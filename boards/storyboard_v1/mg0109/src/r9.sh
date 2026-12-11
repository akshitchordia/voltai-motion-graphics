#!/bin/bash
D=C:/VOLTAI/boards/storyboard_v1/mg0109; n=$(printf "%03d" $1); t=$(python -I -c "print(108.4+($1-1)/23.976)" | tr -d '\r'); u="C:/Users/chord/AppData/Local/Temp/claude/s/016349543807/scratchpad/m9_$n"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=10000 --window-size=1920,1080 --user-data-dir="$u" --screenshot="$D/mg09a/out/o_$n.png" "file:///$D/src/sb0109.html?m=09&o=A&i=$1&t=$t&f=file:///$D/mg09a/frames/f_$n.jpg" >/dev/null 2>&1
rm -rf "$u" 2>/dev/null
