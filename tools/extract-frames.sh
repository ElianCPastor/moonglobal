#!/usr/bin/env bash
# Fotogramas de las escenas "scroll = play".
# Salida por escena:
#   assets/frames/<escena>/f_NNN.webp     1280 px de ancho (ordenador y horizontal)
#   assets/frames/<escena>-m/f_NNN.webp   540x720, recorte central (teléfono en vertical)
# Necesita ffmpeg y cwebp.
set -euo pipefail
FPS=12
extract () {
  local name="$1" src="$2"
  local tmp; tmp="$(mktemp -d)"
  local out="assets/frames/$name" outm="assets/frames/$name-m"
  mkdir -p "$out" "$outm"; rm -f "$out"/f_*.webp "$outm"/f_*.webp
  ffmpeg -y -loglevel error -i "$src" -vf "fps=${FPS},scale=1440:810" -q:v 3 "$tmp/f_%03d.jpg"
  for f in "$tmp"/f_*.jpg; do
    local b; b="$(basename "$f" .jpg)"
    cwebp -quiet -q 52 -resize 1280 0 "$f" -o "$out/$b.webp"
    cwebp -quiet -q 50 -crop 416 0 608 810 -resize 540 720 "$f" -o "$outm/$b.webp"
  done
  rm -rf "$tmp"
  echo "$name: $(ls "$out" | wc -l | tr -d ' ') fotogramas · $(du -sh "$out" | cut -f1) + $(du -sh "$outm" | cut -f1) (teléfono)"
}
extract travesia assets/video/travesia.mp4
extract llegada  assets/video/llegada.mp4
echo "Listo. Actualiza los counts en js/main.js (SCENES)."
# Video del hero (desde assets/video/hero.mp4):
#   ffmpeg -i assets/video/hero.mp4 -an -vf scale=1600:-2 -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -movflags +faststart assets/video/hero-d.mp4
#   ffmpeg -i assets/video/hero.mp4 -an -vf "crop=710:946,scale=540:720" -c:v libx264 -preset slow -crf 28 -pix_fmt yuv420p -movflags +faststart assets/video/hero-m.mp4
