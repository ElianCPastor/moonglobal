/* ============================================================
   MOON GLOBAL — home
   Hero profesional (video soleado) + 2 escenas "scroll = play"
   + contenedor 3D girando + efectos (grano, partículas, glass,
   viñeta, puentes de color, pacing). Todo movimiento = GSAP.
   ============================================================ */
(() => {
  "use strict";

  /* Manifest — actualizar tras tools/extract-frames.sh */
  const SCENES = {
    travesia: { count: 73 },
    llegada: { count: 97 },
  };
  /* Teléfono en vertical: juego de fotogramas recortado al centro (más ligero) */
  const isPhone = window.matchMedia("(max-width: 820px) and (orientation: portrait)").matches;
  const FRAME_PATH = (name, i) =>
    `assets/frames/${name}${isPhone ? "-m" : ""}/f_${String(i + 1).padStart(3, "0")}.webp`;

  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const hasGsap = typeof gsap !== "undefined" && typeof ScrollTrigger !== "undefined";

  /* ---------- i18n ---------- */
  const dict = window.MOON_I18N || {};
  function setLang(lang) {
    const strings = dict[lang];
    if (!strings) return;
    document.documentElement.lang = lang;
    document.body.dataset.lang = lang;
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.dataset.i18n;
      if (strings[key] != null) el.textContent = strings[key];
    });
    document.querySelectorAll("[data-lang-btn]").forEach((b) => {
      const on = b.dataset.langBtn === lang;
      b.classList.toggle("is-active", on);
      b.setAttribute("aria-pressed", String(on));
    });
    try {
      localStorage.setItem("moon-lang", lang);
    } catch (_) {}
  }
  document.querySelectorAll("[data-lang-btn]").forEach((btn) => {
    btn.addEventListener("click", () => setLang(btn.dataset.langBtn));
  });
  let initial = "es";
  try {
    initial = localStorage.getItem("moon-lang") || "es";
  } catch (_) {}
  setLang(initial);

  /* ---------- Scrubber de frames ---------- */
  class FrameScrubber {
    constructor(section) {
      this.section = section;
      this.name = section.dataset.scene;
      this.count = SCENES[this.name] ? SCENES[this.name].count : 0;
      this.canvas = section.querySelector(".scene__canvas");
      this.ctx = this.canvas.getContext("2d");
      this.images = new Array(this.count).fill(null);
      this.loadedCount = 0;
      this.current = -1;
      this.loadingStarted = false;
      this.resize();
    }

    resize() {
      const dpr = Math.min(window.devicePixelRatio || 1, 1.75);
      this.canvas.width = Math.round(this.section.clientWidth * dpr);
      this.canvas.height = Math.round(this.section.clientHeight * dpr);
      if (this.current >= 0) this.draw(this.current, true);
    }

    load() {
      if (this.loadingStarted) return;
      this.loadingStarted = true;
      const order = [];
      for (let i = 0; i < this.count; i += 4) order.push(i);
      for (let i = 0; i < this.count; i++) if (i % 4 !== 0) order.push(i);
      let cursor = 0;
      const next = () => {
        if (cursor >= order.length) return;
        const idx = order[cursor++];
        const img = new Image();
        img.decoding = "async";
        img.onload = img.onerror = () => {
          if (img.complete && img.naturalWidth) this.images[idx] = img;
          this.loadedCount++;
          if (this.current < 0 && idx === 0) this.draw(0);
          next();
        };
        img.src = FRAME_PATH(this.name, idx);
      };
      for (let k = 0; k < 8; k++) next();
    }

    nearestLoaded(i) {
      if (this.images[i]) return i;
      for (let d = 1; d < this.count; d++) {
        if (this.images[i - d]) return i - d;
        if (this.images[i + d]) return i + d;
      }
      return -1;
    }

    draw(rawIndex, force = false) {
      const target = Math.max(0, Math.min(this.count - 1, Math.round(rawIndex)));
      const i = this.nearestLoaded(target);
      if (i < 0 || (i === this.current && !force)) return;
      this.current = i;
      const img = this.images[i];
      const cw = this.canvas.width;
      const ch = this.canvas.height;
      const scale = Math.max(cw / img.naturalWidth, ch / img.naturalHeight);
      const w = img.naturalWidth * scale;
      const h = img.naturalHeight * scale;
      this.ctx.drawImage(img, (cw - w) / 2, (ch - h) / 2, w, h);
    }
  }

  const sceneSections = [...document.querySelectorAll("[data-scene]")];
  const scrubbers = new Map();
  sceneSections.forEach((s) => scrubbers.set(s, new FrameScrubber(s)));
  window.addEventListener("resize", () => scrubbers.forEach((sc) => sc.resize()), {
    passive: true,
  });

  const loadObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          scrubbers.get(e.target).load();
          loadObserver.unobserve(e.target);
        }
      });
    },
    { rootMargin: "180% 0px" },
  );
  sceneSections.forEach((s) => loadObserver.observe(s));

  /* ---------- Video del hero: el póster ya está pintado por CSS ---------- */
  const heroVideo = document.querySelector(".hero__video");
  const conn = navigator.connection;
  const lite = prefersReduced || (conn && (conn.saveData || /2g/.test(conn.effectiveType || "")));
  if (heroVideo && !lite) {
    heroVideo.addEventListener("playing", () => heroVideo.classList.add("is-playing"), {
      once: true,
    });
    heroVideo.src = isPhone ? heroVideo.dataset.srcM : heroVideo.dataset.src;
    heroVideo.play().catch(() => {});
  }

  /* ---------- Videos ambiente ---------- */
  const lazyVideos = document.querySelectorAll("[data-lazy-video]");
  const videoObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        const v = entry.target;
        if (entry.isIntersecting) {
          if (lite) return;
          if (!v.src && v.dataset.src) v.src = v.dataset.src;
          v.play().catch(() => {});
        } else v.pause();
      });
    },
    { rootMargin: "200px 0px" },
  );
  lazyVideos.forEach((v) => videoObserver.observe(v));

  /* ---------- Nav: claro / sobre-hero / sobre-escena ---------- */
  const nav = document.getElementById("nav");
  function updateNavTone() {
    nav.classList.toggle("is-scrolled", window.scrollY > 40);
    nav.classList.toggle("is-hero", window.scrollY < innerHeight * 0.7);
  }
  window.addEventListener("scroll", updateNavTone, { passive: true });
  updateNavTone();

  /* ---------- Experiencia ---------- */
  function startExperience() {
    if (!hasGsap || prefersReduced) {
      /* Sin movimiento: la página ya es legible tal cual (CSS por defecto);
         solo se pinta un fotograma fijo en cada escena. */
      scrubbers.forEach((sc) => {
        sc.load();
        const mid = Math.floor(sc.count / 2);
        const t = setInterval(() => {
          if (sc.nearestLoaded(mid) >= 0) {
            sc.resize();
            sc.draw(mid, true);
            clearInterval(t);
          }
        }, 200);
      });
      return;
    }

    document.documentElement.classList.add("motion");
    scrubbers.forEach((sc) => sc.resize());

    gsap.registerPlugin(ScrollTrigger);

    const lenis = new Lenis({ lerp: 0.09, wheelMultiplier: 0.95, touchMultiplier: 1.4 });
    lenis.on("scroll", ScrollTrigger.update);
    gsap.ticker.add((time) => lenis.raf(time * 1000));
    gsap.ticker.lagSmoothing(0);

    const NAV_OFFSET = -64;
    document.querySelectorAll('a[href^="#"]').forEach((a) => {
      a.addEventListener("click", (e) => {
        const target = document.querySelector(a.getAttribute("href"));
        if (target) {
          e.preventDefault();
          lenis.scrollTo(target, {
            duration: 1.2,
            offset: target.id === "top" ? 0 : NAV_OFFSET,
            onComplete: () => {
              /* el foco sigue al salto, para quien navega con teclado */
              if (target.id !== "top") {
                target.setAttribute("tabindex", "-1");
                target.focus({ preventScroll: true });
              }
            },
          });
          history.replaceState(null, "", a.getAttribute("href"));
        }
      });
    });
    /* El foco del teclado nunca cae en algo aún oculto por una entrada */
    document.addEventListener("focusin", (e) => {
      const hidden = e.target.closest && e.target.closest("[data-stagger]");
      if (hidden) gsap.set(hidden, { opacity: 1, y: 0, overwrite: true });
    });

    /* Hero: entrada inmediata y elegante */
    gsap.fromTo(
      "[data-hero-in]",
      { y: 34, autoAlpha: 0 },
      { y: 0, autoAlpha: 1, duration: 1.0, stagger: 0.1, ease: "power3.out", delay: 0.15 },
    );

    /* Contadores del hero (arrancan al cargar) */
    document.querySelectorAll("[data-count]").forEach((el) => {
      const target = Number(el.dataset.count);
      const decimals = Number(el.dataset.decimals || 0);
      const step = 1 / 10 ** decimals;
      gsap.fromTo(
        el,
        { innerText: 0 },
        {
          innerText: target,
          duration: 1.6,
          delay: 0.5,
          ease: "power2.out",
          snap: { innerText: step },
          onUpdate() {
            el.innerText = Number(el.innerText).toFixed(decimals);
          },
        },
      );
    });

    /* Cue del hero */
    gsap.fromTo(
      "#scrollPulse",
      { scaleY: 1, opacity: 1 },
      { scaleY: 0.4, opacity: 0.3, duration: 1.1, yoyo: true, repeat: -1, ease: "sine.inOut" },
    );

    /* Grano (jitter GSAP) */
    gsap.to("#grain", {
      x: "random(-42, 42)",
      y: "random(-42, 42)",
      duration: 0.12,
      repeat: -1,
      repeatRefresh: true,
      ease: "steps(1)",
    });

    /* Ticker */
    gsap.to("#tickerTrack", { xPercent: -50, duration: 32, repeat: -1, ease: "none" });

    /* Contenedor 3D: giro horizontal continuo */
    const box = document.getElementById("containerBox");
    if (box) {
      gsap.set(box, { rotateX: -12, rotateY: 20 });
      gsap.to(box, { rotateY: "+=360", duration: 17, repeat: -1, ease: "none" });
    }

    /* Escenas de película */
    sceneSections.forEach((section) => {
      const sc = scrubbers.get(section);
      const pinPct = Number(section.dataset.pin || 280);
      const phases = [...section.querySelectorAll(".scene__phase")].map((el) => {
        const [i1, i2, o1, o2] = el.dataset.phase.split(",").map(Number);
        return { el, i1, i2, o1, o2 };
      });
      const voyageFill = section.querySelector("#voyageFill");
      const voyageShip = section.querySelector("#voyageShip");

      ScrollTrigger.create({
        trigger: section,
        start: "top top",
        end: "+=" + pinPct + "%",
        pin: true,
        scrub: 0.65,
        anticipatePin: 1,
        onEnter: () => nav.classList.add("is-dark"),
        onEnterBack: () => nav.classList.add("is-dark"),
        onLeave: () => nav.classList.remove("is-dark"),
        onLeaveBack: () => nav.classList.remove("is-dark"),
        onUpdate(self) {
          const p = self.progress;
          sc.draw(p * (sc.count - 1));
          for (const ph of phases) {
            let a = 0;
            if (ph.i2 > ph.i1 && p >= ph.i1 && p < ph.i2) a = (p - ph.i1) / (ph.i2 - ph.i1);
            else if (p >= ph.i2 && p < ph.o1) a = 1;
            else if (p >= ph.o1 && p < ph.o2) a = 1 - (p - ph.o1) / (ph.o2 - ph.o1);
            const y = (1 - a) * 24 * (p < ph.i2 ? 1 : -1);
            gsap.set(ph.el, { autoAlpha: a, y, overwrite: "auto" });
          }
          if (voyageFill) {
            voyageFill.style.width = p * 100 + "%";
            voyageShip.style.left = p * 100 + "%";
          }
        },
      });
      /* La primera fase es visible desde el arranque de la escena */
      const first = phases[0];
      if (first && first.i1 === 0 && first.i2 === 0) gsap.set(first.el, { autoAlpha: 1 });
    });

    /* Papel: reveals */
    ScrollTrigger.batch("[data-stagger]", {
      start: "top 87%",
      once: true,
      /* solo opacidad (nunca visibility): ocultar un bloque que contiene el
         foco del teclado lo haría perder */
      onEnter: (batch) => {
        const fresh = batch.filter((el) => !el.contains(document.activeElement));
        gsap.fromTo(
          fresh,
          { y: 48, opacity: 0 },
          { y: 0, opacity: 1, duration: 0.9, stagger: 0.09, ease: "power3.out" },
        );
      },
    });
    gsap.utils
      .toArray(".paper__title, .paper .kicker:not(.kicker--light), .paper__text")
      .forEach((el) => {
        gsap.from(el, {
          y: 32,
          autoAlpha: 0,
          duration: 0.85,
          ease: "power3.out",
          scrollTrigger: { trigger: el, start: "top 89%", once: true },
        });
      });

    /* Cita */
    const quote = document.querySelector("[data-quote]");
    if (quote) {
      gsap.fromTo(
        quote,
        { opacity: 0.12, filter: "blur(6px)", y: 26 },
        {
          opacity: 1,
          filter: "blur(0px)",
          y: 0,
          ease: "none",
          scrollTrigger: { trigger: quote, start: "top 85%", end: "top 42%", scrub: true },
        },
      );
    }

    /* Teléfono flotante */
    const phone = document.querySelector("[data-float]");
    if (phone) {
      gsap.to(phone, { y: -12, duration: 3.2, yoyo: true, repeat: -1, ease: "sine.inOut" });
    }

    /* Partículas doradas suaves (visibles en claro y oscuro) */
    const pCanvas = document.getElementById("particles");
    const pCtx = pCanvas.getContext("2d");
    let pw, ph2, parts;
    function initParticles() {
      const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      pw = pCanvas.width = Math.round(innerWidth * dpr);
      ph2 = pCanvas.height = Math.round(innerHeight * dpr);
      const N = innerWidth < 720 ? 26 : 48;
      parts = Array.from({ length: N }, () => ({
        x: Math.random() * pw,
        y: Math.random() * ph2,
        r: (Math.random() * 1.7 + 0.6) * dpr,
        vy: (Math.random() * 0.2 + 0.05) * dpr,
        vx: (Math.random() * 0.12 - 0.06) * dpr,
        a: Math.random() * 0.09 + 0.03,
      }));
    }
    initParticles();
    window.addEventListener("resize", initParticles, { passive: true });
    gsap.ticker.add(() => {
      pCtx.clearRect(0, 0, pw, ph2);
      for (const p of parts) {
        p.y -= p.vy;
        p.x += p.vx;
        if (p.y < -4) {
          p.y = ph2 + 4;
          p.x = Math.random() * pw;
        }
        pCtx.beginPath();
        pCtx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        pCtx.fillStyle = `rgba(216, 178, 90, ${p.a})`;
        pCtx.fill();
      }
    });

    ScrollTrigger.refresh();

    /* Llegar con #sección (p. ej. desde el cotizador): las escenas fijadas
       cambian la altura de la página, así que el salto se rehace al final. */
    const jumpToHash = () => {
      if (location.hash.length < 2) return;
      let target = null;
      try {
        target = document.querySelector(location.hash);
      } catch (_) {}
      if (!target) return;
      lenis.resize(); /* la altura acaba de cambiar con las escenas fijadas */
      lenis.scrollTo(target, { immediate: true, offset: NAV_OFFSET, force: true });
    };
    jumpToHash();
    window.addEventListener("load", () => {
      ScrollTrigger.refresh();
      jumpToHash();
    });
  }

  startExperience();
})();
