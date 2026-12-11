#!/bin/bash
# $1 name $2 window start $3 tin $4 tout $5 word -> tx3/$1.mp4
n=$1;D=C:/VOLTAI/boards/final/tx3/$n;W=$(python -I -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$5");mkdir -p $D/out
one(){ i=$(printf "%03d" $1);u="C:/Users/chord/AppData/Local/Temp/claude/s/016349543807/scratchpad/t3_${n}_$i"
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=10000 --window-size=1920,1080 --user-data-dir="$u" --screenshot="$D/out/o_$i.png" "file:///C:/VOLTAI/boards/final/tx3/src/bits.html?d=$D&s=$S&i=$1&tin=$TI&tout=$TO&w=$W" >/dev/null 2>&1; rm -rf "$u" 2>/dev/null; }
export -f one; export n D W S=$2 TI=$3 TO=$4
seq 1 $(ls $D/frames|wc -l) | xargs -P 10 -I{} bash -c 'one {}'
ffmpeg -v error -y -framerate 24000/1001 -i $D/out/o_%03d.png -c:v libx264 -crf 16 -pix_fmt yuv420p C:/VOLTAI/boards/final/tx3/$n.mp4; echo $n done
