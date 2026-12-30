#!/usr/bin/env bash
# Gera o episódio completo. Uso: EP=ep01 ./montar.sh saida.mp4
set -euo pipefail
cd "$(dirname "$0")"; export EP=${EP:-ep01}; OUT=${1:-$EP.mp4}; PY=${PY:-python3}
[ -d node_modules ] || npm install --silent
$PY voz.py            # falas -> voz/*.wav e tempo.json
node marcas.js        # tempos das cenas -> marcas.json
$PY som.py            # trilha + efeitos + voz -> mix_raw.wav
N=$(node -p "Math.floor(require('./tempo.json').dur*30)"); P=4; q=$((N/P)); : > partes.txt; pids=()
for i in $(seq 0 $((P-1))); do a=$((i*q)); b=$(((i+1)*q)); [ $i = $((P-1)) ] && b=$N
  node render.js $a $b parte$i.mp4 & pids+=($!); echo "file 'parte$i.mp4'" >> partes.txt; done
for p in "${pids[@]}"; do wait "$p"; done
ffmpeg -y -loglevel error -f concat -i partes.txt -i mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 \
  -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
rm -f parte?.mp4 partes.txt; echo "pronto: $OUT"
