#!/bin/bash
# MG03 B animated: frame $1 (1-based, of 116) -> mg03/anim/out_d/o_NNN.png
i=$1; n=$(printf "%03d" $i); w=$(python -I -c "print(round(($i-1)/23.976,4))"); d="C:/Users/chord/AppData/Local/Temp/claude/s/929668775068/scratchpad/m3d_$n"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=3000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/mg03/anim/out_d/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/mg03d.html?w=$w&bg=../mg03/anim/frames/f_$n.jpg" >/dev/null 2>&1
rm -rf "$d"
