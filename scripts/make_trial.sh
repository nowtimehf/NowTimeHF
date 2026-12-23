#!/usr/bin/env bash
# Build a trial-reel variant from a finished Short/Reel.
# Usage: scripts/make_trial.sh <in.mp4> <out.mp4> <start_seconds> "HOOK LINE 1" ["HOOK LINE 2"]
#   start_seconds: 0 keeps the original title card; 2.2 cuts it and opens on movement (cold open).
#   Hook lines are burned in mid-frame (chest height, clear of Instagram's top and bottom UI) for the
#   first HOOK_SECS seconds (default 3) over live movement, with the brand yellow accent bar.
#   HOOK_Y (default 700) moves the hook block down/up when the default would cover a face.
set -euo pipefail
IN="$1"; OUT="$2"; SS="$3"; L1="$4"; L2="${5:-}"; HS="${HOOK_SECS:-3}"; Y="${HOOK_Y:-700}"; EN="enable=lt(t\,$HS)"
FONT="$(cd "$(dirname "$0")/.." && pwd)/brand/Anton-Regular.ttf"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
printf '%s' "$L1" > "$TMP/l1.txt"; printf '%s' "$L2" > "$TMP/l2.txt"
BOX="drawbox=x=0:y=$Y:w=iw:h=$([ -n "$L2" ] && echo 300 || echo 170):color=black@0.55:t=fill:$EN"
T1="drawtext=fontfile=$FONT:textfile=$TMP/l1.txt:fontsize=96:fontcolor=white:x=(w-tw)/2:y=$((Y+25)):borderw=3:bordercolor=black:$EN"
VF="$BOX,$T1"
if [ -n "$L2" ]; then
  VF="$VF,drawtext=fontfile=$FONT:textfile=$TMP/l2.txt:fontsize=96:fontcolor=white:x=(w-tw)/2:y=$((Y+150)):borderw=3:bordercolor=black:$EN"
fi
BAR_Y=$([ -n "$L2" ] && echo $((Y+285)) || echo $((Y+155)))
VF="$VF,drawbox=x=(iw-160)/2:y=$BAR_Y:w=160:h=8:color=0xF2B705:t=fill:$EN"
ffmpeg -v error -y -ss "$SS" -i "$IN" -vf "$VF" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 128k -movflags +faststart "$OUT"
echo "built $OUT ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT" | cut -d. -f1)s)"
