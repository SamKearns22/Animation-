#!/usr/bin/env python3
"""Subtitles for a film with recorded lines (film-quality-rules 62; Terfwarts, 3 Nov: three pre-flight rounds went on
subtitles that flashed by too fast to read, and Myrtle's were timed as equal shares of her talking time).

Short and quick: each line is split at sentence and comma breaks into pieces of at most four words. Each piece comes
up on the syllable it starts with, found in Sam's take (the script's syllables laid over the recording's syllable
peaks), snapped to a pause when one is right there. Then every piece is made readable at the moment it is cut: on
screen at least 0.8 s and no more than 220 words a minute (pre-flight's own limit). A piece that is nearly long enough
makes the next one wait a touch; one that is too quick is joined to its neighbour, as long as the two still fit two
rows (62 characters).

The kit's style for every film (rule 62, tool job 11 Nov; set on Remakes): pieces of 3-5 words, each up on the
syllable it starts with, never joined into longer rows (`pieces`), drawn large in the lower third in Montserrat Black,
white with a black outline and shadow (`draw`). finish.py burns them in from the film's caption_at and refuses a film
without one. `line_caption` / `chunk_times` (joined pieces, the old white caption) stay only for films finished before.

MAP
  chunks ........... the words cut into pieces at sentence and comma breaks
  pieces ........... the kit's timing: each piece on its syllable, never joined (fix: {piece index: seconds})
  caption_at ....... the piece on screen at t, from the film's LINES (what a film's caption_at returns)
  draw ............. the kit's caption look, on an RGBA layer or picture
  readable_faults .. rule 62's check at the delivered speed (SPEED, rule 70): rows, width, time on screen
  readable / chunk_times / line_caption ... the old joined style (finished films only)

In a film (the template does this):

    import subtitles as SUB
    PIECE_FIX = {}                                   # {line n: {piece index: seconds}} only where a take needs it
    def caption_at(t):
        return SUB.caption_at(LINES, t, PIECE_FIX)

A line is a dict with 'n', 'text', '_dur' (seconds), and for a recording '_voice' (samples) and '_stretches'
([(start, end)] of talk, seconds into the line).
"""
import math
import os
import re

import mouths

_CACHE = {}
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, 'fonts', 'Montserrat-Black.ttf')   # Gotham Black's free stand-in (Sam, 11 Nov)
SPEED = float(__import__('os').environ.get('FILM_SPEED', 1.2))   # rule 70, our standard: every animatic and final is delivered at 1.2x (finish.py; Sam, 27 Dec, after Christmas Preach: "Make 1.2 our standard for now"; 1.1 before). To change it: this number
SIZE, WIDE, BASE, ROW = 64, 900, 1450, 84   # the look on the 1080 x 1920 frame: px size, row width, last row's y, row gap


LEANS = set("a an the of to in on at by for from with and but or so my your his her their our its is are was were be as if that who every i you he she we they human entire whole other very most more not".split())      # never left hanging at the end of a piece
STARTS = set("and but because or so who which that if when while as by in of to on for with from".split())                                        # a new piece likes to begin here


def _phrases(w, most=4):
    """The words cut where a speaker would draw breath: pieces of about `most` words, none ending on a word that leans on the next one, a new one gladly begun at "and", "who", "in". It was an even count, which gave
    "it and you / won't even mention it!" and "The people of / Gaza" (30 Dec)."""
    n = len(w)
    if n <= most:
        return [w]
    bare = [re.sub(r"[^a-z']", '', q.lower()) for q in w]
    best = {0: (0., [])}
    for j in range(1, n + 1):
        for i in range(max(0, j - most - 1), j):
            if i in best:
                m, long_ = j - i, len(' '.join(w[i:j]))
                c = best[i][0] + 2. + {1: 9., 2: 3.}.get(m, .6 * abs(m - most)) + (3. if long_ > 26 else 0.) + (5.5 if j < n and bare[j - 1] in LEANS else 0.) - (1.5 if i and bare[i] in STARTS else 0.)
                if j not in best or c < best[j][0] - 1e-9:
                    best[j] = c, best[i][1] + [w[i:j]]
    return best[n][1]


def chunks(text, most=4):
    """[(words, share of the line)]: sentence and comma breaks, then even groups of at most `most` words; a lone last
    word joins the words before it; one or two words alone are joined to the next piece."""
    parts = [p.strip().split() for p in re.split(r'(?<=[.,?!])\s+', text) if p.strip()]
    out = []
    for w in parts:
        for g in _phrases(w, most):
            if len(g) == 1 and out and out[-1][-1][-1] not in '.?!' and len(out[-1]) < 5:
                out[-1] = out[-1] + g
            else:
                out.append(g)
    i = 0
    while i < len(out) - 1:
        if len(out[i]) < 3 and len(out[i]) + len(out[i + 1]) <= 5 and len(' '.join(out[i] + out[i + 1])) <= 34:
            out[i:i + 2] = [out[i] + out[i + 1]]
        else:
            i += 1
    n = sum(len(c) for c in out)
    return [(' '.join(c), len(c) / n) for c in out]


def readable(out, end):
    """[(text, start)] made readable (see the top). `end`: when the last piece goes off, seconds into the line."""
    out = list(out)
    i = 0
    while i < len(out):
        a = out[i][1]
        b = out[i + 1][1] if i + 1 < len(out) else end
        need = max(0.82, len(out[i][0].split()) * 0.275)
        deficit = need - (b - a)
        if 0 < deficit <= 0.3 and i + 1 < len(out):      # nearly long enough: the next piece comes up a touch later
            nb = out[i + 2][1] if i + 2 < len(out) else end
            nneed = max(0.82, len(out[i + 1][0].split()) * 0.275)
            if nb - (out[i + 1][1] + deficit) >= nneed:
                out[i + 1] = (out[i + 1][0], out[i + 1][1] + deficit)
                i += 1
                continue
        if b - a < need and len(out) > 1:
            j = i + 1 if i + 1 < len(out) else i - 1
            lo, hi = sorted((i, j))
            text = out[lo][0] + ' ' + out[hi][0]
            if len(text) <= 62:
                out[lo:hi + 1] = [(text, out[lo][1])]
                i = lo                             # the joined piece is looked at again (up to two rows)
                continue
        i += 1
    return out


def chunk_times(ln, tail=0.45):
    """[(text, start)] for one line, seconds into the line, timed from its recording and made readable."""
    text = ln.get('sub') or ln['text']           # 'sub': the subtitle's own wording, when Sam wants it different
    key = (ln.get('n'), text, round(ln['_dur'], 3))
    if key in _CACHE:
        return _CACHE[key]
    ch = chunks(text)
    out = [(ch[0][0], 0.0)]
    parts = [p.split() for p in re.split(r'(?<=[.,?!])\s+', text) if p.strip()]
    st = ln.get('_stretches') or []
    if ln.get('_voice') is not None and len(ch) > 1 and len(parts) == len(st) > 1:
        # one stretch of talk per phrase (Ad-Vanced Notice line 9, 8 Nov: counted syllables put "Between you and
        # me," two seconds early): each piece is timed inside its own phrase's stretch, by its share of the words
        bounds = [0]
        for p in parts:
            bounds.append(bounds[-1] + len(p))
        w = len(ch[0][0].split())
        for c, _ in ch[1:]:
            k = max(i for i in range(len(parts)) if bounds[i] <= w)
            a0, a1 = st[k]
            at = a0 + (w - bounds[k]) / len(parts[k]) * (a1 - a0) - (0.05 if w == bounds[k] else 0.0)
            out.append((c, max(out[-1][1] + 0.5, at)))
            w += len(c.split())
    elif ln.get('_voice') is not None and len(ch) > 1:
        import audiokit                                 # the syllable beats (from Press Secretary's file, 3 Dec)
        beats = audiokit.syllable_beats(ln['_voice'], ln['_stretches'])
        syl = [sum(mouths._syllables(w) for w in c.split()) for c, _ in ch]
        tot = sum(syl)
        acc = 0
        for (c, _), n in zip(ch[1:], syl[:-1]):
            acc += n
            k = min(len(beats) - 1, int(round(acc / tot * len(beats))))
            at = beats[k] - 0.1 if len(beats) else out[-1][1] + 1.0
            starts = [a for a, _ in ln['_stretches'][1:] if abs(a - at) < 0.35]   # a pause right there: change on it
            if starts:
                at = min(starts, key=lambda a: abs(a - at)) - 0.05
            out.append((c, max(out[-1][1] + 0.5, at)))
    else:
        a = 0.0
        for c, share in ch[1:]:
            a += share * ln['_dur']
            out.append((c, a))
    out = readable(out, ln['_dur'] + tail)
    _CACHE[key] = out
    return out


def line_caption(ln, u):
    """The subtitle on screen `u` seconds into the line."""
    text = None
    for c, t0 in chunk_times(ln):
        if text is None or u >= t0:
            text = c
    return text


# ------------------------------------------------------------------------------- the kit's style (rule 62, 11 Nov)

def spoken_from(ln):
    """Seconds into the line when the voice is first heard: a recording often begins with silence, and the words came up with the recording, up to 1.05 s before he spoke (First Strike line 1; Sam, 28 Dec: "The dialogue needs to kick in
    when the text appears")."""
    S = ln.get('_stretches') if ln.get('_voice') is not None else None
    return max(0., float(S[0][0])) if S else 0.


def pieces(ln, fix=None, most=4):
    """[(text, start)] seconds into the line: 3-5 words at a time, each up on the syllable it starts with (the take's
    syllable beats), never joined into longer rows; a piece shorter than 0.45 s pushes the next a touch later.
    fix: {line n: {piece index: seconds}} where a take's pause fools the syllable count. A line with no recording is
    timed by each piece's share of the words."""
    if '_pieces' in ln:
        return ln['_pieces']
    ch = chunks(ln.get('sub') or ln['text'], most=most)
    out = [[ch[0][0], spoken_from(ln)]]
    hw = ln.get('words') or ln.get('guess')                  # heard word times (source/words.py, seconds on the film's clock): exact. guess: no recording yet, the times the mouths and the cuts go by (film_plan), so a piece never hangs over a cut (27 Dec)
    if len(ch) > 1 and hw and len(hw) == sum(len(c.split()) for c, _ in ch):
        k = 0
        for (c, _), (prev, _) in zip(ch[1:], ch[:-1]):
            k += len(prev.split())
            out.append([c, max(out[-1][1] + 0.45, hw[k][0] - ln['start'] - 0.06)])
    elif len(ch) > 1 and ln.get('_voice') is not None:
        import audiokit                                 # the syllable beats (from Press Secretary's file, 3 Dec)
        beats = audiokit.syllable_beats(ln['_voice'], ln['_stretches'])
        syl = [sum(mouths._syllables(w) for w in c.split()) for c, _ in ch]
        acc = 0
        for (c, _), n in zip(ch[1:], syl[:-1]):
            acc += n
            k = min(len(beats) - 1, int(round(acc / sum(syl) * len(beats))))
            out.append([c, max(out[-1][1] + 0.45, beats[k] - 0.06 if len(beats) else out[-1][1] + 0.8)])
    elif len(ch) > 1:
        a = 0.0
        for (c, _), (_, share) in zip(ch[1:], ch[:-1]):
            a += share * ln.get('_dur', ln.get('end', 0) - ln.get('start', 0))
            out.append([c, max(out[-1][1] + 0.45, a)])
    out = fit(out, ln.get('_dur', ln.get('end', 0) - ln.get('start', 0)) + 0.45, ln.get('_pace') or SPEED)      # (_pace: a film's own delivery speed, `pace:` in its plan)
    for i, at in ((fix or {}).get(ln.get('n', ln.get('no')), {}) or {}).items():
        out[i][1] = at
    ln['_pieces'] = [tuple(p) for p in out]
    return ln['_pieces']


def need(text, speed=SPEED, fps=12):
    """Seconds a piece needs on screen in the film's own time, so the delivered file (at `speed`) keeps it up at
    least 0.8 s and at most 220 words a minute (readable_faults' limits), with a drawing to spare."""
    return max(0.8, len(text.split()) * 60 / 220) * speed + 1.0 / fps


LATE = 0.5           # s: the most a piece may come up after its own syllable (the voice check allows 0.6)
EARLY = 0.3          # s: the most a piece may come up before its own syllable (Christmas Preach, 27 Dec: "King of England" was up .85 s before he said it)


def share(out, said, end, speed):
    """Pieces that cannot all have their reading time (he says the line faster than the limit): every one is short by the same share, none far from its own syllable. Was: the first piece paid for
    them all ("I am literally the" gone in half a second)."""
    def put(part):
        at, n = [said[0]], [need(p[0], speed) * part for p in out]
        for k in range(1, len(out)):
            at.append(max(said[k], at[-1] + n[k - 1]))
            if at[k] > said[k] + LATE:
                return None
        lim = end
        for k in range(len(out) - 1, 0, -1):
            at[k] = min(at[k], lim - n[k])
            if at[k] < said[k] - EARLY:
                return None
            lim = at[k]
        return at if lim - at[0] >= n[0] - 1e-6 else None
    lo, hi, best = 0., 1., list(said)
    for _ in range(12):
        mid = (lo + hi) / 2
        got = put(mid)
        lo, hi, best = (mid, hi, got) if got else (lo, mid, best)
    return [[p[0], a] for p, a in zip(out, best)]


def fit(out, end, speed=SPEED):
    """Check audit A2 (26 Nov; Open Wounds' captions flagged 'too fast to read' on 9 runs, the kit and the check never
    agreeing): each piece made readable where it is made. While the pieces' times fit the line, each comes up as near
    its syllable as it can: later only as far as the piece before needs, earlier only as far as the line's end needs
    (`end`: seconds into the line). When they cannot all fit, the shortest neighbours join, if the two are at most 5
    words in two rows (the kit's 3-5 words); a piece that still cannot fit is left, and the check still says so.
    R8 chat 5 (Milburn's kit test went red: three pieces pushed 0.64-0.79 s after their word, past the voice check's
    0.6 s): a piece is never pushed more than LATE after its own syllable; one that would be counts as not fitting,
    so its neighbours join instead, and if they cannot, it comes up in step with the voice."""
    said = [p[1] for p in out]
    out = [list(p) for p in out]
    while True:
        first = out[0][1]
        for k in range(1, len(out)):                        # forward: never before the last piece has had its time
            out[k][1] = max(out[k][1], out[k - 1][1] + need(out[k - 1][0], speed))
        lim = end
        for k in range(len(out) - 1, 0, -1):               # backward: never so late the next has no time
            out[k][1] = max(first, min(out[k][1], lim - need(out[k][0], speed)))
            lim = out[k][1]
        gaps = [((out[k + 1][1] if k + 1 < len(out) else end) - out[k][1]) - need(out[k][0], speed)
                for k in range(len(out))]
        bad = [k for k, g in enumerate(gaps) if g < -1e-6] + [k for k in range(len(out)) if not said[k] - EARLY <= out[k][1] <= said[k] + LATE]
        bad = list(dict.fromkeys(bad))
        if not bad or len(out) < 2:
            return out
        joined = False
        for i in bad:
            for j in sorted({i - 1, i + 1} & set(range(len(out))), key=lambda q: len(out[q][0].split())):
                lo, hi = sorted((i, j))
                text = out[lo][0] + ' ' + out[hi][0]
                if len(text.split()) <= 5 and len(rows(text)) <= 2 and \
                        max(_font().getbbox(r)[2] for r in rows(text)) <= WIDE:
                    out[lo:hi + 1] = [[text, said[lo]]]
                    said[lo:hi + 1] = [said[lo]]
                    joined = True
                    break
            if joined:
                break
        if not joined:                                      # in step with the voice wins: the shortage is shared, and the check says what is short
            return share(out, said, end, speed)


def caption_at(lines, t, fix=None, lead=0.05, tail=0.45):
    """The piece on screen at t (or None): each line's pieces from just before it starts to `tail` after it ends,
    never running into the next line."""
    for i, ln in enumerate(lines):
        nxt = lines[i + 1]['start'] - 2 * lead if i + 1 < len(lines) else 1e9
        if ln['start'] + spoken_from(ln) - lead <= t < min(ln['end'] + tail, nxt):
            u = t - ln['start']
            P = pieces(ln, fix)
            return [c for i, (c, a) in enumerate(P) if a <= u or not i][-1]
    return None


def _font(ss=1):
    from PIL import ImageFont
    return ImageFont.truetype(FONT, int(SIZE * ss))


def rows(text, ss=1):
    import body as B
    f = _font(ss)
    R, w = B.wrap(text, f, WIDE * ss), text.split()
    if len(R) == 2 and len(w) > 2:                # two rows of even length, never one word left alone under a full row ("Why would you expect / me", 30 Dec)
        R = min(([' '.join(w[:i]), ' '.join(w[i:])] for i in range(1, len(w))), key=lambda q: max(f.getlength(q[0]), f.getlength(q[1])))
    return R


def draw(img, text, ss=None, base=None):
    """The kit's caption on an RGBA picture or layer: large, lower third, at most two rows, Montserrat Black, white
    with a black outline and a shadow down and right. ss: the picture's supersampling (burnham.SS when not given)."""
    from PIL import Image, ImageDraw
    if ss is None:
        import sys
        B = sys.modules.get('burnham')            # finished films: as they were drawn
        ss = B.SS if B else max(1, round(img.size[0] / 1080))   # new films: the picture's own scale (tool audit, 3 Dec:
        # the template's captions came out small and at the top once it stopped loading Burnham's film file)
    f = _font(ss)
    rs = rows(text, ss)
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i, row in enumerate(rs):
        y = ((base or BASE) - ROW * (len(rs) - 1 - i)) * ss   # base: a shot's own height (Blessed note 37)
        d.text((540 * ss + 6 * ss, y + 7 * ss), row, font=f, fill=(0, 0, 0, 150), anchor='mm',
               stroke_width=int(7 * ss), stroke_fill=(0, 0, 0, 150))                 # the shadow, down and right
        d.text((540 * ss, y), row, font=f, fill=(255, 255, 255), anchor='mm', stroke_width=int(7 * ss),
               stroke_fill=(0, 0, 0))
    if img.mode == 'RGBA':
        img.alpha_composite(lay)
    else:
        img.paste(lay, (0, 0), lay)


def readable_faults(caption_at, end, fps, speed=SPEED):
    """Rule 62 on the delivered file (rule 70: played at `speed`): each piece at most 5 words and two rows that fit
    the width, on screen at least 0.8 s and at most 220 words a minute AT THAT SPEED. Returns faults."""
    seen = {}
    for i in range(int(end * fps)):
        c = caption_at(i / fps)
        if c:
            seen.setdefault(c, []).append(i / fps)
    f = _font()
    out = []
    for c, ts in seen.items():
        rs = rows(c)
        wide = max(f.getbbox(r)[2] for r in rs)
        if len(rs) > 2 or wide > WIDE or len(c.split()) > 5:
            out.append(f'caption "{c}": {len(c.split())} words, {len(rs)} rows, {wide} px wide (max 5 words, 2 rows, '
                       f'{WIDE} px)')
        dur, words = len(ts) / fps / speed, len(c.split())
        if dur < 0.8 or words / max(dur, 0.01) * 60 > 220:
            out.append(f'caption "{c}": {dur:.2f} s on screen at {speed:g}x for {words} words (too fast to read)')
    return out


def place_name(text, y=.75, x=70, size=58, gap=10):
    """A place's name as films show it: white spaced capitals low on the left, a soft shadow so it reads on pale ground. 1080x1920 layer."""
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    f = ImageFont.truetype(FONT, size)

    def word(fill):
        lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        d, at = ImageDraw.Draw(lay), x
        for c in text.upper():
            d.text((at, int(1920 * y)), c, font=f, fill=fill)
            at += f.getlength(c) + gap
        return lay

    out = word((0, 0, 0, 230)).filter(ImageFilter.GaussianBlur(6))
    out.alpha_composite(word((0, 0, 0, 150)), (2, 3))
    out.alpha_composite(word((255, 255, 255, 255)))
    return out
