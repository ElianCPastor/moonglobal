# web_moonglobal — sitio público de Moon Global Logistics

Sitio estático bilingüe (ES principal / EN) con scroll cinematográfico
(GSAP + Lenis), sensación cálida «cualquiera puede importar» (NO oscuro/
futurista — decisión firme del usuario). Incluye cotizador.

## ⚠️ ADVERTENCIA CRÍTICA DE SINCRONIZACIÓN

La copia de PRODUCCIÓN vive en el VPS (`/opt/moonglobal-site`, servida por el
Caddy de moon-control-tower en https://moonglobalpe.com) y tiene **commits
locales que NUNCA se subieron a este repo** (arreglos hechos en el servidor
con permiso del usuario). Este repo local está DESACTUALIZADO respecto a
producción. Antes de editar aquí: traer primero los cambios del VPS
(`ssh -i ~/.ssh/moon_deploy_key root@187.127.60.165`, revisar
`/opt/moonglobal-site`, git log) o se pisarán arreglos de producción.
GitHub Pages (eliancpastor.github.io/moonglobal) fue el hosting inicial y ya
NO es la producción.

## Estructura

- `index.html` — landing (hero soleado, secciones scroll-driven)
- `cotizador.html` + `js/cotizador.js` — cotizador; las tarifas están en la
  constante `RATES` de ese JS
- `assets/img/logo-mark.png` — logo oficial (transparente, extraído de
  «logo parte 2.png» del usuario)
- `css/`, `js/`, `tools/`
- Guías SEO (solo español, sin JS): `importar-desde-china/`, `carga-consolidada-lcl/`,
  `contenedor-completo-fcl/`, `carga-aerea/`, `agenciamiento-de-aduanas/`. Las genera
  `python3 tools/build_pages.py` (también `sitemap.xml`): editar el texto allí, no en
  los `index.html`. Usan rutas absolutas (`/css/...`).
- `robots.txt` (Cloudflare antepone su bloque gestionado), `llms.txt`, `404.html`,
  `favicon.ico`.

## Datos de contacto en el sitio

WhatsApp real del negocio: +51 927 349 567 (verificar que ningún placeholder
+51 987 654 321 sobreviva). Correo: operaciones@moonglobalpe.com.

## Deploy

Cambios → commit aquí → sincronizar con `/opt/moonglobal-site` en el VPS
(idealmente: unificar primero los commits del VPS con este repo y de ahí en
adelante desplegar por git pull, como moon-control-tower).
