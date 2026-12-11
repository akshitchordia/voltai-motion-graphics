#!/bin/bash
# $1=row (TA..C2) $2=k (1-5) -> stills/$1_k$2.png
d="C:/Users/chord/AppData/Local/Temp/claude/s/016349543807/scratchpad/tx_$1$2"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=6000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/tx/stills/$1_k$2.png" "file:///C:/VOLTAI/boards/storyboard_v1/tx/src/tx.html?r=$1&k=$2" >/dev/null 2>&1
rm -rf "$d"
