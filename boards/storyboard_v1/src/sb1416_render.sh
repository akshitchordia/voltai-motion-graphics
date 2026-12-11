#!/bin/bash
# $1=m (14|15|16) $2=o (A-D) $3=k (1|2) -> mg$m/stills/MG${m}_${o}_k${k}.png
d="C:/Users/chord/AppData/Local/Temp/claude/s/929668775068/scratchpad/sb_$1$2$3"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=4000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/mg$1/stills/MG$1_$2_k$3.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/sb1416.html?m=$1&o=$2&k=$3" >/dev/null 2>&1
rm -rf "$d"
