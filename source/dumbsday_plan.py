#!/usr/bin/env python3
"""Dumbsday: the world, drawn once, in metres (rule 1; guides/film-quality-rules.md). Every shot reads from it.

Plan view: x east, z north, y up; facings in degrees (0 = north, 90 = east).
- The heroes stand in a loose, staggered group about 3.7 m wide and 3.8 m deep round (0, -1), facing north, posed as
  in Sam's still (references/dumbsday/01-sam-heroes-together.jpg, trailer-55): Gambit front left, Steve front
  centre-left, Thor centre, Sam Wilson right with the shield, the rest staggered behind (left to right as the line-up
  camera sees them; that camera looks south, so screen left is east).
- Doctor Doom floats 1 m up, 14 m north of them, facing south (Sam's still 2).
- The dead fountain stands 9 m behind the heroes (still 1: the tiered fountain behind the group).
- The Sentinels (18 m giants) stand 38-80 m out on both sides: behind the heroes (seen in the line-up camera) and
  behind Doom, two flanking him (still 2).
- The two facing cameras (Sam's Q3: "two cameras facing each other ... some closer shots too, mix them up") both sit
  on the west side of the line between Doom and the heroes (the 180-degree rule): the heroes look up and a little
  camera-left at Doom; Doom looks down and a little camera-right at them. The four close singles are taken from
  Doom's side, chest up, the same side of the line.
"""
LIFT = 1.0                       # Doom floats this far up (m)
DOOM_AT = (0.0, 14.0)
HEROES = {                       # (x, z): screen left to right in the line-up camera (tight for the tall frame)
    'gambit':       (1.85, 0.45),
    'mystique':     (1.55, -2.70),
    'nightcrawler': (1.05, -1.50),
    'steve':        (0.65, 0.80),
    'cyclops':      (0.35, -2.45),
    'thor':         (-0.20, -0.55),
    'beast':        (-0.75, -2.95),
    'shangchi':     (-0.85, -1.65),
    'samw':         (-1.40, -0.35),
    'reed':         (-1.85, -2.10),
}
SPEAKERS = ('steve', 'thor', 'cyclops', 'reed', 'samw')
SENTINELS = {                    # (x, z, facing): 18 m tall, all turned towards the middle of the field
    'sentinel_hL': (-9.0, -38.0, 15.0), 'sentinel_hR': (10.0, -46.0, -20.0),
    'sentinel_hL2': (-24.0, -62.0, 25.0), 'sentinel_hR2': (26.0, -74.0, -25.0),
    'sentinel_dL': (-12.5, 44.0, 160.0), 'sentinel_dR': (12.5, 46.0, 200.0),
    'sentinel_dL2': (-28.0, 70.0, 155.0), 'sentinel_dR2': (30.0, 82.0, 205.0),
}
SENTINEL_H = 18.0
FOUNTAIN = (-0.8, -9.0)


def _single(who, dist=1.9, eye=1.6, side=-0.25):
    """A chest-up close single of a hero, from Doom's side of them, the same side of the line as the wide cameras."""
    x, z = HEROES[who]
    return dict(pos=(x + side, eye, z + dist), look=(x, eye - 0.22, z))


CAMS = {
    'L': dict(pos=(-0.25, 1.6, 5.7), look=(0.0, 2.15, -1.0), focal=960.0),              # the line-up, wide (shots 1, 9)
    'D': dict(pos=(-0.45, 1.55, 10.3), look=(0.0, 2.05, 14.0), focal=1100.0),       # Doom, wide: all of him (2, 8)
    'Dmid': dict(pos=(-0.35, 2.25, 11.5), look=(0.0, 2.3, 14.0), focal=1100.0),     # Doom, waist up (shot 6)
    'Dclose': dict(pos=(-0.25, 2.6, 12.3), look=(0.0, 2.52, 14.0), focal=1100.0),   # Doom, chest up (shot 10)
    'thor': dict(_single('thor'), focal=1100.0),                                   # shot 3
    'cyclops': dict(_single('cyclops'), focal=1100.0),                             # shot 4
    'reed': dict(_single('reed'), focal=1100.0),                                   # shot 5
    'samw': dict(_single('samw'), focal=1100.0),                                   # shot 7
}

PLAN = dict(
    CEIL=60.0,
    ROOMS={'battlefield': (-60.0, -90.0, 60.0, 90.0)},
    OPENINGS={},
    THINGS={'fountain': dict(at=FOUNTAIN, size=(4.4, 4.4, 3.6), facing=0)},
    PEOPLE=dict({w: dict(at=xz, facing=0, who=w) for w, xz in HEROES.items()},
                doom=dict(at=DOOM_AT, facing=180, who='doom', y=LIFT)),
    CAMS={k: dict(pos=v['pos'], look=v['look']) for k, v in CAMS.items()},
    GROUPS={},
    LOOKS={'battlefield': dict(floor=(104, 96, 82), wall=(128, 120, 108))},
)
