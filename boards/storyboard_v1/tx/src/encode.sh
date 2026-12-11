#!/bin/bash
# $1=row $2=out name
cd C:/VOLTAI/boards/storyboard_v1/tx/anim/$1
ffmpeg -v error -y -framerate 24000/1001 -i out/o_%03d.png -i audio.m4a -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -crf 17 -preset medium -c:a copy -shortest ../$2.mp4
