#!/usr/bin/env python3
"""listening: the kit turns each listener's head to whoever speaks, on the word timings (Dumbsday lessons 4, Sam's
"Y to all", 20 Dec). Sam picked "glances at whoever speaks" for Dumbsday's silent heroes (Q4, 18 Dec; rule 94's
crowd-variety pick), yet the heads turned in perfect sync and Yelena never looked at who spoke: both were keyed by
hand in the film's own moves file. Now the film writes the pick once and the kit carries it out for everyone.

THE PICK (the moves file's library part, before the first block; rule 94: Sam's own choice, written as he made it)
    listen: glance      turn to each speaker soon after they start, hold while they speak, ease back to rest
    listen: watch       turn to each speaker and stay on them until the next one speaks
    listen: still       no turns (Sam's "frozen in poster poses")
  No line: the kit turns no one (a film made before 20 Dec draws as it did).

WHAT THE FILM HANDS THE KIT (its acting side, acting.register):
    look_at(shot, who, other, t) -> the head yaw (the film's own units, as `keys head_yaw` uses) that has `who`
                                    look at `other`; None: they cannot (off the set). rest is look_at(.., None, t).
    lines: [(n, who)]           who says each line; the timing is the film's own line_start / line_end (the takes)

On each line up to MAX_TURN listeners glance (a different few each line, in an order shuffled by name), each in
their own slot: a start STEP after the one before, quick and slow turns alternating, their own linger; everyone sways
a little at one of three rates a quarter turn apart. So no two heads move together (unison.named_faults, which
pre-flight runs, checks it; tried on groups of 3-14 and shots of 2.5-9 s, none alike). The head turns HEAD_SHARE of
the way (the eyes the rest). A block's own `keys head_yaw` always wins (the film's keys), and a person never turns
while they speak.

MAP
  turners(group, line_no) .. who turns on a line: up to MAX_TURN, a different few each line
  person_time(who, slot) .. a turner's delay, turn time, linger and sway (the same every render)
  speech(side) ...... [(start, end, who)] of every spoken line, by start
  keys(side, shot, who, pick, group) .. the head-yaw keys [(t, value)] for one listener in one shot (cached)
  head(side, shot, who, t, pick, group) .. the head yaw at t (keys eased, plus the sway); None when the kit has nothing
  TURN_MAX ........ the most a head turns off its rest to look (degrees): a head, not an owl's
  HEAD_SHARE ...... the share of the look the head turns (the eyes the rest)
"""
import hashlib
import math

PICKS = ('glance', 'watch', 'still')
TURN_MAX = 40.0
HEAD_SHARE = 0.7              # the head turns this share of the way, the eyes the rest (Dumbsday's hand keys: 0.6-0.75)
SWAY = 2.5                    # degrees of the head's own slow sway while listening


def _h(who):
    return [b / 255.0 for b in hashlib.md5(who.encode()).digest()]


MAX_TURN = 5                  # at most this many listeners turn on one line (a different few each line)
STEP = 0.28                   # one turner's start after the one before (seconds)


def turners(group, line_no):
    """Who turns to the speaker on this line, in their order: up to MAX_TURN of the group, rotating line by line in
    an order shuffled by name (not a wave along the line). Everyone turning to one voice in the same second cannot
    be staggered apart (7 of 10 tripped the unison check with times from names alone)."""
    g = sorted(group, key=lambda w: _h(w)[:4])
    if len(g) <= MAX_TURN:
        return g
    k = (line_no * MAX_TURN) % len(g)
    return (g[k:] + g[:k])[:MAX_TURN]


def person_time(who, slot=None):
    """(delay, turn, linger, sway period, sway phase): slot k of a line's turners starts k*STEP after the first, quick
    and slow turns alternating, and lingers its own while (returns staggered differently from the starts)."""
    u = _h(who)
    k = int(u[0] * 4.99) if slot is None else slot
    return (0.15 + STEP * k + 0.04 * u[1], (0.30 if k % 2 == 0 else 0.60) + 0.04 * u[2],
            0.30 + 0.25 * ((3 * k) % 5) + 0.05 * u[3], 2.6 + 1.6 * u[4], 2 * math.pi * u[5])


def speech(side):
    out = []
    for n, who in side.get('lines') or ():
        try:
            out.append((float(side['line_start'](n)), float(side['line_end'](n)), who))
        except (KeyError, IndexError, TypeError):
            continue
    return sorted(out)


def _ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def _at(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t < t1:
            return a + (b - a) * _ease((t - t0) / max(1e-6, t1 - t0))
    return keys[-1][1]


_CACHE = {}


def keys(side, shot, who, pick, group=()):
    """Head-yaw keys for `who` in `shot` (the shot's span from the side): rest, then on each line they are one of
    the turners for, a turn to the speaker in their slot, held while they speak (glance: plus a linger, then back;
    watch: until their next turn). Their own line: back to rest while they speak."""
    ck = (id(side), shot, who, pick, tuple(sorted(group)))
    if ck in _CACHE:
        return _CACHE[ck]
    a, b = side['span'](shot)
    look = side['look_at']
    rest = look(shot, who, None, a)
    rest = 0.0 if rest is None else rest
    out = [(a - 10.0, rest)]
    cur = rest
    lines = [x for x in speech(side) if x[1] > a - 1.0 and x[0] < b]
    for i, (s, e, spk) in enumerate(lines):
        if spk == who:
            target, (_, turn, _, _, _) = rest, person_time(who)
            on, back = s - turn, None
        else:
            order = turners([w for w in (group or (who,)) if w != spk], i)
            if who not in order:
                continue
            v = look(shot, who, spk, s)
            if v is None:
                continue
            delay, turn, linger, _, _ = person_time(who, order.index(who))
            target = rest + max(-TURN_MAX, min(TURN_MAX, HEAD_SHARE * (v - rest)))
            on, back = s + delay, (e + linger if pick == 'glance' else None)
        if on <= out[-1][0]:
            on = out[-1][0] + 0.05
        out += [(on, cur), (on + turn, target)]
        cur = target
        if back is not None and back > on + turn:
            out += [(back, cur), (back + turn, rest)]
            cur = rest
    _CACHE[ck] = out
    return out


def head(side, shot, who, t, pick, group=()):
    """The listener's head yaw at t, or None (no pick, 'still', or the film hands the kit no look_at). group: everyone
    who may listen in the shot (acting passes the shot's blocks and the side's listeners(shot))."""
    if pick not in ('glance', 'watch') or 'look_at' not in side:
        return None
    k = keys(side, shot, who, pick, group)
    g = sorted(set(group) | {who}, key=lambda w: _h(w)[:4])
    r = g.index(who)                          # each listener sways at their own rate and moment in the group (two
    period = (2.0, 3.0, 4.5)[r % 3]           # sways from names alone matched 91-97%): three rates, and within a
    phase = math.pi / 2 * (r // 3 % 4) + 0.3 * (r // 12)   # rate a quarter turn apart (12 never alike)
    return _at(k, t) + SWAY * math.sin(2 * math.pi * t / period + phase)
