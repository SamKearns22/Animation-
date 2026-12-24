#!/usr/bin/env python3
"""Disgraced (notes/disgraced.md): Channel 4 interview with Huw Edwards in his living room. Chat 2 build: the room
(story/disgraced-places.txt, places kit, three locked views: two, huw, jour), the cast (story/disgraced-people.txt),
both seated in the sitting kit's 'armchair, head level'. Voices, timing and moves come once Sam's takes arrive.

MAP
  frame(view, who_at) ... one view painted with the people seated: [(who, x metres, depth metres, turn degrees)]
  stills ................ the three views: python3 source/disgraced.py stills OUT_DIR
  LINES, SHOTS .......... the script retimed to Sam's takes (TAKES, _retime: chat 9); voice_track(out) lays them as one sound
  state(who, t) ......... one person's pose, mouth, blink, eyes at t (acting list: notes/disgraced.md)
  frame_at(t) ........... the picture at t (no quick looks, Sam 29 Nov: whole-film looks are animatics only, finish.py)
  caption_at(t) ......... the subtitle at t (rule 62)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import people          # noqa: E402
import sitting as C    # noqa: E402
import places as PL    # noqa: E402
import views as V      # noqa: E402
from PIL import Image  # noqa: E402

FILM = 'disgraced'
# Sam's note 2 (chat 7): the chairs a little closer (0.75 -> 0.55 m either side; their feet stay 0.1 m apart) so Huw clears TikTok's buttons
SHOT_VIEWS = {'two': [('journalist', -0.55, 3.5, 65), ('huw', 0.55, 3.5, -65)],
              'huw': [('huw', 0.0, 1.7, -65)], 'jour': [('journalist', 0.0, 1.7, 65)]}
_S = {}
import math                # noqa: E402
import figure as F         # noqa: E402
import mouths              # noqa: E402

# ---- the script on stand-in times (about 2.6 words a second; Sam's takes replace them). 'who': j journalist, h Huw
LINES = [
    dict(who='j', text='Huw, do you describe yourself as a paedophile?', start=0.4, end=3.4),   # Sam's words, chat 7 (N5)
    dict(who='h', text='Yes. I would describe myself as a broadcaster.', start=3.9, end=5.5),
    dict(who='j', text="That's not what I asked you.", start=6.0, end=7.5),
    dict(who='h', text="Oh, I'm sorry, could you repeat that?", start=8.0, end=10.0),
    dict(who='j', text='I asked you whether you consider yourself a paedophile.', start=10.5, end=13.7),
    dict(who='h', text='I would describe my legacy in the media as successful and accomplished.', start=14.3, end=19.4),
    dict(who='j', text='Okay, Huw, say it with me. I,', start=20.0, end=23.0),
    dict(who='h', text='I.', start=23.3, end=23.8),
    dict(who='j', text='Am.', start=24.2, end=24.7),
    dict(who='h', text='Am.', start=25.0, end=25.5),
    dict(who='j', text='A.', start=25.9, end=26.3),
    dict(who='h', text='A.', start=26.6, end=27.0),
    dict(who='j', text='Paedophile.', start=27.5, end=28.5),
    dict(who='h', text='Broadcaster.', start=28.0, end=29.0),   # N9: half a second after "Paedophile." starts, nearly over it
    dict(who='h', text='A really, really good broadcaster.', start=32.6, end=35.0),
]
# the cuts: 1 two, 2 huw, 3 jour, 4 huw, 5 jour, 6 huw, 7 two (to the silence), 8 huw (the line), then back to the two
SHOTS = [('two', 0.0, 3.8), ('huw', 3.8, 5.9), ('jour', 5.9, 7.9), ('huw', 7.9, 10.4), ('jour', 10.4, 14.2),
         ('huw', 14.2, 19.9), ('two', 19.9, 32.2), ('huw', 32.2, 35.4), ('two', 35.4, 37.0)]
DUR = 37.0

# ---- Sam's takes (30 Nov; chat 9 heard them, words.py): one per line in script order. The lines are laid one after
# another with the stand-in's pauses between them (the acting list's beats), "Broadcaster." still 0.5 s after
# "Paedophile." starts (N9) and the small silence before the last line kept; the cuts move with the lines.
TAKES = ['j1', 'h1', 'j2', 'h8', 'j3', 'h2', 'j4', 'h3', 'j5', 'h4', 'j6', 'h5', 'j7', 'h6', 'h7']
SAID = {0: 'Huw, would you describe yourself as a paedophile?', 2: "That's not what I asked.",       # the takes' words
        4: 'I asked you if you consider yourself a paedophile.'}                                    # where they differ
OVERLAP_AFTER = 0.5
FINAL_EXTRA = 1.0     # Sam, round 3 note 2: "extend the final section by a second" (the journalist raises an eyebrow at Huw)
HEARD = {}     # line index -> [(start, end, word)] on the film's clock


def take_path(i):
    import os
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio', f'disgraced-{TAKES[i]}.m4a')


# Sam's notes 5, 7, 8 (30 Nov, round 2): the speech-to-text puts a one-word take's word across the whole file (a quiet
# half second before the word is said included), so the lips ran early and past the word, and it heard "Am" as "M",
# "A" as "Uh", "Paedophile." as "Peter Farrell." (a second word's mouth after the real one ended). Now every take's
# words are fitted inside where the voice is actually loud (speech_span), and a one-word take carries the script's word.
SCRIPT_WORD = {7: 'I.', 8: 'Am.', 9: 'Am.', 10: 'A.', 11: 'A.', 12: 'Paedophile.'}    # line index -> the word said


def speech_span(path, floor=0.06):
    """(onset, offset) in seconds of the take's file where the voice is louder than `floor` of its peak (50 ms steps)."""
    import subprocess
    import numpy as np
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'])
    y = np.frombuffer(raw, np.float32)
    env = [float(np.sqrt((y[k:k + 800] ** 2).mean())) for k in range(0, len(y) - 800, 800)]
    live = [k * 0.05 for k, e in enumerate(env) if e > floor * max(env)]
    return live[0], live[-1] + 0.05


def take_len(i):
    import subprocess
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                          take_path(i)]))


def _retime():
    global DUR
    import words as WD
    old = [(ln['start'], ln['end']) for ln in LINES]
    for i, ln in enumerate(LINES):
        ws = WD.times(take_path(i))
        a0, a1 = ws[0][0], ws[-1][1]            # where the line sits on the film's clock stays as Sam approved it
        on, off = speech_span(take_path(i))     # ... only the lips are fitted to the voice
        if i in SCRIPT_WORD:
            ws = [(on, off, SCRIPT_WORD[i])]
        else:
            ws = [(max(a, on - 0.03) if k == 0 else a, min(b, off + 0.03) if k == len(ws) - 1 else b, w)
                  for k, (a, b, w) in enumerate(ws)]
        if i == 0:
            st = old[0][0]
        elif i == 13:                                    # N9: Huw's "Broadcaster." over the end of "Paedophile."
            st = LINES[12]['start'] + OVERLAP_AFTER
        else:
            prev_end = max(x['end'] for x in LINES[:i])
            gap = 1.2 if i == 14 else old[i][0] - max(e for _, e in old[:i])    # note 2: the silence before the last line 3.6 -> 1.2 s
            st = prev_end + max(0.25, gap)
        ln.update(start=round(st, 3), end=round(st + a1 - a0, 3), take=TAKES[i], take_from=a0, take_to=a1)
        ln['text'] = SAID.get(i, ln['text'])
        HEARD[i] = [(st + x - a0, st + y - a0, w) for x, y, w in ws]
    anchors = [(0.0, 0.0)] + [(o[0], ln['start']) for o, ln in zip(old, LINES)]
    end_new = max(ln['end'] for ln in LINES) + (DUR - max(e for _, e in old))
    anchors.append((DUR, end_new))

    def remap(t):
        for (x0, y0), (x1, y1) in zip(anchors, anchors[1:]):
            if x0 <= t <= x1:
                return y0 + (y1 - y0) * (t - x0) / (x1 - x0 or 1)
        return t
    SHOTS[:] = [(n, round(remap(t0), 3), round(remap(t1), 3)) for n, t0, t1 in SHOTS]
    DUR = round(end_new + FINAL_EXTRA, 3)      # round 3 note 2: the final two-shot a second longer
    SHOTS[-1] = (SHOTS[-1][0], SHOTS[-1][1], DUR)


_retime()
WHO = {'j': 'journalist', 'h': 'huw'}
import words as _WD          # noqa: E402
TRACK = {w: sorted(x for i, ln in enumerate(LINES) if ln['who'] == w for x in _WD.track(HEARD[i])) for w in 'jh'}
BLINKS = {w: F.blinks(7 if w == 'j' else 11, 0.5, DUR, talking=True) for w in 'jh'}


import moves as _moves    # noqa: E402
_orig_pose = _moves.pose


def _pose(sp, name, beat=0.0, target=None):
    """'shape': both open hands up in front at chest height, a small chop down on each word (the journalist
    shaping the words for Huw; no kit gesture raises both hands there, so it is added here: move to shared)."""
    if name != 'shape':
        return _orig_pose(sp, name, beat, target)
    g = _orig_pose(sp, 'palm_open', beat, target)
    dy = 45.0 * beat
    # both hands out in front of the chest, side by side (chat 4: from the two-shot's turned angle the old near hand
    # sat tucked on his chest and read as nothing: "one-armed", critique hunts 1-2; four poses tried side by side)
    g.update(wrL=(-60, 170 + dy, 360), elL=(-190, 280, 150), wrR=(130, 170 + dy, 340), elR=(220, 280, 130))
    g['hand'] = {'L': 'palm', 'R': 'palm'}
    return g


_moves.pose = _pose


OVERLAP = (12, 13)     # N9 (Sam, chat 7): "Paedophile." and "Broadcaster." nearly overlap: both subtitles on screen


def caption_at(t):
    """The subtitle on screen at t (rule 62: on every animatic and final; the kit's style, subtitles.draw). While
    Huw's "Broadcaster." runs over the journalist's "Paedophile." both show, Huw's on the row beneath (Sam, N9)."""
    import subtitles as SUB
    a, b = (LINES[i] for i in OVERLAP)
    if b['start'] - 0.05 <= t < b['end'] + 0.45:
        return a['text'] + '\n' + b['text']
    return SUB.caption_at(LINES, t)


def view_of(t):
    return next((s[0] for s in SHOTS if s[1] <= t < s[2]), SHOTS[-1][0])


def _trap(t, a, b, c, d):
    """0 -> 1 -> 0: up from a to b, held to c, down to d."""
    if t <= a or t >= d:
        return 0.0
    if t < b:
        return (t - a) / (b - a)
    return 1.0 if t <= c else (d - t) / (d - c)


def _say(who, t):
    return any(ln['who'] == who and ln['start'] <= t <= ln['end'] for ln in LINES)


def _setup():
    if not _S:
        _S['B'], _S['H'] = C._setup()
        _S['P'] = __import__('people_before').load(FILM)
        people.install(_S['P'])
        _S['D'] = PL.load(FILM)
    return _S


def frame(view, who_at=None):
    s = _setup()
    B, P, D = s['B'], s['P'], s['D']
    img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    cam = B.Cam(1.0, 540, 960)
    for layer in ('back', 'mid'):
        f = PL.painter(D, view, layer)
        if f:
            f(img, cam, 0.0)
    v = D['views'][view]['camera']
    for who, x, d, yaw in (who_at or SHOT_VIEWS[view]):
        ppm = v['lens'] / d
        k = ppm * 0.00152
        ny = v['horizon'] + v['up'] * ppm - 928 * k
        sp = P[who]
        V.person(img, cam, 540 + x * ppm, ny, k, sp, 0.0, float(yaw), C.pose(sp, 'armchair, head level'))
    f = PL.painter(D, view, 'front')
    if f:
        f(img, cam, 0.0)
    return img.convert('RGB')


def stills(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for v in SHOT_VIEWS:
        frame(v).save(os.path.join(out_dir, f'still-{v}.jpg'), quality=88)
        print(os.path.join(out_dir, f'still-{v}.jpg'))


def _line(i):
    return LINES[i]


# ---- acting (chat 5, Sam 30 Nov: "learn from the Andy-Pat-Milburn scenes ... that is the minimum standard for
# facial acting", "and physical acting"). As Milburn: a mood per beat that changes ON the words, the listener acting
# too, big body moves, all in the moves kit (story/disgraced-moves.txt, source/acting.py) so every head move is sized
# to read at its camera's distance. Before: hand-written here, outside the kit: the nods moved the eyes 2-4 px and
# never read (chat 5 watch), and brows and lids were never set at all.
SHOT_ID = [str(i + 1) for i in range(len(SHOTS))]            # 1 two, 2 huw, 3 jour, ... 9 two (the moves file's shots)
SPAN = {SHOT_ID[i]: (s[1], s[2]) for i, s in enumerate(SHOTS)}
T = {f's{n}': ln['start'] for n, ln in enumerate(LINES, 1)}   # beats: each line's start (s8 = Huw's first "I.")
# The house face's channels: smile, corners (closed lips: both corners up + / down -), smirk (one corner up), lid4
# (upper lid, 0 open), brow_up (raised), frown (+ inner ends down: cross; - inner ends up: worried), squint, look.
MOODS = {
    'neutral': dict(),
    # the journalist: alert and professional (1-6), then tired only in the last part (Sam 29 Nov)
    'alert': dict(lid4=0.0, brow_up=0.012, corners=0.0),
    # round 4 (Sam, 30 Nov): the journalist's first line "a bit more journalistic curiosity ... asking sincerely": brows lifted,
    # their inner ends up (earnest), lids wide open, a small interested lift of the mouth corners
    'curious': dict(lid4=0.0, brow_up=0.07, frown=-0.008, corners=0.3),
    'sceptical': dict(lid4=0.18, frown=0.035, squint=0.25, corners=-0.35),             # Huw's evasion lands
    'patient': dict(lid4=0.14, brow_up=0.03, frown=0.0, corners=-0.25, squint=0.15),  # "That's not what I asked you"
    # round 2 (Sam, 30 Nov): note 9 "more slanted irritated eyebrows" on "That's not what I asked": the inner ends of the brows driven
    # well down (frown +, three times the sceptical look), the brows low, lids narrowed; note 6: Huw's "Oh, I'm sorry" apologetic and
    # concerned (inner ends up, worried; lids a little down; mouth corners down; no smirk)
    'irritated': dict(lid4=0.2, brow_up=0.0, frown=0.11, squint=0.35, corners=-0.6),
    'apologetic': dict(lid4=0.12, brow_up=0.055, frown=-0.06, corners=-0.6, squint=0.0),
    # round 3 note 2: the journalist's last look at Huw, one eyebrow cocked (the near brow high), lids heavy, mouth down
    'cocked brow': dict(lid4=0.3, brow_up=(0.09, -0.035), frown=0.0, corners=-0.8),
    'firm': dict(lid4=0.12, frown=0.055, squint=0.3, corners=-0.6),                     # the line again, harder
    'disbelief': dict(lid4=0.0, brow_up=0.05, frown=-0.015, corners=-0.7),             # "legacy ... accomplished"
    'exasperated': dict(lid4=0.2, brow_up=0.035, frown=-0.02, corners=-0.6),           # "Okay, Huw, say it with me"
    'coaxing': dict(lid4=0.05, brow_up=0.045, frown=-0.01, corners=0.25),               # each word, hopeful
    'pleading': dict(lid4=0.0, brow_up=0.055, frown=-0.025, corners=-0.4),              # "Paedophile."
    'defeated': dict(lid4=0.42, brow_up=0.03, frown=-0.025, corners=-1.0),              # the slump
    # Huw: pleasant, smug, innocent, proud; never troubled
    'composed': dict(lid4=0.16, brow_up=0.006, corners=0.35, smirk=0.25),
    'smug': dict(lid4=0.32, brow_up=0.03, corners=0.4, smirk=0.8, squint=0.2),        # "Yes, I am a broadcaster."
    'innocent': dict(lid4=0.0, brow_up=0.055, frown=-0.02, corners=0.3),               # "could you repeat that?"
    'thinking': dict(lid4=0.12, brow_up=0.03, frown=0.03, corners=-0.2, squint=0.3),   # the considering look
    'proud': dict(lid4=0.3, brow_up=0.02, corners=0.75, squint=0.35),                  # "successful and accomplished"
    'eager': dict(lid4=0.0, brow_up=0.045, corners=0.6),                               # copying each word
    'calm': dict(lid4=0.28, brow_up=0.012, corners=0.45, smirk=0.4),                   # "Broadcaster."
    'quietly proud': dict(lid4=0.34, brow_up=0.02, corners=0.8, smirk=0.5, squint=0.4),
    # N10 (Sam, chat 7): "even more smug and self-satisfied" on his last line: heavy lids, brows lifted, the widest
    # pleased corners, the cheeks pushed up (squint)
    'self-satisfied': dict(lid4=0.5, brow_up=0.045, corners=1.0, squint=0.55),
}


def word_at(n, words, k=1):
    """When line n reaches `words` (the k-th time) on the stand-in timing: the words spread over the line by their
    length, as the lips are (mouths.track); Sam's takes replace this."""
    ln = LINES[n - 1]
    heard = HEARD.get(n - 1, [])                      # Sam's take: the real moment the word is said (chat 9)
    bare = [w.strip('.,?!').lower() for w in words.split()]
    seen = 0
    for i in range(len(heard)):
        if [x[2].strip('.,?!').lower() for x in heard[i:i + len(bare)]] == bare:
            seen += 1
            if seen == k:
                return heard[i][0]
    ws = ln['text'].split()
    want = words.split()
    lens = [len(w) + 1 for w in ws]
    tot = float(sum(lens))
    seen = 0
    for i in range(len(ws)):
        if [w.strip('.,?!').lower() for w in ws[i:i + len(want)]] == [w.strip('.,?!').lower() for w in want]:
            seen += 1
            if seen == k:
                return ln['start'] + (ln['end'] - ln['start']) * sum(lens[:i]) / tot
    raise KeyError(f'line {n} has no {words!r}')


def face_sp(shot, who, t, mood, shades=None):
    """The moves kit's seam: who's build with the face for a mood, lips on their own lines, blinks; eyes on the
    other man (0.3 in the turned face's own frame: chat 4, Sam's note 2) unless the block keys them away."""
    s_ = _setup()
    w = 'j' if who == 'journalist' else 'h'
    d = dict(s_['P'][who], **MOODS[mood])
    d.setdefault('look', 0.3)
    if who == 'huw':                # Sam's note 4 (chat 7): his closed mouth one level line, no lip flap (faces.lips)
        d['rest_line'] = True
        d['smirk'] = 0.0
    shape = mouths.at(TRACK[w], t)
    d['mouth'] = 'set' if shape == 'rest' else 'v:' + shape
    d['blink'] = F.blinking(t, BLINKS[w])
    return d


def screen_s(shot, who, t):
    """views.person's scale for who in shot (the moves kit sizes head moves from it: R8 A3)."""
    v = _setup()['D']['views'][view_of(SPAN[shot][0])]['camera']
    d = next(x[2] for x in SHOT_VIEWS[view_of(SPAN[shot][0])] if x[0] == who)
    return v['lens'] / d * 0.00152


_MOVES = {}


def _acting_side():
    """Disgraced's side of the kit (chat 5): stand-in timing until Sam records; both men in the sitting kit's armchair,
    turned 65 degrees; the film places them itself (marks unused); head moves sized from each camera's distance."""
    import disgraced as M
    import sitting as SIT
    return dict(
        module=M, T=M.T, word_at=M.word_at, line_end=lambda n: M.LINES[n - 1]['end'],
        line_start=lambda n: M.LINES[n - 1]['start'], span=lambda shot: M.SPAN[shot],
        ground=lambda on, x, d: None, props={}, extras={},
        seats={'armchair': lambda: SIT.seat_for('armchair')},
        sp=M.face_sp, mark=lambda shot, who: None, people=set(), acting_list='notes/disgraced.md', hooks={},
        stands_in={}, screen_s=M.screen_s, shot_names=M.SHOT_ID)   # its SHOTS name views, not shots


import acting as _AC                 # noqa: E402  the kit holds no film: each film hands it its own side
_AC.register(FILM, _acting_side)


def shot_at(t):
    return next((SHOT_ID[i] for i, s in enumerate(SHOTS) if s[1] <= t < s[2]), SHOT_ID[-1])


def state(who, t):
    """(sp, joints) for 'j' or 'h' at t, from the moves file (the acting list in notes/disgraced.md)."""
    if not _MOVES:
        import acting as AC
        AC.register(FILM, _acting_side)
        _MOVES.update(AC=AC, desc=AC.load(FILM), film=AC.film_side(FILM))
    m = _MOVES
    shot = shot_at(t)
    key = m['AC'].block_key(shot, WHO[who], m['desc']['shots'])
    if key not in m['desc']['shots']:            # off screen in this shot: drawn by nobody
        key = next(k for k in m['desc']['shots'] if m['desc']['shots'][k]['who'] == WHO[who])
    sp, _, _, j, hy = m['AC'].person(m['desc'], m['film'], key, t)
    if hy is not None:
        j['_head_yaw'] = hy
    return sp, j


DRAWN = {}     # who -> views.person's return for the last frame drawn (movesize, rule 92)


# Sam's note 6 (chat 7): a slow zoom in through shot 1 (the opening two-shot), eased in and out, about the faces' height
ZOOM = dict(shot='1', z0=1.0, z1=1.05, cy=860)


# Sam's round 3 note 1 (30 Nov): "slow zoom in during I, am, a, broadcaster": a second, slower zoom in the closing two-shot (shot 7)
# from just before Huw's first "I." to just after "Broadcaster.", eased in and out, then held to the cut
def _zoom_spans():
    return [(ZOOM['shot'], SPAN[ZOOM['shot']][0], SPAN[ZOOM['shot']][1], ZOOM['z0'], ZOOM['z1']),
            ('7', HEARD[6][-1][0] - 0.3, HEARD[13][-1][1] + 0.3, 1.0, 1.09)]


def zoom_at(t):
    """The camera's zoom at t (1.0 outside the zooming shots): eased from z0 to z1 over the span, held after it in its shot."""
    for shot, a, b, z0, z1 in _zoom_spans():
        if shot_at(t) == shot and t >= a:
            u = max(0.0, min(1.0, (t - a) / (b - a)))
            return z0 + (z1 - z0) * (3 * u * u - 2 * u * u * u)
    return 1.0


def frame_at(t):
    s_ = _setup()
    B, D = s_['B'], s_['D']
    view = view_of(t)
    img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    z = zoom_at(t)
    cam = B.Cam(z, 540, ZOOM['cy'] + (960 - ZOOM['cy']) / z)     # the faces' height held still as it zooms
    for layer in ('back', 'mid'):
        f = PL.painter(D, view, layer)
        if f:
            f(img, cam, t)
    v = D['views'][view]['camera']
    for who, x, d, yaw in SHOT_VIEWS[view]:
        w = 'j' if who == 'journalist' else 'h'
        sp, j = state(w, t)
        ppm = v['lens'] / d
        k = ppm * 0.00152
        ny = v['horizon'] + v['up'] * ppm - 928 * k
        j2 = V.person(img, cam, 540 + x * ppm, ny, k, sp, t, float(yaw), j, head_yaw=j.pop('_head_yaw', None))
        DRAWN[who] = j2                         # movesize measures each head move on screen from this
        _eyeline(w, t, view, 540 + x * ppm, ny, j2)
    f = PL.painter(D, view, 'front')
    if f:
        f(img, cam, t)
    return img.convert('RGB')


# rule 43: who each one looks at, and where that is from each camera (views' yaw: + screen right). Two-shot: the
# other chair straight across (90); a single: the other one just off the frame's edge beside the lens, as the
# chairs are turned (65). The considering look on line 6 is away on purpose (acting list).
AIM = {('two', 'j'): 90.0, ('two', 'h'): -90.0, ('jour', 'j'): 65.0, ('huw', 'h'): -65.0}
LOOK_AWAY = [('huw', LINES[5]['start'] + .5, LINES[5]['start'] + 2.3, 'acting list line 6: eyes drift up as if '
              'thinking, then settle on him')]


def _eyeline(w, t, view, x, y, j2):
    import filmkit
    if (view, w) not in AIM:
        return
    other = 'huw' if w == 'j' else 'journalist'
    aim = AIM[(view, w)]
    filmkit.eyeline(WHO[w], t, (x, y), (math.copysign(1, aim), 0.0), (x + 1000 * math.copysign(1, aim), y),
                    aim=aim, drawn=j2 if isinstance(j2, dict) else None, at=other)


# ONE ROOM (Sam 29 Nov: "the bookcase isn't lined up with how we see the bookcase when we see Huw close up"): each
# single sees the wall straight behind its person where the two-shot's line of sight through them lands (Huw at
# 0.75 m across, 3.5 m out, the wall at 5.2: 0.75 x 5.2 / 3.5 = 1.11), so single x = room x - ROOM_SHIFT[view].
ROOM_SHIFT = {'huw': 0.75 * 5.2 / 3.5, 'jour': -0.75 * 5.2 / 3.5}    # read by seenchecks.rooms (pre-flight)
# rule 75: what the opening words (Sam's Hook Text) and the subtitles must never cover: each face, per camera,
# measured from the drawn frames (chat 4) with a margin
FACES = {('two', 'journalist'): (150, 720, 390, 940), ('two', 'huw'): (690, 720, 940, 940),   # chat 7: closer chairs, the zoom
         ('huw', 'huw'): (370, 610, 770, 1020), ('jour', 'journalist'): (330, 610, 730, 1020)}
KEEP_CLEAR = [(f'{who} face', (lambda t, who=who: next((b for (v, w), b in FACES.items()
                                                        if w == who and v == view_of(t)), None)))
              for who in ('journalist', 'huw')]
SEAT_POSE = 'armchair, head level'     # both seated in it (seenchecks.armrests: hands on the arms, not off the end)


if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        stills(sys.argv[2])
    elif sys.argv[1:2] == ['frame']:
        frame_at(float(sys.argv[3])).save(sys.argv[2], quality=90)
    else:
        raise SystemExit(__doc__)


def picture(t):
    """the critique tool asks a film for its frame by this name"""
    return frame_at(t)


def voice_track(out):
    """Sam's takes on the film's clock as one track DUR long, each cleaned by the SHARED cleaner takes.clean (hum and hiss out, cut
    to the speech, session tone matched, levelled, faded: the way every film's voices are made). Round 5 (Sam, 30 Nov: "a sort of audio
    hush around many of the lines"): chat 9's own mix levelled the raw files with loudnorm, which lifted each quiet one-word take's room
    noise by the same 12 dB as the word, and never called the shared cleaner."""
    import subprocess
    import numpy as np
    import takes as TK
    voices, cut = TK.clean('disgraced-', {i + 1: [TAKES[i]] for i in range(len(LINES))})
    mix = np.zeros(int(DUR * TK.SR) + TK.SR)
    for i, ln in enumerate(LINES):
        y = voices[i + 1]
        at = ln['start'] + (cut[(i + 1, TAKES[i])] - ln['take_from'])     # the file's second take_from lands at the line's start
        k = max(0, int(round(at * TK.SR)))
        mix[k:k + len(y)] += y[:max(0, len(mix) - k)]
    mix = mix[:int(DUR * TK.SR)] * min(1.0, 0.89 / max(1e-6, float(np.abs(mix).max())))
    raw = out + '.f32'
    mix.astype(np.float32).tofile(raw)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(TK.SR), '-ac', '1', '-i', raw, '-c:a', 'aac',
                    '-b:a', '160k', out], check=True)
    os.remove(raw)
    return out


HOOK = ('Huw Edwards GRILLED', {'y': 560, 'x': 540, 'tilt': -7, 'until': 3.3})   # Sam's Hook Text (30 Nov, his words and capitals); above the heads
