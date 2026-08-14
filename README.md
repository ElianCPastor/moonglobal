# Moon Global — sitio "scroll = play"

Sitio bilingüe (ES principal / EN), tema claro alegre y profesional (crema + teal
MoonGlobal + dorado sol). Landing con video soleado y contenido inmediato,
dos escenas "la película se reproduce al hacer scroll" (travesía y llegada),
contenedor 3D girando 360°, y **cotizador express** (`cotizador.html`) con
precio referencial editable en `js/cotizador.js` (objeto RATES).

Estático puro — sube la carpeta tal cual a GitHub Pages, Netlify o Vercel.

## Ver en local

```bash
python3 -m http.server 8899
# → http://localhost:8899
```

## Cómo funciona

- **Escenas de película** (`.scene[data-scene]`): GSAP ScrollTrigger fija la sección
  (`data-pin` = duración en % de viewport) y el progreso del scroll mueve el
  "playhead": cada frame JPEG se dibuja en un `<canvas>` (cover-fit, DPR-aware).
  Los textos entran/salen por fases (`data-phase="in1,in2,out1,out2"` en fracciones
  del progreso). Cero `@keyframes` a mano: todo movimiento es GSAP.
- **Lenis** con pacing afinado (lerp 0.085) + scrub suavizado (0.65).
- **Seis efectos**: grano de película (jitter GSAP), partículas (canvas),
  viñeta, tarjetas glass, tintes de color por escena, pacing de scroll.
- **Carga**: preloader ligado a los frames del hero (revela al 40 %); las demás
  escenas precargan al acercarse (2 pasadas: cada 4.º frame primero).
- Fallback automático para `prefers-reduced-motion` o sin GSAP: frame medio
  estático + textos visibles.

## Regenerar las secuencias de frames

```bash
./tools/extract-frames.sh   # ffmpeg → assets/frames/<escena>/f_NNN.jpg (1440w, q4)
```

Si cambias FPS o recortas videos, actualiza los `count` del manifest `SCENES`
en `js/main.js`.

## Editar contenido

- Textos ES/EN: `js/i18n.js`
- Contacto: buscar `wa.me` y `mailto:` en `index.html` (placeholder actual)
- Videos fuente: `assets/video/` (generados con Higgsfield · Seedance 2.0)
