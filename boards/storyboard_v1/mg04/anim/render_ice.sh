#!/bin/bash
# MG04 iceberg round 2: $1 = version (1-4), $2 = frame (1..192) -> out_ice$1/o_NNN.png
V=$1; i=$2; n=$(printf "%03d" $i); w=$(python -I -c "print(round(($i-1)/23.976,4))"); d="C:/Users/chord/AppData/Local/Temp/claude/s/578956509880/scratchpad/ice_${V}_$n"
mkdir -p "C:/VOLTAI/boards/storyboard_v1/mg04/anim/out_ice$V"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=3000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/mg04/anim/out_ice$V/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/mg04ice.html?v=$V&w=$w" >/dev/null 2>&1
rm -rf "$d"
