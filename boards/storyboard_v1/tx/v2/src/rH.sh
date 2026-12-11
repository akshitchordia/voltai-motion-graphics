#!/bin/bash
# hook test frame $1 (001..054) -> animH/out/o_$1.png
B=C:/VOLTAI/boards/storyboard_v1/tx/v2; i=$1; t=$(python -I -c "print(round(10.8+($((10#$i))-1)/23.976,4))")
c=""; [ -f $B/animH/cutq/c_$i.png ] && c="&c=../animH/cutq/c_$i.png"; [ -f $B/animH/cut/c_$i.png ] && c="&c=../animH/cut/c_$i.png"
d="C:/Users/chord/AppData/Local/Temp/claude/s/016349543807/scratchpad/rH_$i"; mkdir -p $B/animH/out
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=8000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="$B/animH/out/o_$i.png" "file:///$B/src/v2.html?r=H&t=$t&f=../animH/frames/f_$i.jpg$c" >/dev/null 2>&1
rm -rf "$d" 2>/dev/null
