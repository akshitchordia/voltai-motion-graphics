#!/bin/bash
# $1=row $2=frame index -> anim/C1b/out/o_NNN.png
n=$(printf "%03d" $2); d="C:/Users/chord/AppData/Local/Temp/claude/s/016349543807/scratchpad/rf_$1_$n"; mkdir -p C:/VOLTAI/boards/storyboard_v1/tx/anim/C1b/out
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=6000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/tx/anim/C1b/out/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/tx/src/anim.html?r=$1&i=$2&cb=1" >/dev/null 2>&1
rm -rf "$d"
