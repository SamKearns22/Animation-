#!/usr/bin/env python3
"""MAP  blocks_people: the FRONT DOOR to the flat people (body kit stage 7; Sam, 23 Dec). A film's people file (story/FILM-people.txt, the lines people.py reads) becomes the kit's flat 2D
people, and one call draws anyone into a film's picture. Nothing else to set: film_plan.py uses it.

  cast(film, text=None) ........ reads the people file and puts everybody in the kit's cast. {who: CAST entry}; everybody is then known to every blocks_* tool by their name in the file
  entry(d) ..................... one person: (CAST entry, [what their lines ask for that these people cannot do yet])
  missing(film) ................ those lists in plain words, a line each: say them to Sam before building; film_plan's checks stop on them. A new garment: a blocks_body.WEAR row and its
                                 DESIGN in blocks_wear (blocks_flat's MAP says how); a new head: references/faces/NAME/trace.py
  tall(who) .................... crown to soles, metres (a person comes out the height their file says)
  Actor(who, ...) .............. one person through a film: stood or sat, breathing, blinking, looking, talking. at(t, arms=, reach=, look=, face=, turn=) -> the frame; ex= from lips(t)
  words(ln) .................... the words of a line with their times: heard in Sam's take, or spread over the line when there is none yet
  draw(img, cam, who, f, x, floor, m, view) ... a frame laid into a film's picture (body.Cam): x and floor in the film's dots, m metres a dot. Returns the drawing's joints (G)
  boxes ........................ where each person drawn last came out (dots of the picture)
  sheet ........................ python3 source/blocks_people.py sheet FILM OUT.jpg     everyone, front, side and back, at their true heights
                                 python3 source/blocks_people.py missing FILM           what the file asks for that cannot be drawn yet

Heads: 'head: house NAME' takes the traced head in references/faces/NAME (trace.py). A real person without one is NOT faked: a stand-in is drawn and missing() says so. Everybody else is invented
from their lines (blocks_folk). Any move of the kit works on them: blocks_acts, blocks_bouts, blocks_dance, blocks_poses, blocks_seats, blocks_crowd (each file's MAP).
"""
import math
import os
import re
import sys

import cv2
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
import blocks_body as B                 # noqa: E402
import blocks_flat as FL                # noqa: E402
import houseline                         # noqa: E402
import rustic                            # noqa: E402
import blocks_folk as FO                # noqa: E402
import blocks_poses as PO               # noqa: E402
import blocks_shapes as SH              # noqa: E402
import people as PF                     # noqa: E402  the people file's own reader

dk = lambda c, a: tuple(int(np.clip(v * a, 0, 255)) for v in c)
lum = lambda c: .3 * c[0] + .59 * c[1] + .11 * c[2]

# ------------------------------------------------------------------------------------------------ a person from their lines
CUTS = dict(crop='crop', bald='bald', side='parted', bob='bob', long='long', curly='curls', bun='bun', pony='tied', none='bald', curls='curls', knot='topbun', short='crop', shag='long', slick='quiff', taper='crop', fringe='crop',
            receding='crop', back='quiff', swept='quiff')
WOMENS = ('bun', 'topbun', 'tied')                 # the kit's bun and ponytail are cut for the woman's head
BUILDS = dict(man='average', woman='hourglass', male='average', female='hourglass', broad='stocky', curvy='hourglass', plump='full', muscular='jacked')
KIT_EXTRAS = ('skirt', 'open shirt')     # the extras these people have


def _traced(name):
    """The traced head for a name in references/faces ('hemsworth_gentle' is hemsworth's gentler pick), or None."""
    for n in (name, name.split('_')[0]):
        if os.path.exists(os.path.join(ROOT, 'references', 'faces', n, 'trace.py')):
            return n
    return None


def _shape_word(m):
    """The nearest face shape and nose to the pushes of a 'face:' line."""
    g = lambda *k: sum(float(m.get(q, 0.)) for q in k)
    S = dict(square=g('jaw_wide'), round=g('face_wide'), narrow=-g('face_wide'), pointed=-g('jaw_wide'), long=g('chin_long', 'face_long'))
    s = max(S, key=S.get)
    N = dict(big=g('nose_long'), broad=g('nose_wide'), small=-g('nose_long', 'nose_wide'))
    n = max(N, key=N.get)
    return s if S[s] > .02 else 'plain', n if N[n] > .02 else 'plain'


def _near(c, table):
    return min(range(len(table)), key=lambda i: sum((a - b) ** 2 for a, b in zip(c, table[i])))


def _head(d, sex, age, no):
    """(the name of the head, its own colours)"""
    skin = tuple(d.get('skin', (240, 202, 176)))
    hair = tuple(d.get('hair_c', (92, 64, 46)))
    st = d.get('hair_style', 'side' if sex == 'm' else 'bob')
    cut = CUTS.get(st, 'parted')
    if st == 'receding':
        no.append('receding hair (a crop is drawn)')
    if d.get('hair_streak') or d.get('hair_big'):
        no.append('streaks or a big mass of hair')
    if d.get('house') and _traced(d['house']['name']):
        n = _traced(d['house']['name'])
        return n, {}                                                    # a real person's own traced head: their colours are the tracing's
    if d.get('house') or d.get('measured') or d.get('head_part'):
        no.append(f"{d.get('name', d['who']).split(',')[0].split('(')[0].strip()}'s own head: not traced yet (references/faces/NAME/trace.py), so a stand-in's face is drawn")
    sk = _near(skin, [q['skin'] for q in FO.SKINS])
    col = list(FO.HAIRS)[_near(hair, list(FO.HAIRS.values()))]
    shape, nose = _shape_word(d.get('face_m') or {})
    kid = f"{'boy' if sex == 'm' else 'girl'}-{SH.shape('', sex, age)['kid']}" if age and age < 18 else None      # a child: grown from our grown-ups at the age of their body, so every haircut works (blocks_young)
    base = kid or ('man' if sex == 'm' else 'woman')
    if sex == 'm' and cut in WOMENS:
        no.append(f'the haircut "{st}" on a {"boy" if kid else "man"} (the kit\'s own is drawn)')
        cut = 'parted'
    elif kid and st == 'fringe':
        cut = 'fringe' if sex == 'm' else 'bobfringe'
    elif kid and not d.get('hair_style'):                                # nothing was said about their hair: a child's own cut for that age
        cut = FO.KIDCUT[kid.split('-')[0]][int(kid.split('-')[1])]
    beard = None                                                         # (Sam's Y to every kind, 25 Dec)
    if d.get('beard') is not None or d.get('full_beard'):
        beard = dict(moustache='tache', droopy='droopy', goatee='goatee', santa='long', long='long').get(d.get('beard_style'), 'stubble' if d.get('beard_thin') else 'full')
    elif d.get('pencil') is not None:
        beard = 'pencil'
    elif d.get('stub'):
        beard = 'stubble'
    for k, w in (('freckles', 'freckles'), ('piercings', 'piercings')):
        if d.get(k):
            no.append(w)
    gl = None if d.get('glasses') is None else 'square' if d.get('glasses_thick') or lum(d['glasses']) < 70 else 'round'
    name = FO.head(base, cut, shape, nose, gl, beard, sk, col, old=0 if age else int((d.get('face_m') or {}).get('aged', 0)))
    k = tuple(a / max(b, 1) for a, b in zip(skin, FO.SKINS[sk]['skin']))
    shade = tuple(int(np.clip(a * b, 0, 255)) for a, b in zip(FO.SKINS[sk]['shade'], k))
    strand = dk(hair, .66) if sum(hair) > 200 else tuple(min(255, int(v * 1.75 + 14)) for v in hair)
    tint = dict(skin=skin, ear=skin, shade=shade, line=dk(shade, .72), hair=hair, hair_in=dk(hair, .7), strand=strand, brow=tuple(d['brows']) if d.get('brows') else dk(hair, .8))
    if d.get('eyes'):
        tint['iris'] = tuple(d['eyes'])
    if d.get('lips'):
        tint['lip'] = tuple(d['lips'])
    if beard:
        b = d.get('beard') or d.get('pencil') or d.get('stub_c') or (d.get('full_beard') or {}).get('chin') or hair
        tint['beard'] = tuple(b)
    return name, tint


def entry(d):
    """One person of a people file (people.parse's dict) as the kit's CAST entry, and what of their lines cannot be drawn yet."""
    no = []
    age = d.get('child', {}).get('child_age')
    word = d.get('figure') or 'average'
    st = d.get('hair_style')
    sex = {'woman': 'f', 'man': 'm'}.get(d.get('sex')) or ('f' if st in PF.WOMEN or d.get('outfit') in ('dress', 'blouse') or str(word).startswith('f') or d.get('lashes') else 'm')
    word = _build(word, sex)
    face, tint = _head(d, sex, age, no)
    if os.path.exists(os.path.join(HERE, f'blocks_{face}.py')):          # a real person whose own clothes are drawn in a file of their own (blocks_hegseth): it puts them in SEVEN
        __import__(f'blocks_{face}')
    own = next((s for n, s in {**B.SEVEN}.items() if s['face'] == face), None)
    if own is not None:                                                 # somebody the kit already has, their own body (The Patriot, Farage ...)
        s = dict(style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32), **own)
        if d.get('masked') is False:
            s['masked'] = False
    else:
        s = dict(SH.shape(word, sex, age), face=face, short=.62, seam=.13)
        if tint:
            s['tint'] = tint
        s['skin'] = tint.get('skin', B.SK)
    if own is None or d.get('outfit'):
        s = _dressed(s, d, sex, age, no)
    elif d.get('flat'):                                                 # somebody in his own clothes with something put on over them (The Patriot under an oxygen mask)
        import blocks_uniforms as UN
        s = UN.dress_as(s, d['flat'])
    s['who'] = d.get('who')
    if d.get('height') or own is None:
        want = d.get('height') or (None if age else 1.66 if sex == 'f' else 1.77)
        for _ in range(3) if want else ():
            s['size'] = s['size'] * want / tall(s)
    return s, no


def _build(word, sex):
    T = SH.WOMEN if sex == 'f' else SH.MEN
    w = str(word)
    w = w.split(' ')[-1].split('-')[-1].split('_')[-1]
    w = BUILDS.get(w, w)
    return w if w in T else 'heavy' if w in ('full', 'pear') else 'average' if sex == 'm' else 'hourglass'


def _dressed(s, d, sex, age, no):
    top, legs, shoe = tuple(d.get('jacket', (74, 88, 112))), tuple(d.get('trousers', PF.DEFAULTS['trousers'])), tuple(d.get('shoe', PF.DEFAULTS['shoe']))
    kind, ex = d.get('outfit', 'jumper'), list(d.get('extras', ()))
    s.update(top=top, legs=legs, shoe=shoe)
    if kind == 'suit':
        s.pop('short', None), s.pop('seam', None)
        s.update(wear='two_piece', shirt=tuple(d.get('shirt', PF.DEFAULTS['shirt'])), tie=tuple(d['tie']) if d.get('tie') and d.get('collar') != 'open' else None)
        if d.get('unbuttoned') and not d.get('flat'):
            import blocks_open
            s = blocks_open.wear(s)
    elif kind == 'dress':
        import blocks_skirts as SK
        s['wear'] = 'plain_tee'
        s = SK.dress(s, tuple(d.get('dress') or top), long=.56)
        if d.get('sleeve') and not d.get('short_sleeve'):
            no.append('long sleeves on a dress (short ones are drawn)') if 'sleeves' in ' '.join(d.get('_lines', ())) else None
    else:
        s['wear'] = 'plain_tee' if d.get('short_sleeve') else 'plain_jumper'
        if not d.get('short_sleeve'):
            s.pop('short', None), s.pop('seam', None)
    if d.get('flat'):
        if d['flat'].split()[0] in ('gown', 'swirl'):
            import blocks_chamber as CH
            s = CH.dress_as(s, d['flat'])
        elif d['flat'].startswith('hutt gown'):                         # Auld Lang Syne: the five women chained to Andrew the Hutt
            s = __import__('blocks_auld_hutt').dress_as(s, d['flat'])
        else:                                                           # working clothes (blocks_uniforms: The Patriots 2, 24 Dec); one nobody has drawn yet is said, never a crash
            try:
                import blocks_uniforms as UN
                s = UN.dress_as(s, d['flat'])
                if d.get('unbuttoned'):                                 # (a pocket square and a pin stay on it)
                    import blocks_open
                    s = blocks_open.wear(s)
            except (ImportError, ValueError):
                no.append(f"{d['flat']!r}: a uniform nobody has drawn yet (plain clothes are drawn)")
    if 'skirt' in ex:
        import blocks_skirts as SK
        s = SK.skirted(s, legs, long=.52)
    if d.get('leg_cover') or d.get('shorts_print'):
        no.append('shorts (trousers are drawn)')
    for e in ex:
        if e not in KIT_EXTRAS:
            no.append(f'{e}: not in the flat people\'s wardrobe yet, so plain clothes are drawn')
    for k, w in (('hoops', 'earrings'), ('bangles', 'bangles')):
        if d.get(k):
            no.append(w)
    return s


# ------------------------------------------------------------------------------------------------ a whole film's people
NO = {}


def path(film):
    return os.path.join(ROOT, 'story', film + '-people.txt')


def cast(film, text=None):
    """Everybody of the film's people file, put in the kit's cast under their own names. A crowd's lines ('crowd: ...') are not people: blocks_crowd draws those."""
    if text is None:
        if not os.path.exists(path(film)):
            raise FileNotFoundError(f'{os.path.relpath(path(film), ROOT)}: write the film\'s people there first (story/satire-template-people.txt is one to copy; the lines are in source/people.py)')
        text = open(path(film), encoding='utf-8').read()
    out, NO[film], SAME[film] = {}, {}, []
    for w, d in PF.parse(text).items():
        if d.get('crowd') is not None:
            continue
        as_before(film, w, d)
        s, no = entry(d)
        B.CAST[w] = out[w] = s
        if no:
            NO[film][w] = no
    return out


SAME = {}                                # film: [what as_before() took from an earlier film, a line each]


def as_before(film, w, d):
    """Somebody we have already drawn starts from the last time (rule 28; Sam on Trump, Huang-derful note 39, on the birthday dancers and on The Patriot): a known name gets their own traced head, and height, build and
    clothes come from their last film wherever this film's lines say nothing. A name that reads like a real person's and has no head is said."""
    title = re.sub(r'[^a-z ]', ' ', str(d.get('name') or '').split('(')[0].lower())
    heads = os.path.join(ROOT, 'references', 'faces')
    if not d.get('house') and not d.get('child') and 'invented' not in str(d.get('name')):
        for n in sorted(os.listdir(heads), key=len, reverse=True):          # one with photos and no tracing yet is said by missing(), as for `head: house NAME`
            if not n.startswith('invented') and '_' not in n and all(q in title.split() or q == w.lower() for q in n.split('-') if q not in ('not', 'v2')):
                d['house'] = dict(name=n)
                if _traced(n):
                    SAME[film].append(f'{w} has {n}\'s own traced head (no head was written)')
                break
        else:
            if re.match(r'[A-Z][a-z]+ [A-Z][a-z]+', str(d.get('name') or '')):
                SAME[film].append(f'{w} ({d["name"].split("(")[0].strip()}) is drawn as somebody invented: a real person needs photos and a traced head first')
    if not d.get('house'):
        return
    n = d['house']['name'].split('_')[0]
    want = [k for k in ('height', 'figure', 'outfit') if not d.get(k) and not (k == 'outfit' and os.path.exists(os.path.join(HERE, f'blocks_{n}.py')))]      # clothes drawn in a file of their own are never swapped for an older film's
    if not want:
        return
    import subprocess
    old = []
    for f in sorted(os.listdir(os.path.join(ROOT, 'story'))):
        if f.endswith('-people.txt') and f != film + '-people.txt' and not f.startswith('facetool'):
            t = open(os.path.join(ROOT, 'story', f), encoding='utf-8').read()
            if re.search(rf'house {re.escape(n)}\b', t):
                old.append((int(subprocess.run(['git', '-C', ROOT, 'log', '-1', '--format=%ct', '--', 'story/' + f], capture_output=True, text=True).stdout or 0), f, t))
    for _, f, t in sorted(old, reverse=True):
        e = next((e for e in PF.parse(t).values() if (e.get('house') or {}).get('name', '').split('_')[0] == n), None)
        got = [k for k in want if e and e.get(k)]
        if not got:
            continue
        if 'outfit' in got:
            d.update({k: v for k, v in e.items() if k in ('outfit', 'jacket', 'shirt', 'tie', 'collar', 'trousers', 'shoe', 'dress', 'extras', 'short_sleeve', 'flat', 'unbuttoned') and k not in d})
        d.update({k: e[k] for k in got if not d.get(k)})
        SAME[film].append(f'{w}\'s {" and ".join(dict(height="height", figure="build", outfit="clothes")[k] for k in got)}: as in {f[:-11]} (nothing was written)')
        return


def missing(film):
    if film not in NO:
        cast(film)
    return [f'{w}: cannot draw {q}' for w, no in NO[film].items() for q in no]


def tall(who):
    """Crown (hair and all) to soles."""
    g = FL.track(who, [PO.stand(who)], view='front')[0]
    return float(PO.spots(g)['crown'][1])


# ------------------------------------------------------------------------------------------------ somebody through a film
def words(ln):
    """[(start, end, word)] in film seconds. ln: a line of the film (text, start, end, audio; _stretches once timed)."""
    if ln.get('_heard') is None and ln.get('_said'):                    # a take whose pauses were closed (film_plan.closed): its words' times came with it
        ln['_heard'] = [(a + ln['start'], b + ln['start'], w) for a, b, w in ln['_said']]
    if ln.get('_heard') is None:
        f = os.path.join(HERE, 'audio', str(ln.get('audio')) + '.m4a')
        if ln.get('audio') and ln.get('_voice') is not None and os.path.exists(f):
            import words as W
            ln['_heard'] = [(a + ln['start'], b + ln['start'], w) for a, b, w in W.times(f)]
        else:                                                           # no take yet: the words share the line's talking time by their length
            T = ln.get('_stretches') or [(0., ln['end'] - ln['start'])]
            ws = ln['text'].split()
            n = np.cumsum([0.] + [len(w) + 1. for w in ws])
            dur = np.cumsum([0.] + [b - a for a, b in T])
            at = lambda u: float(np.interp(u, dur, [T[0][0]] + [b for _, b in T]))
            ln['_heard'] = [(ln['start'] + at(n[i] / n[-1] * dur[-1]), ln['start'] + at(n[i + 1] / n[-1] * dur[-1]) - .01, w) for i, w in enumerate(ws)]
    return ln['_heard']


class Actor:
    """One person through a film. lines: the film's lines they say (words() times them); seat: a seat's height in metres to have them sat, None: stood. Everything said to at() is what a shot changes."""

    def __init__(self, who, lines=(), seed=1, seat=None, rate=None, dur=60.):
        import blocks_speech as BS
        self.who, self.seed, self.seat = who, seed, seat
        self.f0 = PO.stand(who) if seat is None else PO.sit(who, h=seat)
        self.L = [BS.Lips(words(q), (q['_voice'], rate, q['start']) if q.get('_voice') is not None and rate else None, bool(q.get('sung'))) for q in lines]
        self.beats = [BS.Beats(words(q), (q['_voice'], rate, q['start']) if q.get('_voice') is not None and rate else None, seed + i, q['text']) for i, q in enumerate(lines)]
        r, t, self.blinks = np.random.default_rng(seed + 40), float(np.random.default_rng(seed).uniform(.4, 2.2)), []
        while t < dur:
            self.blinks.append(t)
            t += float(r.uniform(2.2, 4.6))
        for q in self.beats:                                            # who acts his words blinks where a phrase ends, never on the word that matters
            self.blinks = sorted([t for t in self.blinks if not q.span[0] - .3 < t < q.span[1] + .3] + q.blinks)

    def acted(self, mood, t):
        """The feeling at t with what the face does on the stressed words laid on it (blocks_speech.Beats); as it was when he is silent."""
        q = self.beat(t)
        return q.face(mood, t) if q else mood

    def beat(self, t):
        return next((q for q in self.beats if q.span[0] - .3 < t < q.span[1] + .5), None)

    def lips(self, t):
        """(the mouth's values, how much they are talking 0 to 1)"""
        for L in self.L:
            if L.span[0] - .4 < t < L.span[1] + .5:
                return L.at(t)
        return {}, 0.

    elbows = {}                                               # {'R': how far out to the side that reaching arm's elbow points, 0 straight down}; not named: the usual, well out
    along = {}                                                           # side -> the picture's turn: a forearm laid along a desk (lie_along)

    def at(self, t, arms=None, reach=None, look=0., face=None, turn=0., nod=0., view='front', lean=0.):
        """The frame at t. arms: hands by name, as blocks_poses ('folded', {'R': 'chin'}); reach: {'R': (x, y, z, how far it has come 0 to 1)} a hand put at a place, metres from between the feet (x to
        the right of the picture, y up, z towards us); look: -1 to 1, where the eyes go; face: the feeling (blocks_body.FACE words); turn: the head round to the side, degrees (25 at most: further is another drawing)."""
        import filmkit
        f = dict(self.f0, R=np.array(self.f0['R']), root=np.array(self.f0['root'], float), face=dict(B.FACE), ex={})
        a, talk = filmkit.shifts(t, seed=self.seed, amount=1.), self.lips(t)          # held poses with small quick shifts, never a loop
        b = math.sin(2 * math.pi * t / 4. + self.seed)
        for m, tilt, bow in (('chest', .7, .35 * b), ('neck', 1.3, .2 * b), ('head', 2.0, nod + (self.beat(t).dip(t) if self.beat(t) else 0.))):
            f['R'][B.B[m]] = B.Rz(-a * tilt) @ (B.Ry(float(np.clip(turn, -25, 25))) if m == 'head' else np.eye(3)) @ B.Rx(bow) @ f['R'][B.B[m]]
        if lean:                                                            # the back goes forward from the hips, the shoulders with it; the head stays up
            for m, w in (('abdomen', .5), ('chest', 1.), ('neck', .7), ('head', .2), *((n + sd, 1.) for sd in 'LR' for n in ('clav', 'uarm', 'farm', 'hand'))):
                if m in B.B:
                    f['R'][B.B[m]] = B.Rx(lean * w) @ f['R'][B.B[m]]
        near = min((t - q for q in self.blinks if t >= q), default=9.)
        f['face'].update(face or {}, lookx=float(np.clip(look, -1, 1)))
        if near < .13:
            f['face']['open'] = .04
        f['ex'] = {k: v for k, v in talk[0].items() if abs(v) > .02}
        if (B.CAST.get(self.who) or {}).get('clock'):                    # somebody with something on them that moves by itself (the ghost's fire, blocks_epstein) carries the film's time
            f['t'] = round(float(t), 3)
        if arms:
            f['arms'] = arms
        elif self.seat is None:
            f.pop('arms', None)
        for sd, to in (reach or {}).items():
            to, w = np.asarray(to[:3], float) + [f['root'][0], 0, 0], float(to[3]) if len(to) > 3 else 1.
            if w <= 0:
                continue
            J = B.joints(self.who, f)
            hangs = float(np.clip((J['sh' + sd][1] - to[1] - .03) / .07, 0, 1))      # a hand resting lower than the shoulder: the elbow hangs under it, by his side. It was flung "well out" for every hand on a desk, a pose "no human ever uses" (Sam, 28 Dec; guides/figure-rig.md had the rule, this line did not)
            if hangs > 0 and view == 'front' and self.seat is None and sd not in self.elbows:      # standing at a desk or a lectern: seen from the front how far ahead the hand lies cannot be told, so the arm goes out to it nearly straight, as people lean on one; folded up it was that pose again, or the hand hung in the air
                s_, L_ = J['sh' + sd], .955 * (np.linalg.norm(J['el' + sd] - J['sh' + sd]) + np.linalg.norm(J['wr' + sd] - J['el' + sd]))
                flat = math.hypot(to[0] - s_[0], to[1] - s_[1])
                to[2] = to[2] * (1 - hangs) + (s_[2] + math.sqrt(max(0., L_ * L_ - flat * flat))) * hangs
            pole = np.array([B.SG[sd] * (1 - .80 * hangs), -.6 - .4 * hangs, -.2 - .30 * hangs]) if sd not in self.elbows else np.array([B.SG[sd] * self.elbows[sd], -1., -.1])
            if sd in self.along:
                to, el = lie_along(J, sd, to, self.along[sd])
                pole = B.unit(pole) * (1 - w) + B.unit(el - (J['sh' + sd] + to) / 2) * w
            B.reach(f, self.who, 'arm' + sd, J['wr' + sd] * (1 - w) + to * w, pole=pole)
            f['R'][B.B['hand' + sd]] = f['R'][B.B['farm' + sd]].copy()
            if f.get('arms') and sd in f['arms']:                       # sat, his hands lie in his lap by name: the one that reaches does not
                f['arms'] = {q: v for q, v in f['arms'].items() if q != sd}
        return PO.turn(f, view) if view != 'front' else f


def lie_along(J, sd, to, R):
    """(wrist, elbow) of an arm laid on a desk by somebody sat at it, facing us: the elbow on the desk beside him, as high and as far ahead as the hand, so that the whole forearm lies along the edge and its real length shows.
    The elbow hung by his side, behind the desk's edge, and the forearm came out at us: 17 of its 28 cm showed, a stump (Sam, 2 Jan: "Does that look proportional to you?"). How far ahead the hand lies cannot be told from the front, so
    that is what gives. R: turns the picture's axes into his own (he may be sat a little turned)."""
    sh, wr = R.T @ J['sh' + sd], R.T @ to
    up, fore = np.linalg.norm(J['el' + sd] - J['sh' + sd]), np.linalg.norm(J['wr' + sd] - J['el' + sd])
    room = up * up - (sh[1] - wr[1]) ** 2                                 # what the upper arm has left, sideways and ahead, once it has come down to the desk
    far = math.sqrt(max(0., room))
    x = float(np.clip(wr[0] + B.SG[sd] * fore, sh[0] - far, sh[0] + far))
    el = np.array([x, wr[1], sh[2] + math.sqrt(max(0., room - (x - sh[0]) ** 2))])
    wr = np.array([wr[0], wr[1], el[2] + math.sqrt(max(0., fore * fore - (wr[0] - x) ** 2))])
    return R @ wr, R @ el


def restless(t, no):
    """-1 to 1: which foot somebody restless has his weight on at t: held a while, then over in a moment, each person (no) at a pace and an amount of their own; never a loop."""
    r = np.random.default_rng(100 + 17 * no)
    at, was, sg = -float(r.uniform(0, 1.6)), 0., 1. if no % 2 else -1.
    slow = 1. + .22 * (no % 4)
    now = sg * float(r.uniform(.6, 1.))
    while True:
        nxt = at + float(r.uniform(.8, 2.1)) * slow
        if t < nxt:
            u = float(np.clip((t - at) / .42, 0, 1))
            return was + (now - was) * u * u * (3 - 2 * u)
        sg = -sg if r.random() < .8 else sg
        at, was, now = nxt, now, sg * float(r.uniform(.5, 1.))


def shift_weight(f, who, x):
    """His hips x metres over to one side, the shoulders a little less, both feet where they stand."""
    J = B.joints(who, f)
    f['R'], f['root'] = np.array(f['R']), np.asarray(f['root'], float) + [x, -abs(x) * .10, 0]
    for m, k in (('abdomen', 1.), ('chest', 1.), ('neck', .5), ('head', .2)):
        if m in B.B:
            f['R'][B.B[m]] = B.Rz(x * 38. * k) @ f['R'][B.B[m]]
    for sd in 'LR':
        B.reach(f, who, 'leg' + sd, J['an' + sd])


def sigh(f, t):
    """A sigh t seconds in: the shoulders up with the breath (.6 s), down as it goes out, lower than they were, and there they stay; the head sinks with them."""
    v = float(np.interp(t, [0, .25, .6, .8, 1.5, 2.2], [0, .5, 1, .95, -.75, -.6]))
    f['shrug'] = {sd: .030 * v if v > 0 else .036 * v for sd in 'LR'}
    f['R'] = np.array(f['R'])
    f['R'][B.B['head']] = B.Rx(-3. * v if v > 0 else -9. * v) @ f['R'][B.B['head']]


def shrug(f, who, t, much=1., keep=()):
    """A shrug t seconds in: the shoulders up in three drawings, held, dropped; the head goes over to one side and back. keep: the hands that lie on something and stay there."""
    v = float(np.interp(t, [0, .10, .22, .46, .62, .80], [0, .55, 1, 1, .25, 0])) * much
    J = B.joints(who, f)
    f['shrug'] = {sd: float((f.get('shrug') or {}).get(sd, 0.)) + .052 * v for sd in 'LR'}
    f['tilt'] = float(f.get('tilt') or 0.) + 7. * v
    if keep:
        f['R'] = np.array(f['R'])
        for sd in keep:
            B.reach(f, who, 'arm' + sd, J['wr' + sd], pole=J['el' + sd] - (J['sh' + sd] + J['wr' + sd]) / 2)      # the elbow where it was: pointed anywhere else it flew out to the side


def laugh(f, t, left, who=0, much=1., dots=999., body=None):
    """Laughing, t seconds in, `left` seconds still to go: the shoulders jump three times to a breath, four drawings to a jump, the head goes back and dips with them. who: a number, so that no two shake in step.
    dots: how many dots of a 1080-wide page a metre of him is: the further off he is the bigger he laughs (1 Jan: in a whole village seen at once nobody saw it: 15 dots of shoulder, 5 of body), up to shoulders by the ears, rocking back and dipping forward."""
    seated = body is None
    feet = {} if seated else {sd: B.joints(body, f)['an' + sd].copy() for sd in 'LR'}
    on = min(1., t / .25, left / .3) * much
    beat = t * 12 + who * 1.7
    burst = 1. if beat % 17 < 13 else .25
    v = (.5 - .5 * math.cos(2 * math.pi * beat / 4.)) * burst * on
    far = float(np.clip((700. - dots) / 230., 0., 1.))               # 700 dots a metre and nearer (two thirds of the page tall or more): as it always was; 470 and less, a whole person seen: the full belly laugh
    f['shrug'] = {sd: (.030 + .030 * far) * v for sd in 'LR'}
    f['root'] = np.asarray(f['root'], float) + [0, -(.010 + .034 * far) * v, 0]
    f['R'] = np.array(f['R'])
    f['R'][B.B['head']] = B.Rx(-5. * on + 5. * v) @ f['R'][B.B['head']]
    if far:
        slow = math.sin(2 * math.pi * (t / 1.1 + who * .37))         # and he rocks: from side to side and back, a little over a second each, no two together
        for m, a in (('abdomen', .5), ('chest', .8), ('head', .9)):
            f['R'][B.B[m]] = B.Rz(far * on * 6. * a * slow) @ B.Rx(far * (-9. * on + 14. * v) * a) @ f['R'][B.B[m]]
        for sd in 'LR':                                              # both feet where they stand, the knees give
            if seated is False:
                B.reach(f, body, 'leg' + sd, feet[sd])


# ------------------------------------------------------------------------------------------------ into a film's picture
boxes = {}


FINE = [None]                  # dots drawn for each dot of the page, each way; None: 3 (2 at full size). A review copy is half the page's size already (film_engine)


def draw(img, cam, who, f, x, floor, m, view='front', first=None, shadow=True, depth=None, only=None, shade=None, room=None, twice=False):
    """Someone in frame f (or a drawing G already laid flat) on the film's picture. x, floor: where between their feet is, in the film's dots; m: metres a dot (at zoom 1); cam: body.Cam.
    shade(rgb) -> rgb: the light where they stand (a drive gone dark). first(S, G): something drawn behind them. The picture may be clear (RGBA): only the dots they cover change.
    depth: metres from the lens to their middle (or draw them inside cover.person(img, who, depth), or stand them on a set camera's floor point). With it the clipping checks see every
    part of them by themselves, and inside cover.nearest(img) whatever is nearer shows, dot by dot (flatsolid.py)."""
    import body
    import cover
    # only: just these parts ('armL'), for a hand that lies on a thing drawn after him
    G = f if 'hipL' in f else FL.track(who, [f], view=view)[0]
    SS = img.size[0] / body.W
    X, Y = cam.P(x, floor)
    ppm = cam.S(1.) / m                                                 # dots of this picture to a metre
    ss = FINE[0] or (3 if SS <= 1 else 2)
    P = np.array([v for a, v in G.items() if a[:2] in ('sh', 'el', 'wr', 'kn', 'an', 'he', 'ba', 'hi', 'ha') and isinstance(v, np.ndarray) and v.shape == (2,)])
    top = float(PO.spots(G)['crown'][1]) + .18 + G['s'].get('above', 0.)      # above: metres a tall headdress stands over the crown (Count Binface's bin)
    x0, x1 = X + (P[:, 0].min() - .46) * ppm, X + (P[:, 0].max() + .46) * ppm
    y0, y1 = Y - max(top, P[:, 1].max() + .15) * ppm, Y - (P[:, 1].min() - .24) * ppm
    if room:                                                            # the seat drawn with him is wider than he is: (x0, x1, y0, y1), metres (physical.seat_room)
        x0, x1, y0, y1 = min(x0, X + room[0] * ppm), max(x1, X + room[1] * ppm), min(y0, Y - room[3] * ppm), max(y1, Y - room[2] * ppm)
    if only and all(q[:3] == 'arm' for q in only):                       # an arm alone (a hand laid on a desk): only its own piece of the page is drawn, not all of him again
        Q = np.array([G[j + q[3]] for q in only for j in ('sh', 'el', 'wr', 'hand')])
        x0, x1, y0, y1 = max(x0, X + (Q[:, 0].min() - .16) * ppm), min(x1, X + (Q[:, 0].max() + .16) * ppm), max(y0, Y - (Q[:, 1].max() + .16) * ppm), min(y1, Y - (Q[:, 1].min() - .16) * ppm)
    pad = int(40 * SS)                                                  # past the picture's edge and trimmed: cut at the edge itself, a pen line ran along it
    x0, y0, x1, y1 = max(-pad, int(x0)), max(-pad, int(y0)), min(img.size[0] + pad, int(x1) + 1), min(img.size[1] + pad, int(y1) + 1)
    bx = (max(0, x0), max(0, y0), min(img.size[0], x1), min(img.size[1], y1))
    boxes[who if isinstance(who, str) else who.get('who')] = bx
    if bx[2] - bx[0] < 4 or bx[3] - bx[1] < 4:
        return G
    w, h = x1 - x0, y1 - y0
    under = np.array(img.crop((x0, y0, x1, y1)).convert('RGBA'))
    clear = img.mode == 'RGBA' and under[bx[1] - y0:bx[3] - y0, bx[0] - x0:bx[2] - x0, 3].min() < 255
    at = ((x0 + w / 2) - X) / ppm, (Y - (y0 + h / 2)) / ppm

    name = who if isinstance(who, str) else who.get('who')
    k_, rec, zb = 1080. / img.size[0], cover.REC[0] is not None and cover.REC[0].mode == 'cover', cover.depths_of(img)
    (name, d) = (name, float(depth)) if depth is not None else cover.flat_depth(name, X * k_, Y * k_) if rec or zb is not None else (name, None)
    follow, parts, theirs, cut = rec or zb is not None and d is not None, [], [], []

    def page(bg):
        S = FL.Sheet((w, h), at, ppm, ss=ss)
        S.im[:] = bg
        S.lw = houseline.nib(S.px, ss, SS)
        S.page = SS
        S.again, S.twice = tuple(only or ()), twice
        if shadow and not clear:
            FL.shadow(S, G)
        if first:
            first(S, G)
        if follow:
            S.follow()
        if rustic.ON[0] and (shadow or first) and not clear:            # a chair and a shadow are the set's: they take its line, not theirs
            before = S.im.copy()
            FL.person(S, G)
            theirs.append(cv2.resize(rustic._changed(S.im, before), (w, h), interpolation=cv2.INTER_AREA))
        else:
            FL.person(S, G)
        parts[:] = (S.labels(), S.names, S.lab) if follow else ()
        if only:                                                        # cut out by its own shape, dot for dot, line and all. It was pieced together from the dots whose colour had changed and a map half as fine: the line under a sleeve on a desk broke into dashes that moved as he did (Sam, 2 Jan, after two mendings of the pieces)
            m_ = np.maximum.reduce([S.whole[q] for q in only])
            S.im[m_ == 0] = bg[m_ == 0]
            cut.append(cv2.resize((m_ > 0).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA))
        return S.im
    if clear:                                                           # alone on a clear page: what differs from a colour nobody wears, close to the ink's own so that no edge carries a rim of it
        bg = np.zeros((h * ss, w * ss, 3), np.uint8) + np.array(np.array(B.INK) + 2, np.uint8)
    else:
        bg = np.repeat(np.repeat(under[..., :3], ss, 0), ss, 1)
    out = page(bg)
    own = theirs[-1] if theirs else None
    a = cut[0] if only else cv2.resize((out != bg).any(-1).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)
    c = cv2.resize(out, (w, h), interpolation=cv2.INTER_AREA)
    c = c if shade is None else shade(c)
    trim = (bx[0] - x0, bx[1] - y0, bx[2] - x0, bx[3] - y0)
    if follow:
        import flatsolid
        lab, names, small = parts
        t = lambda q: q[trim[1]:trim[3], trim[0]:trim[2]]
        if rec:
            cover.flat_person(img, name, d, G, t(lab), names, np.dstack([t(c), np.full(t(c).shape[:2], 255, np.uint8)]), bx, X * k_, Y * k_, ppm * k_)
        if zb is not None and d is not None and not clear:              # nearer things already there stay in front of him, dot by dot
            near, far = (cv2.resize(q, (small.shape[1] * 2, small.shape[0] * 2), interpolation=cv2.INTER_NEAREST) for q in
                         flatsolid.zmap(G, small, names, lambda xs, ys: np.stack([at[0] + (2 * xs + 1 - w / 2) / ppm, at[1] - (2 * ys + 1 - h / 2) / ppm], 1), d))
            near, far = (np.pad(q, ((0, max(0, h - q.shape[0])), (0, max(0, w - q.shape[1]))), mode='edge')[:h, :w] for q in (near, far))
            z = zb[bx[1]:bx[3], bx[0]:bx[2]]
            win = (t(a) > 0) & (t(near) <= z + cover.NEAR_TOL)
            if only:
                win = t(a) > 0
            else:
                win = cover.apart(name, d, bx, z, t(a) > 0, win)        # two people who do not touch: the nearer whole over the further
            z[win] = t(far)[win]
            if not only:
                cover.shown(name, d, bx, z, win)
            t(a)[~win] = 0
    if clear:
        img.alpha_composite(Image.fromarray(np.dstack([c, np.round(a * 255).astype(np.uint8)])).crop(trim), bx[:2])
        return G
    under[..., :3] = np.where(a[..., None] > 0, c, under[..., :3])
    img.paste(Image.fromarray(under).crop(trim).convert(img.mode), bx[:2])
    if rustic.ON[0]:
        rustic.mine(img, bx, (own if own is not None else a)[trim[1]:trim[3], trim[0]:trim[2]] * (a[trim[1]:trim[3], trim[0]:trim[2]] > 0) > 0)
    return G


def laid(who, f, view='front'):
    """One frame laid flat: its joints in the picture, metres (shL, elR, handL ...)."""
    return FL.track(who, [f], view=view)[0]


def spot(G, name, cam, x, floor, m):
    """Where a joint of drawing G ('handR', 'elL') is in the film's own dots."""
    p = G[name]
    return x + p[0] / m, floor - p[1] / m


# ------------------------------------------------------------------------------------------------ the sheet
def _cell(a):
    film, text, who, view, px, H = a
    rustic.wear(rustic.look_of(film))
    cast(film, text)
    f = PO.turn(PO.stand(who), view)
    S = FL.Sheet((int(px * .95), H), (0, H / px / 2 - .10), px, bg=(230, 226, 220))
    g = FL.track(who, [f], view=view)[0]
    FL.shadow(S, g)
    FL.person(S, g)
    return S.done()


def sheet(film, out, views=('front', 'right', 'back'), text=None, tall_=640):
    """Everyone, front, side and back, at their true heights, with their names and heights underneath."""
    import multiprocessing
    from concurrent.futures import ProcessPoolExecutor
    from PIL import ImageDraw, ImageFont
    C = cast(film, text)
    top = max(tall(w) for w in C)
    px = (tall_ - 40) / (top + .22)
    jobs = [(film, text, w, v, px, tall_) for w in C for v in views]
    with ProcessPoolExecutor(4, mp_context=multiprocessing.get_context('forkserver')) as ex:
        r = list(ex.map(_cell, jobs))
    n = len(views)
    ft = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 20)
    blocks = []
    for i, w in enumerate(C):
        im = np.array(B.paper(Image.fromarray(np.hstack(r[i * n:i * n + n]))))
        bar = Image.new('RGB', (im.shape[1], 40), (250, 248, 244))
        ImageDraw.Draw(bar).text((12, 8), f'{w}: {tall(w):.2f} m', font=ft, fill=(60, 54, 50))
        blocks.append(np.vstack([im, np.array(bar)]))
    if len(blocks) % 2:
        blocks.append(np.full_like(blocks[0], 230))
    Image.fromarray(np.vstack([np.hstack(blocks[k:k + 2]) for k in range(0, len(blocks), 2)])).save(out, quality=92)
    for q in missing(film):
        print('NOT YET:', q)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['sheet']:
        print(sheet(a[1], a[2]))
    elif a[:1] == ['missing']:
        print('\n'.join(missing(a[1])) or 'everything in the file can be drawn')
    else:
        print(__doc__)
