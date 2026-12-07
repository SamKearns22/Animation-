#!/usr/bin/env python3
"""Coplifting (notes/coplifting.md): two police officers at a Greggs counter, evasive, while the manager tells them
about the daily robber, who comes back and fills a bag from the fridge behind them. Chat 5 build: the shop
(story/coplifting-places.txt, ONE plan, two locked cameras: side_a on the shop floor straight on at the counter,
side_b behind the counter straight out), the cast (story/coplifting-people.txt) standing where the plan puts them.
Started from source/satire_template.py's tables (BENCHMARK, SHOT_CAST, HAS); the drawing follows source/disgraced.py
(places kit painter, people kit, views.person). Voices, timing and moves come once Sam's takes arrive.

MAP
  STAND ................. where each person stands on the PLAN (x across as camera A sees it, depth from the street)
                          and which way they face (degrees on the plan: 0 faces camera A, 180 faces camera B)
  IN_VIEW ............... who each camera draws (side_b's lens stands where the manager would be: she is left out)
  frame(view, stand) .... one view painted with the people standing: pieces and people far to near from the lens
  stills ................ both views: python3 source/coplifting.py stills OUT_DIR
  BENCHMARK ............. rule 3 (from the notes' list)
  LINES, SHOTS, T ....... the script on stand-in times, the 19 shots (SHOT_VIEW: each shot's camera), the beats
  employee_at ........... the employee's round behind the manager: coplifting_work.ROUND (coffee, the oven, the
                          worktop; her work moves, the things she moves, a different task each counter-side shot)
  stand_at(t), picture(t)  who stands where at t; the frame at t (the board draws it)
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from PIL import Image  # noqa: E402
import coplifting_grab as _GR  # noqa: E402
import coplifting_work as _WK  # noqa: E402
import touching as _TC  # noqa: E402

FILM = 'coplifting'
NAME = FILM
HAS = {'people', 'rooms', 'voices', 'props'}
TITLE = ('COPLIFTING',)

# ---- where people stand, on the shop's ONE plan (metres; story/coplifting-places.txt): the counters' front is at
# depth 5.9, the till at x 0.45-0.8, the back counter at 7.75, the fridge on the right wall (x 1.75 to 2.4, depth
# 2.0 to 3.6). facing: 0 = towards camera A (out to the street), 180 = towards camera B (in to the counter),
# 90 = towards +x (the fridge wall), -90 = towards -x (the seating wall).
STAND = {
    'manager': (0.42, 7.0, 0.0),       # behind the till, facing the officers
    'employee': (0.85, 7.55, 180.0),   # at coffee machine one, back to the shop floor, working (0.85, not 1.0:
                                       # her head clear of the app's buttons in camera A, x 900)
    'officer1': (0.05, 5.45, 180.0),   # at the counter, facing the manager (chat 10: camera B at their eye level and
    'officer2': (-0.38, 4.9, 180.0),    # 1.2 m away; Sam, 7 Dec: "Have cop 2 stand back two steps, so he's slightly behind
                                       # his colleague": 0.55 m back; officer 1 at 0.05 so the robber shows past him;
                                       # Sam: "move cop 2 a tiny bit to the right": -0.3 -> -0.38)
    'robber': (1.45, 2.95, 90.0),     # at the fridge (now on the right wall: Sam, 7 Dec, buttons), side-on, filling his bag
}
IN_VIEW = {'side_a': ['manager', 'employee'],
           'side_b': ['officer1', 'officer2', 'robber']}

# Rule 3: the 8-10 things that make a Greggs recognisable, each with how ours has it (refs: references/coplifting/shop/)
BENCHMARK = [dict(place='greggs', refs=['references/coplifting/shop'], at=1.0, items=[
    ('menu screens over the back counter', 'three screens with titles, a word and a photo panel (places_shop menu screen)'),
    ('glass bake cases full of bakes', 'three display counters: sausage rolls, steak bakes, pink jammies, yum yums, doughnuts'),
    ('coffee machines on the back counter', 'two machines, cup stacks and a milk jug'),
    ('coffee shelf with the slogan', 'coffee shelf piece'),
    ('blue Greggs sign', 'logo on the back wall and over the window inside'),
    ('the till on the counter', 'till piece on the low middle case'),
    ('ceiling with CCTV domes', 'ceiling tiles, five CCTV domes and downlights'),
    ('side-wall product fridge', 'chiller: baguettes in wire baskets, sandwiches, drinks, salads'),
    ('glass shop front and door', 'shop front with panes and the door, the street through the glass'),
    ('cafe tables and blue chairs', 'three cafe tables, six chairs, wood slats on the seating wall'),
])]

_S = {}


def _setup():
    if not _S:
        import people
        import people_parts as PP
        import places as PL
        from satire_style import install_circle_hands
        install_circle_hands(PP.B)
        PP.B.SS = 1                               # drawn at the film's size (as every satire film), so the clipping
                                                  # check's layers and the frame are the same size
        _S['B'], _S['V'], _S['PL'] = PP.B, PP.V, PL
        _S['P'] = people.install(people.load(FILM))
        _S['D'] = PL.load(FILM)
    return _S


def cam_xd(view, x, d):
    """A plan point as the view's camera sees it: (across, depth from the lens), as places.Piece.cam_xd."""
    c = _setup()['D']['views'][view]['camera']
    ax, ad = c.get('at', (0.0, 0.0))
    fa = math.radians(c.get('facing', 0.0))
    rx, rd = x - ax, d - ad
    return rx * math.cos(fa) - rd * math.sin(fa), rx * math.sin(fa) + rd * math.cos(fa)


def turn_in(view, facing):
    """A plan facing as views.person's turn in this view (0 = facing the lens)."""
    c = _setup()['D']['views'][view]['camera']
    t = (facing - c.get("facing", 0.0)) % 360.0
    return t - 360.0 if t > 180.0 else t


def frame(view, stand=None, t=None):
    s = _setup()
    B, V, PL, P, D = s['B'], s['V'], s['PL'], s['P'], s['D']
    stand = {w: STAND[w] for w in IN_VIEW[view]} if stand is None else stand   # {} = nobody (the empty room)
    img = B.canvas((255, 255, 255))
    cam = B.Cam(1.0, 540, 960)
    L = PL.LevelCam.of(D, view)
    actors, touch, work = [], None, None
    for who, (x, d, facing) in stand.items():
        cx, cd = cam_xd(view, x, d)
        if cd < 0.4:
            raise ValueError(f'{who} stands behind or at the lens of {view} ({cd:.2f} m)')
        sp, joints, hy = dict(P[who]), None, None
        if t is not None:
            got = state(who, t)
            if got:
                sp, joints, hy = got
        k = L.ppm(cd) * 0.00152 * sp.get('height', 1.75) / 1.75
        sx, sole_y = L.p(cx, cd, 0.0)
        first = []
        if who == 'robber' and t is not None:
            sp, joints, touch = robber_pose(view, L, sp, t, sx, sole_y, k, turn_in(view, facing), cd)
        if who == 'employee' and t is not None:
            sp, joints, hy, work, first = _WK.pose(view, L, sp, t, sx, sole_y, k, turn_in(view, facing), cd)
        h, half = sp.get('height', 1.75), (0.3 if sp.get('build') == 'stout' else 0.25)
        box = (x - half, x + half, 0.0, h, d - 0.15, d + 0.15)        # the person's room on the plan, for the order
        actors.append((cd, lambda im, sx=sx, ny=sole_y - 928 * k, k=k, sp=sp, yaw=turn_in(view, facing), j=joints,
                       hy=hy, who=who, first=first: ([f(im) for f in first], DRAWN.__setitem__(
                           who, V.person(im, cam, sx, ny, k, sp, t or 0.0, yaw, j, head_yaw=hy))), box))
    # a turned camera: every piece and person painted far to near by their distance from THIS lens (places.paint_with;
    # the back/mid/front layers go by plan depth, which says nothing on a turned camera)
    for v in D['views'].values():                    # the fridge empties as he takes (every view sees the same shelves)
        for it in v['items']:
            if it['kind'] == 'chiller':
                it['raw']['gone'] = _GR.chiller_gone(_GR.at(t, T['grab'], T['crazy'])) if t is not None else ''
    _WK.pieces(D, t)                                 # the oven's door and trays, the machine's cup, the cup stack
    if t is not None:
        actors += _WK.things(view, t)                # the cups she has set down, the tray on the worktop
    PL.paint_with(img, D, view, cam, 0.0, actors, layers=('back', 'mid', 'front'))
    if touch:                                       # his hand closed on the product: did it land on it? (touching
        placed, pt = touch                           # tool: a frame whose hand missed is not made)
        placed.pts = DRAWN['robber']
        _TC.check_thing(placed, 'R', pt, who='the product he takes')
        GRAB_TOUCH[t] = (pt, placed)
    if work:                                        # the employee's hands on what she holds (the same check)
        WORK_TOUCH[t] = []
        for sd, pt, what in work[1]:
            work[0].pts = DRAWN['employee']
            _TC.check_thing(work[0], sd, pt, who=what)
            WORK_TOUCH[t].append((pt, work[0]))
    return img.convert('RGB')


WORK_TOUCH = {}                                     # t -> [(picture point, placed)] the employee's hands on things
GRAB_TOUCH = {}                                     # t -> (picture point, placed) of each frame his hand is on a product


def robber_pose(view, L, sp, t, sx, sole_y, k, yaw, cd):
    """The robber at t (coplifting_grab, its MAP): (sp with his scowl, joints, touch) where touch is (placed, the
    product's picture point) while his hand is on it, else None. Before the first grab and after he stops: the bag
    hanging at his side (its fill so far)."""
    import coplifting_cast as CAST
    import places_shop as S
    V = _setup()['V']
    sp = dict(sp, **CAST.FACE['robber'])
    st = _GR.at(t, T['grab'], T['crazy'])
    j = CAST.pose(sp, st['fill'], 'L', yaw)
    if not T['grab'] <= t < T['crazy']:
        return sp, j, None
    j['lean'], j['bob'] = st['lean'], st['bob']     # bob: the knee dip for the low shelf (feet stay on the floor)
    V.arm_to(j, 'L', _GR.bag_hand(st), 'down', 'fist')
    where, val, shape = _GR.hand(st)
    placed = _TC.Placed(sx, sole_y, k, yaw, lean=st['lean'], bob=st['bob'], name='the robber')
    touch = None
    if where in ('item', 'from'):
        g = _GR.GRABS[st['i']][0]
        piece = next(p for p in _setup()['PL'].pieces(_setup()['D'], view) if p.it['kind'] == 'chiller')
        _, (x, z, d) = S.chiller_grip(piece, g)
        icx, icd = cam_xd(view, x, d)
        pt = L.p(icx, icd, z)
        depth = (cd - icd) / (0.00152 * sp.get('height', 1.75) / 1.75)
        if where == 'item' and val >= 1.0:
            _TC.reach(j, 'R', placed, pt, 'fist', 'down', depth)
            touch = (placed, pt)
        else:
            p_item = placed.body(*pt, depth)
            a, b = (_GR.INTO, p_item) if where == 'item' else (p_item, _GR.ABOVE)
            V.arm_to(j, 'R', tuple(q + (r - q) * val for q, r in zip(a, b)), 'down', 'fist')
    else:
        V.arm_to(j, 'R', val, 'down', shape)
    if st['held'] is not None:                     # the product from the shelf to the bag: drawn before the bag,
        j['props'] = [_GR.card_prop(st['held'], st['pushed'])] + list(j['props'])   # whose front hides it going in
    return sp, j, touch


# ---- the script on stand-in times (about 2.6 words a second, 0.45 s between lines; Sam's takes replace them).
# who: c1 officer 1, c2 officer 2, m the manager. Words exactly as Sam's brief (notes' checklist rows 17-48).
_SCRIPT = [
    ('c1', 'Hey, we heard there was, uh, a robbery.'), ('m', 'Four hours ago.'),
    ('c2', "That's nuts."), ('c1', 'Tell us about it.'), ('m', "It's the usual guy."),
    ('c1', 'What guy?'), ('c2', 'Yeah, what guy?'), ('m', 'The one who does this every day.'),
    ('c1', 'Every day?'), ('c2', 'Wow, that must... suck!'), ('m', 'Yeah. It does.'),
    ('c1', 'Huge bummer.'), ('c2', "So what's he look like."),
    ('m', 'Same as last time I called you. Which was yesterday.'),
    ('c1', 'Yesterday...'), ('c2', 'No... I would recall that...'), ('m', 'And the day before.'),
    ('c1', 'No way.'), ('m', "Every day for months. Oh look, he's back."),
    ('c2', 'You got any CCTV of this guy.'), ('m', 'So much.'),
    ('c1', 'Damn, you should show that to someone.'), ('c2', 'Could help.'), ('c1', 'Help someone find him.'),
    ('c2', 'Someone should definitely stop this guy.'), ('m', "He's right there."),
    ('c1', 'Like, right behind us?'), ('c2', "That's crazy."), ('c1', 'So crazy.'),
    ('c2', 'God, it is a scourge, you know. An absolute scourge.'),
    ('c1', 'I hate that this is happening to you and I just want you to know that we think it... super sucks.'),
    ('c2', 'Big sucks.'),
]
LINES, _t = [], 0.6
for _w, _x in _SCRIPT:
    _d = max(0.8, len(_x.split()) / 2.6)
    LINES.append(dict(who=_w, text=_x, start=round(_t, 2), end=round(_t + _d, 2)))
    _t += _d + 0.45
DUR = round(_t + 1.2, 2)
# the 19 shots (notes' shot table): a cut every time the other side of the counter speaks; side B (the officers) on
# the officers' lines, side A (the manager) on hers. Shot n starts 0.2 s before its first line.
SHOT_VIEW = {}
SHOTS = []
for _i, ln in enumerate(LINES):
    _v = 'side_a' if ln['who'] == 'm' else 'side_b'
    if not SHOTS or SHOT_VIEW[SHOTS[-1][0]] != _v:
        _n = str(len(SHOTS) + 1)
        SHOT_VIEW[_n] = _v
        _st = 0.0 if not SHOTS else max(0.0, ln['start'] - 0.2)
        if SHOTS:
            SHOTS[-1] = (SHOTS[-1][0], SHOTS[-1][1], _st)
        SHOTS.append((_n, _st, DUR))
assert len(SHOTS) == 19, len(SHOTS)
# beats (the board's key moments): "he's back", the robber at the fridge, "He's right there", he stops, he leaves
T = {'back': LINES[18]['start'] + 1.6, 'grab': LINES[19]['start'] + 0.5, 'there': LINES[25]['start'],
     'crazy': LINES[27]['end'], 'out': LINES[30]['start']}
SHOT_CAST = {n: (['manager'] if v == 'side_a' else ['officer1', 'officer2']) for n, v in SHOT_VIEW.items()}
for _n in ('15', '17', '19'):
    SHOT_CAST[_n] = SHOT_CAST[_n] + ['robber']
DOOR = (1.75, 1.35, 0.0)          # just inside the door, facing out to the street


# The employee's round behind the manager (Sam, 7 Dec, on the board: "the employee never moves"): her places at the
# back counter, each in camera A, back to the shop floor; chat 8: her work at each (coplifting_work.ROUND).
def employee_at(t):
    """(x, depth, facing) of the employee at t (coplifting_work.at: walking side-on between her places)."""
    st = _WK.at(t)
    return (st['x'], st['d'], st['facing'])


def shot_of(t):
    return next((s[0] for s in SHOTS if s[1] <= t < s[2]), SHOTS[-1][0])


def stand_at(t):
    """Where everyone stands at t (the board's positions; the moves stage replaces the robber's slide with his walk):
    the robber comes back at "Oh look, he's back", fills his bag at the fridge, stops after "That's crazy" and walks
    out of the door during the last lines."""
    out = {w: STAND[w] for w in ('manager', 'officer1', 'officer2')}
    out['employee'] = employee_at(t)
    if t >= T['back']:
        if t < T['crazy'] + 0.6:
            out['robber'] = STAND['robber']
        else:
            u = min(1.0, (t - T['crazy'] - 0.6) / 4.0)
            (x0, d0, _), (x1, d1, f1) = STAND['robber'], DOOR
            if u < 1.0:
                out['robber'] = (x0 + (x1 - x0) * u, d0 + (d1 - d0) * u, f1)
    return out


def picture(t):
    """The frame at t without captions: the shot's view with whoever is in it, acting (story/coplifting-moves.txt)."""
    view = SHOT_VIEW[shot_of(t)]
    return frame(view, {w: p for w, p in stand_at(t).items() if w in IN_VIEW[view]}, t)


# ================================================================================================ the acting
# The moves kit (source/acting.py) reads story/coplifting-moves.txt: one block per acting-list row (rule 74) and per
# person in its shot. Its "shots" are the ROWS: each line of the script is a stretch of the film (r17 .. r48, the brief's
# row numbers, as the acting list in notes/coplifting.md), from just before the line to just before the next; the cuts
# stay SHOTS. Stand-in timing until Sam records: the words spread over each line by their length (word_at).
import figure as F         # noqa: E402
import mouths              # noqa: E402

WHO = {'c1': 'officer1', 'c2': 'officer2', 'm': 'manager'}
ROW0 = 17                                   # the brief's row of line 1 (rows 17-48 are the script)
ACT_ID = [f'r{ROW0 + i}' for i in range(len(LINES))]
ACT_SPAN = {}
for _i, _ln in enumerate(LINES):
    _a = 0.0 if _i == 0 else max(0.0, _ln['start'] - 0.2)
    if _i:
        ACT_SPAN[ACT_ID[_i - 1]] = (ACT_SPAN[ACT_ID[_i - 1]][0], _a)
    ACT_SPAN[ACT_ID[_i]] = (_a, DUR)
for _n, _ln in enumerate(LINES, 1):         # beats: sN a line's start, eN its end (any block may time from them)
    T[f's{_n}'], T[f'e{_n}'] = _ln['start'], _ln['end']


def act_of(t):
    return next((k for k in ACT_ID if ACT_SPAN[k][0] <= t < ACT_SPAN[k][1]), ACT_ID[-1])


def word_at(n, words, k=1):
    """When line n (1-32) reaches `words` (the k-th time) on the stand-in timing: the words spread over the line by
    their length, as the lips are; Sam's takes replace this."""
    ln = LINES[n - 1]
    ws, want = ln['text'].split(), [w.strip('.,?!').lower() for w in words.split()]
    lens = [len(w) + 1 for w in ws]
    seen = 0
    for i in range(len(ws)):
        if [w.strip('.,?!').lower() for w in ws[i:i + len(want)]] == want:
            seen += 1
            if seen == k:
                return ln['start'] + (ln['end'] - ln['start']) * sum(lens[:i]) / float(sum(lens))
    raise KeyError(f'line {n} has no {words!r}')


TRACK = {w: sorted((ln['start'] + a, ln['start'] + b, sh) for ln in LINES if ln['who'] == c
                   for a, b, sh in mouths.track(ln['text'], [(0.0, ln['end'] - ln['start'])]))
         for c, w in WHO.items()}
BLINKS = {w: F.blinks(seed, 0.5, DUR, talking=True) for w, seed in
          (('manager', 23), ('officer1', 29), ('officer2', 31), ('employee', 37), ('robber', 41))}


def face_sp(shot, who, t, mood, shades=None):
    """The moves kit's seam: who's build, lips on their own lines, blinks; the face's feeling is laid over it by the
    kit (the passed set); the eyes go where the block's focus keys say."""
    d = dict(_setup()['P'][who])
    d['look'] = 0.0
    shape = mouths.at(TRACK.get(who, []), t)
    d['mouth'] = 'set' if shape == 'rest' else 'v:' + shape
    d['blink'] = F.blinking(t, BLINKS[who])
    return d


def screen_s(shot, who, t):
    """views.person's scale for who in the row's shot (the moves kit sizes head moves from it)."""
    view = SHOT_VIEW[shot_of(ACT_SPAN[shot][0] + 0.01)]
    x, d, _ = stand_at(ACT_SPAN[shot][0] + 0.01).get(who, STAND.get(who, (0.0, 3.0, 0.0)))
    L = _setup()['PL'].LevelCam.of(_setup()['D'], view)
    return L.ppm(cam_xd(view, x, d)[1]) * 0.00152


DRAWN = {}
_MOVES = {}


def _acting_side():
    """Coplifting's side of the kit: stand-in timing; everyone standing where stand_at puts them (the film places
    them; marks unused); head moves sized from each camera's distance."""
    import coplifting as M
    return dict(
        module=M, T=M.T, word_at=M.word_at, line_end=lambda n: M.LINES[n - 1]['end'],
        line_start=lambda n: M.LINES[n - 1]['start'], span=lambda shot: M.ACT_SPAN[shot],
        ground=lambda on, x, d: None, props={}, extras={}, seats={},
        sp=M.face_sp, mark=lambda shot, who: None, people=set(), acting_list='notes/coplifting.md', hooks={},
        stands_in={}, screen_s=M.screen_s, shot_names=M.ACT_ID)


import acting as _AC       # noqa: E402  the kit holds no film: each film hands it its own side
_AC.register(FILM, _acting_side)


def state(who, t):
    """(sp, joints, head yaw) for who at t from the moves file, or None when the row has no block for them (the
    employee's work and the robber's grabbing come in their own blocks later: drawn standing till then)."""
    if not _MOVES:
        _MOVES.update(desc=_AC.load(FILM), film=_AC.film_side(FILM))
    m = _MOVES
    row = act_of(t)
    key = _AC.block_key(row, who, m['desc']['shots'])
    if key not in m['desc']['shots'] or m['desc']['shots'][key]['who'] != who:
        return None
    sp, _, _, j, hy = _AC.person(m['desc'], m['film'], key, t)
    return sp, j, hy


def stills(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    out = []
    for v in IN_VIEW:
        p = os.path.join(out_dir, f'still-{v}.jpg')
        frame(v).save(p, quality=88)
        out.append(p)
        print(p)
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        stills(sys.argv[2])
    else:
        print(__doc__)
