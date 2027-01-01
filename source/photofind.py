#!/usr/bin/env python3
"""MAP  photofind: real photos to draw from, found in our own list, so no website can refuse the search (Sam, 1 Jan: "You often struggle with Wikimedia ...
There is probably a better way"). FIRST choice for any reference that is not one named person or place: feelings, poses, clothes, tools, rooms, animals, vehicles.

    python3 source/photofind.py "WORDS" OUT_DIR [N]     N photos (default 24) into OUT_DIR, with sheet.jpg (numbered) and credits.txt
    python3 source/photofind.py "WORDS" --list [N]      only what the list says of them; nothing is fetched

WORDS: every word must be in the photo's description or title; a|b means either; -word means not. Words are matched from their start: smil finds smiling.
The list (source/data/photos/openimages.tsv.xz) is 167,000 photos of Google's Open Images, validation and test sets: pictures listed as CC BY 2.0, each with a
sentence said by a person who looked at it (Localized Narratives, CC BY 4.0, Pont-Tuset and others 2020). The pictures come from its open store, which does
not count requests. It does NOT know who anybody is: for a named person or place, news pages first, then source/wikifetch.py.
For looking at, and drawing fresh: a photo shown in a film needs its line from credits.txt, and its licence checked on its own page."""
import lzma
import os
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = os.path.join(HERE, 'data', 'photos', 'openimages.tsv.xz')
STORE = 'https://open-images-dataset.s3.amazonaws.com/{}/{}.jpg'
SETS = {'v': 'validation', 't': 'test'}


def find(words, n=24):
    """[(set, id, turn, page, who, title, sentence)], the shortest sentence first: a photo of one thing is described in few words."""
    want, no = [], []
    for w in words.lower().split():
        (no if w[0] == '-' and len(w) > 1 else want).append(re.compile(r'\b(?:' + '|'.join(re.escape(a) for a in w.lstrip('-').split('|') if a) + ')'))
    out = []
    with lzma.open(LIST, 'rt', encoding='utf-8') as f:
        for line in f:
            r = line.rstrip('\n').split('\t')
            t = (r[5] + ' ' + r[6]).lower()
            if all(w.search(t) for w in want) and not any(w.search(t) for w in no):
                out.append(r)
    seen, one = set(), []
    for r in sorted(out, key=lambda r: len(r[6])):
        if r[1] not in seen:
            seen.add(r[1]); one.append(r)
    return one[:n], len(one)


def fetch(rows, out, wide=900):
    from PIL import Image, ImageDraw, ImageOps
    import io
    os.makedirs(out, exist_ok=True)

    def one(a):
        k, r = a
        try:
            im = Image.open(io.BytesIO(urllib.request.urlopen(STORE.format(SETS[r[0]], r[1]), timeout=25).read())).convert('RGB')
            im = im.rotate(int(r[2]), expand=True) if r[2] not in ('', '0') else ImageOps.exif_transpose(im)
            im.thumbnail((wide, wide)); im.save(f'{out}/{k:02d}.jpg', quality=90)
            return k, im
        except Exception as e:                                  # said, never passed over
            print(f'{k:02d} could not be fetched: {str(e)[:80]}'); return k, None
    with ThreadPoolExecutor(6) as P:
        got = [x for x in P.map(one, enumerate(rows)) if x[1] is not None]
    with open(f'{out}/credits.txt', 'w', encoding='utf-8') as f:
        f.writelines(f'{k:02d} "{r[5]}" by {r[4]}, CC BY 2.0 as listed, https://www.flickr.com/photos/{r[3]} | {r[6]}\n' for k, r in enumerate(rows))
    if got:
        c, s = 8, 300
        S = Image.new('RGB', (c * s, s * -(-len(got) // c)), (30, 30, 30)); D = ImageDraw.Draw(S)
        for j, (k, im) in enumerate(got):
            t = im.copy(); t.thumbnail((s - 4, s - 4)); x, y = j % c * s, j // c * s; S.paste(t, (x, y))
            D.text((x + 5, y + 3), str(k), fill='yellow', stroke_width=3, stroke_fill='black', font_size=26)
        S.save(f'{out}/sheet.jpg', quality=88)
    return len(got)


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    rows, all_ = find(sys.argv[1], n)
    print(f'{all_} photos match "{sys.argv[1]}"' + ('' if all_ else ': try fewer words, or other words for it (a|b)'))
    if sys.argv[2] == '--list':
        for r in rows:
            print(r[1], '|', r[5][:40], '|', r[6][:150])
    elif rows:
        print(fetch(rows, sys.argv[2]), 'fetched:', f'{sys.argv[2]}/sheet.jpg')
