#!/bin/bash
# render camera-test frame $1 (1-based) of 168 -> anim/out/o_NNN.png
i=$1; n=$(printf "%03d" $i); w=$(python -I -c "print(round(($i-1)/23.976,4))")
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=2500 --window-size=1920,1080 --user-data-dir="C:/Users/chord/AppData/Local/Temp/claude/s/578956509880/scratchpad/cam_$n" --screenshot="C:/VOLTAI/boards/storyboard_v1/anim/out/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/cam.html?s=CL&b=formal&w=$w&bg=../anim/frames/f_$n.jpg" >/dev/null 2>&1
