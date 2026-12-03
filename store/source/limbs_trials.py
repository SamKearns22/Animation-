#!/usr/bin/env python3
"""limbs_trials (STORED 3 Dec 2026, tool audit stage 2): the October tryouts that drew two finished films with the
house limbs, cut out of source/limbs.py word for word so the kit file loads no old film. Not for new films.

  python3 source/limbs.py still OUT.jpg          The Patriots' two-shot, today and with the new limbs, side by side
  python3 source/limbs.py animatic OUT.mp4       The Patriots animatic (540 x 960) with the new limbs
  python3 source/limbs.py cryminister OUT.mp4 [--fixes]   Cry Minister's quick look (540 x 960) with the new limbs;
                                                 --fixes: steady elbows, in-betweens, no flat folds, slower arm pump
  (those commands now live here: python3 store/source/limbs_trials.py ...)
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'source'))
from limbs import HERE, LENS, install   # noqa: E402

# ------------------------------------------------------------------------------------------------ The Patriots

def patriots_frame(PP, t):
    """The Patriots' frame at t without title and captions, drawn by the film's own code."""
    B = PP.B
    view = next(v for v, a, b in PP.SHOTS if a <= t < b)
    img = B.canvas()
    cam = B.Cam(*PP.CAMS[view])
    g = PP.background(img, cam, t)
    PP.gulls(img, cam, t)
    PP.mates(img, cam, g, t, PP.MATES[:1])
    PP.stuck(img, cam, g, t, PP.WHERE)
    PP.mates(img, cam, g, t, PP.MATES[1:])
    (_, fy), s = g.feet(0, 1.0)
    sp, target = PP.rep_state(t, view)
    pst = PP.pro_state(t)
    PP.protester(img, cam, 670, fy - 928 * s, s, pst, t)
    B.person(img, cam, 220, fy - 928 * s, s, sp, t)
    PP.mic(img, B.Local(cam, 220, fy - 928 * s, s), sp['arms']['R'][1], sp['arms']['R'][0], target)
    if pst['arms']['L'][2] == 'point':
        PP.protester(img, cam, 670, fy - 928 * s, s, dict(pst, arm_only='L'), t)
    return img.convert('RGB').resize((1080, 1920), Image.LANCZOS)


def still(out, t=0.6):
    import peepee as PP
    PP.B.SS = 2
    today = patriots_frame(PP, t)
    restore = install(PP.B)
    try:
        new = patriots_frame(PP, t)
    finally:
        restore()
    w, h = 760, int(760 * 1920 / 1080)
    sheet = Image.new('RGB', (2 * w + 60, h + 110), (240, 236, 228))
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 30)
    for i, (im, lab) in enumerate(((today, 'Today'), (new, 'New arm and leg shapes, everything else as today'))):
        sheet.paste(im.resize((w, h), Image.LANCZOS), (20 + i * (w + 20), 20))
        d.text((20 + i * (w + 20), h + 40), lab, font=f, fill=(20, 20, 20))
    sheet.save(out, quality=90)
    print(out)


# ------------------------------------------------------------------------------------------------ Cry Minister fixes

def _arm_near(F, rig, side, target, bend, prev):
    """The rig's arm, but with the elbow on whichever of its two possible sides is nearer to where it was a frame ago
    (the bend rule only chooses the first frame), so an elbow never flips across in a single frame."""
    sh = rig.shoulder(side)
    U, Fh = rig.upper, rig.fore + F.HAND.get('fist', 14)
    dx, dy = target[0] - sh[0], target[1] - sh[1]
    d = min(math.hypot(dx, dy), U + Fh)
    d = max(d, abs(U - Fh) + 1e-3)
    a = math.acos(max(-1.0, min(1.0, (U * U + d * d - Fh * Fh) / (2 * U * d))))
    base = math.atan2(dy, dx)
    cands = [(sh[0] + U * math.cos(base + s_ * a), sh[1] + U * math.sin(base + s_ * a)) for s_ in (1, -1)]
    sgn = -1 if side == 'L' else 1
    key = {'out': lambda e: sgn * e[0], 'in': lambda e: -sgn * e[0], 'down': lambda e: e[1], 'up': lambda e: -e[1]}[bend]
    el = max(cands, key=key)                                # the film's own rule chooses the elbow...
    if prev is not None and math.hypot(el[0] - prev[0], el[1] - prev[1]) > 0.6 * U:
        ok = [e for e in cands if sgn * e[0] >= sgn * sh[0] - 10] or cands   # ...unless it would flip in one frame:
        el = min(ok, key=lambda e: math.hypot(e[0] - prev[0], e[1] - prev[1]))   # then the nearer, never crossed
    dd = math.hypot(target[0] - el[0], target[1] - el[1]) or 1.0
    wr = (el[0] + (target[0] - el[0]) / dd * rig.fore, el[1] + (target[1] - el[1]) / dd * rig.fore)
    return el, wr


def cryminister_fixes(CM):
    if getattr(CM, '_limb_fixes', False):                    # once only
        return
    CM._limb_fixes = True
    F = CM.F
    B_ = CM.B_
    # 3. moves too fast for 12 frames a second: an in-between for "Any job", a longer face-palm swing
    CM.GEST[10] = dict(
        L=B_(10, (-0.1, 'set-up', (-200, 300)), (0.12, 'lift', (-320, 110)), (0.42, 'wide', (-410, 30), 'slow'), (2.0, 'hold', (-400, 40))),
        R=B_(10, (-0.1, 'set-up', (200, 300)), (0.12, 'lift', (320, 110)), (0.42, 'wide', (410, 30), 'slow'), (2.0, 'hold', (400, 40))))
    CM.GEST[15] = dict(R=B_(15, (-0.3, 'set-up', (140, 260)), (-0.17, 'swing out', (290, 60)), (-0.05, 'up', (190, -160)),
                            (0.14, 'palm', (-8, -212)), (4.0, 'hold', (-10, -214))))
    # ("Just STOP YELLING" is the film's own: fists wound up and slammed down, Sam 9 Oct)
    # 2. ("COME ON" now set in the film itself: fists lifted clear of the real app's username)
    # 1. elbows keep to the side they were on: each frame's elbow is the solution nearest the last frame's, walked
    #    through from the start of the shot (so every frame is the same however the render splits the work)
    orig = CM.andy_sp

    def andy_sp(t, n=None):
        sp = orig(t, n)
        n = n or CM.line_of_t(t)
        g = CM.GEST.get(n)
        if not g:
            return sp
        rig = F.Rig(sp)
        t0 = CM.shot_at(t)[1]
        for side, beats in g.items():
            bend = CM.BEND.get(n, {}).get(side, 'out')
            prev = None
            k = math.ceil(t0 * CM.FPS - 1e-6)
            steps = [k / CM.FPS for k in range(k, int(math.floor(t * CM.FPS + 1e-6)) + 1)] or [t]
            if abs(steps[-1] - t) > 1e-6:
                steps.append(t)
            for tt in steps:
                el, wr = _arm_near(F, rig, side, beats.at(tt), bend, prev)
                prev = el
            sp['arms'][side] = (el, wr, 'fist')
        return sp
    CM.andy_sp = andy_sp
    # the selfie: his phone arm swells as it reaches towards the lens
    orig_run = CM.run_andy

    def run_andy(img, t):
        LENS.update(side='L', swell=2.2)
        try:
            return orig_run(img, t)
        finally:
            LENS.clear()
    CM.run_andy = run_andy
    # 4. the running man pumps his arms twice a second (six drawings a pump) instead of three (four drawings)
    orig_man = CM.alley_man
    CM.alley_man = lambda img, X, d, duck, u: orig_man(img, X, d, duck, u * 2 / 3)


def _part_frame(args):
    CM, i = _PARTS['CM'], args
    CM.B.SS = 1
    img = CM.overlay(CM.picture(i / CM.FPS), i / CM.FPS)
    return np.asarray(img.convert('RGB').resize((540, 960), Image.LANCZOS)).tobytes()


_PARTS = {}


def parts(CM, out, spans):
    """Stretches of the film (seconds from, to), back to back, each with its own sound, as a quick look."""
    import subprocess
    import imageio_ffmpeg
    from multiprocessing import Pool
    _PARTS['CM'] = CM
    mix = CM.soundtrack()
    sr = CM.SR
    frames, sound = [], []
    for a, b in spans:
        i0, i1 = int(round(a * CM.FPS)), int(round(b * CM.FPS))
        frames += list(range(i0, i1))
        sound.append(mix[int(i0 / CM.FPS * sr):int(i1 / CM.FPS * sr)])
    wav = out + '.wav'
    CM.MA.write_wav(wav, np.concatenate(sound))
    ff = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', '540x960', '-r', str(CM.FPS), '-i', '-', '-i', wav, '-map', '0:v', '-map', '1:a',
                           '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k',
                           '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(os.cpu_count()) as pool:
        for fr in pool.imap(_part_frame, frames, chunksize=2):
            ff.stdin.write(fr)
    ff.stdin.close()
    ff.wait()
    os.remove(wav)
    print(out, f'{os.path.getsize(out) / 1e6:.1f} MB, {len(frames) / CM.FPS:.1f} s')


def main():
    a = sys.argv[1:]
    if a[0] == 'still':
        still(a[1])
    elif a[0] == 'animatic':
        import peepee as PP
        install(PP.B)                                        # the render's helper processes inherit the new limbs
        PP.render(a[1], (540, 960), 26, 1)
    elif a[0] == 'parts':                                   # only some stretches of Cry Minister, back to back, with sound
        import cryminister as CM
        install(CM.B)
        cryminister_fixes(CM)
        spans = [tuple(float(v) for v in x.split('-')) for x in a[2:]]
        parts(CM, a[1], spans)
    elif a[0] == 'cryminister':
        import cryminister as CM
        install(CM.B)                                        # after the film's own arm checker, which stays on
        if '--fixes' in a:
            cryminister_fixes(CM)
        CM.E.render('cryminister-limbs', a[1], lock=False, size=(540, 960), ss=1, fps=CM.FPS, dur=CM.DUR, picture=CM.picture,
                    overlay=CM.overlay, shot_of=CM.shot_of, sound=CM.soundtrack, write_wav=CM.MA.write_wav,
                    set_ss=lambda v: setattr(CM.B, 'SS', v), crf=26)


if __name__ == '__main__':
    main()
