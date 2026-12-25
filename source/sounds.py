#!/usr/bin/env python3
"""MAP  sounds: every sound effect our films have used, in one place, by plain name (Sam, 25 Dec: "A list and store of all our sound effects that we've used would be good")

The store: sounds/store/ (one file each). The list: sounds/list.tsv (number, kind, name, words to find it by, who it came from, films, file). A number never changes, so Sam can say "use 34".
From `Sam`: he found or recorded it. `made`: made by our own code. `kept`: in the project, nobody wrote down where from. Voices and music are not here.

    python3 source/sounds.py find glass breaking              what we have that fits, best first. LOOK HERE FIRST at planning: Sam is asked only for what is not here (rule 26)
    python3 source/sounds.py add FILE "name" --kind "Hits and falls" --words "thud drop" --from Sam --film "Vetoed"      a new one, copied in; the day a film is posted, each new sound it used
    python3 source/sounds.py used "name" --film "Vetoed"      one we had, used again
    python3 source/sounds.py reel OUT.mp4 [34 35 ..]          each one played in turn with its number and name on screen, for Sam's phone
    python3 source/sounds.py sheet OUT.png                    the whole list as a picture

In a film's plan:   sound: glass smash | at TIME, gain .8      (the name or the number; film_plan.py asks path() here)
"""
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
STORE, LIST = os.path.join(ROOT, 'sounds', 'store'), os.path.join(ROOT, 'sounds', 'list.tsv')
COLS = ('no', 'kind', 'name', 'words', 'from', 'films', 'file')
WHO = dict(Sam='yours', made='made in code', kept='in the project')
LONG = 2.6                                            # seconds of each one in the reel


def rows():
    return [dict(zip(COLS, ln.split('\t'))) for ln in open(LIST, encoding='utf-8').read().splitlines()[1:] if ln.strip()]


def save(R):
    with open(LIST, 'w', encoding='utf-8') as f:
        f.write('no\tkind\tname\tfind it by\tfrom\tused in\tfile\n' + ''.join('\t'.join(str(r[c]) for c in COLS) + '\n' for r in R))


def get(name):
    k = str(name).strip().lower()
    return next((r for r in rows() if k in (r['no'], r['name'].lower())), None)


def path(name):
    """The file of a sound by its name or number, or None."""
    r = get(name)
    return os.path.join(STORE, r['file']) if r else None


def find(words, n=12):
    W, out = [w for w in re.findall(r'[a-z0-9-]+', words.lower()) if w not in ('a', 'the', 'of', 'and', 'being', 'sound')], []
    stem = lambda w: re.sub(r'(ing|ed|es|s|e|y)$', '', w) if len(w) > 4 else w                                          # noqa: E731
    same = lambda a, b: a == b or stem(a) == stem(b)                                                                     # noqa: E731
    for r in rows():
        name, more = re.findall(r'[a-z0-9-]+', r['name'].lower()), r['words'].lower().split()
        s = sum(2 * any(same(w, q) for q in name) + any(same(w, q) for q in more) for w in W)
        if s:
            out.append((s, r))
    out.sort(key=lambda q: -q[0])
    return [r for s, r in out if s >= .3 * out[0][0]][:n]


def near(name):
    """For a plan's fault: what the writer may have meant."""
    return ', '.join(r['name'] for r in find(name, 4)) or 'nothing like it in the store'


def add(file, name, kind, words, who, film):
    R = rows()
    if get(name):
        raise SystemExit(f'sounds: "{name}" is there already (number {get(name)["no"]}): another name, or `used`')
    if who not in WHO:
        raise SystemExit(f'sounds: --from is one of {", ".join(WHO)}')
    kinds = list(dict.fromkeys(r['kind'] for r in R))
    if kind not in kinds:
        raise SystemExit('sounds: --kind is one of: ' + '; '.join(kinds))
    data = open(file, 'rb').read()
    for r in R:
        if open(os.path.join(STORE, r['file']), 'rb').read() == data:
            raise SystemExit(f'sounds: this very file is number {r["no"]}, "{r["name"]}": `used` instead')
    out = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-') + os.path.splitext(file)[1].lower()
    shutil.copy(file, os.path.join(STORE, out))
    R.append(dict(no=max(int(r['no']) for r in R) + 1, kind=kind, name=name, words=words, films=film, file=out, **{'from': who}))
    save(R)
    print(f'number {R[-1]["no"]}: {name}')


def used(name, film):
    R, r = rows(), get(name)
    if not r:
        raise SystemExit(f'sounds: no "{name}": {near(name)}')
    for q in R:
        if q['no'] == r['no'] and film not in q['films'].split(', '):
            q['films'] = film if q['films'] == '-' else f'{q["films"]}, {film}'
    save(R)


def _font(n):
    from PIL import ImageFont
    import body
    return ImageFont.truetype(body.SANS, n)


def _clip(r):
    """Its first LONG seconds from where it really starts, all at one loudness."""
    import numpy as np
    import audiokit as MA
    import filmkit
    x = MA.load(os.path.join(STORE, r['file']))
    a = max(0, int((filmkit.onset(x, MA.SR) - .08) * MA.SR))
    x = x[a:a + int(LONG * MA.SR)].copy()
    e = min(len(x) // 3, int(.25 * MA.SR))
    if len(x) > LONG * MA.SR - 2:
        x[-e:] *= np.linspace(1, 0, e)
    loud = np.sqrt(np.sort(x ** 2)[-max(1, len(x) // 4):].mean())
    return x * min(.16 / max(loud, 1e-6), .9 / max(np.abs(x).max(), 1e-6))


def reel(out, only=()):
    import tempfile
    from concurrent.futures import ThreadPoolExecutor
    import numpy as np
    from PIL import Image, ImageDraw
    import audiokit as MA
    R = [r for r in rows() if not only or r['no'] in only]
    with ThreadPoolExecutor(4) as ex:
        X = list(ex.map(_clip, R))
    fps, T = 10, []
    with tempfile.TemporaryDirectory() as d:
        lines, track = [], []
        for i, (r, x) in enumerate(zip(R, X)):
            n = int(np.ceil((max(len(x) / MA.SR, 1.1) + .45) * fps))
            y = np.zeros(int(n / fps * MA.SR))
            y[int(.2 * MA.SR):][:len(x)] = x[:len(y) - int(.2 * MA.SR)]
            track.append(y)
            T.append(n / fps)
            im = Image.new('RGB', (720, 1280), (244, 240, 230))
            q = ImageDraw.Draw(im)
            q.text((360, 250), r['kind'], font=_font(34), fill=(120, 110, 100), anchor='mm')
            q.text((360, 520), r['no'], font=_font(210), fill=(178, 24, 52), anchor='mm')
            size = 66
            while q.textlength(r['name'], font=_font(size)) > 640:
                size -= 2
            q.text((360, 720), r['name'], font=_font(size), fill=(30, 28, 28), anchor='mm')
            film = 'in no posted film' if r['films'] == '-' else r['films']
            for k, ln in enumerate([film] if len(film) < 40 else [film[:film.rfind(', ', 0, 40) + 1], film[film.rfind(', ', 0, 40) + 2:]]):
                q.text((360, 820 + 44 * k), ln, font=_font(32), fill=(90, 84, 80), anchor='mm')
            q.text((360, 1000), WHO[r['from']], font=_font(30), fill=(120, 110, 100), anchor='mm')
            im.save(os.path.join(d, f'{i}.png'))
            lines.append(f"file '{i}.png'\nduration {n / fps}\n")
        open(os.path.join(d, 'l.txt'), 'w').write(''.join(lines) + f"file '{len(R) - 1}.png'\n")
        MA.write_wav(os.path.join(d, 's.wav'), np.concatenate(track))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(d, 'l.txt'), '-i', os.path.join(d, 's.wav'), '-r', str(fps), '-c:v', 'libx264', '-preset', 'veryfast',
                        '-pix_fmt', 'yuv420p', '-crf', '24', '-c:a', 'aac', '-b:a', '128k', '-t', str(sum(T)), '-movflags', '+faststart', out], check=True)
    print(f'{len(R)} sounds, {sum(T):.0f} s, {os.path.getsize(out) / 1e6:.1f} MB: {out}')


def sheet(out):
    from PIL import Image, ImageDraw
    R = rows()
    kinds = list(dict.fromkeys(r['kind'] for r in R))
    im = Image.new('RGB', (1080, 60 + 44 * len(R) + 92 * len(kinds)), (244, 240, 230))
    q, y = ImageDraw.Draw(im), 30
    for k in kinds:
        q.text((40, y + 24), k, font=_font(38), fill=(178, 24, 52))
        y += 84
        for r in (r for r in R if r['kind'] == k):
            q.text((100, y), r['no'], font=_font(28), fill=(120, 110, 100), anchor='ra')
            q.text((124, y), r['name'], font=_font(28), fill=(30, 28, 28))
            size = 24
            t = 'in no posted film' if r['films'] == '-' else r['films']
            while q.textlength(t, font=_font(size)) > 500:
                size -= 1
            q.text((1050, y + 3), t, font=_font(size), fill=(110, 102, 96), anchor='ra')
            y += 44
        y += 8
    im.save(out)
    print(out, im.size)


if __name__ == '__main__':
    a = sys.argv[1:]
    o = {a[i][2:]: a[i + 1] for i in range(len(a) - 1) if a[i].startswith('--')}
    p = [q for i, q in enumerate(a) if not q.startswith('--') and not (i and a[i - 1].startswith('--'))]
    if p[:1] == ['find'] and len(p) > 1:
        F = find(' '.join(p[1:]))
        for r in F:
            print(f'{r["no"]:>4}  {r["name"]}  ({WHO[r["from"]]}; {r["films"]})')
        print('' if F else 'nothing fits: ask Sam for it')
    elif p[:1] == ['add'] and len(p) == 3 and {'kind', 'words', 'from', 'film'} <= set(o):
        add(p[1], p[2], o['kind'], o['words'], o['from'], o['film'])
    elif p[:1] == ['used'] and len(p) == 2 and 'film' in o:
        used(p[1], o['film'])
    elif p[:1] == ['reel'] and len(p) > 1:
        reel(p[1], p[2:])
    elif p[:1] == ['sheet'] and len(p) == 2:
        sheet(p[1])
    else:
        raise SystemExit(__doc__)
