/* ============================================================
   MOON GLOBAL — cotizador express
   Tarifas REFERENCIALES editables (USD, 2026). La cotización
   final siempre la confirma el equipo por WhatsApp.
   ============================================================ */
(() => {
  "use strict";

  /* ---- Tarifas referenciales (edítalas aquí) ---- */
  const RATES = {
    lcl: {
      perCbm: { china: 55, india: 65, europa: 70 }, // flete por m³ (mín. 1 m³)
      local: 220, // gastos locales puerto
      customs: 160, // agenciamiento de aduana
      deliveryLima: 130,
    },
    fcl20: {
      flat: { china: 1500, india: 1750, europa: 1650 },
      local: 480,
      customs: 260,
      deliveryLima: 260,
      maxCbm: 28,
    },
    fcl40: {
      flat: { china: 1900, india: 2150, europa: 2050 },
      local: 520,
      customs: 260,
      deliveryLima: 280,
      maxCbm: 60,
    },
    air: {
      perKg: { china: 6.2, india: 6.8, europa: 5.8 }, // por kg cobrable (mín. 45 kg)
      volumetricDivisor: 6000, // kg volumétrico = cm³/6000 → m³*166.7
      local: 160,
      customs: 160,
      deliveryLima: 90,
      minKg: 45,
    },
    provinceExtra: 250, // adicional entrega en provincias
    igv: 0.18, // impuestos aprox. sobre valor CIF (referencial)
    rangeLow: 0.9,
    rangeHigh: 1.15,
  };

  /* ---------- i18n (compartido con la home) ---------- */
  const dict = window.MOON_I18N || {};
  let lang = "es";
  function setLang(next) {
    const strings = dict[next];
    if (!strings) return;
    lang = next;
    document.documentElement.lang = next;
    document.body.dataset.lang = next;
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.dataset.i18n;
      if (strings[key] != null) el.textContent = strings[key];
    });
    document.querySelectorAll("[data-lang-btn]").forEach((b) => {
      const on = b.dataset.langBtn === next;
      b.classList.toggle("is-active", on);
      b.setAttribute("aria-pressed", String(on));
    });
    if (typeof onLangChange === "function") onLangChange();
    try {
      localStorage.setItem("moon-lang", next);
    } catch (_) {}
  }
  document.querySelectorAll("[data-lang-btn]").forEach((btn) => {
    btn.addEventListener("click", () => setLang(btn.dataset.langBtn));
  });
  try {
    setLang(localStorage.getItem("moon-lang") || "es");
  } catch (_) {
    setLang("es");
  }

  const t = (key) => (dict[lang] && dict[lang][key]) || key;

  /* ---------- Interacciones del formulario ---------- */
  const LIMITS = { weight: [1, 30000], volume: [0.1, 70], value: [0, 5000000] };
  const form = document.getElementById("quoteForm");
  const volumeField = document.getElementById("volumeField");
  const originLabel = document.getElementById("originLabel");
  const importRow = document.getElementById("importRow");
  const submitBtn = document.getElementById("quoteSubmit");
  const errorEl = document.getElementById("quoteError");
  const resultEl = document.getElementById("quoteResult");
  let errorKey = null;

  function shipType() {
    return form.querySelector('input[name="ship"]:checked').value;
  }
  function mode() {
    return form.querySelector('input[name="mode"]:checked').value;
  }
  function setKey(el, key) {
    el.dataset.i18n = key;
    el.textContent = t(key);
  }
  function syncMode() {
    const isExport = mode() === "export";
    setKey(originLabel, isExport ? "qt.q2x" : "qt.q2");
    setKey(submitBtn, isExport ? "qt.goX" : "qt.go");
    importRow.hidden = isExport; /* valor e impuestos solo aplican a importar */
  }
  function showError(key, field) {
    errorKey = key;
    form.querySelectorAll("[aria-invalid]").forEach((el) => el.removeAttribute("aria-invalid"));
    if (!key) {
      errorEl.classList.remove("is-visible");
      errorEl.textContent = "";
      return;
    }
    errorEl.textContent = t(key);
    errorEl.classList.add("is-visible");
    if (field) {
      field.setAttribute("aria-invalid", "true");
      field.focus();
    }
  }
  var onLangChange = () => {
    if (errorKey) errorEl.textContent = t(errorKey);
    /* un resultado calculado en el otro idioma se recalcula al pedirlo de nuevo */
    resultEl.classList.remove("is-visible");
  };

  form.addEventListener("change", (e) => {
    if (e.target.name === "ship") {
      const isFcl = shipType().startsWith("fcl");
      volumeField.style.opacity = isFcl ? "0.45" : "1";
      volumeField.querySelector("input").disabled = isFcl;
    }
    if (e.target.name === "mode") {
      syncMode();
      resultEl.classList.remove("is-visible");
    }
  });
  syncMode();

  /* Devuelve el primer dato fuera de rango, o null */
  function invalidField() {
    const ship = shipType();
    const check = (id, required) => {
      const el = document.getElementById(id);
      const raw = el.value.trim();
      if (raw === "") return required ? el : null;
      const n = Number(raw);
      const [min, max] = LIMITS[id];
      return Number.isFinite(n) && n >= min && n <= max ? null : el;
    };
    const w = check("weight", true);
    if (w) return { key: "qt.errWeight", field: w };
    if (!ship.startsWith("fcl")) {
      const v = check("volume", ship === "lcl");
      if (v) return { key: "qt.errVolume", field: v };
    }
    if (mode() === "import") {
      const val = check("value", false);
      if (val) return { key: "qt.errValue", field: val };
    }
    return null;
  }

  /* ---------- Cálculo ---------- */
  function estimate() {
    const origin = form.querySelector('input[name="origin"]:checked').value;
    const ship = shipType();
    const weight = Number(document.getElementById("weight").value) || 0;
    const volume = Number(document.getElementById("volume").value) || 0;
    const value = mode() === "import" ? Number(document.getElementById("value").value) || 0 : 0;
    const dest = document.getElementById("dest").value;

    const rows = [];
    let freight = 0;
    let local = 0;
    let customs = 0;
    let delivery = 0;
    let warning = null;

    if (ship === "lcl") {
      if (volume <= 0 || weight <= 0) return { error: true };
      const chargeableCbm = Math.max(volume, weight / 1000, 1);
      freight = chargeableCbm * RATES.lcl.perCbm[origin];
      local = RATES.lcl.local;
      customs = RATES.lcl.customs;
      delivery = RATES.lcl.deliveryLima;
      rows.push([t("qt.rowFreight") + ` (${chargeableCbm.toFixed(1)} m³)`, freight]);
      if (volume > 12) warning = t("qt.warnFcl");
    } else if (ship === "fcl20" || ship === "fcl40") {
      if (weight <= 0) return { error: true };
      const cfg = RATES[ship];
      freight = cfg.flat[origin];
      local = cfg.local;
      customs = cfg.customs;
      delivery = cfg.deliveryLima;
      rows.push([t("qt.rowFreight") + (ship === "fcl20" ? " (20')" : " (40' HC)"), freight]);
    } else {
      if (weight <= 0) return { error: true };
      const volKg = volume > 0 ? volume * 1_000_000 / RATES.air.volumetricDivisor : 0;
      const chargeableKg = Math.max(weight, volKg, RATES.air.minKg);
      freight = chargeableKg * RATES.air.perKg[origin];
      local = RATES.air.local;
      customs = RATES.air.customs;
      delivery = RATES.air.deliveryLima;
      rows.push([t("qt.rowFreight") + ` (${Math.round(chargeableKg)} kg)`, freight]);
      if (chargeableKg > 2000) warning = t("qt.warnSea");
    }

    rows.push([t("qt.rowLocal"), local]);
    rows.push([t("qt.rowCustoms"), customs]);
    rows.push([t("qt.rowDelivery") + (dest === "prov" ? ` (${t("qt.q7b")})` : ""), delivery + (dest === "prov" ? RATES.provinceExtra : 0)]);

    const subtotal = rows.reduce((s, [, v]) => s + v, 0);

    let taxes = null;
    if (value > 0) {
      taxes = (value + subtotal) * RATES.igv;
      rows.push([t("qt.rowTaxes"), taxes]);
    }

    const total = subtotal + (taxes || 0);
    return {
      error: false,
      rows,
      low: Math.round((total * RATES.rangeLow) / 10) * 10,
      high: Math.round((total * RATES.rangeHigh) / 10) * 10,
      warning,
      summary: { origin, ship, weight, volume, dest, value },
    };
  }

  const fmt = (n) =>
    "$" + Math.round(n).toLocaleString(lang === "es" ? "es-PE" : "en-US");

  const rangeEl = document.getElementById("resultRange");
  const rowsEl = document.getElementById("resultRows");
  const noteEl = document.getElementById("resultNote");
  const ctaEl = document.getElementById("resultCta");
  const waEl = document.getElementById("resultWa");
  const shipNames = () => ({ lcl: "LCL", fcl20: "FCL 20'", fcl40: "FCL 40'HC", air: t("qt.q3d") });
  const originName = (o) => t({ china: "qt.o1", india: "qt.o2", europa: "qt.o3" }[o]);
  const waLink = (msg) => "https://wa.me/51918264315?text=" + encodeURIComponent(msg);
  function show() {
    resultEl.classList.add("is-visible");
    const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    resultEl.scrollIntoView({ behavior: calm ? "auto" : "smooth", block: "start" });
  }

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const bad = invalidField();
    if (bad) {
      showError(bad.key, bad.field);
      resultEl.classList.remove("is-visible");
      return;
    }
    showError(null);

    /* Exportación: no hay tarifas de exportación aquí, así que no se inventa
       un precio; se prepara la consulta para WhatsApp. */
    if (mode() === "export") {
      const ship = shipType();
      const weight = Number(document.getElementById("weight").value);
      const volume = ship.startsWith("fcl") ? 0 : Number(document.getElementById("volume").value) || 0;
      const origin = form.querySelector('input[name="origin"]:checked').value;
      resultEl.classList.add("qresult--export");
      setKey(rangeEl, "qt.xTitle");
      rowsEl.innerHTML = "";
      setKey(noteEl, "qt.xNote");
      setKey(ctaEl, "qt.xCta");
      waEl.href = waLink(
        `${t("qt.xMsg")} ${originName(origin)} · ${shipNames()[ship]} · ${weight} kg` +
          (volume ? ` · ${volume} m³` : "") +
          ".",
      );
      show();
      return;
    }

    const r = estimate();
    if (r.error) {
      showError("qt.errWeight", document.getElementById("weight"));
      resultEl.classList.remove("is-visible");
      return;
    }
    resultEl.classList.remove("qresult--export");
    delete rangeEl.dataset.i18n;
    setKey(noteEl, "qt.rnote");
    setKey(ctaEl, "qt.rcta");

    rangeEl.textContent = `${fmt(r.low)} – ${fmt(r.high)}`;
    rowsEl.innerHTML = "";
    for (const [label, amount] of r.rows) {
      const div = document.createElement("div");
      div.className = "qresult__row";
      const l = document.createElement("span");
      l.textContent = label;
      const v = document.createElement("span");
      v.textContent = fmt(amount);
      div.append(l, v);
      rowsEl.appendChild(div);
    }
    if (r.warning) {
      const div = document.createElement("div");
      div.className = "qresult__row";
      const l = document.createElement("span");
      l.textContent = r.warning;
      div.appendChild(l);
      rowsEl.appendChild(div);
    }

    const s = r.summary;
    waEl.href = waLink(
      `${t("qt.waMsg")} ${t("qt.q1a")} · ` +
        `${originName(s.origin)} · ${shipNames()[s.ship]} · ${s.weight} kg` +
        (s.volume ? ` · ${s.volume} m³` : "") +
        (s.value ? ` · USD ${s.value}` : "") +
        ` · ${s.dest === "prov" ? t("qt.q7b") : t("qt.q7a")}. ` +
        `${t("qt.waMsg2")} ${fmt(r.low)}–${fmt(r.high)}.`,
    );
    show();
  });
})();
