#!/bin/bash
S=${S:-C1}
# render one animation frame: $1 = frame number (1-based)
i=$1; n=$(printf "%03d" $i); t=$(python -I -c "print(round(($i-1)/23.976,4))")
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=2500 --window-size=1920,1080 --user-data-dir="C:/Users/chord/AppData/Local/Temp/claude/s/578956509880/scratchpad/chr$((i%4))" --screenshot="C:/VOLTAI/boards/directions_v2/anim/out_$S/o_$n.png" "file:///C:/VOLTAI/boards/directions_v2/src/comp.html?s=$S&b=formal&t=$t&bg=../anim/frames/f_$n.jpg" >/dev/null 2>&1
