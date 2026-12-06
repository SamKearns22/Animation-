#!/bin/bash
# Animatic 6 (scene-2 chat 10, note 55): animatic 5 for shots 1-3 (0-23.6 s) + shot 4 redrawn (every pixel of the
# furniture and cash shows the nearest part) from /tmp/w/s4 (`huangderful_s4.py frames /tmp/w/s4 30`), the song under
# all, to 27.5 s. (Animatic 5: v13 0-12.3 s + shot 2 from /tmp/w/s2sing + animatic 4 from 20.6 s.) Change OUT and the
# inputs for the next animatic.
set -e
cd "$(dirname "$0")/.."
MIX=music/parody-chorus/wonderful-time-parody-chorus.m4a
OUT=animations/drafts/huang-derful-animatic6.mp4
ffmpeg -v error -y -i animations/drafts/huang-derful-animatic5.mp4 -framerate 30 -start_number 708 -i /tmp/w/s4/f%05d.png \
 -i $MIX -filter_complex \
"[0:v]fps=30,trim=end_frame=708,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v0];\
[1:v]fps=30,format=yuv420p,setsar=1[v1];\
[v0][v1]concat=n=2:v=1:a=0[v];[2:a]atrim=0:27.5,asetpts=PTS-STARTPTS,afade=t=out:st=27.0:d=0.5[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart $OUT
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -show_entries format=duration -of csv=p=0 $OUT
