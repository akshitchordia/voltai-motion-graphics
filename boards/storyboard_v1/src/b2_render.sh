#!/bin/bash
# NEW BASE renders (11 Dec 2026). PAGE=mg67|mg05b|mg03d, Q=extra query (e.g. "m=6&o=G"), OUT=out dir under storyboard_v1, frame $1 (1-based)
i=$1; n=$(printf "%03d" $i); w=$(python -I -c "print(round(($i-1)/23.976,4))"); d="C:/Users/chord/AppData/Local/Temp/claude/s/929668775068/scratchpad/b2_${PAGE}_$n"
mkdir -p "C:/VOLTAI/boards/storyboard_v1/$OUT"
if [ "$PAGE" = mg03d ]; then X="&bg=../mg03/anim_b2/frames/f_$n.jpg&mt=../mg03/anim_b2/matte/f_$n.png"; else X="&b=2"; fi
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=5000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="C:/VOLTAI/boards/storyboard_v1/$OUT/o_$n.png" "file:///C:/VOLTAI/boards/storyboard_v1/src/$PAGE.html?$Q&w=$w$X" >/dev/null 2>&1
rm -rf "$d"
