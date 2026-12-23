#!/usr/bin/env python3
"""kitlist: what a script needs, as HAVE / ADAPT / NEW, filled by READING the kit catalogue, never by matching words
(cost-cutting jobs B and C, Sam's Y, 23 Dec: "he gets one list: what we have, what we can adapt, what is new").

WHY: the start of a film matched every brief line, dialogue too, against the catalogue by its words. Patriot Christmas
got "mothers: nothing fits" and, for "little boy", a dark jacket sleeve. Meaning needs a reader: the planning chat reads
guides/kit-catalogue.md whole, once (3 reads), and fills one table. This tool writes the empty table, checks the filled
one (a file that is not there, a brief line nobody answered, an ADAPT that does not say what changes) and prints
the list for Sam in plain words, with no prices (none until three films are measured on the meter: meter.py).

MAP
  blank() .... the numbered brief and the empty table, under HEAD in the film's notes (kitfilm.lookups calls it)
  rows() ..... the filled table: brief line numbers, thing, status, files, what changes / nearest looked at
  faults() ... what is wrong with it (handover end lists them for a film that has the table)
  sam() ...... the one list for Sam
  score() .... replay: a list filled from a past script against what that film really used (notes/learn/kit-list)

    python3 source/kitlist.py check FILM      python3 source/kitlist.py sam FILM      python3 source/kitlist.py test
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CATALOGUE = os.path.join(ROOT, 'guides', 'kit-catalogue.md')
HEAD = '## What we have, can adapt, must build'
COLS = '| brief lines | thing (in Sam\'s kind of words) | HAVE / ADAPT / NEW / NONE | file | what changes, or the nearest piece looked at |'
HOW = ('(Fill this by READING, before any question to Sam: read guides/kit-catalogue.md whole, once, in three Reads (limit 100 '
       'each time), then guides/pose-gallery.md\'s table. One row per person, garment, hair, place, prop, pose, move, '
       'group and effect; also each reaction, exit and hand-over of a thing, and each side a known face is seen from '
       '(replayed on three past scripts, those were the ones missed). HAVE: as it is; ADAPT: say what changes; NEW: name the nearest piece you looked at; NONE: '
       'lines with nothing to draw (dialogue, rules), e.g. "12-30". Every numbered line is answered. Then `python3 '
       'source/kitlist.py check FILM`, and `sam FILM` prints the list that goes to Sam with the script. No prices.)')
STATUS = ('HAVE', 'ADAPT', 'NEW', 'NONE')


def _notes(film, notes_dir=None):
    return os.path.join(notes_dir or os.path.join(ROOT, 'notes'), film.replace('_', '-') + '.md')


def blank(brief):
    """The lines for the film's notes."""
    return ['', HEAD, HOW] + [f'{i}. {w}' for i, w in enumerate(brief, 1)] + ['', COLS, '|---|---|---|---|---|', '']


def _part(text):
    at = text.rfind(HEAD)
    if at < 0:
        return None
    end = text.find('\n## ', at + 5)
    return text[at:end if end > 0 else len(text)]


def _nums(cell):
    out = set()
    for a, b in re.findall(r'(\d+)(?:\s*-\s*(\d+))?', cell):
        out |= set(range(int(a), int(b or a) + 1))
    return out


def rows(text):
    """[(numbers, thing, status, files, note)]; the numbered brief lines as {n: words}."""
    part = _part(text) or ''
    brief = {int(n): w for n, w in re.findall(r'^(\d+)\. (.+)$', part, re.M)}
    out = []
    for ln in part.splitlines():
        if not ln.startswith('|') or ln.startswith(('| brief lines', '|---', '| ---')):
            continue
        c = [x.strip() for x in ln.strip().strip('|').split('|')] + [''] * 5
        if c[1] or c[2]:
            out.append((_nums(c[0]), c[1], c[2].upper(), re.findall(r'[\w./-]+\.(?:py|txt|md)', c[3]), c[4]))
    return out, brief


def faults(film, notes_dir=None, catalogue=None):
    p = _notes(film, notes_dir)
    if not os.path.exists(p):
        return []
    text = open(p, encoding='utf-8').read()
    if _part(text) is None:
        return []                                     # a film begun before 23 Dec
    rs, brief = rows(text)
    if not rs:
        return [f'KIT LIST: the table under "{HEAD[3:]}" is empty: read guides/kit-catalogue.md whole and fill it']
    known = catalogue if catalogue is not None else open(CATALOGUE, encoding='utf-8').read()
    for extra in ('pose-gallery.md', 'acting-set.md'):
        g = os.path.join(ROOT, 'guides', extra)
        known += open(g, encoding='utf-8').read() if catalogue is None and os.path.exists(g) else ''
    out, seen = [], set()
    for nums, thing, st, files, note in rs:
        seen |= nums
        if st not in STATUS:
            out.append(f'KIT LIST: "{thing}": say HAVE, ADAPT, NEW or NONE (it says "{st}")')
        if st in ('HAVE', 'ADAPT'):
            if not files:
                out.append(f'KIT LIST: "{thing}" is {st} but names no file')
            for f in files:
                if not any(os.path.exists(os.path.join(ROOT, d, f)) for d in ('', 'source', 'story', 'guides')):
                    out.append(f'KIT LIST: "{thing}": {f} does not exist')
                elif os.path.basename(f) not in known:
                    out.append(f'KIT LIST: "{thing}": {f} is not in the catalogue: is it really a shared piece?')
        if st in ('ADAPT', 'NEW') and not note:
            out.append(f'KIT LIST: "{thing}": ' + ('say what changes' if st == 'ADAPT' else
                                                  'name the nearest piece you looked at'))
    left = sorted(set(brief) - seen)
    if left:
        out.append('KIT LIST: brief lines nobody answered: ' + '; '.join(f'{n} "{brief[n][:50]}"' for n in left[:8])
                   + (f' and {len(left) - 8} more' if len(left) > 8 else ''))
    return out


def sam(film, notes_dir=None):
    rs, _ = rows(open(_notes(film, notes_dir), encoding='utf-8').read())
    out = []
    for st, head in (('HAVE', 'We have'), ('ADAPT', 'We can adapt'), ('NEW', 'New, to build')):
        mine = [(t, n) for _, t, s, _, n in rs if s == st]
        if mine:
            out += [f'**{head}:**'] + [f'- {t}' + (f' ({n})' if st == 'ADAPT' else '') for t, n in mine]
    return '\n'.join(out)


def score(mine, truth):
    """mine: {thing: status}; truth: {thing: status} (what the film really did). (right, wrong lines)."""
    bad = [f'{k}: list said {mine.get(k, "nothing")}, the film: {v}' for k, v in truth.items() if mine.get(k) != v]
    return len(truth) - len(bad), bad


def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    brief = ['Little boy on Santa\'s lap', 'Mothers and fathers queue', 'Boy: "I want a train"']
    cat = 'a child `source/people.py` ... places `source/places.py`'
    head = '\n'.join(['# Notes'] + blank(brief))
    put = lambda body: open(os.path.join(d, 'kt.md'), 'w').write(head + body + '\n\n## Notes\n| 9 | x |\n')
    bad = []
    put('')
    if len(faults('kt', d, cat)) != 1:
        bad.append('an empty table passed')
    put('| 1 | little boy | HAVE | source/people.py | |\n| 2 | the queue | ADAPT | source/people.py | winter coats |\n'
        '| 1 | Santa\'s chair | NEW | | nearest: the armchair |\n| 3 | talk | NONE | | |')
    if faults('kt', d, cat):
        bad.append(f'a good list refused: {faults("kt", d, cat)}')
    if 'winter coats' not in sam('kt', d) or 'talk' in sam('kt', d) or '.py' in sam('kt', d) or '%' in sam('kt', d):
        bad.append('Sam\'s list wrong: ' + sam('kt', d))
    put('| 1 | little boy | HAVE | source/nothere.py | |\n| 1 | queue | ADAPT | source/ledger.py | |\n| 1 | chair | MAYBE | | |')
    f = ' '.join(faults('kt', d, cat))
    for want in ('nothere.py does not exist', 'ledger.py is not in the catalogue', 'say what changes', 'MAYBE',
                 'nobody answered: 2'):
        if want not in f:
            bad.append(f'missed: {want}')
    return not bad, '; '.join(bad) or ('an empty list, a missing file, an unlisted piece, an unexplained change and an '
                                       'unanswered brief line are each named; Sam\'s list has no files and no prices')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['test']:
        ok, say = selftest()
        print(('OK: ' if ok else 'FAILED: ') + say)
        sys.exit(not ok)
    elif a[:1] == ['check'] and len(a) > 1:
        print('\n'.join(faults(a[1])) or 'kit list: complete')
    elif a[:1] == ['sam'] and len(a) > 1:
        print(sam(a[1]))
    else:
        print(__doc__)
