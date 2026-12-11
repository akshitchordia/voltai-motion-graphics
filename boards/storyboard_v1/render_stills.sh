#!/bin/bash
# usage: render_stills.sh MG01 MG02 ...  -> stills/MGxx.png (headless Chrome, 1920x1080)
cd "$(dirname "$0")"
S="C:/Users/chord/AppData/Local/Temp/claude/s/578956509880/scratchpad"
one(){ m=$1; d="$S/ud_$m"; mkdir -p "$d"
 "/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --user-data-dir="$d" --virtual-time-budget=4000 --window-size=1920,1080 --screenshot="C:/VOLTAI/boards/storyboard_v1/stills/$m.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/sb.html?m=$m" >/dev/null 2>&1
 t=$("/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --allow-file-access-from-files --user-data-dir="$d" --virtual-time-budget=3000 --dump-dom "file:///C:/VOLTAI/boards/storyboard_v1/src/sb.html?m=$m" 2>/dev/null | grep -o '<title>[^<]*' ); echo "$m $t"; }
export -f one; export S
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one {}'
