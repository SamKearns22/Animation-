#!/bin/bash
# usage: SCRATCH=DIR source/huangderful_join.sh  (DIR/s2sing holds section 2 frames from python3 source/huangderful_s2.py DIR/s2sing 30)
# Section 1 (v13, 0-12.3 s, 30 fps) then section 2 (12.3-23.6 s, frames 369 on): one picture after the other and the
# full song unbroken under both (Sam, 5 Dec, note 35: "the two scenes need to connect naturally in the music").
set -e
cd "$(dirname "$0")/.."
S=${SCRATCH:-/tmp/w}
F=$S/s2sing
OUT=animations/drafts/huang-derful-sections1-2.mp4
MIX=music/parody-chorus/wonderful-time-parody-chorus.m4a
ffmpeg -v error -y -i animations/drafts/huang-derful-section1-v13.mp4 -framerate 30 -start_number 369 -i $F/f%05d.png -i $MIX \
 -filter_complex "[0:v]fps=30,format=yuv420p,setsar=1[v0];[1:v]fps=30,format=yuv420p,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v];\
[2:a]atrim=0:23.6,asetpts=PTS-STARTPTS[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart $OUT
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT; echo "section 2 frames: $(ls $F/f*.png | wc -l)"
