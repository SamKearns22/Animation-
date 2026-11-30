#!/usr/bin/env python3
"""checkverdicts: what each check caught, counted from the answers already written in a film's notes (check audit,
Sam's Y, 30 Nov: "record whether each flag was real or meant, automatically").

A film's notes table answers every flag a check raised: a row whose first cell is the flag's own words (in backticks) or
a mark name (HANDS_OK, ALLOWED_POPS ...), and whose second-last cell says real / chosen / meant / fixed. This reads those
rows live (no second record to keep), so every film that answers its flags builds the count.

MAP
  rows() ....... [(check, flag text, verdict)] for one notes file; verdict real | meant | other
  by_check() ... {check: {'real': n, 'meant': n}} across every film's notes (current and archived)
  main ......... `python3 source/checkverdicts.py` prints the table, worst false-alarm share first
"""
import collections, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKS = ('HANDS_OK', 'ALLOWED_POPS', 'THREE_QUARTER_OK', 'MOVESIZE_OK')
MEANT = ('chosen', 'meant', 'allowed', 'fine', 'left', 'kept')
REAL = ('real', 'fixed', 'redrawn')


def _name(cell):
    c = cell.strip().strip('`*').strip()
    if re.search(r'drawn over|passes through it|pass(?:es)? through', c):
        return 'layers (drawn over)'
    for m in MARKS:
        if c.startswith(m):
            return m.lower()
    return re.split(r'[:\d(]', c, maxsplit=1)[0].strip().lower()[:30]


def rows(path):
    out = []
    for line in open(path, encoding='utf-8', errors='replace'):
        if not line.startswith('|') or line.startswith('|-'):
            continue
        cells = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(cells) < 5 or not (cells[0].startswith('`') or cells[0].startswith(MARKS)):
            continue
        v = cells[-2].lower()
        verdict = 'real' if v.startswith(REAL) else 'meant' if v.startswith(MEANT) else 'other'
        out.append((_name(cells[0]), cells[0][:80], verdict))
    return out


def by_check(root=ROOT):
    c = collections.defaultdict(collections.Counter)
    paths = glob.glob(os.path.join(root, 'notes', '*.md')) + glob.glob(os.path.join(root, 'notes', 'archive', '*.md'))
    for p in paths:
        for name, _flag, verdict in rows(p):
            c[name][verdict] += 1
    return c


def main(argv):
    c = by_check()
    tot = collections.Counter()
    for k, v in sorted(c.items(), key=lambda kv: -sum(kv[1].values())):
        tot.update(v)
        n = sum(v.values())
        print(f'{k:32s} real {v["real"]:3d}  meant {v["meant"]:3d}  other {v["other"]:3d}  false alarms {v["meant"] / n:4.0%}')
    print('all:', dict(tot))


if __name__ == '__main__':
    main(sys.argv[1:])
