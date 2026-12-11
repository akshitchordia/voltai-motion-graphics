#!/bin/bash
n=$(printf "%03d" $1); u="C:/Users/chord/AppData/Local/Temp/claude/s/016349543807/scratchpad/end_$n"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=15000 --window-size=1920,1080 --user-data-dir="$u" --screenshot="C:/VOLTAI/boards/storyboard_v1/mgend/out/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/mgend/src/end.html?i=$1" >/dev/null 2>&1
rm -rf "$u" 2>/dev/null
