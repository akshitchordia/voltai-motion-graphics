#!/bin/bash
# $1=option P|F|T  $2=key 1|2|3 -> mg06/stills_v2/MG06v2_$1_k$2.png  (keys: 81.9 "AI math problems", 89.9 "every possible input", 94.4 "the exact bug")
T=$(echo "81.9 89.9 94.4" | cut -d' ' -f$2); w=$(python -I -c "print(round($T-76.6,4))"); d="C:/Users/chord/AppData/Local/Temp/claude/s/929668775068/scratchpad/v2_$1$2"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=5000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/mg06/stills_v2/MG06v2_$1_k$2.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/mg67.html?m=6&o=$1&w=$w" >/dev/null 2>&1
rm -rf "$d"
