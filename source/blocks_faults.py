#!/usr/bin/env python3
"""DO NOT OPEN THIS FILE IF YOU ARE JUDGING THE BLIND TEST (notes/blocks-seeing.md says when it may be opened).
blocks_faults: the planted faults of the seeing trial, laid over blocks_scene by its HOOKS and AFTER; nothing else changes.
The answer key is notes/blocks/key-do-not-open.md.   python3 source/blocks_faults.py 1|2 OUT.mp4 REC.json   |  frame 1|2 T OUT.jpg
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import blocks_scene as S                      # noqa: E402
from ink import INK                           # noqa: E402

V, B, M = S.V, S.B, S.M
G = dict(hat=False)


def _swap(st, i, prop):
    j = st['j']
    j['props'] = [q for k, q in enumerate(j.get('props', [])) if k != i] + [prop]


# ================================================================================================ film 1: the drawing
def drawing(t, s, who):
    L, D = who['len'], who['dot']
    S.CHAIR_X = 0.02 + (0.10 if s == 's5' and t >= 8.2 else 0.0)
    G['hat'] = s == 's5'                                                   # 1 the hat grows
    if s == 's5' and t > 8.45:                                             # 2 a hand off its arm
        L['j'].setdefault('hand', {})
        L['j']['hand'] = dict(L['j']['hand'], L='none')

        def loose(p, j2, sk=L['sp']['skin']):
            x, y = j2['wrL']
            p.ell(x + 44, y + 52, 25, 23, sk, INK, 2.6)
        L['j']['props'] = L['j']['props'] + [loose]
    if s == 's4':                                                          # 3 a pasted shoulder
        def cap(p, j2, c=D['sp'].get('sleeve') or D['sp']['jacket']):
            x, y = j2['shL']
            p.ell(x + 4, y + 8, 44, 50, tuple(int(v * 1.06) for v in c), INK, 3.0)
        D['j']['props'] = list(D['j'].get('props', [])) + [cap]
    if s == 's3':                                                          # 4 the beard's colour
        kf = dict(L['sp']['kit_face'], beard=(116, 84, 60))
        L['sp'] = dict(L['sp'], kit_face=kf)
    if s == 's5':                                                          # 5 her body becomes the plain old one
        D['sp'] = dict(D['sp'], shoulders=166, figure=None, turned_curves=None, turned_bust=None, sex='man', arm_w=35)
    if 6.0 > t >= S.TRIP and s == 's3' or s == 's3':                       # 7 the late reaction (with s4 below)
        if t >= S.TRIP + 0.1:
            w = S.dot_at(S.TRIP - 0.1)
            w['j']['bob'] += 2.0 * (t - S.TRIP)
            w['sp'] = dict(w['sp'], blink=D['sp'].get('blink', 0))
            who['dot'] = D = w
    if s == 's4':
        jump = S.ease((t - 6.80) / 0.12)
        j = M.seated(D['sp'])
        j['chair_draw'] = lambda *a, **k: None
        V.arm_to(j, 'L', (-60, 400, 215), 'back', 'fist')
        V.arm_to(j, 'R', (80, 395, 215), 'back', 'fist')
        S._shock(j, jump, 0.0)
        j['props'] = D['j']['props']
        D['j'] = j
        D['sp'] = dict(D['sp'], wide=0.5 * jump, brow_up=0.02 + 0.07 * jump, jaw=0.8 * jump, corners=0.3 * (1 - jump), squint=0.0)
    if s == 's3' and t < S.TRIP:                                           # 8 sliding feet: the ground goes by at the wrong speed
        x1 = S.LEN_X + 0.62 * 0.9 * (S.TRIP - 3.9)
        L['x'] = x1 - (x1 - L['x']) * 1.55
    if s == 's1':                                                          # 9 a statue: she never moves or breathes
        d0 = S.dot_at(0.0)
        d0['sp'] = dict(d0['sp'], blink=0.0)
        who['dot'] = d0
        L['sp'] = dict(L['sp'], look=-1.25, gaze_dy=-0.5)                  # 10 his eyes go away from her
    if s == 's3':                                                          # 11 the cup grows
        n = len(L['j']['props']) - 1

        def big(p, j2, full=t < S.TRIP + 0.08, sk=L['sp']['skin']):
            x, y = j2['wrR']
            y -= 6
            w, h, k = 34, 58, 1.42
            p.poly([(x - w * k, y - h * k), (x + w * k, y - h * k), (x + w * .86 * k, y + h * .5 * k), (x - w * .86 * k, y + h * .5 * k)], S.CUP, INK, 2.6)
            p.ell(x, y - h * k, w * k, 9 * k, S.COFFEE if full else (210, 208, 202), INK, 2.2)
            p.ell(x, y + 2, 25, 23, sk, INK, 2.6)
        _swap(L, n, big)
    if s == 's2':                                                          # 12 the far arm hidden behind her
        V.arm_to(D['j'], 'R', (10, 250, -70), 'back', 'fist')
        D['j'].setdefault('behind', set())
        D['j']['behind'] = set(D['j']['behind']) | {'R'}


def chair_over(t, s, img, who):                                            # 6 the chair cuts through him
    if s != 's5' or t < 8.2:
        return img
    lens = S.CAMS['wide']
    over = img.copy()
    S._chair(over, lens, S.CHAIR_X - 0.02, S.FLOOR_D, 1)
    x0, y0 = lens.p(S.CHAIR_X - 0.36, S.FLOOR_D, 1.0)
    x1, y1 = lens.p(S.CHAIR_X - 0.10, S.FLOOR_D, 0.47)
    b = tuple(int(v) for v in (x0, y0, x1, y1))
    img.paste(over.crop(b), b[:2])
    S.CHAIR_X = 0.02
    return img


# ================================================================================================ film 2: the story
def story(t, s, who):
    L, D = who['len'], who['dot']
    if t < S.SPLASH:                                                       # A the payoff is on his shirt from the start
        L['j']['body_props'] = list(L['j'].get('body_props', [])) + [S.stain_prop(1.0)]
    who['bag']['x'] = S.DOT_X + 0.42                                       # B he trips on nothing: the bag is behind her chair
    if s in ('s3', 's4', 's5') and t >= S.TRIP:                            # C she is cross and bored, never shocked, never laughs
        d = S.dot_at(0.6)
        d['j']['bob'] += 2.0 * S.math.sin(t * 2)
        d['sp'] = dict(d['sp'], brow_up=0.0, frown=0.12, lid4=0.45, corners=-1.1, look=0.3, jaw=0.0, wide=0.0, mouth='rest', squint=0.3,
                       blink=D['sp'].get('blink', 0))
        who['dot'] = d


def balloon(t, s, img, who):                                               # D a bright thing steals the last line
    if s != 's5' or t < 8.2:
        return img
    p = B.Pen(img, B.Cam(1.0, 540, 960))
    u = (t - 8.2) / 1.8
    x, y = 980 - 860 * u, 330 + 70 * S.math.sin(t * 7)
    p.line([(x, y + 84), (x + 14 * S.math.sin(t * 9), y + 190)], INK, 3)
    p.ell(x, y, 74, 88, (255, 214, 0), INK, 3)
    p.ell(x - 24, y - 30, 14, 20, (255, 246, 190), None, 0)
    return img


def setup(n):
    S.HOOKS[:], S.AFTER[:] = ([drawing], [chair_over]) if n == 1 else ([story], [balloon])
    if n == 1:
        import people_hats as H
        real = H.head_box

        def head_box(sp, view):
            a, b, c = real(sp, view)
            return (a * 1.24, b * 1.24, c * 1.16) if G['hat'] and sp.get('who') == 'len' else (a, b, c)
        H.head_box = head_box


if __name__ == '__main__':
    if sys.argv[1] == 'frame':
        setup(int(sys.argv[2]))
        S.cast()
        S.overlay(S.picture(float(sys.argv[3])), float(sys.argv[3])).save(sys.argv[4])
    else:
        n = int(sys.argv[1])
        S.render(sys.argv[2], record=sys.argv[3], setup=lambda: setup(n))
