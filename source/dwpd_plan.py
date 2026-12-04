"""DWP'd: the Jobcentre Plus desk, drawn once in metres (guides/film-quality-rules.md, rule 1). Every shot reads from it.

x east, z north, y up; facings in degrees (0 = north, 90 = east). Measured from Sam's photos (references/dwpd/01, 02)
and real office furniture: a 1.6 x 0.8 m grey desk top 0.72 m up, the perforated steel modesty panel on its public
(west) side, one round chrome leg at its free (south) end, an end panel at the north end; the work coach on
her side (east), the claimant's blue cantilever chair on the public side (west), where the DWP screen sits.

The two-shot (Sam, 2 Dec, his picture references/dwpd/03): both side by side at the same distance, the screen on
the left and the coach on the right, each three-quarter to the lens and turned towards the other; the desk between
them seen at a side angle (its free end and perforated public side show), her monitor and keyboard on its near end
so her eyes on the monitor keep her face to us; all inside the app-safe area.

    python3 source/plan.py dwpd sketch OUT.jpg     the plan from above
"""

CEIL = 2.7
ROOMS = {'jobcentre': (-6.0, -4.5, 3.5, 4.0)}
OPENINGS = {
    'west windows': dict(wall=('x', -6.0), span=(-2.0, 3.0), sill=0.85, head=2.3,
                         to='the car park and trees through vertical blinds (photo 1)'),
    'north windows': dict(wall=('z', 4.0), span=(-5.0, 0.3),   # ends short of the sign (Sam, 3 Dec)
                          sill=0.85, head=2.3,
                          to='the car park and trees through vertical blinds (photo 1)'),
}
SIGN = dict(x=(0.5, 2.0), y=(2.15, 2.6))     # the Jobcentre Plus sign on the north wall (photo 1); Sam, 3 Dec: moved
#   left and up so it sits whole above her head in the two-shot, readable at phone size, clear of the app buttons
BOARD = dict(x=(1.5, 2.6), y=(0.95, 1.45))     # the noticeboard under it
LOOKS = {'jobcentre': dict(floor=(140, 132, 120), wall=(226, 222, 210), ceiling=(236, 236, 232),
                           thing=(196, 200, 204))}

DESK = dict(at=(0.0, 0.5), size=(1.6, 0.8, 0.72))       # the top: 1.6 m long, 0.8 m deep, 0.72 m up
DESK_FACING = 60.0     # its long side runs away from us, turned 30 degrees so its end and the perforated public side
#                        show (Sam, 2 Dec: "the desk between them at a side angle"); its free end (chrome leg) nearest
SCREEN_AT, SCREEN_FACING = (-0.97, 0.285), 116.0      # desk_pt(-0.3, -0.95); each three-quarter to the lens, turned towards the other (Sam's
COACH_AT, COACH_FACING = (0.874, 0.427), 240.0        # desk_pt(0.5, 0.72), square to her side; picture 03: the side-by-side cheat); facings set by the camera


def desk_pt(along, across):
    """A point on the desk's plan: `along` its length towards the near (free) end, `across` towards her side."""
    import math
    a = math.radians(DESK_FACING)
    ux, uz = math.cos(a), -math.sin(a)          # along: the desk's own x
    vx, vz = math.sin(a), math.cos(a)           # across: its own z (her side; the public side is -)
    return (round(DESK['at'][0] + along * ux + across * vx, 3), round(DESK['at'][1] + along * uz + across * vz, 3))


def coach_pt(forward, right):
    """A point `forward` metres in front of the coach's hips and `right` to her right."""
    import math
    a = math.radians(COACH_FACING)
    fx, fz = math.sin(a), math.cos(a)
    return (round(COACH_AT[0] + forward * fx + right * fz, 3), round(COACH_AT[1] + forward * fz - right * fx, 3))


THINGS = {
    # sizes along x and z AS IT STANDS (plan.py's way: a turn past 45 degrees swaps them); the drawing reads DESK
    'desk': dict(at=DESK['at'], size=(0.8, 1.6, 0.72), facing=DESK_FACING, why="the work coach's desk (photos 01-02: grey top, perforated panel, chrome leg)"),
    'monitor': dict(at=coach_pt(0.55, 0.38), size=(0.12, 0.52, 0.46), facing=COACH_FACING - 180 + 35, y=0.72, on='desk',
                    why='her monitor, 35 degrees to her right, turned to her: her eyes on it keep her face to us, and it never stands between her and her single camera'),
    'keyboard': dict(at=coach_pt(0.42, 0.0), size=(0.15, 0.44, 0.03), facing=60, y=0.72,
                     on='desk', solid=False, why='she types from line 3'),
    'mouse': dict(at=coach_pt(0.38, 0.3), size=(0.1, 0.06, 0.04), facing=60, y=0.72, on='desk', solid=False,
                  why='her hand on the mouse, line 1'),
    'papers': dict(at=desk_pt(-0.35, 0.05), size=(0.3, 0.21, 0.01), facing=60, y=0.72, on='desk', solid=False,
                   why='forms on the desk (photo 2)'),
    'phone': dict(at=desk_pt(-0.6, 0.22), size=(0.18, 0.2, 0.06), facing=250, y=0.72, on='desk', solid=False,
                  why='the desk phone (photo 1)'),
    'coach chair': dict(at=COACH_AT, size=(0.5, 0.5, 0.95), facing=COACH_FACING, why='blue office chair'),
    'claimant chair': dict(at=SCREEN_AT, size=(0.5, 0.55, 0.85), facing=SCREEN_FACING,
                           why='blue cantilever chair on chrome tubes (photos 01-02)'),
    'bin': dict(at=coach_pt(0.1, -0.5), size=(0.3, 0.3, 0.34), facing=0,
                why="the waste paper bin by the side of the desk, at her right hand (brief row 13)"),
    'divider': dict(at=(0.0, 1.75), size=(2.6, 0.04, 1.45), facing=0,
                    why='frosted glass divider in an aluminium frame behind the desk (photo 2)'),
    'back desk': dict(at=(-3.0, 2.6), size=(1.6, 0.8, 0.72), facing=0, why='the next desk along (photo 1)'),
    'back chair': dict(at=(-3.0, 1.9), size=(0.5, 0.55, 0.85), facing=0, why='its blue claimant chair'),
}
PEOPLE = {
    'coach': dict(at=COACH_AT, facing=COACH_FACING, who='coach', on='coach chair',
                  why='seated at her side of the desk, three-quarter, turned to her keyboard and monitor'),
    'screen': dict(at=SCREEN_AT, facing=SCREEN_FACING, who='screen', on='claimant chair',
                   why='seated on the public side, three-quarter, turned to her'),
}
TWO = dict(pos=(0.12, 1.2, -3.3), look=(0.12, 0.66, 0.3), focal=1287, shift=(130, 270),
           why="Sam's picture 03: both side by side, each three-quarter towards the other, the desk between them "
               'at a side angle; framed inside the app-safe area (left of the buttons, above the subtitles). '
               "Sam, 3 Dec: the same view, moved in the picture (shift: frame dots right and down, no change of angle) "
               'so each character has the same room to the frame edge and less empty floor shows at the front. '
               'Sam, 3 Dec (2nd): "move in a little bit closer ... I want the scene to be right in front of the viewers\' '
               'faces": 10% closer (focal 1287). Measured: his widest arm 53 dots from the left, her chair 54 from '
               'the right, her hair edge at x 949 (just into the margin before the app buttons; told Sam)')


def _single(at, bearing, dist, y, look_y, focal, why):
    """A camera `dist` metres out from someone at `at`, on the bearing `bearing` (degrees), at height y."""
    import math
    a = math.radians(bearing)
    return dict(pos=(round(at[0] + dist * math.sin(a), 3), y, round(at[1] + dist * math.cos(a), 3)),
                look=(at[0], look_y, at[1]), focal=focal, why=why)


# the singles, front on (rule 38), each looking just off the lens towards the other side: she looks at her monitor
# (35 degrees to her right, so off to screen left, where the screen sits in the two-shot). Her camera is ON her
# facing line with a long lens: she is drawn in one of five views, so a camera off her line or close up put her
# hands off the keyboard (chat 4, seen at full size); the screen is turned a
# little to screen right, towards her
COACH_ONE = _single(COACH_AT, COACH_FACING, 3.2, 1.3, 1.12, 3500,
                    'coach single: front on, waist up, typing; her eyes on the monitor just off the lens to the left')
SCREEN_ONE = _single(SCREEN_AT, SCREEN_FACING + 18, 1.7, 1.0, 0.8, 1350,
                     'screen single: the page front on, turned a little to screen right, towards her')
SCREEN_CLOSE = _single(SCREEN_AT, SCREEN_FACING + 18, 1.3, 1.02, 0.92, 1420,
                       'screen close-up (line 8, the sad beat): the page fills the frame, turned towards her')
COACH_CLOSE = _single(COACH_AT, COACH_FACING, 3.2, 1.3, 1.24, 6400,
                      "coach close-up (Sam, 4 Dec, note 1 on animatic 3: the opening shot cuts to her as she starts "
                      'line 1 and back to the two-shot half way through it): her own camera, on her facing line, '
                      'the long lens closer in, head and shoulders; 5600 showed her two hands as round blobs on the bottom edge')
CAMS = {'two': TWO, 'coach': COACH_ONE, 'coach close': COACH_CLOSE, 'screen': SCREEN_ONE, 'screen close': SCREEN_CLOSE,
        1: TWO, '1b': TWO, 9: TWO, 2: COACH_ONE, 4: COACH_ONE, 6: COACH_ONE, 8: COACH_ONE, 3: SCREEN_ONE,
        5: SCREEN_ONE, 7: SCREEN_CLOSE}
SHOT_MARKS = {'two': ['coach', 'screen'], 'coach': ['coach'], 'coach close': ['coach'], 'screen': ['screen'], 'screen close': ['screen']}
THREE_QUARTER_OK = [('two', who, "Sam's staging (2 Dec, picture 03): both three-quarter, turned towards each other")
                    for who in ('coach', 'screen')]
GROUPS = {}
