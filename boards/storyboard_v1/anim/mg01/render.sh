#!/bin/bash
# render MG01 test frame $1 (1-based, of 228) -> anim/mg01/out/o_NNN.png
i=$1; n=$(printf "%03d" $i); w=$(python -I -c "print(round(($i-1)/23.976,4))")
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=2500 --window-size=1920,1080 --user-data-dir="C:/Users/chord/AppData/Local/Temp/claude/s/578956509880/scratchpad/m1_${G:-lens}_$n" --screenshot="C:/VOLTAI/boards/storyboard_v1/anim/mg01/out_${G:-lens}/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/mg01.html?g=${G:-lens}&w=$w&bg=../anim/mg01/frames/f_$n.jpg" >/dev/null 2>&1
rm -rf "C:/Users/chord/AppData/Local/Temp/claude/s/578956509880/scratchpad/m1_${G:-lens}_$n"
