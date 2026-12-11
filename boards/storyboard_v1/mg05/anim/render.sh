#!/bin/bash
# MG05 options: O=1|2|3, frame $1 (1-based, of 269) -> mg05/anim/out$O/o_NNN.png
i=$1; n=$(printf "%03d" $i); w=$(python -I -c "print(round(($i-1)/23.976,4))"); d="C:/Users/chord/AppData/Local/Temp/claude/s/929668775068/scratchpad/m5_${O}_$n"
mkdir -p "C:/VOLTAI/boards/storyboard_v1/mg05/anim/out$O"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=4000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/mg05/anim/out$O/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/mg05.html?o=$O&w=$w" >/dev/null 2>&1
rm -rf "$d"
