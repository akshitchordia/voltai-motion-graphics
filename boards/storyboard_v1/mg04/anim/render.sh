#!/bin/bash
# MG04 animated: $1 = page (c2 | v3), $2 = frame (1..192) -> out_$1/o_NNN.png
P=$1; i=$2; n=$(printf "%03d" $i); w=$(python -I -c "print(round(($i-1)/23.976,4))"); d="C:/Users/chord/AppData/Local/Temp/claude/s/578956509880/scratchpad/m4_${P}_$n"
mkdir -p "C:/VOLTAI/boards/storyboard_v1/mg04/anim/out_$P"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=3000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/mg04/anim/out_$P/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/mg04$P.html?w=$w" >/dev/null 2>&1
rm -rf "$d"
