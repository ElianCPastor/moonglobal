#!/usr/bin/env bash
# Extracción automatizada de frames para las escenas "scroll = play".
# Salida: assets/frames/<escena>/f_NNN.jpg (1440w, JPEG q4)
set -euo pipefail
FPS=12
WIDTH=1440
QUALITY=4
extract () {
  local name="$1" src="$2"
  local out="assets/frames/$name"
  mkdir -p "$out"; rm -f "$out"/*.jpg
  ffmpeg -y -loglevel error -i "$src" -vf "fps=${FPS},scale=${WIDTH}:-2" -q:v ${QUALITY} "$out/f_%03d.jpg"
  echo "$name: $(ls "$out" | wc -l | tr -d ' ') frames · $(du -sh "$out" | cut -f1)"
}
extract travesia assets/video/travesia.mp4
extract llegada  assets/video/llegada.mp4
echo "Done. Actualiza los counts en js/main.js (SCENES)."
