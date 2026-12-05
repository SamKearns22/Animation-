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
[ -n "$S4ONLY" ] || ffmpeg -v error -y -i animations/drafts/huang-derful-section1-v13.mp4 -framerate 30 -start_number 369 -i $F/f%05d.png -i $MIX \
 -filter_complex "[0:v]fps=30,format=yuv420p,setsar=1[v0];[1:v]fps=30,format=yuv420p,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v];\
[2:a]atrim=0:23.6,asetpts=PTS-STARTPTS[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart $OUT
[ -n "$S4ONLY" ] || { ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT; echo "section 2 frames: $(ls $F/f*.png | wc -l)"; }

# Shot 4 (scene-2 chat 6; Sam, 5 Dec: "Please get started on the animatic"): sections 1-2 as joined above, then shot 4
# (23.6-27.5 s, frames from python3 source/huangderful_s4.py frames DIR/s4 30), the song unbroken to 27.5 s (fading
# over its last half second). Run with S4ONLY=1 to reuse the sections 1-2 video already joined.
F4=$S/s4
if [ -d "$F4" ]; then
  A=animations/drafts/huang-derful-animatic1.mp4
  ffmpeg -v error -y -i $OUT -framerate 30 -start_number 708 -i $F4/f%05d.png -i $MIX \
   -filter_complex "[0:v]fps=30,format=yuv420p,setsar=1[v0];[1:v]fps=30,scale=1080:1920,format=yuv420p,setsar=1[v1];\
[v0][v1]concat=n=2:v=1:a=0[v];[2:a]atrim=0:27.5,asetpts=PTS-STARTPTS,afade=t=out:st=27.0:d=0.5[a]" \
   -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart $A
  ffprobe -v error -show_entries format=duration -of csv=p=0 $A; echo "shot 4 frames: $(ls $F4/f*.png | wc -l)"
fi
