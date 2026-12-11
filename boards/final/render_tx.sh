#!/bin/bash
# render one transition clip for the final: $1 name $2 row(X|H) $3 t0 $4 dir (with frames/, optional cut/) $5 window start s $6 word $7 label ("" = none)
# -> boards/final/tx/$1.mp4 (1920x1080, 23.976, no audio; the assembler uses proxy audio). Start time on the new base = $5.
name=$1;row=$2;t0=$3;D=$4;S=$5;W=$(python -I -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$6");L=$(python -I -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$7")
O=C:/VOLTAI/boards/final/tx/$name; mkdir -p $O; N=$(ls $D/frames | wc -l); SRC=C:/VOLTAI/boards/storyboard_v1/tx/v2/src/v2.html
one(){ i=$(printf "%03d" $1); t=$(python -I -c "print(round($S+($1-1)/(24000/1001),4))"); c=""; [ -f $D/cut/c_$i.png ] && c="&c=file:///$D/cut/c_$i.png"
 d="C:/Users/chord/AppData/Local/Temp/claude/s/016349543807/scratchpad/ft_${name}_$i"
 "/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=8000 --window-size=1920,1080 --user-data-dir="$d" --screenshot="$O/o_$i.png" "file:///$SRC?r=$row&t=$t&t0=$t0&w=$W&l=$L&f=file:///$D/frames/f_$i.jpg$c" >/dev/null 2>&1; rm -rf "$d" 2>/dev/null; }
export -f one; export name row t0 D S W L O SRC
seq 1 $N | xargs -P 10 -I{} bash -c 'one {}'
ffmpeg -v error -y -framerate 24000/1001 -i $O/o_%03d.png -c:v libx264 -pix_fmt yuv420p -crf 16 -preset medium C:/VOLTAI/boards/final/tx/$name.mp4
echo "$name start $S frames $(ls $O | wc -l)"
