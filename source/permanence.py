"""permanence: nothing the film has put in the room goes missing on its own (Sam, 17 Dec, Vetoed: the kerosene bottle
stood on the desk and vanished as the fire spread, because the list of things drawn was cut off 2 s after the fire).

A film that draws through people_at(t) (items whose last member is the draw function) is walked at 12 a second. A
kind is the draw function's name. Every kind on screen and later gone before the film ends is a fault, unless (Sam's
pick, 18 Dec: "it stays on screen unless it leaves the frame, burns, or the beat sheet says it goes"; nothing for the
film to list):
  - the same thing is still drawn by another kind (the beat sheet's word in both names: held_axe_items -> axe_items);
  - it goes at a cut (the shot's own set and people);
  - drawn alone on its last frame it shows nothing, or touches the frame's edge: it left by the frame;
  - a fire is drawn over where it was: it burnt;
  - it is an effect that ends itself (a stream, a flash, a spark, a fall);
  - the beat sheet says it goes (thrown away, off camera, put away, burnt up), in a sentence naming it;
  - the film's own LEAVES names it (the film's always wins; never needed).
Each excuse is said on the RAN line, so nothing passes in silence (rule 93). Films with no people_at are not read
here (they have scene(t); audit.py's pop-in test is theirs)."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERIC = {'item', 'items', 'draw', 'locals', 'lambda', 'held', 'flying', 'body', 'the', 'own', 'make', 'fn', 'at',
           'layer', 'items', 'part', 'parts', 'put', 'one', 'two', 'and'}
EFFECT_WORDS = {'stream', 'flash', 'spark', 'sparks', 'smoke', 'muzzle', 'splash', 'drip', 'drops', 'fall', 'puff',
                'pour', 'strike', 'glow', 'shell', 'casing', 'dust', 'trail', 'blur'}
FIRE_WORDS = ('fire', 'flame', 'burn')
GOES = ('throws away', 'throws it away', 'tosses away', 'off camera', 'off screen', 'out of frame', 'out of shot',
        'puts away', 'puts it away', 'pockets', 'burns up', 'burnt up', 'burned up', 'burns away', 'is gone',
        'takes it with', 'leaves with', 'throws away the', 'eats')
EDGE = 6          # px (1080 x 1920): a thing this near the frame's edge on its last frame left by the edge
SAY = []          # the excuses taken on the last run (the RAN line)


def _kind(it):
    f = it[-1] if isinstance(it, (tuple, list)) else it
    return getattr(f, '__qualname__', type(f).__name__)


def _items(film, t):
    out = {}
    for it in film.people_at(t):
        out.setdefault(_kind(it), it)
    return out


def _words(kind):
    return {w for w in re.split(r'[^a-z]+', kind.lower()) if len(w) > 2 and w not in GENERIC}


def story_text(film):
    """The screenplay, lower case ('' if none): the beat sheet, and the brief's rows in the film's notes ("The brief
    as a checklist"); never the handover's working notes."""
    name = getattr(film, 'NAME', getattr(film, '__name__', '')).replace('_', '-')
    out = []
    for p in (f'notes/{name}-beats.md', f'story/{name}-beats.md'):
        fp = os.path.join(ROOT, p)
        if os.path.exists(fp):
            with open(fp, encoding='utf-8') as f:
                out.append(f.read().lower())
    fp = os.path.join(ROOT, f'notes/{name}.md')
    if os.path.exists(fp):
        with open(fp, encoding='utf-8') as f:
            txt = f.read()
        m = re.search(r'^## The brief as a checklist.*?(?=^## |\Z)', txt, re.S | re.M)
        if m:
            out.append(m.group(0).lower())
    return '\n'.join(out)


def story_goes(story, words):
    """The beat sheet's sentence saying one of these things goes, or None."""
    for s in re.split(r'(?<=[.!?\n])\s*', story):
        if any(re.search(r'\b' + re.escape(w) + r'\b', s) for w in words) and any(g in s for g in GOES):
            return s.strip()[:90]
    return None


def _cam(film, t):
    fn = getattr(film, 'cam_for', None)
    try:
        return fn(t) if fn is not None else None
    except Exception:
        return None


def _alone(film, it, t):
    """The thing drawn alone on a clear frame at t: its alpha mask (1080 x 1920 times body.SS), or None."""
    from PIL import Image
    import body as B
    cam = _cam(film, t)
    if cam is None or not isinstance(it, (tuple, list)):
        return None
    ss = getattr(B, 'SS', 1)
    try:
        im = Image.new('RGBA', (1080 * ss, 1920 * ss), (0, 0, 0, 0))
        it[-1](im, cam)
        return im.getchannel('A')
    except Exception:
        return None


def _box(mask):
    import body as B
    if mask is None:
        return None
    bb = mask.getbbox()
    ss = getattr(B, 'SS', 1)
    return tuple(v / ss for v in bb) if bb else ()


BURNT = 0.8       # share of a thing's own pixels a fire must cover for it to read as burnt


def _covered(mask, fires):
    """The share of the thing's pixels any fire covers."""
    import numpy as np
    m = np.asarray(mask) > 0
    n = m.sum()
    if not n:
        return 0.0
    f = np.zeros_like(m)
    for x in fires:
        if x is not None:
            f |= np.asarray(x) > 0
    return float((m & f).sum()) / float(n)


def faults(film, fps=12):
    del SAY[:]
    if not hasattr(film, 'people_at'):
        return []
    end = getattr(film, 'BLACK_AT', getattr(film, 'DUR', 0))
    leaves = tuple(getattr(film, 'LEAVES', ()))
    cuts = [s[1] for s in getattr(film, 'SHOTS', [])][1:]
    story = story_text(film)
    n = int(end * fps)
    frames = []
    for i in range(n):
        t = i / fps
        frames.append((t, _items(film, t)))
    things_after = {}                                   # word -> the last time any kind naming it is drawn
    for t, now in frames:
        for k in now:
            for w in _words(k):
                if w in story:
                    things_after[w] = t
    bad = {}
    prev, prev_t = {}, None
    for t, now in frames:
        for k in set(prev) - set(now):
            if k in bad or any(x[0] == k for x in SAY):
                continue
            why = None
            ws = _words(k)
            told = {w for w in ws if re.search(r'\b' + re.escape(w) + r'\b', story)}
            if leaves and k.startswith(leaves):
                why = "the film's LEAVES names it"
            elif any(abs(t - c) <= 1.0 / fps + 1e-6 for c in cuts):
                why = 'it goes at a cut'
            elif told and any(things_after.get(w, -1) >= t for w in told):
                why = f'the {"/".join(sorted(told))} is still drawn by another part'
            elif ws & EFFECT_WORDS:
                why = 'an effect that ends itself'
            else:
                mask = _alone(film, prev[k], prev_t)
                box = _box(mask)
                if box == ():
                    why = 'it shows nothing on its last frame'
                elif box and (box[0] <= EDGE or box[1] <= EDGE or box[2] >= 1080 - EDGE or box[3] >= 1920 - EDGE):
                    why = 'it left by the frame\'s edge'
                else:
                    fires = [_alone(film, it, prev_t) for kk, it in prev.items()
                             if kk != k and any(f in kk.lower() for f in FIRE_WORDS)]
                    if box and fires and _covered(mask, fires) >= BURNT:
                        why = 'a fire covers it (burnt)'
                    elif told:
                        s = story_goes(story, told)
                        if s:
                            why = f'the beat sheet says it goes ("{s}")'
            if why:
                SAY.append((k, round(t, 2), why))
            else:
                bad[k] = round(t, 2)
        prev, prev_t = now, t
    return [f'OBJECT PERMANENCE: "{k}" is on screen and gone from {t} s, before the film ends, and nothing says '
            f'why (it did not leave the frame, burn, or go in the beat sheet): keep drawing it'
            for k, t in bad.items()]


def ran_line():
    return 'object permanence: RAN' + (f'; went on purpose: ' + '; '.join(f'{k} at {t} s ({w})' for k, t, w in SAY)
                                       if SAY else '')


if __name__ == '__main__':
    import importlib
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    m = importlib.import_module(sys.argv[1])
    if '--no-leaves' in sys.argv and hasattr(m, 'LEAVES'):
        del m.LEAVES                                  # as a new film would be: nothing listed by hand
    f = faults(m)
    print('\n'.join(f) if f else 'object permanence: nothing goes missing on its own')
    print(ran_line())
