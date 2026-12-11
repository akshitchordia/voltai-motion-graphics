#!/bin/bash
# storyboard still: $1=row $2=t -> stills/$1_$2.png (uses frames/f_$2.jpg and cut/c_$2.png if present)
d="C:/Users/chord/AppData/Local/Temp/claude/s/016349543807/scratchpad/rs_$1_$2"; B=C:/VOLTAI/boards/storyboard_v1/tx/v2
c=""; [ -f $B/cut/c_$2.png ] && c="&c=../cut/c_$2.png"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=8000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="$B/stills/$1_$2.png" "file:///$B/src/v2.html?r=$1&t=$2&f=../frames/f_$2.jpg$c" >/dev/null 2>&1
rm -rf "$d" 2>/dev/null
