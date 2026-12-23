#!/usr/bin/env bash
# Re-cut a main-lane Reel/Short to house standard: trim dead lead-in, cap the length,
# burn in a cold-open hook over live movement.
#
# Usage: scripts/make_reel_cut.sh <in.mp4> <out.mp4> <start_seconds> <duration_seconds> "HOOK LINE 1" ["HOOK LINE 2"]
#   start_seconds   where the exercise actually begins (skips walking into frame / setting up)
#   duration_seconds total output length. Main-lane data: best Reels are 17-22s, median watch ~5s.
#   HOOK_Y (default 700) moves the hook block; use ~300 for floor work where the subject sits low
#                        in frame, leaving the top third empty.
#   HOOK_SECS (default 3) how long the hook stays up.
#
# Same visual treatment as scripts/make_trial.sh (Anton, black scrim, brand yellow bar) so
# re-cuts are indistinguishable from the hooked Reels already running.
set -euo pipefail
IN="$1"; OUT="$2"; SS="$3"; DUR="$4"; L1="$5"; L2="${6:-}"; HS="${HOOK_SECS:-3}"; Y="${HOOK_Y:-700}"
EN="enable=lt(t\,$HS)"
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
ffmpeg -v error -y -ss "$SS" -t "$DUR" -i "$IN" -vf "$VF" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 128k -movflags +faststart "$OUT"
echo "built $OUT ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT" | cut -d. -f1)s)"
