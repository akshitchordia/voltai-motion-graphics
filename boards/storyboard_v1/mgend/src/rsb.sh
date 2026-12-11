#!/bin/bash
o=$1;t=$2;u="C:/Users/chord/AppData/Local/Temp/claude/s/016349543807/scratchpad/sb19_${o}_$t"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=15000 --window-size=1920,1080 --user-data-dir="$u" --screenshot="C:/VOLTAI/boards/storyboard_v1/mgend/sb19/${o}_$t.png" "file:///C:/VOLTAI/boards/storyboard_v1/mgend/src/sb19.html?o=$o&t=$t" >/dev/null 2>&1
rm -rf "$u" 2>/dev/null
