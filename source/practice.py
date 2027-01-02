#!/usr/bin/env python3
"""MAP  practice: the one way to make a practice clip, a test clip or a test still, in the house look by itself (Sam, 27 Dec: "Ensure our art style here remains our house style in all clips
including practice clips"). The look is whatever rustic.py and house_look.py lay on a film. Nothing here switches the look off, and there is no grey version.

  clip(out, draw, secs) .... draw(img, t) paints one picture on a PIL page 1080 x 1920 (people with blocks_people.draw, a creature of its own through rustic.thing; settings and props just drawn, they are straight); 12 drawings a second, `PROGRESS n%` as it goes
  still(out, draw, t) ...... one picture of it
  strip(out, draw, times) .. several side by side, to look at before the clip is made
  finish(img) .............. a picture already painted some other way (a Sheet, an array): the colours, the shadows and the paper laid on it
  beside(out, pics) ........ run by all of them: OUT-beside-our-films.jpg, the picture next to three finished films at the same size, and how thick its lines are (linetest.py): look at it first
  room(img) ................ what is behind when the clip brings nothing: a plain painted wall, a skirting board and a floor (bg=None in clip)

A practice with places, words or acting in it is quicker as a short plan (python3 source/film_plan.py new NAME): a plan has the look by itself too.
    python3 source/practice.py test OUT.jpg|OUT.mp4    three people of the kit in it, to look at
"""
import os
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import house_look                # noqa: E402
import houseline                 # noqa: E402
import rustic                    # noqa: E402

W, H, FPS = 1080, 1920, 12
LOOK = ['house']                 # the house line (Sam, 28 Dec), whatever film's people the clip borrows; only First Strike's own practice clip, passed before that day, keeps the old edge
PRACTICE = True                  # film_engine.render: no film checks
WALL, SKIRT, FLOOR = (176, 160, 138), (222, 211, 190), (132, 104, 78)


def room(img, floor=1500):
    """A plain wall and floor in the film's own warm colours; floor: how far down the page they meet."""
    from PIL import ImageDraw

    from body import INK
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, floor), fill=WALL)
    d.rectangle((0, floor, W, H), fill=FLOOR)
    d.rectangle((-9, floor - 46, W + 9, floor), fill=SKIRT, outline=INK, width=max(1, round(houseline.line(4, 4))))


def finish(img, zoom=1.):
    """The set's rough line and the paper look on a painted picture; people on it that rustic knows keep the line they have."""
    img = img if isinstance(img, Image.Image) else Image.fromarray(np.asarray(img, np.uint8))
    rustic.wear(LOOK[0])
    return house_look.apply(rustic.line(img.convert('RGB'), (1., 540., 960.), zoom)).convert('RGB')


def painted(draw, t, bg=None):
    """One picture with its lines, before the paper (the engine lays that)."""
    import body
    body.SS = 1                     # this page is 1080 dots wide: one dot is one dot (at the films' 2 everybody came out twice the size)
    rustic.wear(LOOK[0])
    img = Image.new('RGB', (W, H), WALL)
    room(img) if bg is None else img.paste(bg if isinstance(bg, Image.Image) else bg(t))
    rustic.page(img)
    got = rustic.whole(img, lambda im: draw(im, t))
    return rustic.line(got if isinstance(got, Image.Image) else img, (1., 540., 960.), 1.)


def picture(draw, t, bg=None):
    return house_look.apply(painted(draw, t, bg)).convert('RGB')


def clip(out, draw, secs, size=(1080, 1920), bg=None, sound=None):
    """The clip, written to `out` by the films' own engine. sound: a WAV."""
    import cv2

    import body
    import film_engine as E
    # the kept pictures do not know which draw() made them: a map clip came out with six seconds of Tel Aviv in it, or died with KeyError (This Again, 2 Jan). So each clip starts with none kept
    shutil.rmtree(os.path.join(os.environ.get('FILM_CACHE', os.path.expanduser('~/.cache/filmcache')), f'practice-{size[0]}x{size[1]}-ss1'), ignore_errors=True)
    was = cv2.getNumThreads()
    cv2.setNumThreads(1)            # before the helpers start: set inside one it waited for ever (27 Dec)
    try:
        E.render('practice', out, size=size, ss=1, fps=FPS, dur=max(1, round(secs * FPS)) / FPS, picture=lambda t: painted(draw, t, bg), overlay=lambda im, t: im, shot_of=lambda t: 'clip', sound=lambda: None,
                 write_wav=(lambda path, mix: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sound, '-t', str(secs), path], check=True)) if sound else _silence(secs), set_ss=lambda v: setattr(body, 'SS', 1), redo=('clip',), stamp=False, of=sys.modules[__name__])
    finally:
        cv2.setNumThreads(was)
    beside(out, [picture(draw, secs / 2, bg)])
    return out


def beside(out, pics):
    """What was made, beside our finished films at the same size: OUT-beside-our-films.jpg (linetest.py)."""
    if LOOK[0] == 'house':
        import linetest
        linetest.tell(pics, os.path.splitext(out)[0] + '-beside-our-films.jpg')


def _silence(secs):
    return lambda path, mix: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(secs), path], check=True)


def still(out, draw, t=0., bg=None):
    im = picture(draw, t, bg)
    im.save(out, quality=93)
    beside(out, [im])
    return out


def strip(out, draw, times, bg=None, tall=640):
    ims = [picture(draw, t, bg) for t in times]
    beside(out, ims[:2])
    ims = [im.resize((tall * W // H, tall), Image.LANCZOS) for im in ims]
    Image.fromarray(np.hstack([np.asarray(im) for im in ims])).save(out, quality=93)
    return out


if __name__ == '__main__':
    import christmas_preach as film
    import film_plan as FP
    F, P, B = film.FROM_PLAN, FP.P, FP.B
    who = [w for w in F.actor if None in F.actor[w]][:3]

    def draw(img, t):
        for w, x in zip(who, (250, 560, 850)):
            P.draw(img, B.Cam(1.0, 540, 960), w, F.actor[w][None].at(t), x, 1690, 1.78 / 900)
    if sys.argv[1:2] == ['test']:
        out = sys.argv[2] if len(sys.argv) > 2 else '/tmp/practice.jpg'
        clip(out, draw, 2.) if out.endswith('.mp4') else strip(out, draw, (0., 1., 2.))
    else:
        print(__doc__)
