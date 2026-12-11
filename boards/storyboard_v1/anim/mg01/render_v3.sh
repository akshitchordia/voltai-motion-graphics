#!/bin/bash
# MG01 v3 (site-exact grid): V=follow|wander|read, frame $1 (1-based, of 228) -> anim/mg01/v3_$V/o_NNN.png
i=$1; n=$(printf "%03d" $i); w=$(python -I -c "print(round(($i-1)/23.976,4))"); d="C:/Users/chord/AppData/Local/Temp/claude/s/578956509880/scratchpad/m3_${V}_$n"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=3000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/anim/mg01/v3_$V/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/mg01g.html?v=$V&w=$w&bg=../anim/mg01/frames/f_$n.jpg" >/dev/null 2>&1
rm -rf "$d"
