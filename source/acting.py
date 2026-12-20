#!/usr/bin/env python3
"""MAP  Moves from the acting list (ranking item 7; overnight chat 7, 14 Nov). A film's moves are plain lines in
`story/FILM-moves.txt`, one block per shot, each block one row of the acting list (rule 74): who, the line, the word
the move lands on, the face and the body. This kit turns each block into the pose the film draws (views.person's
joints, plus mark and yaw when the person walks), timed to the voice. Closest before it: moves.py (gaits, keyed
poses), blessed.py's arm_keys/_bump (lifted here unchanged), perform.py. What is new: the moves are words, not code;
a hand place, a body move or a gait written once is in the library for every film; `check` ties each block to its
acting-list row (the word it lands on). No film imports this until Sam approves the kit (overnight run, answer 2).

THE LANGUAGE (story/FILM-moves.txt; '#' starts a comment)
    gait NAME: like walk, sps 1.8, step 0.5, swing 0.42, bend 0.25, lean -3       a gait (moves.GAITS) by its numbers
    place NAME: sw+300, 40, 150, out, palm      a hand place for the RIGHT hand (the left is mirrored): x (sw = the
                                               shoulders' half-width; 0.55sw allowed), y down, z forward; elbow pole
                                               (a word or 'pole 1 0.8 0.3'); hand shape. PLACES has the library's.
    body NAME: lean 7, roll 5                   a body move: channels per unit (lean, nod, roll, dip, bob, head_dy);
                                               'lean 2.5 shifts 81 0.8 1.4' = filmkit.shifts idle life (seed, hold)
    ## SHOT: WHO, line N, lands on "WORD"       starts a block (lands on: a quoted word or a beat name)
    row: ...                                   the acting-list row, as words (read by people, not the kit)
    like: SHOT                                 the same block as another shot (oath2 = oath)
    face: MOOD, shades on | gaze -0.6 from A to B | MOOD2 from A      the face column (the film's moods)
    walk: GAIT from X D to X D on PLACE, over S|auto, phase P, settle W | settle A to B, still from T, chest C,
          sway A [at STEPS_PER_S]      linear from A to B; mixed into the stance over the settle; the head rolls
    L: / R: / both: KEY | KEY ...               a hand through timed keys; KEY = 'PLACE at T', 'PLACE from T to T'
                                               (held), 'rest at T' (where the stance puts it); a second line for the same
                                               hand lies over the first from its first key on ('rest' = the first's)
    body: MOVE [AMOUNT] [with CH V, CH V] from A to B[, rise R, fall F]    up and back down (a bump)
    body: MOVE [AMOUNT] ... from A over D                                   eased up, then held
    body: MOVE [AMOUNT] ... except from A to B[, rise R, fall F]            held, down only between A and B
    holds L|R: PROP [between A and B, ...]      a thing in the hand (the film's PROPS: beads, bible ...)
    stance: seated | upright on SEAT, lap 0.4 | slump on SEAT [, yaw Y] [, with EXTRA]   (chat 8) the base pose:
                                               moves.seated, or the sitting kit on the film's seat (lean and hands go
                                               into its spec); EXTRA is something the film draws with it (van seat)
    keys CH [from T]: V at T | V at T          a channel eased through values (first line for a channel sets it, a
                                               second adds); 'from T': only after T. CH: lean, nod, roll, head_dy,
                                               shoulders (sh/arms ride, lean follows), head_yaw, and the eyes: look,
                                               gaze, lid, head_dx (moved onto the face), focus (-1 screen left ..
                                               1 right: where a front-on listener looks; the eyes lead by 0.17 s,
                                               the face's slide and tilt follow: focus, not turn; focus.py)
    gesture: NAME from TIME                    (films after DWP'd only) one of the ten passed gestures (nod, head shake,
                                               shrug, point, sigh, startle, lean in, slump, palms up, hand to chest):
                                               its before, main move, hold and settle from TIME (actingset.py)
    idle: CH A sine P | CH A shifts SEED H0 H1 | CH A pulse P W [, quiet while MOVE]     life that is always on
    face: ..., head down 8 | gaze V eased from A over D | blink off|shut from A to B | MOOD while MOVE above X
    walk: ... facing -90, turns 0 at T, still bob from T, settle T to T (times allowed), sway 0
    place NAME: hw+22, ... , world             x in head half-widths; 'world': placed after the lean (unleaned)
    code: FN (why)                             a one-off move left in the film's code, named (jury, cot, Walliams)
    ## SHOT: WHO ...                           a second person in a shot is the block 'SHOT.WHO' (oath.judge)
  TIMES: "word" (the block's line says it), a beat in the film's timeline (s2, hollow, bang), end (the line's last
    word), cut / start (the shot's), landed (the walk's end), min(A, B), +/- seconds; a bare number is seconds into
    the shot.

    python3 source/acting.py check FILM             every block parses; each lands on a move within 0.3 s (rule 74);
                                                    every acting-list row in the film's notes has a block, landing
                                                    on the row's word (check_list, chat 8)

MAP  library 70 | parse 120 | times 410 | hands 455 | body 545 | pose 590 | films 840 | check 965 | the catalogue tile (picture) | main
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)

import figure as F           # noqa: E402
import views as V            # noqa: E402
import moves                 # noqa: E402

# =============================================== library ===========================================================
# Hand places for the right hand (x out from the body; the left hand mirrors x): (sw multiple, x, y, z, pole, shape).
# Each was tuned on a finished film and is named for what it means, so the acting list's words find it.
PLACES = {
    'heart': (0.0, 30.0, 135.0, 78.0, 'out', 'palm'),        # Blessed arrival: hand on the heart (chat 6: not 'in')
    'point': (1.0, 150.0, 20.0, 230.0, 'out', 'point'),      # points at the pack (note 34)
    'wide': (1.0, 300.0, 40.0, 150.0, 'out', 'palm'),        # flung open at shoulder height
    'sweep': (1.0, 300.0, 40.0, 160.0, 'out', 'palm'),       # swept open to a crowd
    'messiah': (1.0, 290.0, -110.0, 90.0, 'out', 'palm'),    # up and out, palms open
    'arms out': (1.0, 200.0, 120.0, 40.0, 'down', 'palm'),   # out to the side on the way up (figure-rig 3's waypoint)
    'hair': (0.55, 0.0, -250.0, 40.0, 'out', 'palm'),        # a hand back through the hair (note 49; 'in' folded)
    'hair back': (0.95, 0.0, -200.0, -30.0, 'out', 'palm'),
    'oath hand': (1.0, 40.0, -140.0, 100.0, (1.0, 0.8, 0.3), 'palm'),   # the raised hand of an oath, palm out
    'oath mid': (1.0, 70.0, 60.0, 90.0, (1.0, 0.8, 0.3), 'palm'),       # its way up: the elbow never folds tight
    'bible': (0.0, 6.0, 120.0, 128.0, 'down', 'fist'),       # a book held up at the shirt opening
    'clasp low': (0.0, 10.0, 420.0, 60.0, 'back', 'fist'),   # hands clasped low in front (the dock)
    # Open Wounds chat 15 (Sam's acting plan, 25 Nov): talking gestures, seated or standing, seen three-quarter
    'palm up': (0.0, 60.0, 290.0, 225.0, 'down', 'palm'),         # one hand forward and low, open palm turning up (May's photo 1)
    'finger up': (0.0, 40.0, 40.0, 245.0, 'back', 'point'),       # the schoolmistress's raised forefinger, tipped at the listener (upright reads rude)
    'finger tap': (0.0, 40.0, 95.0, 270.0, 'back', 'point'),      # ... tapping the air once, forward
    'palm open': (0.0, 60.0, 200.0, 215.0, 'back', 'palm'),       # the finger opens into a palm, forward at the chest
    'chop high': (0.0, 50.0, 115.0, 195.0, 'down', 'palm'),       # a flat hand up, about to chop
    'chop low': (0.0, 50.0, 270.0, 200.0, 'down', 'palm'),        # ... chopped down, level with the lap / waist
    'open out': (1.0, -40.0, 230.0, 235.0, 'down', 'palm'),         # both hands open outward a little (the public): the far hand, forward not out wide (critique r1: wide, the arm swung out behind her)
    'open near': (1.0, 30.0, 300.0, 170.0, 'down', 'palm'),       # ... the near hand opens on her lap (higher, the elbow jutted: hands on hips)
    'lap fwd': (0.0, 70.0, 418.0, 125.0, 'down', 'palm'),         # both hands slide forward on the lap as she shifts forward (the hook; chat 32: y 378 hovered over the thigh, kitchecks.rests 'thigh')
    # Open Wounds chat 35 (Sam's faults 4 and 6, May): gestures at the chest with force, a seated hand ON the thigh
    'palm up chest': (0.0, 70.0, 185.0, 230.0, 'down', 'palm'),   # the open palm turning up, held out at chest height (low, 'palm up' hung by the knee: "no gesture")
    'chop firm low': (0.0, 100.0, 175.0, 185.0, 'down', 'palm'),  # the chop's stop, the forearm level in front of the chest ('chop raised low' at 250 hung low: "no force, a shrug")
    'open near lap': (1.0, 20.0, 405.0, 215.0, 'down', 'palm'),   # the near hand opens, palm on the top of her thigh, forward of the hem ('open near' sat on the jacket at the hip)
    'press': (0.0, 60.0, 255.0, 235.0, 'down', 'palm'),           # standing: palm down, pressing, forward at the waist (the far hand, out past her body: the near hand in front of her read as holding her stomach)
    'point back': (1.0, 60.0, 10.0, -95.0, 'front', 'point'),     # a jab back past the shoulder, hand by the ear, elbow bent and low (our round hands have no thumb; Open Wounds chat 37, Sam note 23.3: at y -70, x 95 the arm reached up and out, "over there", not "backwards")
    'point back mid': (1.0, 75.0, 60.0, -40.0, 'down', 'palm'),   # its way up and back down: the hand by the shoulder, elbow down (chat 37: in front of the chest it crossed the belly)
    'point back swing': (1.0, 120.0, 230.0, -20.0, 'down', 'palm'),  # first from rest: the arm swings up at her side nearly straight (chat 37: any bent in-between at the waist read as a hand on the hip, Sam note 23.3)
    'point side': (1.0, 350.0, 110.0, 170.0, 'down', 'point'),     # a plain point out to her own side, the arm nearly straight at shoulder height (Open Wounds chat 42, Sam note 27: 'point back' twisted the arm; "Perhaps she just points to the side instead")
    'point side swing': (1.0, 200.0, 250.0, 60.0, 'down', 'palm'),  # its way out from rest and back: the arm swinging up straight at her side
    'hand low front': (1.0, -10.0, 330.0, 110.0, 'down', 'palm'), # from her side to the front of her thigh, elbow down (the swing out from rest read as a hand on the hip)
    'chop wide high': (0.0, 120.0, 130.0, 175.0, 'down', 'palm'),   # the chop out to its own side: a far hand standing three-quarter (chat 18: Kemi's chop high aimed its forearm at the lens)
    'chop wide low': (0.0, 120.0, 270.0, 180.0, 'down', 'palm'),
    'chop raised': (0.0, 120.0, 40.0, 90.0, 'down', 'palm'),     # a seated near hand's chop up: forearm upright beside the shoulder (chat 19: May's chop high, from a forward hand, aimed the forearm at the lens and hid the hand in the sleeve)
    'chop raised low': (0.0, 120.0, 250.0, 140.0, 'down', 'palm'),  # ... chopped down beside her, not forward at the lens
    'pat high': (0.0, 110.0, 215.0, 205.0, 'down', 'palm'),        # patting the air down, level (targets)
    'pat low': (0.0, 110.0, 270.0, 205.0, 'down', 'palm'),         # 
    'palms lift': (1.0, 40.0, 225.0, 210.0, 'out', 'palm'),       # seated: both hands up off the chair arms, palms open
    'palm flip': (1.0, 150.0, 120.0, 100.0, 'out', 'palm'),        # a breezy flip of the palm outward, out to its own side at the chest (critique r1: low, it read as resting on the chair arm; hunt 2: in front, as a hand on the chest)
    'palms out': (1.0, -20.0, 170.0, 200.0, 'out', 'palm'),
    'palms out near': (1.0, 160.0, 95.0, 100.0, 'out', 'palm'),   # ... the near hand, kept to its own side (critique r1: in front of the chest the two read as one; hunt 2: up off the chair arm)       # both palms open towards the interviewer (hunt 2: the elbow kept bent, straight it read as a long arm)
}
# Points bent at the elbow by their nature: a raised forefinger (a teacher's finger, a tap on the air) aims at nothing;
# a thumb-style point back over the shoulder can only be made with the elbow bent. The hand check's 'bent point'
# (rule 41) is for a straight-armed point AT something (Open Wounds chat 18: May at 1.75 s, Kemi at 11.0 s).
try:                                # the shared acting set's gesture hand places, 'g shrug' ... (actingset.py)
    from actingset import GPLACES as _GP
    PLACES.update(_GP)
except ImportError:                 # a fresh copy without the set: the old library only
    pass
RAISED = {'finger up', 'finger tap', 'point back'}
# A point aims the finger AT something, so the hand is out in front of or beside the body. A point with the hand
# behind the shoulder (z < 0: behind the body's front-back middle) twists the arm round behind her: Open Wounds
# note 23.3 (chat 37) and again note 27 (chat 42, Sam: "Kemi's point still twists her arm in a wrong and awkward
# way"). Chat 37 retuned the in-betweens and kept the pose itself, and the hand check's 'point unreadable' warning on
# it went by unanswered: the pose was the fault, not its path (Seeing like Sam 4: a limb behind the body breaks a flat
# drawing). behind_points(film) flags any such point a film's moves use; pre-flight runs it (kittest point_never_behind).
def behind_points(film):
    """Faults: each pointing hand place a film's moves file uses with the hand behind the body."""
    path = os.path.join(ROOT, 'story', f'{film}-moves.txt')
    if not os.path.exists(path):
        return []
    names = sorted(PLACES, key=len, reverse=True)
    out = []
    for n, line in enumerate(open(path), 1):
        if not re.match(r'\s*[RL]\s*:', line):
            continue
        body = line.split('#')[0]
        for nm in names:
            if re.search(r'(?<![\w ])\s*' + re.escape(nm) + r'(?= (?:at|from)\b)', ' ' + body.replace('|', '| ')):
                pl = PLACES[nm]
                if pl[5] == 'point' and pl[3] < 0:
                    out.append(f'POINT BEHIND: {film} moves line {n}: "{nm}" points with the hand behind the body '
                               f'(z {pl[3]:.0f}): the arm twists round behind (Sam, Open Wounds notes 23.3 and 27); '
                               'point out to the side or forward instead')
                body = body.replace(nm, ' ')
    return out


# Body moves: channels per unit of the move (the first channel is the one an AMOUNT sets; the rest scale with it).
# lean: degrees forward; nod: + down; roll: head tilt; dip: down at the knees, feet kept; bob, head_dy: drops.
BODY = {
    'lean in': dict(lean=7.0, roll=5.0),
    'bow': dict(lean=6.0, nod=1.4),
    'chin up': dict(nod=-2.5),
    'dip': dict(dip=60.0),
    'slump': dict(bob=12.0, head_dy=10.0, lean=4.0),
    'start': dict(bob=5.0),                                   # a small start (a bang heard)
    'tilt': dict(roll=4.0),
    'nod': dict(nod=0.9),
    'preen': dict(nod=-1.2),
    'bask': dict(lean=(2.5, 81, 0.8, 1.4), roll=(5.0, 82, 0.7, 1.3)),   # weight shifts, basking (filmkit.shifts)
    'lean': dict(lean=1.0), 'roll': dict(roll=1.0), 'nod by': dict(nod=1.0),
    'peer': dict(lean=10.0, roll=-9.0, nod=6.0),             # leans in and peers down at someone (the judge, note 36)
    'head shake': dict(roll=3.5, head_dx=8.4),               # one slow shake of the head, dying away ('from A over D')
}
SHAKES = {'head shake'}                                      # moves that swing once each way over their 'over'
# Head move sizes from the camera's distance (R8 A3, Sam's Y, 27 Nov: "The acting tool turns the words ('small nod',
# 'curt') into a size that reads at that camera's distance, so a move too small to see can't be written"). A head move
# written with a size word instead of a number ('nod small from A to B', 'lean in house from ...') moves the eyes this
# many pixels on the 1080 x 1920 frame, whatever the person's size on screen: the amount is worked out at draw time
# from film['screen_s'](shot, who, t), the views.person scale the film draws that person at. Inside movesize's window
# (MIN_PX 10 to MAX_PX: 18 for nods, 40 bow, 70 leans): 'curt' is the house size (quick, never small: Sam, 26 Nov).
SIZE_PX = {'small': 12.0, 'slight': 12.0, 'house': 14.0, 'curt': 14.0, 'big': 17.0}
SIZE_PX_BIG = {'small': 12.0, 'slight': 12.0, 'house': 25.0, 'curt': 25.0, 'big': 35.0}   # bow, lean in, lean
BIG_MOVES = {'bow', 'lean in', 'lean'}
SIZED = {'nod', 'nod by', 'chin up', 'preen', 'peer', 'bow', 'lean in', 'lean'}   # movesize.HEAD_MOVES
_PX_CURVE = {}
_KS = [0.05 * 1.25 ** n for n in range(26)]                # 0.05 to about 13 times the table amount


def px_curve(move, sp, yaw=0.0, table=None):
    """[(k, px)]: how far (px on the 1080 x 1920 frame) the eyes move for k times the move's table amount on a person
    drawn at views.person scale 1. Exactly in proportion to the scale, but not to k (a deeper lean tips the head
    further), so measured at many k: once per move, build and side."""
    base = dict((table or BODY)[move])
    deg, _ = V.snap(yaw)
    key = (move, tuple(sorted((c, v[0] if isinstance(v, tuple) else v) for c, v in base.items())),
           round(sp.get('height', 1.75), 2), sp.get('kit_house') is not None, deg)
    if key not in _PX_CURVE:
        from PIL import Image
        B = V.B                                         # the people engine (body), as views draws with

        def eyes(k):
            j = V.standing(sp)
            for c, v in base.items():
                c = 'head_roll' if c == 'roll' else c
                j[c] = j.get(c, 0.0) + k * (v[0] if isinstance(v, tuple) else v)
            ss, B.SS = B.SS, 1
            try:
                import cover                            # a measuring draw: not part of the picture being checked
                with cover.unseen():
                    jj = V.person(Image.new('RGBA', (1080, 1920)), B.Cam(1.0, 540, 960), 540, 1200, 1.0, dict(sp),
                                  0.0, yaw, j)
            finally:
                B.SS = ss
            d = jj.get('_drawn') or {}
            e = d.get('eyes') or []
            if e:
                return (sum(x['white'][0] for x in e) / len(e), sum(x['white'][1] for x in e) / len(e))
            return d.get('head_at')
        p0 = eyes(0.0)
        _PX_CURVE[key] = [(k, math.dist(p0, eyes(k))) for k in _KS]
    return _PX_CURVE[key]


def screen_amount(move, size, sp, s, yaw=0.0, table=None):
    """The amount (the move's first channel's units, as a moves file writes it) that moves the eyes SIZE_PX[size]
    pixels on a person drawn at views.person scale s."""
    base = dict((table or BODY)[move])
    f0 = next(iter(base.values()))
    f0 = abs(f0[0] if isinstance(f0, tuple) else f0)
    want = (SIZE_PX_BIG if move in BIG_MOVES else SIZE_PX)[size] / max(1e-6, abs(s))
    cur = px_curve(move, sp, yaw, table)
    for (k0, p0), (k1, p1) in zip(cur, cur[1:]):
        if p0 <= want <= p1:
            return min(f0 * (k0 + (k1 - k0) * (want - p0) / max(1e-9, p1 - p0)), TIP_BACK_MAX.get(move, 1e9))
    return min(f0 * (cur[0][0] if want < cur[0][1] else cur[-1][0]), TIP_BACK_MAX.get(move, 1e9))


# Disgraced chat 7 (Sam's note 7: "Huw's neck goes too long when he looks up"): lifting the chin barely moves the
# eyes, so sizing a chin up by the eyes' travel tipped a small far figure (the two-shot) back 11.6 degrees, the jaw
# lifting off a stretched neck (and 5.5-6 degrees on his close-ups, Sam: "a bit too much neck" later too). 3.5
# degrees reads as a lift with the jaw still near the collar (compared at 0, 3, 4, 6 on his last line): the amount (nod units, views_c.NOD_DEG 2.9
# degrees each) never goes past it, however far the camera is.
TIP_BACK_MAX = {'chin up': 3.5 / 2.9, 'preen': 3.5 / 2.9}
CHANNELS = ('lean', 'nod', 'roll', 'dip', 'bob', 'head_dy')
SWAY = 3.5                     # the swagger's head roll towards each planted foot (degrees)


def ease(u):
    return u * u * (3 - 2 * u)


def ramp(t, a, b):
    return min(1.0, max(0.0, (t - a) / max(1e-6, b - a)))


# A real head never snaps (Sam, 26 Nov, Open Wounds chat 38 note 24.1: a nod rising in 0.12 s, "very sharp and doesn't
# correspond to anything a person would actually do"). Head moves take at least this long to go and come back (s),
# whatever a moves file writes: a film cannot draw the snap. Measured on the nods Sam passed (0.2-0.3 s down).
HEAD_MIN = {'nod': (0.2, 0.22), 'nod by': (0.2, 0.22), 'chin up': (0.25, 0.25), 'preen': (0.2, 0.22),
            'bow': (0.3, 0.3), 'tilt': (0.18, 0.2), 'peer': (0.25, 0.25)}


def bump(t, a, b, rise=0.2, fall=0.25):
    return ease(ramp(t, a, a + rise)) * (1 - ease(ramp(t, b - fall, b)))


# =============================================== parse =============================================================
def _num(s):
    return float(s.strip())


def _split_time(text):
    """'heart from "feeling" to "mate" -0.35' -> words before the first time word, then the time parts."""
    return text


def parse(text):
    """The moves file -> {'gaits', 'places', 'body', 'shots': {shot: block}}. A block is a dict of its lines."""
    out = dict(gaits={}, places={}, body={}, shots={})
    cur = None
    for raw in text.splitlines():
        line = raw.split(' #')[0].rstrip() if not raw.lstrip().startswith('row:') else raw.rstrip()
        if not line.strip() or line.lstrip().startswith('#') and not line.startswith('##'):
            continue
        if line.startswith('## '):
            m = re.match(r'## (\w+): (\w+)(?:, line (\d+))?(?:, lands on (.+))?', line)
            if not m:
                raise ValueError(f'moves: cannot read the block line {line!r}')
            shot, who, n, lands = m.groups()
            lands = lands.split(' (')[0].strip() if lands else None
            cur = dict(shot=shot, who=who, line=int(n) if n else None, lands=lands, hands=[], body=[], holds=[],
                       face=None, walk=None, like=None, row=None,
                       stance=None, keys=[], idle=[], code=None, at=None, gestures=[])
            out['shots'][block_key(shot, who, out['shots'])] = cur
            continue
        key, _, rest = line.partition(':')
        key, rest = key.strip(), rest.strip()
        if cur is None:
            kind, _, name = key.partition(' ')
            if kind == 'gait':
                out['gaits'][name] = _gait(rest)
            elif kind == 'place':
                out['places'][name] = _place(rest)
            elif kind == 'body':
                out['body'][name] = _channels(rest)
            elif kind == 'listen':                  # Dumbsday lessons 4: Sam's rule-94 pick, carried out by the kit
                import listening
                if rest not in listening.PICKS:
                    raise ValueError(f'moves: listen {rest!r}: one of {", ".join(listening.PICKS)}')
                out['listen'] = rest
            else:
                raise ValueError(f'moves: unknown library line {line!r}')
            continue
        if key == 'row':
            cur['row'] = rest
        elif key == 'like':
            cur['like'] = rest
        elif key == 'face':
            cur['face'] = _face(rest)
        elif key == 'walk':
            cur['walk'] = _walk(rest)
        elif key in ('L', 'R', 'both'):
            for sd in (('L', 'R') if key == 'both' else (key,)):
                cur['hands'].append((sd, [_key(k) for k in rest.split('|')]))
        elif key == 'body':
            cur['body'].append(_body(rest))
        elif key.startswith('holds'):
            cur['holds'].append(_holds(key.split()[1], rest))
        elif key == 'stance':
            cur['stance'] = _stance(rest)
        elif key.startswith('keys'):
            cur['keys'].append(_keyline(key, rest))
        elif key == 'idle':
            cur['idle'].append(_idle(rest))
        elif key == 'gesture':
            m = re.match(r'([a-z ]+?) from (.+)$', rest)
            if not m:
                raise ValueError(f'moves: gesture line needs "gesture: NAME from TIME": {line!r}')
            cur['gestures'].append((m.group(1), m.group(2).strip()))
        elif key == 'code':
            cur['code'] = rest
        elif key == 'at':
            cur['at'] = rest
        else:
            raise ValueError(f'moves: unknown line in block {cur["shot"]}: {line!r}')
    return out


def block_key(shot, who, shots=None):
    """A shot's first block is keyed by the shot ('van'); anyone else in it by 'shot.who' ('oath.judge')."""
    if shots is None or shot not in shots or shots[shot]['who'] == who:
        return shot
    return f'{shot}.{who}'


def _stance(rest):
    """'seated' | 'standing' | 'upright on SEAT, lap 0.4' | 'slump on SEAT' (SEAT: the film's seats)."""
    if ' on ' in rest and ',' in rest.split(' on ')[0]:     # a sitting-kit pose named with a comma
        kind0, _, after = rest.partition(' on ')                # ('armchair, head level on armchair': Disgraced)
        parts = [kind0.strip() + ' on ' + after.split(',')[0].strip()] + [p.strip() for p in after.split(',')[1:]]
        kind, _, seat = parts[0].partition(' on ')
    else:
        parts = [p.strip() for p in rest.split(',')]
        kind, _, seat = parts[0].partition(' on ')
    d = dict(kind=kind.strip(), seat=seat.strip() or None, lap=None, extras=[])
    for p in parts[1:]:
        if p.startswith('with '):
            d['extras'].append(p[5:].strip())               # the film draws something with the pose (a seat)
            continue
        k, v = p.split()
        d[k] = float(v)
    return d


def _keyline(key, rest):
    """'keys CH: V at T | V at T' (eased between, held outside); 'keys CH from T: ...' applies only after T."""
    m = re.match(r'keys (\w+)(?: from (.+))?$', key)
    ks = []
    for k in rest.split('|'):
        v, _, at = k.strip().partition(' at ')
        ks.append((float(v), at.strip() or '0'))
    return dict(ch=m.group(1), after=m.group(2), keys=ks)


def _idle(rest):
    """'CH A sine P' (a slow swing, P seconds a cycle), 'CH A shifts SEED H0 H1' (filmkit.shifts weight shifts),
    'CH A pulse P W' (a half-sine W s long at the start of every P s: a sob, a breath); ', quiet while MOVE' scales
    the line down while that body move is up."""
    out = dict(ch=[], quiet=None)
    for p in [p.strip() for p in rest.split(',')]:
        if p.startswith('quiet while '):
            out['quiet'] = p[len('quiet while '):]
            continue
        w = p.split()
        out['ch'].append((w[0], float(w[1]), w[2], [float(x) for x in w[3:]]))
    return out


def _gait(rest):
    parts = [p.strip() for p in rest.split(',')]
    base = parts[0].split()[1]
    d = dict(like=base)
    for p in parts[1:]:
        k, v = p.split()
        d[k] = float(v)
    return d


def _place(rest):
    parts = [p.strip() for p in rest.split(',')]
    m = re.match(r'^(?:([\d.]*)sw)?\s*([+-]?\s*[\d.]+)?$', parts[0].replace(' ', ''))
    unit = 'hw' if 'hw' in parts[0] else 'sw'
    m = re.match(r'^(?:([\d.]*)(?:sw|hw))?\s*([+-]?\s*[\d.]+)?$', parts[0].replace(' ', ''))
    a = float(m.group(1) or 1.0) if unit in parts[0] else 0.0
    c = float(m.group(2)) if m.group(2) else 0.0
    pole = parts[3]
    if pole.startswith('pole'):
        pole = tuple(float(x) for x in pole.split()[1:])
    return (a, c, float(parts[1]), float(parts[2]), pole, parts[4], unit, 'world' in parts[5:])


def _channels(rest):
    d = {}
    for p in rest.split(','):
        w = p.split()
        if 'shifts' in w:
            d[w[0]] = (float(w[1]), int(w[3]), float(w[4]), float(w[5]))
        else:
            d[w[0]] = float(w[1])
    return d


def _face(rest):
    parts = [p.strip() for p in rest.split('|')]
    first = [x.strip() for x in parts[0].split(',')]
    f = dict(mood=first[0], shades=None, gaze=[], later=[], eased=[], blink=[], down=None, ** {'while': []})
    for x in first[1:]:
        if x.startswith('shades'):
            f['shades'] = x.split()[1]
        elif x.startswith('head down'):
            f['down'] = float(x.split()[2])
    for p in parts[1:]:
        m = re.match(r'gaze ([-\d.]+) eased from (.+) over ([\d.]+)$', p)
        if m:
            f['eased'].append((float(m.group(1)), m.group(2), float(m.group(3))))
            continue
        m = re.match(r'blink (off|shut) from (.+) to (.+)$', p)
        if m:
            f['blink'].append(m.groups())
            continue
        m = re.match(r'(\w+) while ([a-z ]+) above ([\d.]+)$', p)
        if m:
            f['while'].append((m.group(1), m.group(2), float(m.group(3))))
            continue
        if p.startswith('gaze'):
            m = re.match(r'gaze ([-\d.]+) from (.+) to (.+)$', p)
            f['gaze'].append((float(m.group(1)), m.group(2), m.group(3)))
        else:
            mood, _, at = p.partition(' from ')
            f['later'].append((at.strip(), mood.strip()))
    return f


def _walk(rest):
    m = re.match(r'(\w+) from ([-\d.]+) ([-\d.]+) to ([-\d.]+) ([-\d.]+) on (\w+)(.*)$', rest)
    g, x0, d0, x1, d1, where, more = m.groups()
    w = dict(gait=g, a=(float(x0), float(d0)), b=(float(x1), float(d1)), on=where, over='auto', phase=0.0,
             settle=0.15, still=None, chest=0.0, sway=SWAY)
    for p in [p.strip() for p in more.split(',') if p.strip()]:
        k, _, v = p.partition(' ')
        if k == 'settle' and ' to ' in v:
            w['settle'] = tuple(_num_or_time(x) for x in v.split(' to '))
        elif k == 'facing':
            w['facing'] = float(v)
        elif k == 'turns':
            a_, _, at = v.partition(' at ')
            w['turn'] = (float(a_), at.strip())
        elif k == 'still' and v.startswith('bob'):
            w['still'], w['still_bob'] = v.replace('bob', '').replace('from', '').strip(), True
        elif k in ('over',):
            w[k] = v if v == 'auto' else float(v)
        elif k == 'still':
            w['still'] = v.replace('from', '').strip()
        elif k == 'sway':
            a, _, r = v.partition(' at ')
            w['sway'], w['sway_rate'] = float(a), float(r) if r else None
        else:
            w[k] = float(v)
    return w


def _num_or_time(x):
    try:
        return float(x)
    except ValueError:
        return x.strip()


def _key(text):
    text = text.strip()
    m = re.match(r'(.+?) from (.+) to (.+)$', text)
    if m:
        return ('hold', m.group(1).strip(), m.group(2).strip(), m.group(3).strip())
    m = re.match(r'(.+?) at (.+)$', text)
    if not m:
        raise ValueError(f'moves: a hand key needs "at" or "from .. to": {text!r}')
    return ('at', m.group(1).strip(), m.group(2).strip())


def _body(rest):
    m = re.match(r'(.+?) (except from|from) (.+)$', rest)
    head, how, tail = m.groups()
    w = dict(curve='bump' if how == 'from' else 'except', rise=0.2, fall=0.25, over=None)
    h = re.match(r'([a-z][a-z ]*?)(?: ([-\d.]+))?(?: with (.+))?$', head.strip())
    w['move'], amt, extra = h.groups()
    w['amount'] = float(amt) if amt else None
    w['size'] = None
    mv = w['move'].rsplit(' ', 1)
    if len(mv) == 2 and mv[1] in SIZE_PX:              # 'nod small', 'lean in house': sized at draw time (R8 A3)
        w['move'], w['size'] = mv
    w['with'] = _channels(extra) if extra else {}
    parts = [p.strip() for p in tail.split(',')]
    m2 = re.match(r'(.+) over ([\d.]+)$', parts[0])
    if m2:
        w['curve'], w['a'], w['over'] = 'ramp', m2.group(1), float(m2.group(2))
    else:
        w['a'], w['b'] = parts[0].split(' to ')
    for p in parts[1:]:
        k, v = p.split()
        w[k] = float(v)
    return w


def _holds(side, rest):
    name, _, wins = rest.partition(' between ')
    spans = []
    if wins:
        for s in ('between ' + wins).split(', between '):
            a, b = s.replace('between ', '').split(' and ')
            spans.append((a.strip(), b.strip()))
    return (side, name.strip(), spans)


def lines(film):
    """The moves file for the page (page.py): (line number, 'SHOT (WHO): the line') for every line in a block, so a
    note on a move ("his dip on 'super' is too deep") finds its line and the chat opens that one line."""
    p = os.path.join(ROOT, 'story', f'{film}-moves.txt')
    if not os.path.exists(p):
        return []
    out, cur = [], None
    for n, raw in enumerate(open(p, encoding='utf-8'), 1):
        ln = raw.rstrip()
        m = re.match(r'## (\w+): (\w+)', ln)
        if m:
            cur = f'{m.group(1)} ({m.group(2)})'
            continue
        if cur and ln.strip() and not ln.startswith('#'):
            out.append((n, f'{cur}: {ln.strip()}'))
    return out


def gist(text):
    """A moves line without its times, for the page: 'gates2 (brand): R: messiah | hair | hair back | rest'."""
    if ': row:' in text:
        return text[:100]
    t = re.sub(r'"([^"]*)"', r'\1', text.replace('min(', '('))
    t = re.sub(r'[-+]?\d+\.?\d*|\b(at|from|to|over|rise|fall|between|and|except)\b|[,()]', ' ', t)
    return re.sub(r'\s+', ' ', t).replace(' |', ' |').strip()[:110]


def load(film):
    with open(os.path.join(ROOT, 'story', f'{film}-moves.txt')) as f:
        return parse(f.read())


# =============================================== times =============================================================
class Clock:
    """Resolves the language's times for one block at one shot: words through the film's word_at, beats from T."""

    def __init__(self, film, block, shot, landed=None):
        self.f, self.b, self.shot = film, block, shot
        self.start, self.cut = film['span'](shot)
        self.landed = landed
        self._memo = {}

    def __call__(self, text):
        if text in self._memo:
            return self._memo[text]
        anchored = [False]

        def word(m):
            anchored[0] = True
            return repr(self.f['word_at'](self.b['line'], m.group(1)))

        def name(m):
            n = m.group(0)
            if n == 'min' or n == 'max':
                return n
            anchored[0] = True
            if n == 'end':
                return repr(self.f['line_end'](self.b['line']))
            if n.startswith('end') and n[3:].isdigit():
                return repr(self.f['line_end'](int(n[3:])))
            if n == 'cut':
                return repr(self.cut)
            if n == 'start':
                return repr(self.start)
            if n == 'landed':
                return repr(self.landed)
            return repr(self.f['T'][n])
        s = re.sub(r'"([^"]+)"', word, text)
        s = re.sub(r'(?<![\d.\'])\b[a-z_][a-z_0-9]*\b', name, s)
        v = float(eval(s, {'__builtins__': {}}, {'min': min, 'max': max}))
        if not anchored[0]:
            v += self.start
        self._memo[text] = v
        return v


# =============================================== hands (blessed.py's arm_keys, lifted unchanged) ===================
def _contact(j, side, off):
    el, wr = j['el' + side], j['wr' + side]
    return V._add(wr, V._mul(V._unit(V._sub(wr, el)), off))


def _rest_spec(sp, side, j=None):
    j = j or V.standing(sp)
    shape = j.get('hand', {}).get(side, 'fist')
    sg = -1 if side == 'L' else 1
    e = V._unit(V._sub(j['el' + side], j['sh' + side]))
    return _contact(j, side, F.HAND.get(shape, 14)), (sg * e[0], e[1], e[2]), shape


def _arm(j, side, target, pole, off, shape):
    sg = -1 if side == 'L' else 1
    px, py, pz = V.POLES[pole] if isinstance(pole, str) else pole
    # The tool holds the limit (Huang-derful note 22, Sam 5 Dec): a hand blended between two places can pass so near the
    # shoulder that the elbow would fold tighter than the figure check's 25 degrees, and the person failed the check. The
    # hand is kept at least the reach of a 26-degree elbow from the shoulder, pushed straight out along the same line.
    a_, b_ = F.UPPER * 0.98, F.FORE * 0.98 + off
    dmin = math.sqrt(a_ * a_ + b_ * b_ - 2 * a_ * b_ * math.cos(math.radians(26)))
    sh = j['sh' + side]; dv = V._sub(target, sh); dl = math.sqrt(sum(c * c for c in dv))
    if 1e-6 < dl < dmin:
        target = V._add(sh, V._mul(dv, dmin / dl))
    el, end = V.ik3(sh, target, a_, b_, (sg * px, py, pz))
    j['el' + side], j['wr' + side] = el, V._add(el, V._mul(V._unit(V._sub(end, el)), F.FORE * 0.98))
    j.setdefault('hand', {})[side] = shape
    return j


def arm_keys(j, sp, side, t, keys):
    """The hand on `side` through timed keys [(t, spec)]: spec = (target, pole, shape), or None for the hand where `j`
    already has it (rest). Between two keys the contact point and the pole blend, eased."""
    rest = _rest_spec(sp, side, j)

    def spec(s):
        if s is None:
            return rest
        tgt, pole, shape = s[:3]
        return (tgt, V.POLES[pole] if isinstance(pole, str) else pole, shape) + tuple(s[3:])
    if t <= keys[0][0]:
        a = b = spec(keys[0][1])
        u = 0.0
    elif t >= keys[-1][0]:
        a = b = spec(keys[-1][1])
        u = 0.0
    else:
        (t0, sa), (t1, sb) = next(((k0, k1) for k0, k1 in zip(keys, keys[1:]) if t < k1[0]))
        a, b = spec(sa), spec(sb)
        u = ease(ramp(t, t0, t1))
    if a is rest and b is rest:
        return j
    j.setdefault('_moving', set()).add(side)     # off its rest: kitchecks.rests tests only arms at rest (chat 19)
    tgt = moves.lerp(a[0], b[0], u)
    pole = moves.lerp(a[1], b[1], u)
    off = F.HAND.get(a[2], 14) + (F.HAND.get(b[2], 14) - F.HAND.get(a[2], 14)) * u
    now = b if u >= 0.5 else a
    if now[2] == 'point' and len(now) > 3 and now[3]:
        j['point_bent'] = True          # a raised finger (RAISED): bent at the elbow on purpose, aimed at no target
    return _arm(j, side, tgt, pole, off, now[2])


def place(name, side, sw, places, lean=0.0):
    """A named hand place for `side` as an arm spec. 'wide fist' = the place 'wide' with a fist."""
    shape = None
    if name not in places:
        base, _, shp = name.rpartition(' ')
        if base in places and shp in F.HAND:
            name, shape = base, shp
        else:
            raise KeyError(f'moves: no hand place {name!r} (the library: {", ".join(sorted(places))})')
    a, c, y, z, pole, shp = places[name][:6]
    unit, world = places[name][6] if len(places[name]) > 6 else 'sw', len(places[name]) > 7 and places[name][7]
    size = sw if isinstance(sw, dict) else dict(sw=sw, hw=70)
    sg = -1 if side == 'L' else 1
    tgt = (sg * (a * size[unit] + c), y, z)
    if world and lean:
        tgt = unlean(tgt, lean)
    return tgt, pole, shape or shp, name in RAISED


def unlean(p, lean):
    """A point where it should end up AFTER the body leans `lean` degrees, in the torso frame before the lean."""
    cs, sn = math.cos(math.radians(lean)), math.sin(math.radians(lean))
    x, y, z = p
    dy = y - V.HIP_Y
    return x, V.HIP_Y + cs * dy - sn * z, sn * dy + cs * z


def _elbows_on_rests(j):
    """A seated gesture from an armrest or desk: the elbow stays on the surface it rested on (never sinks into it;
    rule 78). Lengths kept: the elbow moves on the circle the upper arm and forearm allow (Open Wounds chat 19: Blair's
    elbow sank 1 cm into the wing chair's arm on his heart and chop gestures)."""
    import sitting as SIT
    spec, lean = j.get('spec') or {}, j.get('lean', 0.0)
    for s in sorted(j.get('_moving') or ()):
        a = (spec.get('arms') or {}).get(s)
        plane = a and (a.get('rest') if a.get('rest') is not None else a.get('elbow_rest'))
        if plane is None:
            continue
        S, E, H = (V.leaned(j[k + s], lean) for k in ('sh', 'el', 'wr'))
        if E[1] <= plane + 1.0:                   # above or on it: free
            continue
        U, Fo = math.dist(S, E), math.dist(E, H)
        E2 = SIT._elbow_on_plane(S, H, plane, U, Fo, 1 if s == 'R' else -1)
        if E2 is not None:
            j['el' + s] = tuple(V.leaned(E2, -lean))


def hand_keys(keys, side, sw, clock, places, lean=0.0):
    out = []
    for k in keys:
        spec = None if k[1] == 'rest' else place(k[1], side, sw, places, lean)
        if k[0] == 'at':
            out.append((clock(k[2]), spec))
        else:
            out += [(clock(k[2]), spec), (clock(k[3]), spec)]
    return out


# =============================================== body ==============================================================
def body_value(m, t, clock, table, with_u=False):
    """{channel: value} of one body move at t (and its 0..1 curve, with_u)."""
    if m['curve'] == 'ramp' and m['move'] in SHAKES:
        a = clock(m['a'])
        w = ramp(t, a, a + m['over'])
        u = math.sin(2 * math.pi * w) * (1 - w) if 0 < w < 1 else 0.0
    elif m['curve'] == 'ramp':
        a = clock(m['a'])
        u = ease(ramp(t, a, a + m['over']))
    else:
        r0, f0 = HEAD_MIN.get(m['move'], (0.0, 0.0))
        u = bump(t, clock(m['a']), clock(m['b']), max(m['rise'], r0), max(m['fall'], f0))
        if m['curve'] == 'except':
            u = 1 - u
    base = dict(table[m['move']])
    first = next(iter(base))
    if m['amount'] is not None:
        f0 = base[first][0] if isinstance(base[first], tuple) else base[first]
        k = abs(m['amount'] / f0) if f0 else 1.0
        base = {c: ((v[0] * k,) + v[1:] if isinstance(v, tuple) else v * k) for c, v in base.items()}
    base.update(m['with'])
    out = {}
    for c, v in base.items():
        if isinstance(v, tuple):
            import filmkit
            out[c] = u * filmkit.shifts(t, seed=v[1], amount=v[0], hold=(v[2], v[3]))
        else:
            out[c] = v * u
    return (out, u) if with_u else out


def dip(j, amt, splay=0.2):
    """Down at the knees by `amt` person units, feet kept on the floor, knees opening a little (blessed._dip)."""
    if amt <= 0:
        return j
    j['bob'] = j.get('bob', 0.0) + amt
    for sd, sg in (('L', -1), ('R', 1)):
        x, y, z = j['foot' + sd]
        j['foot' + sd] = (x, y - amt, z)
        j['knee_pole' + sd] = (sg * splay, 0.0, 1.0)
    return j


# =============================================== pose ==============================================================
def install_gaits(desc):
    for name, g in desc['gaits'].items():
        d = dict(moves.GAITS[g['like']])
        d.update({k: v for k, v in g.items() if k != 'like'})
        moves.GAITS[name] = d


def block_for(desc, shot):
    b = desc['shots'][shot]
    own = b
    while b.get('like'):
        b = dict(desc['shots'][b['like']], shot=own['shot'], who=own['who'], like=None)
    return b


def walk_time(w):
    if w['over'] != 'auto':
        return w['over']
    return math.hypot(w['b'][0] - w['a'][0], w['b'][1] - w['a'][1]) / moves.speed(w['gait'])


EYES = ('look', 'gaze', 'lid', 'squint', 'head_dx', 'focus', 'focus_eyes')   # channels the face draws (from sp); focus:
EYES_LEAD = 0.17                                     # front-on focus (focus.py), the eyes two drawings ahead
ALIAS = {'roll': 'head_roll'}


def _keys_at(t, keys):
    """A number eased between timed keys [(t, value)], held before the first and after the last (blessed._keys)."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t < t1:
            return a + (b - a) * ease(ramp(t, t0, t1))
    return keys[-1][1]


def _idle_value(kind, amt, args, t, start):
    if kind == 'sine':
        return amt * math.sin(2 * math.pi * (t - start) / args[0])
    if kind == 'pulse':
        ph = ((t - start) % args[0]) / args[0]
        w = args[1] / args[0]
        return amt * math.sin(math.pi * min(1.0, ph / w)) if ph < w else 0.0
    import filmkit
    return filmkit.shifts(t, seed=int(args[0]), amount=amt, hold=(args[1], args[2]))


def channels(b, clock, t, table):
    """The block's channel values at t: (set, add, curve) -- `keys` lines set a channel (a second line for the same
    channel adds to the first), idle and body moves add; `curve` is each body move's 0..1 (for 'quiet while')."""
    put = {}
    for kl in b['keys']:
        if kl['after'] is not None and t < clock(kl['after']):
            continue
        v = _keys_at(t, [(clock(at), x) for x, at in kl['keys']])
        c = ALIAS.get(kl['ch'], kl['ch'])
        put[c] = put.get(c, 0.0) + v
        if c == 'focus':                         # C2 (19 Nov): the eyes lead, the face's slide and tilt follow
            put['focus_eyes'] = put.get('focus_eyes', 0.0) + _keys_at(t + EYES_LEAD,
                                                                       [(clock(at), x) for x, at in kl['keys']])
    curve, add = {}, {}
    for m in b['body']:
        vals, u = body_value(m, t, clock, table, with_u=True)
        curve[m['move']] = max(curve.get(m['move'], 0.0), u)
        for c, v in vals.items():
            add[c] = add.get(c, 0.0) + v
    for il in b['idle']:
        q = 1 - curve.get(il['quiet'], 0.0) if il['quiet'] else 1.0
        for c, amt, kind, args in il['ch']:
            add[c] = add.get(c, 0.0) + q * _idle_value(kind, amt, args, t, clock.start)
    return put, add, curve


def _realize_seated(sp, b, film, places, put, add, t):
    """The sitting kit's stances ('upright on SEAT', 'slump on SEAT'): lean and hands go into its spec."""
    import sitting as SIT
    st = b['stance']
    seat = film['seats'][st['seat']]()
    if st['kind'] in ('upright', 'slump'):
        spec = (SIT.spec_upright if st['kind'] == 'upright' else SIT.spec_slump)(sp, seat)
    else:                                         # any sitting-kit pose by its name (Open Wounds chat 14: Blair in
        spec = SIT.POSES[st['kind']][0](sp, seat)  # the wing chair, 'stance: armchair on armchair')
    for side, keys in b['hands']:
        if keys[0][1] == 'rest':                  # a gesture from where the pose rests the hand: keyed in pose()
            continue
        a, c, y, z, pole, shp = places[keys[0][1]][:6]
        spec['arms'][side] = SIT.arm_free((c, y, z), pole if not isinstance(pole, str) else V.POLES[pole], shp)
    if 'lean' in put or 'lean' in add:
        spec = dict(spec, lean=put.pop('lean', spec.get('lean', 0.0)) + add.pop('lean', 0.0))
    j = SIT.realize(sp, seat, spec)
    if st.get('lap') is not None:
        j['legs_over'] = {'L': st['lap'], 'R': st['lap']}
    return j


def SEATED_KINDS():
    """The stances the sitting kit realizes: upright, slump, and any of its named poses (sitting.POSES)."""
    import sitting as SIT
    return {'upright', 'slump'} | set(SIT.POSES)


def pose(desc, film, shot, sp, t):
    """(mark or None, yaw, joints) for the block of `shot` (or 'shot.who') at film time t. Eye channels (look, gaze,
    lid, head_dx) are left in the joints under those names for `person` to move onto the face."""
    b = block_for(desc, shot)
    places = dict(PLACES, **desc['places'])
    table = dict(BODY, **desc['body'])
    w = b['walk']
    start = film['span'](b['shot'])[0]
    k = t - start
    mark, yaw = None, 0.0
    st = b['stance'] or dict(kind='standing', seat=None, lap=None)
    landed = start + walk_time(w) if w else None
    clock = Clock(film, b, b['shot'], landed)
    if any(m.get('size') for m in b['body']):           # head moves sized from the camera's distance (R8 A3)
        if 'screen_s' not in film:
            raise ValueError(f"{b['shot']}: a head move is written with a size word ('small', 'house', 'curt', 'big'), "
                             f"so the film must say how big each person is on screen: film['screen_s'](shot, who, t)")
        s_now = film['screen_s'](b['shot'], b.get('who'), t)
        yaw0 = (b['stance'] or {}).get('yaw', 0.0)
        b = dict(b, body=[dict(m, amount=screen_amount(m['move'], m['size'], sp, s_now, yaw0, table))
                          if m.get('size') else m for m in b['body']])
    put, add, curve = channels(b, clock, t, table)
    if w:
        dur = walk_time(w)
        u = min(1.0, max(0.0, k / dur))
        mark = film['ground'](w['on'], w['a'][0] + (w['b'][0] - w['a'][0]) * u, w['a'][1] + (w['b'][1] - w['a'][1]) * u)
        g = moves.gait(sp, k + w['phase'], w['gait'])
        if isinstance(w['settle'], tuple):
            s0, s1 = (clock(x) - start if isinstance(x, str) else x for x in w['settle'])
        else:
            s0, s1 = dur - w['settle'], dur + w['settle']
        settle = ease(ramp(k, s0, s1))
        j = moves.mix_poses(g, V.standing(sp), settle)
        still = (clock(w['still']) - start) if w['still'] else s1
        if k >= still:
            j['bob'] = 0.0
            if not w.get('still_bob'):
                j['lean'] = 0.0
        if w['sway']:
            rate = w.get('sway_rate') or moves.GAITS[w['gait']]['sps']      # towards each planted foot
            j['head_roll'] = w['sway'] * math.sin(math.pi * rate * (k + w['phase'])) * (1 - settle)
        if w['chest']:
            j['lean'] = j.get('lean', 0.0) - w['chest'] * (1 - settle)
        yaw = w.get('facing', 0.0)
        if w.get('turn') and t >= clock(w['turn'][1]):
            yaw = w['turn'][0]
    elif st['kind'] in SEATED_KINDS():
        j = _realize_seated(sp, b, film, places, put, add, t)
    elif st['kind'] == 'seated':
        j = moves.seated(sp)
    else:
        j = V.standing(sp)
    yaw = st.get('yaw', yaw) if not w else yaw
    lean_now = put.get('lean', j.get('lean', 0.0)) + add.get('lean', 0.0)
    size = dict(sw=sp.get('shoulders', 150), hw=sp.get('hw', 70))
    seen = set()
    sat = st['kind'] in SEATED_KINDS()
    for side, keys in b['hands']:
        if sat and keys[0][1] != 'rest':          # placed by the sitting kit's own arm solve (_realize_seated)
            continue                              # (chat 14: one from 'rest' is keyed here: May's palm turning up)
        ks = hand_keys(keys, side, size, clock, places, lean_now)
        if side in seen and t < ks[0][0]:
            continue                              # a later line for this hand lies over the first from its start
        seen.add(side)
        arm_keys(j, sp, side, t, ks)
    if sat:
        _elbows_on_rests(j)
    for c, v in put.items():
        if c == 'shoulders':
            continue
        j[c] = v
    dip(j, add.pop('dip', 0.0))
    if 'nod' in add:
        j['nod'] = add.pop('nod') + put.get('nod', 0.0) if 'nod' in put else add.pop('nod')
    if 'roll' in add:
        j['head_roll'] = j.get('head_roll', 0.0) + add.pop('roll')
    for c, v in add.items():
        j[c] = j.get(c, 0.0) + v
    up = put.get('shoulders', 0.0) + add.get('shoulders', 0.0) if ('shoulders' in put or 'shoulders' in add) else None
    if up is not None:                                # a shrug (-) or a slump out (+): the shoulders and arms ride
        j.pop('shoulders', None)
        for sd in 'LR':
            for jt in ('sh', 'el', 'wr'):
                x0, y0, z0 = j[jt + sd]
                j[jt + sd] = (x0, y0 + up * (1.0 if jt == 'sh' else 0.6), z0)
        j['lean'] = j.get('lean', 0.0) + max(0.0, up) * 0.25
    if b['gestures']:                                 # the passed gestures (films after DWP'd), laid on the pose
        import actingset as AS
        if not uses_set(film):
            raise ValueError(f"{b['shot']}: 'gesture:' lines are for films after DWP'd (Sam, 4 Dec)")
        scale = film['screen_s'](b['shot'], b.get('who'), t) if 'screen_s' in film else 1.15
        gface = {}
        held_eyes = j.get('focus_eyes', j.get('focus', 0.0))    # where the block put the pupils (before any gesture)
        for gname, at in b['gestures']:
            g = AS.gesture(gname)
            tt = t - clock(at)
            if tt > g[1] and not AS.ends_at_rest(g):
                tt = g[1]                             # a move that ends held (sigh, slump) holds; never a snap back
            if 0.0 <= tt <= g[1]:
                talks = _talks_during(film, b, clock(at), g[1])
                for c, v in AS.apply(j, sp, g, tt, scale).items():
                    if c in ('jaw', 'shout') and talks:
                        continue                      # never a dropped jaw over his own words (Sam's Y, 17 Dec)
                    if c == 'focus_eyes' and c not in j:
                        j[c] = held_eyes              # a swinging face: the pupils ride with it (head shake)
                    if c in EYES:                     # the eyes' focus, look, slide: moved onto the face by person()
                        j[c] = j.get(c, 0.0) + v
                    else:
                        gface[c] = _add_channel(gface[c], v) if c in gface and not isinstance(v, bool) else v
        if gface:
            j['_gface'] = gface
    for side, name, spans in b['holds']:
        if not spans or any(clock(a) < t < clock(c) for a, c in spans):
            film['props'][name](j, side, sp)
    for name in st.get('extras', ()):
        film['extras'][name](j, sp, yaw)
    j['_curve'] = curve
    return mark, yaw, j


def _talks_during(film, b, start, length, step=0.1):
    """True when the block's person is talking (a lip-sync mouth, 'v:...') at any time in [start, start+length]:
    a gesture's dropped jaw is then left out for the whole gesture, so it neither freezes the talking mouth nor pops
    in and out between words (Coplifting's "Every day?" gasp, uncanny analysis, Sam's Y 17 Dec)."""
    key = (id(film), b['shot'], b['who'], round(start, 3), round(length, 3))
    if key not in _TALKS:
        n = max(1, int(length / step))
        _TALKS[key] = any(str(film['sp'](b['shot'], b['who'], start + i * step, 'neutral', None).get('mouth', ''))
                          .startswith('v:') for i in range(n + 1))
    return _TALKS[key]


_TALKS = {}


def clock_for(film, b):
    landed = film['span'](b['shot'])[0] + walk_time(b['walk']) if b['walk'] else None
    return Clock(film, b, b['shot'], landed)


# ----------------------------------------------------------------------------- the shared acting set (Sam, 4 Dec)
# Every film AFTER DWP'd draws its acting from the passed set (actingset.py): a face line's mood written as a
# feeling ('smug', 'sad big', 'sincere slight', 'bored 0.5') is drawn by the set, and 'gesture: shrug from "word"'
# plays a passed gesture. DWP'd and the films before it keep the way they were (Sam: "I don't want it to apply to
# DWP"): the films below are never switched over; a film not named here is a new one.
FILMS_BEFORE_SET = frozenset({
    'blessed', 'brexit-is-done', 'disgraced', 'dwpd', 'grand-theft-autism', 'huang', 'huwbris', 'milburn',
    'open-wounds', 'patriots3', 'patriots4', 'patriots5', 'protest-tiers', 'ad-vanced-notice', 'facetool', 'vance'})


def film_name(film):
    mod = film.get('module') if isinstance(film, dict) else None
    return getattr(mod, '__name__', str(film)).replace('_', '-')


def uses_set(film):
    """True for a film after DWP'd (a film dict, or its name): its moods and gestures come from the shared set."""
    name = film if isinstance(film, str) else film_name(film)
    name = name.replace('_', '-')
    return not any(name == n or name.startswith(n + '-') for n in FILMS_BEFORE_SET)


def set_mood(mood):
    """('smug', 'clear') for a mood written as a passed feeling and an optional strength (slight, clear, big, or a
    number 0 to 2); else None."""
    import actingset as AS
    w = (mood or '').split()
    if not w or len(w) > 2 or w[0] not in AS.FEELINGS:
        return None
    s = w[1] if len(w) == 2 else 'clear'
    if s in AS.STRENGTH:
        return w[0], s
    try:
        return w[0], float(s)
    except ValueError:
        return None


def _add_channel(a, b):
    if isinstance(a, tuple) or isinstance(b, tuple):
        a = a if isinstance(a, tuple) else (a, a)
        b = b if isinstance(b, tuple) else (b, b)
        return tuple(x + y for x, y in zip(a, b))
    return a + b


def face(desc, film, shot, t, curve=None):
    """(mood, shades, gaze) of the block's face line at t."""
    b = block_for(desc, shot)
    f = b['face']
    if not f:
        return None
    clock = clock_for(film, b)
    mood = f['mood']
    for at, m in f['later']:
        if t >= clock(at):
            mood = m
    for m, mv, x in f['while']:
        if (curve or {}).get(mv, 0.0) > x:
            mood = m
    gaze = sum(g for g, a, c in f['gaze'] if clock(a) <= t < clock(c))
    for g, a, d in f['eased']:
        gaze += g * ease(ramp(t, clock(a), clock(a) + d))
    return mood, f['shades'], gaze


def face_extras(desc, film, key, t):
    """The face line's other parts at t: {'blink': False/True, 'lid4': .., 'head_dy': +..} (blink off/shut windows,
    the lids from a time, the head lowered)."""
    b = block_for(desc, key)
    f = b['face'] or {}
    clock = clock_for(film, b)
    out = {}
    for how, a, c in f.get('blink', []):
        if clock(a) < t < clock(c):
            out['blink'] = how == 'shut'
    if f.get('down'):
        out['head_dy+'] = f['down']
    return out


def person(desc, film, key, t):
    """(face and look, mark, yaw, joints, head yaw) for one block: what the film's person(shot, who, t) returns."""
    b = block_for(desc, key)
    shot, who = b['shot'], b['who']
    sp0 = film['sp'](shot, who, t, 'neutral', None)              # the person's build (the face is set below)
    mark, yaw, j = pose(desc, film, key, sp0, t)
    curve = j.pop('_curve', {})
    mood, shades, gaze = face(desc, film, key, t, curve) or ('neutral', None, 0.0)
    sm = set_mood(mood) if uses_set(film) else None
    if sm:                                    # a passed feeling (actingset.py), on the film's own build and lips
        import actingset as AS
        sp = film['sp'](shot, who, t, 'neutral', shades)
        base = dict(sp)
        sp.update((AS.patriot_feeling if who in film.get('eyes_only', ()) else AS.feeling)(*sm))
    else:
        sp = film['sp'](shot, who, t, mood, shades)
        base = None
    gface = j.pop('_gface', {})
    if gface:                                 # a gesture's face over the mood, never past what Sam passed (17 Dec)
        import actingset as AS
        AS.lay(sp, gface)
    if film.get('deadpan') and base is not None:
        deadpan(sp, base, film['deadpan'], listening='listening' in (b.get('row') or ''))
    if b['face'] and (b['face']['gaze'] or b['face']['eased']):
        sp['gaze_dy'] = gaze
    ex = face_extras(desc, film, key, t)
    if 'head_dy+' in ex:
        sp['head_dy'] = sp.get('head_dy', 0) + ex.pop('head_dy+')
    eyes = {c: j.pop(c) for c in EYES if c in j}
    if 'look' in eyes:
        sp['look'] = eyes['look']
    if 'head_dx' in eyes:
        sp['head_dx'] = sp.get('head_dx', 0.0) + eyes['head_dx']
    if 'gaze' in eyes:
        sp['gaze_dy'] = eyes['gaze']
    if 'lid' in eyes:
        sp['lid4'] = eyes['lid']
    if 'squint' in eyes:                          # the lower lids keyed (Dumbsday, Sam 19 Dec: Steve's grin half shut
        sp['squint'] = eyes['squint']             # his eyes while he talked; 'keys squint: 0.1 at start')
    for c in ('focus', 'focus_eyes'):                # front-on focus (C2): 'keys focus: 0 at A | 1 at B'
        if c in eyes:
            sp[c] = eyes[c]
    sp.update(ex)
    hy = j.pop('head_yaw', None)
    if not any(kl['ch'] == 'head_yaw' for kl in b['keys']):     # the film's own keys win (Dumbsday lessons 4)
        hy = _listen(desc, film, shot, who, t, hy)
    hy = hy if hy is not None and abs(hy) > 0.5 else None
    if mark is None:
        mark = film['mark'](shot, who)
    return sp, mark, yaw, j, hy


def _listen(desc, film, shot, who, t, hy=None):
    """The kit's listening turn (listening.py) carrying out the film's `listen:` pick, added to any head yaw a
    gesture gave; hy unchanged when the film has no pick."""
    import listening
    if not desc.get('listen'):
        return hy
    gk = ('_group', shot)
    if gk not in desc:
        desc[gk] = tuple(sorted({b['who'] for b in desc['shots'].values() if b['shot'] == shot} |
                                set((film.get('listeners') or (lambda s: ()))(shot))))
    v = listening.head(film, shot, who, t, desc['listen'], desc[gk])
    return hy if v is None else v + (hy or 0.0)


def listener(film_name, shot, who, t):
    """The head yaw for a person the moves file has no block for in this shot (a silent hero standing in the
    line-up), or None: so the film's people with no block of their own listen too."""
    desc, film = _LISTEN.get(film_name) or _LISTEN.setdefault(film_name, (load(film_name), film_side(film_name)))
    return _listen(desc, film, shot, who, t)


_LISTEN = {}


def listen_faults(film_name):
    """Pre-flight (Dumbsday lessons 4): the named people in each shot must not turn their heads together
    (unison.named_faults, on what is drawn: the block's own keys or the kit's turns), and a film with a `listen:`
    pick must hand the kit look_at (else the pick is never carried out)."""
    path = os.path.join(ROOT, 'story', f'{film_name}-moves.txt')
    if not os.path.exists(path) or film_name not in FILMS:
        return []
    desc, film = load(film_name), film_side(film_name)
    out = []
    if desc.get('listen') in ('glance', 'watch') and 'look_at' not in film:
        out.append(f"LISTEN: {film_name}'s moves file picks listen: {desc['listen']}, but the film's acting side "
                   "hands the kit no look_at(shot, who, other, t): nobody turns (listening.py)")
    import unison
    for shot in film.get('shot_names') or []:
        names = sorted({b['who'] for b in desc['shots'].values() if b['shot'] == shot} |
                       set((film.get('listeners') or (lambda s: ()))(shot)))
        if len(names) < 2:
            continue
        a, c = film['span'](shot)
        fn = film.get('head_yaw_of') or (lambda s, w, t: head_yaw_at(desc, film, s, w, t))
        out += [f'UNISON {shot}: ' + f for f in unison.named_faults(lambda w, t: fn(shot, w, t), names, a, c)]
    return out


def head_yaw_at(desc, film, shot, who, t):
    """The head yaw the moves give `who` at t (the block's keys, else the kit's listening turn; 0 when neither)."""
    key = block_key(shot, who, desc['shots'])
    if key in desc['shots'] and desc['shots'][key]['who'] == who:
        b = block_for(desc, key)
        kl = [k for k in b['keys'] if k['ch'] == 'head_yaw']
        if kl:
            return channel(desc, film, key, 'head_yaw', t)
    v = _listen(desc, film, shot, who, t)
    return 0.0 if v is None else v


# A deadpan film (Coplifting, Sam 10 Dec: "some parts not appropriate or too much"): the set's slight faces still
# read as pleading brows, a sly side-eye and laughing mouths at phone size. A film side's 'deadpan' dict tones every
# passed feeling (and a gesture's face) down towards the person's own resting face, so no face can act more than it:
#   face   share of the feeling kept (0.5: half a slight); listen: the same for a listener ('(listening)' rows);
#   talk   the talking mouth's size (mouths.draw reads sp['talk_scale']); look: the mood's own sideways eye drift kept.
DEADPAN = dict(face=0.5, listen=0.0, talk=0.6, look=0.0)


def deadpan(sp, base, dp, listening=False):
    """Tone sp's feeling channels down towards base (the person's neutral face), in place; see DEADPAN."""
    import actingset as AS
    dp = dict(DEADPAN, **(dp if isinstance(dp, dict) else {}))
    k = dp['listen'] if listening else dp['face']
    for c in AS.CHANNELS:
        v = sp.get(c)
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            continue
        r = base.get(c, AS.REST.get(c, 0.0))
        r = r if isinstance(r, (int, float)) and not isinstance(r, bool) else 0.0
        sp[c] = r + (dp['look'] if c == 'look' else k) * (v - r)
    sp['sing_smile'] = sp.get('corners', 0.0) >= 0.6
    sp['talk_scale'] = dp['talk']
    return sp

def channel(desc, film, key, ch, t):
    """One channel of a block at t (a hook: gates2_head, guard_eyes)."""
    b = block_for(desc, key)
    landed = film['span'](b['shot'])[0] + walk_time(b['walk']) if b['walk'] else None
    put, add, _ = channels(b, Clock(film, b, b['shot'], landed), t, dict(BODY, **desc['body']))
    return put.get(ch, 0.0) + add.get(ch, 0.0)


# =============================================== films =============================================================
FILMS = {}      # film name -> its side of the kit: each film's OWN file puts itself here (register), the kit names no film


def register(film, side):
    """A film's own file hands the kit its side (stand-in timing, seats, hooks) before it asks for it (tool audit
    chat 5, 4 Dec: the kit used to import three finished films itself, so it could never be tidied without them)."""
    FILMS[film] = side


def film_side(film):
    if film not in FILMS:
        raise KeyError(f"{film}: no side of the kit registered; the film's own file registers it (acting.register)")
    return FILMS[film]()


def install(desc, film):
    """Swap the film's pose functions for the kit's (returns the originals, to put back)."""
    install_gaits(desc)
    BL = film['module']
    keep = {}
    for shot, (fn, walks) in film['stands_in'].items():
        if shot not in desc['shots']:
            continue
        keep.setdefault(fn, getattr(BL, fn))
    by_fn = {}
    for shot, (fn, walks) in film['stands_in'].items():
        if shot in desc['shots']:
            by_fn.setdefault(fn, []).append((shot, walks))

    def make(fn, shots):
        def stand_in(sp, t):
            shot = BL.shot_of(t)
            if shot not in [s for s, _ in shots]:
                shot = shots[0][0]
            mark, yaw, j = pose(desc, film, shot, sp, t)
            j.pop('_curve', None)
            j.pop('head_yaw', None)                       # read by the film's own head hook (gates2_head)
            return (mark, yaw, j) if shots[0][1] else j
        return stand_in
    for fn, shots in by_fn.items():
        setattr(BL, fn, make(fn, shots))
    keep['brand_mood'] = BL.brand_mood
    keep['oath_gaze'] = BL.oath_gaze
    old_mood, old_gaze = BL.brand_mood, BL.oath_gaze

    def mood(t):
        shot = BL.shot_of(t)
        if shot in desc['shots'] and block_for(desc, shot)['face']:
            m, sh, _ = face(desc, film, shot, t)
            return m, sh
        return old_mood(t)

    def gaze(t):
        shot = BL.shot_of(t)
        if shot in desc['shots'] and block_for(desc, shot)['face']:
            return face(desc, film, shot, t)[2]
        return old_gaze(t)
    BL.brand_mood, BL.oath_gaze = mood, gaze
    served = {}
    for key, b in desc['shots'].items():
        if (b['shot'], b['who']) in film.get('people', ()) and not block_for(desc, key)['code']:
            served[(b['shot'], b['who'])] = key
    if served:
        keep['person'] = old_person = BL.person

        def person_in(shot, who, t):
            key = served.get((shot, who))
            return person(desc, film, key, t) if key else old_person(shot, who, t)
        BL.person = person_in
    for fn, (key, ch, floor) in film.get('hooks', {}).items():
        if key in desc['shots'] and any(k['ch'] == ch for k in block_for(desc, key)['keys']):
            keep[fn] = getattr(BL, fn)

            def hook(t, key=key, ch=ch, floor=floor):
                v = channel(desc, film, key, ch, t)
                return (v if abs(v) > floor else None) if floor is not None else v
            setattr(BL, fn, hook)
    return keep


def uninstall(film, keep):
    for fn, f in keep.items():
        setattr(film['module'], fn, f)


# =============================================== check =============================================================
def check(film_name):
    """Faults in plain words: a block that does not read, a time that does not resolve, a block whose acting-list
    'lands on' has no move within 0.3 s of it (rule 74: moves checked against the acting list)."""
    desc = load(film_name)
    film = film_side(film_name)
    install_gaits(desc)
    faults = []
    for shot in desc['shots']:
        b = block_for(desc, shot)
        if b['shot'] not in (film.get('shot_names') or [s for s, _, _ in film['module'].SHOTS]):
            faults.append(f'{shot}: no such shot in the film')
            continue
        if b['code']:
            continue                                    # a one-off move left in the film's code, named by the block
        try:
            landed = film['span'](b['shot'])[0] + walk_time(b['walk']) if b['walk'] else None
            clock = Clock(film, b, b['shot'], landed)
            times = [clock(at) for kl in b['keys'] for _, at in kl['keys']]
            if b['face']:
                times += [clock(at) for at, _ in b['face']['later']]
            for side, keys in b['hands']:
                times += [k for k, _ in hand_keys(keys, side, 150, clock, dict(PLACES, **desc['places']))]
            for m in b['body']:
                times.append(clock(m['a']))
                if m.get('b'):
                    times.append(clock(m['b']))
            times += _gesture_mains(b, clock)              # a passed gesture's main move, a slow blink (chat 6)
            times += [clock(a_) for _, a_, _ in ((b['face'] or {}).get('blink') or [])]
            if b['lands']:
                at = clock(b['lands'])
                if not times or min(abs(x - at) for x in times) > 0.3:
                    faults.append(f'{shot}: nothing lands on {b["lands"]} ({at:.2f} s): the acting list says it should')
            a, c = film['span'](b['shot'])
            if b['line']:                                               # a line can run across a cut (the oath)
                a, c = min(a, film['line_start'](b['line'])), max(c, film['line_end'](b['line']))
            for x in times:
                if x < a - 1.0 or x > c + 5.0:
                    faults.append(f'{shot}: a key at {x:.2f} s is far outside the shot ({a:.2f}-{c:.2f} s)')
        except Exception as e:                                          # noqa: BLE001  any reading fault, in words
            faults.append(f'{shot}: does not read ({e})')
    return faults


# Facial and physical acting at Milburn's standard (Sam, 30 Nov, Disgraced chat 5: "learn from the Andy-Pat-Milburn
# scenes from Milburn for an example of good acting. That is the minimum standard we need for facial acting", "And
# physical acting"). Disgraced's first animatic acted only with its mouths: its moves were hand-written in the film,
# outside this kit, so nothing sized a nod (they moved the eyes 2-4 px) and nothing ever set a brow or a lid. (The
# films with talking lines before this check, BEFORE_MOVES_KIT, are stored: store/source/acting_before.py; tool audit
# chat 4, 3 Dec: a finished film is drawn again from its saved copy, so every film here is a new one.)
FACE_CHANNELS = {'brow_up': 0.01, 'frown': 0.02, 'lid4': 0.12, 'corners': 0.2, 'smile': 0.2, 'smirk': 0.2,
                 'squint': 0.2}           # the least of each that a viewer sees change on a face


def face_faults(module_name, desc=None):
    """Milburn's standard, as checks: a film with talking lines acts in the moves kit (story/FILM-moves.txt), every
    on-screen block has a face line, and every mood it uses moves the face beyond the mouth (a brow, a lid, the mouth's
    corners, a squint: FACE_CHANNELS). (Milburn holds one strong mood through a line, so one mood a line passes.)"""
    import importlib
    film_name = module_name.replace('_', '-')
    try:
        mod = importlib.import_module(module_name.replace('-', '_'))
    except Exception:                                      # noqa: BLE001  not a film module
        return []
    if not getattr(mod, 'LINES', None):
        return []
    if desc is None:
        if not os.path.exists(os.path.join(ROOT, 'story', f'{film_name}-moves.txt')):
            return [f'ACTING: {film_name} has talking lines but no moves file (story/{film_name}-moves.txt): its '
                    f'faces and head moves are never sized or set (Milburn is the minimum, Sam 30 Nov)']
        desc = load(film_name)
    moods = getattr(mod, 'MOODS', None)
    if moods is None:
        return []                                          # a film whose faces the kit does not set (Blessed)
    out = []
    new_film = uses_set(film_name)                       # after DWP'd: a passed feeling is a mood the film has

    def blank(m):
        sm = set_mood(m) if new_film else None
        if sm:
            import actingset as AS
            d = AS.feeling(*sm)
        else:
            d = moods.get(m, {})
        def mag(v):                                    # a brow pair (near, far): the larger of the two
            return max(abs(q) for q in v) if isinstance(v, (tuple, list)) else abs(v)
        return not any(mag(d.get(c, 0.0)) >= x for c, x in FACE_CHANNELS.items())
    for key, b in desc['shots'].items():
        if b['code'] or b['like']:
            continue
        if not b['face']:
            out.append(f'ACTING: {key} ({b["who"]}) has no face line: the face never acts')
            continue
        used = [b['face']['mood']] + [m for _, m in b['face']['later']]
        for m in used:
            if m not in moods and not (new_film and set_mood(m)):
                out.append(f'ACTING: {key} ({b["who"]}) uses the mood {m!r}, which the film does not have')
            elif blank(m):
                out.append(f'ACTING: {key} ({b["who"]}): the mood {m!r} moves nothing but the mouth (a blank face)')
    return out


ROW_ID = re.compile(r'^\s*"?(\d+(?: cont\.)?|\([^)]*\)|\w+)')


def acting_rows(path):
    """The acting-list table in a film's notes ('## The acting list ...'): [(id, who, lands on, row text)]."""
    rows, on = [], False
    for ln in open(path, encoding='utf-8'):
        if ln.startswith('## '):
            on = 'acting list' in ln.lower()
            continue
        if on and ln.startswith('|') and not ln.startswith('| line') and not ln.startswith('|---'):
            cols = [c.strip() for c in ln.strip().strip('|').split('|')]
            m = ROW_ID.match(cols[0])
            rows.append((m.group(1) if m else cols[0], cols[1], cols[-1], cols[0]))
    return rows


def _gesture_mains(b, clock):
    """When each of a block's passed gestures makes its main move (its first channel's third key: after the before)."""
    import actingset as AS
    out = []
    for gname, at in b.get('gestures') or []:
        k = next(iter(AS.gesture(gname)[2].values()))
        out.append(clock(at) + (k[2][0] if len(k) > 2 else k[-1][0]))
    return out


def _move_lines(film_name):
    """The beat sheet's 'Move:' lines (notes/FILM-beats.md), lower case; [] when it has none (films before 17 Dec)."""
    path = os.path.join(ROOT, 'notes', f'{film_name}-beats.md')
    if not os.path.exists(path):
        return []
    out = []
    for ln in open(path, encoding='utf-8'):
        m = re.match(r'\s*[-*]\s*\**Move:?\**:?\s*(.*)$', ln, re.I)
        if m:
            out.append(m.group(1).lower())
    return out


def check_gestures(film_name, desc=None, moves=None):
    """The uncanny analysis's checks (Sam's Y, 17 Dec), faults in plain words:
    - a gesture not in the set;
    - a startle while the person talks (a sudden noise is met in silence; surprise at news is 'surprise');
    - a gesture with no size on a block whose face is slight ('NAME slight' or 'NAME clear': the writer decides);
    - stillness by default: once the beat sheet has 'Move:' lines, every gesture is named in one, with its word."""
    import actingset as AS
    desc = desc or load(film_name)
    film = film_side(film_name)
    if not uses_set(film):
        return []
    install_gaits(desc)
    moves = _move_lines(film_name) if moves is None else moves
    faults = []
    for shot in desc['shots']:
        b = block_for(desc, shot)
        if b['code'] or not b.get('gestures'):
            continue
        clock = clock_for(film, b)
        f = b['face'] or {}
        moods = [f.get('mood') or ''] + [m for _, m in f.get('later') or []]
        slight = any('slight' in str(m).split() for m in moods)
        for gname, at in b['gestures']:
            base, size = AS.split_size(gname)
            if base not in AS.G():
                faults.append(f'{shot}: "{gname}" is not a gesture in the set ({", ".join(AS.ORDER)})')
                continue
            try:
                start = clock(at)
            except Exception as e:                          # noqa: BLE001
                faults.append(f'{shot}: gesture {gname} from {at}: {e}')
                continue
            if base == 'startle' and _talks_during(film, b, start, AS.gesture(base)[1]):
                faults.append(f'{shot}: a startle over his own words: a startle is for a sudden noise, met in '
                              f'silence; surprise at news is "surprise"')
            if slight and size is None and AS.gesture(base)[3]:
                faults.append(f'{shot}: "{base}" on a slight face with no size: write "{base} slight" or '
                              f'"{base} clear" (its face is drawn at the size passed)')
            if moves:
                w = re.findall(r'"([^"]+)"', at)
                word = w[0].lower() if w else ''
                if not any(base in mv and (not word or word in mv) for mv in moves):
                    faults.append(f'{shot}: {base} on "{word}" is not asked for by the beat sheet (its Move lines): '
                                  f'people stay still unless a beat asks for a move')
    return faults


def check_list(film_name):
    """The acting list itself against the moves file (rule 74): every row with someone moving has a block (matched
    by the row's first column: '1', 'montage', '(face change)'), and the row's 'lands on' word, when it is a word of
    that block's line, has a move within 0.3 s of it. Faults in plain words."""
    desc = load(film_name)
    film = film_side(film_name)
    install_gaits(desc)
    faults = []
    by_id = {}
    for key in desc['shots']:
        b = block_for(desc, key)
        m = ROW_ID.match(b['row'] or '')
        if m:
            by_id.setdefault(m.group(1), []).append(b)
    for rid, who, lands, text in acting_rows(os.path.join(ROOT, film['acting_list'])):
        if who.lower() in ('none', ''):
            continue                                     # nobody moves (the gavel: the bang is only heard)
        blocks = by_id.get(rid, []) + by_id.get(rid + ' cont.', [])     # row 6 is gates and gates2 ('6 cont.')
        if not blocks:
            faults.append(f'acting list row {text[:40]!r}: no block in story/{film_name}-moves.txt')
            continue
        word = lands.strip('"').rstrip('!').strip()
        best = None
        for b in blocks:
            if not b['line'] or b['code'] or not word:
                continue
            try:
                at = film['word_at'](b['line'], word)
            except Exception:                            # noqa: BLE001  not a word of the line (a beat: 'the bang')
                continue
            clock = clock_for(film, b)
            times = [clock(x) for kl in b['keys'] for _, x in kl['keys']]
            for side, keys in b['hands']:
                times += [k for k, _ in hand_keys(keys, side, 150, clock, dict(PLACES, **desc['places']))]
            times += [clock(m_['a']) for m_ in b['body']] + [clock(m_['b']) for m_ in b['body'] if m_.get('b')]
            times += _gesture_mains(b, clock)                # Coplifting chat 6: a passed gesture's main move and a
            times += [clock(a_) for _, a_, _ in ((b['face'] or {}).get('blink') or [])]   # slow blink land too
            near = min((abs(x - at) for x in times), default=99)
            if best is None or near < best[0]:
                best = (near, at, b['shot'])
        if best and best[0] > 0.3:
            faults.append(f'acting list row {rid}: lands on "{word}" ({best[1]:.2f} s) but the {best[2]} block\'s '
                          f'nearest move is {best[0]:.2f} s away (the list or the block is out of date)')
    return faults


def picture(t=None, film_name='blessed', key='arrive'):
    """One block's person drawn by the kit alone on the draft clock (rough.py: each word its own second; no film
    code), at t or, with none, the moment the block lands on its word: the catalogue's tile. Tool audit chat 4 (3 Dec):
    until then it was a frame of the finished film (Blessed) with the kit's moves swapped in."""
    import rough as R
    import people_parts as PP
    from PIL import Image
    from satire_style import install_circle_hands
    desc = load(film_name)
    install_gaits(desc)
    film = R.draft_side(film_name, desc)
    B, V = PP.B, PP.V
    install_circle_hands(B)
    if t is None:
        b = block_for(desc, key)
        t = Clock(film, b, b['shot'], None)(b['lands']) + 0.3 if b['lands'] else 1.0
    sp, mark, yaw, j, hy = person(desc, film, key, t)
    s = 0.5 * sp.get('height', 1.75) / 1.75
    img = Image.new('RGBA', (3240, 1920), (232, 228, 222, 255))      # wide: a walk carries the person aside
    V.person(img, B.Cam(1.0, 1620, 960), 1620, 840 - 928 * s, s, sp, t, yaw, j, head_yaw=hy)
    from PIL import ImageChops
    box = ImageChops.difference(img.convert('RGB'), Image.new('RGB', img.size, (232, 228, 222))).getbbox()
    if box:                                       # a walk carries the person off the middle: framed on them
        cx = (box[0] + box[2]) // 2
        img = img.crop((cx - 540, 0, cx + 540, 1920))
    return img


def main():
    a = sys.argv[1:]
    if not a or a[0] != 'check':
        print(__doc__.split('MAP  library')[0])
        return 2
    if a[0] == 'check':
        if a[1] not in FILMS:                          # the film's own file registers its side when imported
            import importlib
            try:
                importlib.import_module(a[1].replace('-', '_'))
            except ImportError:
                pass
            if 'acting' in sys.modules:                # run as a script, the film registered with the module copy
                FILMS.update(sys.modules['acting'].FILMS)
        f = check(a[1]) + check_list(a[1]) + check_gestures(a[1])
        print('\n'.join(f) if f else f'{a[1]} moves: every block reads and lands on its word')
    return 1 if f else 0


if __name__ == '__main__':
    sys.exit(main())
