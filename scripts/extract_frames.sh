#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VIDEO_DIR="$PROJECT_ROOT/data/raw_video"
OUT_DIR="$PROJECT_ROOT/data/frames"

mkdir -p "$OUT_DIR"

# 抽幀頻率：每秒 2 張（你走得慢可以改成 1）
FPS=2

# 抽幀畫質：2~5 都可，數字越小越清晰、檔案越大
JPG_QUALITY=3

echo "Video dir: $VIDEO_DIR"
echo "Output dir: $OUT_DIR"
echo "FPS=$FPS, JPG_QUALITY=$JPG_QUALITY"
echo

for v in "$VIDEO_DIR"/*.MOV "$VIDEO_DIR"/*.mov; do
  [[ -e "$v" ]] || continue
  base="$(basename "$v")"
  name="${base%.*}"

  sub="$OUT_DIR/$name"
  mkdir -p "$sub"

  echo "Extracting frames from: $base"
  ffmpeg -hide_banner -loglevel error \
    -i "$v" \
    -vf "fps=${FPS}" \
    -q:v "$JPG_QUALITY" \
    "$sub/${name}_%05d.jpg"

  count=$(ls -1 "$sub"/*.jpg 2>/dev/null | wc -l | tr -d ' ')
  echo "  -> $count frames saved to $sub"
  echo
done

echo "Done."

