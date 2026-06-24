#!/usr/bin/env bash
# Extract frames + a dominant-palette swatch from a video for the design-inspo skill.
# Usage: extract_frames.sh <video-or-youtube-url> [out_dir] [fps]
#   fps default 0.5 (one frame every 2s). For motion detail use 1 or 2.
# Produces: <out_dir>/frame_*.png  and  <out_dir>/palette.png (ffmpeg palettegen)
# Then: Read the frames visually AND run analyze_image.py on the key ones.
set -euo pipefail

SRC="${1:?need a video path or URL}"
OUT="${2:-./inspo_frames}"
FPS="${3:-0.5}"
mkdir -p "$OUT"

# If it's a URL, download first with yt-dlp
if [[ "$SRC" =~ ^https?:// ]]; then
  echo "Downloading $SRC ..."
  yt-dlp -q --no-warnings -f "bv*[height<=1080]+ba/b[height<=1080]" -o "$OUT/source.%(ext)s" "$SRC"
  SRC="$(ls "$OUT"/source.* | head -1)"
fi

echo "Extracting frames at ${FPS} fps ..."
ffmpeg -y -loglevel error -i "$SRC" -vf "fps=${FPS}" "$OUT/frame_%03d.png"

echo "Building dominant palette swatch ..."
ffmpeg -y -loglevel error -i "$SRC" -vf "palettegen=max_colors=16" "$OUT/palette.png" || true

# Scene-change frames (visual cuts) for transition/pacing analysis
echo "Extracting scene-change frames ..."
ffmpeg -y -loglevel error -i "$SRC" -vf "select='gt(scene,0.3)',showinfo" -vsync vfr "$OUT/scene_%03d.png" 2>/dev/null || true

N=$(ls "$OUT"/frame_*.png 2>/dev/null | wc -l | tr -d ' ')
S=$(ls "$OUT"/scene_*.png 2>/dev/null | wc -l | tr -d ' ')
echo "Done. $N interval frames, $S scene-change frames in $OUT"
echo "Next: Read the frames, run analyze_image.py on palette.png and key frames."
