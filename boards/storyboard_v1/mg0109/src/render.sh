#!/bin/bash
# $1=m $2=o $3=k $4=t -> stills/MG$1_$2_k$3.png
D=C:/VOLTAI/boards/storyboard_v1/mg0109; u="C:/Users/chord/AppData/Local/Temp/claude/s/016349543807/scratchpad/sb_$1$2$3"
c=""; [ -f $D/cut/c_$4.png ] && c="&c=file:///$D/cut/c_$4.png"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=8000 --window-size=1920,1080 --user-data-dir="$u" --screenshot="$D/stills/MG$1_$2_k$3.png" "file:///$D/src/sb0109.html?m=$1&o=$2&t=$4&f=file:///$D/frames/f_$4.jpg$c" >/dev/null 2>&1
rm -rf "$u"
