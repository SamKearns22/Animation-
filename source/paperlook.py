#!/usr/bin/env python3
"""paperlook: rule S7's guard on the finished render (Sam, 30 Nov: "This is supposed to be an automatic style that comes
with every new satire film ... the fact that it wasn't applied is concerning").

Huwbris was drawn by its own frame-by-frame render and went to Sam twice flat: no paper grain, no soft shadows. The engine
(film_engine.render) lays the house look on every drawing, but a film that draws its own frames never passes through it, and
the only check (film_engine.look_faults) reads the film's source for the words 'house_look', never the pictures. So
finish.py (every animatic and final) now measures the clean render itself: the paper's grain on flat areas of a few frames.

MAP
  grain(video, times) ... the flat areas' texture: the lowest quarter of the 32-pixel blocks' spread of brightness, per frame
  faults(video, film) ... [] when the paper is on; else the one line to show (a film may waive with PAPER_OK = "why" in its file)

    python3 source/paperlook.py VIDEO.mp4     prints the grain (laid paper: about 3; flat: 0)
"""
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

MIN_GRAIN = 1.0        # laid paper measures 3.0-3.2 on Patriots 5 and Huwbris; a flat drawing 0.0; video noise alone under 0.3


def _duration(video):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video]))


def grain_of(img):
    a = np.asarray(img.convert('L'), float)
    h, w = a.shape
    sd = [a[y:y + 32, x:x + 32].std() for y in range(0, h - 32, 32) for x in range(0, w - 32, 32)]
    return float(np.percentile(sd, 25))


def grain(video, times=None):
    d = _duration(video)
    times = times or [d * f for f in (0.15, 0.4, 0.65, 0.85)]
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        for t in times:
            png = os.path.join(tmp, 'f.png')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', video, '-frames:v', '1', png], check=True)
            out.append(grain_of(Image.open(png)))
    return out


def faults(video, film=None):
    why = getattr(film, 'PAPER_OK', None)
    if why:
        return []
    g = grain(video)
    if sorted(g)[len(g) // 2] < MIN_GRAIN:
        return [f'S7: {os.path.basename(video)} has no paper look (grain {max(g):.2f}, laid paper is about 3): the film drew its own '
                'frames and never went through film_engine.render, which lays house_look.apply on every drawing. Apply it to each '
                'drawing before the video is made (not to captions), or set PAPER_OK = "why" in the film file']
    return []


if __name__ == '__main__':
    print([round(x, 2) for x in grain(sys.argv[1])])
