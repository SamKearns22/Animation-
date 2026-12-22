#!/usr/bin/env python3
"""Dumbsday's NEW gestures by numbers (rule 102; source/moveplan.py's order of work), planned before the animatic.

The six moves the passed set did not have (notes/dumbsday-v2.md, acting list): Doom's arms dropping from the grand pose
(shot 2), Cyclops touching his visor (shot 4), Sam Wilson's shield arm lowering (shot 7), Doom's arms thrown up and
slapped to his sides (shot 8), Doom's wave-off and open arms (shot 10). The Sentinels' sag (shot 8) is their own
drawing's sag (dumbsday_v2_sentinel.sag), eased in from "terrible" in dumbsday.picture.

Each move is written as hand places in story/dumbsday-v2-moves.txt; here, for each:
  1 the room ..... the person stands alone on their mark (no one within 1.5 m in the shot's camera: the singles show
                   one hero; Doom floats alone), so the only solids a hand can meet are the person's own body
  2-3 the tries .. every hand key judged ALONE (the held places: grand, hang, arms up, slap, visor, shield up, wave,
                   open) by the kit's drawing checks (moveplan.judge_with -> drawing_checks: both arms' 3D test)
  4 the plan ..... the keys in time order as the moves file times them (acting.Clock)
  5 the body ..... each contact by numbers: the slap's palm lands on the thigh's side (within 40 units of the hip
                   line, below the hip), the visor's fingers at the visor (beside the head, not inside it)
  6 the check .... every drawing of the shot (moveplan.gate at 12 a second): drawing checks + the contacts
  7 the record ... moveplan.record (notes/moves/dumbsday-v2.json), with the poses the film draws (as_judged)

    python3 source/dumbsday_v2_moves.py           plan, judge, gate and record all six; prints the report
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import moveplan as MP     # noqa: E402

# (move, who, shot key, the held keys: (name, kind, place, time words), contact)
MOVES = [
    ('doom arms drop', 'doom', 's2', [('grand', 'hold', 'start'), ('hang', 'ready', '"um" +0.3'),
                                      ('rest', 'rest', '"um" +0.9')], None),
    ('cyclops visor', 'cyclops', 's4', [('visor', 'hold', '"cheap"'), ('rest', 'rest', 'cut')], 'visor'),
    ('samw shield lowers', 'samw', 's7', [('shield up', 'ready', 'start'), ('rest', 'rest', 'cut')], None),
    ('doom arms up and slap', 'doom', 's8', [('arms up', 'hold', '"couldn\'t"'), ('slap', 'hold', '"tell" +0.1'),
                                             ('rest', 'rest', 'cut')], 'slap'),
    ('doom wave-off', 'doom', 's10', [('wave out', 'hold', '"this" +0.1'), ('arms open', 'hold',
                                                                         '"rollercoaster" +0.5')], None),
]


def _film():
    import dumbsday_v2 as D
    D.acted('doom', 7.0)                        # loads the moves file
    return D


def pose_at(D, who, t):
    got = D.acted(who, t)
    if got is None:
        raise ValueError(f'{who} has no block at {t:.2f} s')
    return got[1]


def contact_fault(kind, who, j, t, clock):
    """The contact by numbers, in the body's own frame (person units: x out, y down, z forward)."""
    if kind == 'slap' and abs(t - clock('"tell"')) < 0.08:
        import acting as A
        import figure as F
        for sd in 'LR':
            wr, hip = A._contact(j, sd, F.HAND['palm']), j['hip' + sd]      # the palm's middle, not the wrist
            if not (hip[1] < wr[1] and abs(abs(wr[0]) - abs(hip[0]) - 40) < 70):
                return f'{sd} palm not on the thigh at the slap ({wr[0]:.0f}, {wr[1]:.0f})'
    if kind == 'visor' and clock('"everything"') <= t <= clock('"cheap"'):
        wr = j['wrR']
        if wr[1] > 0 or abs(wr[0]) < 30:
            return f'hand not at the visor ({wr[0]:.0f}, {wr[1]:.0f}, {wr[2]:.0f})'
    return ''


def plan_one(D, move, who, shot, keys, contact):
    import acting as A
    desc, film = D._MOVES['desc'], D._MOVES['film']
    key = A.block_key(shot, who, desc['shots'])
    b = A.block_for(desc, key)
    clock = A.clock_for(film, b)
    t0, t1 = D.ACT_SPAN[shot]
    verdicts, plan, phases = {}, [], []
    for name, kind, when in keys:
        t = min(t1 - 1e-3, clock(when))
        j = pose_at(D, who, t)
        verdicts[name] = MP.judge_with(lambda j=j: j, who=who)
        plan.append((name, round(t, 3)))
    ts = [clock(w) for _, _, w in keys]
    for (name, kind, _), a, c in zip(keys, ts, ts[1:] + [t1]):
        phases.append((name, kind, round(min(a, t1), 3), round(min(c, t1), 3), name))

    def faults(t):
        j = pose_at(D, who, t)
        out = []
        why = MP.drawing_checks(j, who)
        if why:
            out.append(why)
        if contact:
            c = contact_fault(contact, who, j, t, clock)
            if c:
                out.append(c)
        return out
    gated = MP.gate(faults, t0, t1 - 1e-3)
    poses = {t: pose_at(D, who, t) for t in MP.samples(t0, t1 - 1e-3)}
    bad = [f'{k}: {v[0]}' for k, v in verdicts.items() if v[0] != 'ok']
    print(f'{move}: {len(verdicts)} keys, {sum(v[0] == "ok" for v in verdicts.values())} pass; '
          f'gate {len(poses)} drawings, {len(gated)} faults' + ('' if not gated else
                                                                f' (first {min(gated):.2f} s: {gated[min(gated)][0]})'))
    for x in bad:
        print('   ', x)
    if not bad and not gated:
        MP.record('dumbsday-v2', move, verdicts, plan, note=f'{who}, shot {shot[1:]}: hand places in '
                  f'story/dumbsday-v2-moves.txt', span=(t0, t1), poses=poses, phases=phases, keys=verdicts, gated=gated,
                  source=os.path.abspath(__file__))
    return bad, gated


def main():
    D = _film()
    left = 0
    for m in MOVES:
        bad, gated = plan_one(D, *m)
        left += len(bad) + len(gated)
    print('all recorded (notes/moves/dumbsday-v2.json)' if not left else f'{left} faults: NOT recorded')
    return left


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
