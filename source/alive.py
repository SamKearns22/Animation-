"""alive: everyone the camera sees breathes, blinks and glances, whoever is drawn (Dumbsday V2 point 2, Sam's Y, 22 Dec:
the heroes standing behind whoever spoke were cut-outs: no block in the moves file, so nothing moved them).

It acts where a film's person is DRAWN (views.person, for the name cover.person is drawing), so no film keeps a list of
who is behind whom. Small on purpose: it must not pull the eye off the speaker. Never in step: each person's breath has
its own length and start, and in every round of ROUND seconds each takes a different turn to glance.

The film's own keys win: a block that speaks or keys the head itself carries sp['alive_head'] = False (acting.person),
and only the breath stays; sp['alive'] = False (a body, a statue) or a head lying on something: nothing at all.

MAP
  ORDER ............. the film's cast in order (people.install sets it): one glance turn each, never two at once
  breath(who, t) .... how far the shoulders are up, body units
  drift(who, t) ..... (roll, nod) the head's own slow drift, degrees and nod units
  glance(who, t) .... (head turn in degrees, eyes -1..1): the eyes go first, the head follows, back after its own while
  blinks(who, t) .... shut at t? only for a film that says nothing about blinks
  live(sp, j, head_yaw, yaw, t, who) .. all of it laid on a person about to be drawn
"""
import hashlib
import math
import random

ORDER = []
BREATH = 7.0           # shoulders' rise, body units (a man is 928 from neck to sole): 1.3 cm
STEP = 0.45            # one person's turn to glance after another's, seconds
TURN = (9.0, 15.0)     # degrees the head would go on a glance
SHIFT, TIP = 0.4, 0.1  # drawn as: body units across and degrees of tip, for each of those degrees


def _u(who, n=0):
    return [b / 255.0 for b in hashlib.md5(f'{who}/{n}'.encode()).digest()]


def _round():
    return max(9, len(ORDER) + 1)


def breath(who, t):
    u = _u(who)
    per = 3.1 + 1.6 * u[0]
    return BREATH * 0.5 * (1 - math.cos(2 * math.pi * (t / per + u[1])))


def drift(who, t):
    u = _u(who)
    a, b = 2 * math.pi * (t / (5.3 + 3.0 * u[2]) + u[3]), 2 * math.pi * (t / (4.1 + 2.6 * u[4]) + u[5])
    return 1.3 * math.sin(a), 0.05 * math.sin(b)


def _ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def glance(who, t):
    n = _round()
    i = ORDER.index(who) if who in ORDER else int(_u(who)[6] * 254) % n
    long = n * STEP
    head = eyes = 0.0
    for c in (int(t // long) - 1, int(t // long)):
        turns = list(range(n))
        random.Random(977 * c + 21).shuffle(turns)      # this round's order
        u = _u(who, c)
        k = turns[i % n]                              # neighbours in the order: one quick, one slow, each staying its own
        t0 = c * long + k * STEP + 0.05 * u[0]        # while, so neither the going nor the coming back matches
        go, stay = (0.24, 0.62)[k % 2] + 0.05 * u[1], 0.5 + 0.33 * ((3 * k) % 5) + 0.08 * u[2]
        way = 1 if (k + c) % 2 else -1
        up = _ease((t - t0 - 0.12) / go) - _ease((t - t0 - 0.12 - go - stay) / (go * 1.3))
        ey = _ease((t - t0) / 0.09) - _ease((t - t0 - go - stay) / 0.09)
        head += way * (TURN[0] + (TURN[1] - TURN[0]) * u[4]) * up
        eyes += way * 0.55 * ey
    return head, max(-0.7, min(0.7, eyes))


_BLINKS = {}


def blinks(who, t):
    import figure as F
    if who not in _BLINKS:
        _BLINKS[who] = F.blinks(int(_u(who)[7] * 255) * 31 + 7, 0.0, 600.0)
    return F.blinking(t % 600.0, _BLINKS[who])


def live(sp, j, head_yaw, yaw, t, who):
    """(sp, j, head_yaw) with the life laid on; the dicts given are never changed."""
    if who is None or t is None or sp.get('alive') is False or j.get('alive') is False:
        return sp, j, head_yaw
    sp, j = dict(sp), dict(j)
    up = breath(who, t)
    for part in ('sh', 'el', 'wr'):
        for sd in 'LR':
            p = j.get(part + sd)
            if p is not None and len(p) == 3:
                j[part + sd] = (p[0], p[1] - up, p[2])
    sp.setdefault('blink', blinks(who, t))
    if sp.get('alive_head') is False:
        return sp, j, head_yaw
    roll, nod = drift(who, t)
    j['head_roll'], j['nod'] = j.get('head_roll', 0.0) + roll, j.get('nod', 0.0) + nod
    turn, eyes = glance(who, t)
    sp['look'] = max(-1.0, min(1.0, sp.get('look', 0.0) + eyes))
    # The drawn head has a view every 45 degrees: a small turn would do nothing, or flip it to the next view for a second.
    # The glance is carried by the eyes, the head shifting that way and tipping a little; its view stays as the film has it.
    sp['head_dx'] = sp.get('head_dx', 0.0) + SHIFT * turn
    j['head_roll'] += TIP * turn
    return sp, j, head_yaw
