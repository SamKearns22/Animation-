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
HEROES = {                       # (x, z): spread evenly in three staggered rows (Sam, 18 Dec: "spread evenly ... a bit too bunched")
    'gambit':       (1.30, 0.35),   # 19 Dec: 25 cm in and back, so the line-up's closer camera keeps him whole
    'steve':        (0.75, 0.85),
    'samw':         (-1.00, 0.65),
    'nightcrawler': (0.30, -0.45),   # 19 Dec: from behind Steve to the gap between him and Thor (crouched, he was hidden)
    'thor':         (-0.35, -0.65),
    'reed':         (-1.95, -0.80),
    'mystique':     (1.60, -2.15),
    'cyclops':      (0.55, -2.20),
    'shangchi':     (-1.00, -2.10),  # 19 Dec: out from behind Thor's shoulder and cape
    'yelena':       (-1.85, -2.25),   # Beast's mark (Sam, 18 Dec: Yelena in Beast's place); 19 Dec: 25 cm out (Sam: beside Shang-Chi they read as holding hands)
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


TALL = {'thor': 1.90, 'cyclops': 1.78, 'reed': 1.73, 'samw': 1.78}   # the people file's heights (the singles' framing)
SEEN = 1.6                       # m of frame height at the hero (Sam, 18 Dec, framings sheet 1, option 1: "the close
#                                  ups are too close ... from Doomsday's perspective, so slightly from above": knees up)


def _single(who, dist=2.4, eye=2.25, west=0.2, seen=SEEN):
    """A close single of a hero seen from Doom's side and a little above (Sam's option 1): on the line from the hero
    to Doom, `dist` m from the hero, `eye` m up, a little west (the same side of the line as the wide cameras)."""
    import math
    x, z = HEROES[who]
    dx, dz = DOOM_AT[0] - x, DOOM_AT[1] - z
    n = math.hypot(dx, dz)
    return dict(pos=(x + dx / n * dist - west, eye, z + dz / n * dist), look=(x, TALL[who] - 0.65, z),
                focal=1920.0 * dist / seen)


CAMS = {
    'L': dict(pos=(-0.15, 3.365, 3.885), look=(-0.15, 0.85, -0.9), focal=1200.0),       # the line-up, close and angled down (Sam, 18 Dec) (shots 1, 9):
    #   the closest centred framing with all ten whole (19 Dec: focal 1190 nearer cut Gambit out of the frame)
    'D': dict(pos=(-0.45, 1.55, 10.3), look=(0.0, 2.05, 14.0), focal=1100.0),       # Doom, wide: all of him (shot 8)
    'D1': dict(pos=(-0.45, 1.55, 10.3), look=(0.0, 2.05, 14.0), focal=1500.0),      # shot 2: closer (Sam, 18 Dec, option 2)
    # Doom's closer shots: the lens sized so the frame shows what the shot list says (waist up 1.9 m, chest up 1.15 m
    # of the frame's height: the house heads are big; board chat 1: at focal 1100 both showed all of him)
    'Dmid': dict(pos=(-0.35, 2.25, 11.5), look=(0.0, 2.25, 14.0), focal=1920.0 * 2.5 / 1.9),    # waist up (shot 6)
    'Dclose': dict(pos=(-0.25, 2.6, 12.3), look=(0.0, 2.42, 14.0), focal=1920.0 * 1.7 / 1.15),  # chest up (shot 10)
    'thor': _single('thor', seen=1.75),     # shot 3 (Sam, 19 Dec: "Zoom out a tiny bit": 1.75 m of frame, was 1.6)
    'cyclops': _single('cyclops', seen=SEEN * 1.25),   # (Sam, 20 Dec: zoom out by 25%: 2.0 m of frame, was 1.6)                                                  # shot 4
    'reed': _single('reed', seen=SEEN * 1.25),         # (Sam, 20 Dec: zoom out by 25%: 2.0 m of frame, was 1.6)                                                        # shot 5
    'samw': _single('samw'),                                                        # shot 7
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
