#!/bin/bash
# Animatic 5 (scene-2 chat 9): v13 (0-12.3 s) + new shot 2 frames from /tmp/w/s2sing (12.3-20.6 s) + animatic 4 from 20.6 s
# (shots 3-4 unchanged), the song under all, to 27.5 s. Change OUT and the third input for the next animatic.
set -e
cd "$(dirname "$0")/.."
MIX=music/parody-chorus/wonderful-time-parody-chorus.m4a
OUT=animations/drafts/huang-derful-animatic5.mp4
ffmpeg -v error -y -i animations/drafts/huang-derful-section1-v13.mp4 -framerate 30 -start_number 369 -i /tmp/w/s2sing/f%05d.png \
 -i animations/drafts/huang-derful-animatic4.mp4 -i $MIX -filter_complex \
"[0:v]fps=30,trim=end_frame=369,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v0];\
[1:v]fps=30,format=yuv420p,setsar=1[v1];\
[2:v]fps=30,trim=start_frame=618,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v2];\
[v0][v1][v2]concat=n=3:v=1:a=0[v];[3:a]atrim=0:27.5,asetpts=PTS-STARTPTS,afade=t=out:st=27.0:d=0.5[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart $OUT
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -show_entries format=duration -of csv=p=0 $OUT
