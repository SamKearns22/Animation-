#!/usr/bin/env python3
"""Dumbsday stills for Sam (rule S7, Sam 3 Dec: every picture he sees carries the paper look). The film file never
lays the house look itself (film_engine.look_faults: the engine does it on renders), so stills for Sam come from here:
the whole frame first, then any crop or scale. The checks keep reading the clean frame (dumbsday.frame_image).

    python3 source/dumbsday_stills.py OUT.jpg T [T ...]     film times side by side at phone size, paper look on
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def still(t):
    import dumbsday as D
    import house_look
    return house_look.for_sam(D.frame_image(t).convert('RGB'))


def sheet(out, ts, w=540):
    from PIL import Image
    ims = [still(t).resize((w, w * 16 // 9)) for t in ts]
    sh = Image.new('RGB', (w * len(ims), w * 16 // 9), (255, 255, 255))
    for k, im in enumerate(ims):
        sh.paste(im, (w * k, 0))
    sh.save(out, quality=90)
    return out


if __name__ == '__main__':
    if len(sys.argv) >= 3:
        print(sheet(sys.argv[1], [float(x) for x in sys.argv[2:]]))
    else:
        print(__doc__)
