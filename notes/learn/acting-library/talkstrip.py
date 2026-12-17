"""The talking strip (uncanny analysis, Sam's Y to all, 17 Dec): every gesture in the shared set played the way films
use it, on a TALKING face with a mood on, the gesture's face laid over the mood by the kit's own rule
(actingset.lay: added, cut at what Sam passed), its jaw left out while he talks (as acting.pose does), the pupils
held where the block put them unless the gesture moves them (as acting.pose does). Each frame shows him at a medium
close-up (big) and, top right, the same moment at wide-shot size (his face about 100 dots tall), so a move that
only reads close up shows.

    python3 notes/learn/acting-library/talkstrip.py OUT_DIR [GESTURE ...]     one clip per gesture, then all joined

Startle and sigh are silent moves (actingset.USE): he talks after them, not during.
"""
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gestures as GS        # noqa: E402
import facerange as FR       # noqa: E402
import actingset as AS       # noqa: E402
import body as B             # noqa: E402
import views as V            # noqa: E402

# each gesture with the mood it is usually said with, and whether he talks during it
PLAN = [('nod', 'sincere', True), ('head shake', 'sad', True), ('shrug', 'sheepish', True),
        ('point', 'bored', True), ('sigh', 'exasperated', False), ('startle', 'startled', False),
        ('surprise', 'curious', True), ('lean in', 'curious', True), ('slump', 'defeated', True),
        ('palms up', 'pleading', True), ('hand to chest', 'sincere', True)]
TALK = ['etc', 'AI', 'E', 'MBP', 'O', 'etc', 'FV', 'AI', 'L', 'E', 'WQ', 'O']     # a stand-in line, a shape a drawing
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
WIDE = 0.45                  # the wide-shot scale (face about 100 dots tall)
EYES = ('look', 'focus', 'focus_eyes', 'head_dx')


def face_for(sp, mood, g, t, talks_now, talks_in_gesture):
    """The face the kit would draw: the mood, the gesture's face laid over it, the mouth talking or at rest."""
    j = V.standing(sp)
    gf = AS.apply(j, sp, g, t, GS.S) if t is not None else {}
    d = {**sp, **FR.REST, **AS.feeling(mood, 'clear')}
    eyes = {c: gf.pop(c) for c in list(gf) if c in EYES}
    if talks_in_gesture:
        gf.pop('jaw', None)
        gf.pop('shout', None)
    AS.lay(d, gf)
    for c, v in eyes.items():
        d[c] = d.get(c, 0.0) + v
    d['mouth'] = talks_now or 'rest'
    return d, j


def frame(sp, name, mood, d, j, g):
    img = B.canvas(FR.BG)
    V.person(img, B.Cam(1.0, 540, 960), GS.NECK[0], GS.NECK[1], GS.S, d, 0.0, float(g[0]), j)
    small = B.canvas(FR.BG)
    V.person(small, B.Cam(1.0, 540, 960), 540, 900, WIDE, d, 0.0, float(g[0]), j)
    img = img.convert('RGB').resize((1080, 1920), Image.LANCZOS)
    small = small.convert('RGB').resize((1080, 1920), Image.LANCZOS).crop((390, 560, 690, 1160))
    import house_look as HL
    img = HL.for_sam(img).convert('RGB')
    small = HL.for_sam(small).convert('RGB')
    img.paste(small, (770, 250))
    dr = ImageDraw.Draw(img)
    dr.rectangle((770, 250, 1069, 849), outline=(120, 120, 120), width=3)
    dr.text((60, 90), name, fill=(20, 20, 20), font=ImageFont.truetype(FONT, 54))
    dr.text((60, 160), f'{mood}, ' + ('talking through it' if name not in ('startle', 'sigh') else 'silent, then talks'),
            fill=(80, 80, 80), font=ImageFont.truetype(FONT, 38))
    dr.text((782, 806), 'wide shot', fill=(80, 80, 80), font=ImageFont.truetype(FONT, 30))
    return img


def clip(sp, name, mood, talks, out_dir):
    g = AS.gesture(name)
    fr = os.path.join(out_dir, 'frames-' + name.replace(' ', '-'))
    os.makedirs(fr, exist_ok=True)
    n = int(round((GS.LEAD + g[1] + GS.TAIL + (0.0 if talks else 1.0)) * GS.DRAW))
    hold = GS.FPS // GS.DRAW
    k = 0
    for i in range(n):
        t = i / GS.DRAW - GS.LEAD
        tg = min(max(0.0, t), g[1])
        in_g = 0.0 <= t <= g[1]
        talking = (t >= -0.2 and (t <= g[1] + 0.3 if talks else t > g[1])) and t <= g[1] + 1.0
        shape = 'v:' + TALK[i % len(TALK)] if talking else None
        d, j = face_for(sp, mood, g, tg if in_g else (0.0 if t < 0 else g[1]), shape, talks)
        im = frame(sp, name, mood, d, j, g)
        for _ in range(hold):
            im.save(os.path.join(fr, f'{k:04d}.png'))
            k += 1
    out = os.path.join(out_dir, name.replace(' ', '-') + '-practice.mp4')   # practice: never read as a finished film (17 Dec)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(GS.FPS), '-i',
                    os.path.join(fr, '%04d.png'), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out],
                   check=True)
    return out


if __name__ == '__main__':
    out_dir = sys.argv[1]
    want = sys.argv[2:]
    os.makedirs(out_dir, exist_ok=True)
    sp = FR.person('disgraced', 'journalist')
    paths = [clip(sp, n, m, tk, out_dir) for n, m, tk in PLAN if not want or n in want]
    for p in paths:
        print(p)
    if len(paths) > 1:
        print(GS.join(paths, os.path.join(out_dir, 'talking-strip-practice.mp4')))
