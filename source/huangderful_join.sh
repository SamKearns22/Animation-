#!/bin/bash
# usage: SCRATCH=DIR source/huangderful_join.sh  (DIR/s2sing holds section 2 frames from python3 source/huangderful_s2.py DIR/s2sing 30)
# join section 1 (v13) and section 2 (frames at 30 fps) with the full song: 0-12.3 then 13.8-23.6, a 30 ms fade each side of the cut
set -e
cd /home/user/Animation-
S=${SCRATCH:-/tmp/w}
F=$S/s2sing
OUT=animations/drafts/huang-derful-sections1-2.mp4
MIX=music/parody-chorus/wonderful-time-parody-chorus.m4a
N=$(ls $F/f*.png | wc -l)
ffmpeg -v error -y -i animations/drafts/huang-derful-section1-v13.mp4 -framerate 30 -start_number 414 -i $F/f%05d.png -i $MIX \
 -filter_complex "[0:v]fps=30,format=yuv420p,setsar=1[v0];[1:v]fps=30,format=yuv420p,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v];\
[2:a]atrim=0:12.3,asetpts=PTS-STARTPTS,afade=t=out:st=12.27:d=0.03[a0];[2:a]atrim=13.8:23.6,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.03[a1];[a0][a1]concat=n=2:v=0:a=1[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart $OUT
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT; echo frames $N
