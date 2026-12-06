#!/bin/bash
# Animatic 7 (scene-2 chat 10, notes 61-62): animatic 6 for shot 1 (0-12.3 s) + shot 2 redrawn (arms laid along the
# senators' shoulders, the crowd on the new-film drawing) from /tmp/w/s2v7 (`huangderful_s2.py /tmp/w/s2v7 30 12.3
# 20.6`) + animatic 6 from 20.6 s (shots 3-4 unchanged), the song under all, to 27.5 s. (Animatic 6: animatic 5 to
# 23.6 s + shot 4 from /tmp/w/s4.) Change OUT and the inputs for the next animatic.
set -e
cd "$(dirname "$0")/.."
MIX=music/parody-chorus/wonderful-time-parody-chorus.m4a
OUT=animations/drafts/huang-derful-animatic7.mp4
ffmpeg -v error -y -i animations/drafts/huang-derful-animatic6.mp4 -framerate 30 -start_number 369 -i /tmp/w/s2v7/f%05d.png \
 -i $MIX -filter_complex \
"[0:v]fps=30,split[a][b];[a]trim=end_frame=369,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v0];\
[1:v]fps=30,format=yuv420p,setsar=1[v1];\
[b]trim=start_frame=618,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v2];\
[v0][v1][v2]concat=n=3:v=1:a=0[v];[2:a]atrim=0:27.5,asetpts=PTS-STARTPTS,afade=t=out:st=27.0:d=0.5[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart $OUT
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -show_entries format=duration -of csv=p=0 $OUT
