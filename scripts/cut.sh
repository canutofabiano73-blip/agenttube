#!/usr/bin/env bash
# Uso: scripts/cut.sh ENTRADA.mp4 INICIO FIM SAIDA.mp4
# INICIO e FIM em segundos (ex.: 1190 1250). Saída: MP4 vertical 1080x1920.
set -euo pipefail
in="$1"; start="$2"; end="$3"; out="$4"
ffmpeg -y -ss "$start" -to "$end" -i "$in" \
  -vf "crop=ih*9/16:ih,scale=1080:1920" \
  -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 160k -movflags +faststart \
  "$out"
