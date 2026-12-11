#!/bin/bash
# M=6|7 O=D|A|C, frame $1 -> mg0$M/anim/out$O${V}/o_NNN.png
i=$1; n=$(printf "%03d" $i); w=$(python -I -c "print(round(($i-1)/23.976,4))"); d="C:/Users/chord/AppData/Local/Temp/claude/s/929668775068/scratchpad/a${M}${O}_$n"
mkdir -p "C:/VOLTAI/boards/storyboard_v1/mg0$M/anim/out$O${V}"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=5000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/mg0$M/anim/out$O${V}/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/mg67.html?m=$M&o=$O&w=$w" >/dev/null 2>&1
rm -rf "$d"
