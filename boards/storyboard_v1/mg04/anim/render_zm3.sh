#!/bin/bash
# MG04 floating A animated: $1 = frame -> out_zm3/o_NNN.png
i=$1; n=$(printf "%03d" $i); w=$(python -I -c "print(round(($i-1)/23.976,4))"); d="C:/Users/chord/AppData/Local/Temp/claude/s/578956509880/scratchpad/zm3_$n"
mkdir -p C:/VOLTAI/boards/storyboard_v1/mg04/anim/out_zm3
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=4000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/mg04/anim/out_zm3/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/mg04zoom3.html?w=$w" >/dev/null 2>&1
rm -rf "$d"
