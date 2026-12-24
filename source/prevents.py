#!/usr/bin/env python3
"""MAP  prevents: a tool job names the past notes it would have prevented, tried on those saved cases, before it starts; the
job that would have prevented most goes first (cost-cutting job H, Sam's Y, 23 Dec).

  notes() ....... every note Sam gave that a film's Notes table keeps: {(film, id): (shot, words, choice?)}. A number used twice in
                  one table is 3, 3b, 3c.
                  Also Sam's own logged messages, a line each, as film `said`, id CHAT@TIME.N (Dumbsday's notes sit in no
                  table), and the archived tables.
  table ......... notes/tool-jobs.tsv: job, state (plan, running, built, dropped), film, note, caught (yes, no, untried), how.
                  `how` is what was run on the saved case and what it said: a guess is `untried`.
  fault() ....... why a job may not start yet (None: it may): it names no note, a named note is not in the film's table,
                  a case is untried, or none was caught. A choice of Sam's is not a mistake and does not count.
  rank() ........ the planned jobs, most caught first; a note given twice in different rounds is two notes.
  lines() ....... what handover.py start prints for a job's notes file (nothing for a film).

    python3 source/prevents.py find WORDS...                       past notes holding any of the words, with their ids
    python3 source/prevents.py add JOB FILM ID yes|no|untried "how"  a case for a job (again: replaced)
    python3 source/prevents.py state JOB plan|running|built|dropped
    python3 source/prevents.py rank                                planned jobs, best first, and what each still lacks
    python3 source/prevents.py check JOB
"""
import csv
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TABLE = os.path.join(ROOT, 'notes', 'tool-jobs.tsv')
COLS = ['job', 'state', 'film', 'note', 'caught', 'how']
STATES, CAUGHT = ('plan', 'running', 'built', 'dropped'), ('yes', 'no', 'untried')


def notes(root=ROOT):
    out = {}
    for p in sorted(glob.glob(os.path.join(root, 'notes', '*.md')) + glob.glob(os.path.join(root, 'notes', 'archive', '*.md'))):
        film, head = os.path.basename(p)[:-3], None
        if film.startswith('_'):
            continue
        for ln in open(p, encoding='utf-8', errors='replace'):
            if not ln.startswith('|'):
                head = None
                continue
            c = [x.strip() for x in re.split(r'(?<!\\)\|', ln.strip().strip('|'))]
            low = [x.lower() for x in c]
            if low[0] == '#' and 'note' in low and ('should have caught' in low or 'tool that let it through' in low):
                head = low
                continue
            if not head or not re.match(r'\d+', c[0]) or len(c) < len(head) - 1:
                continue
            i, words = c[0], c[head.index('note')]
            k, n = i, 1
            while (film, k) in out:
                n += 1
                k = i + 'abcdefghij'[n - 1]
            line = c[head.index('line')] if 'line' in head else ''
            out[(film, k)] = (c[head.index('shot')] if 'shot' in head else '', words, line.lower().startswith('choice'))
    for p in sorted(glob.glob(os.path.join(root, 'notes', 'ledger', 'sam', '*.md'))):
        chat, when, n = os.path.basename(p)[:-3], '', 0
        for ln in open(p, encoding='utf-8', errors='replace'):
            m = re.match(r'### (\S+)', ln)
            if m:
                when, n = m.group(1), 0
            elif when and ln.strip() and not ln.startswith('(handover log'):
                n += 1
                out[('said', f'{chat}@{when}.{n}')] = (when[:10], ln.strip(), False)
    return out


def table(path=None):
    path = path or TABLE
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader((x for x in f if not x.startswith('#')), delimiter='\t'))


def save(rows, path=None):
    with open(path or TABLE, 'w', encoding='utf-8') as f:
        f.write("# Tool jobs and the past notes each would have prevented, tried on the saved cases (source/prevents.py; Sam's Y, 23 Dec)\n")
        w = csv.DictWriter(f, COLS, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def cases(job, rows):
    return [r for r in rows if r['job'] == job and r['film']]


def counted(job, rows, known):
    return [r for r in cases(job, rows) if r['caught'] == 'yes' and (r['film'], r['note']) in known
            and not known[(r['film'], r['note'])][2]]


def fault(job, rows=None, known=None):
    rows, known = table() if rows is None else rows, notes() if known is None else known
    mine = cases(job, rows)
    if not mine:
        return 'it names no past note it would have prevented (prevents.py find WORDS, then add)'
    bad = [f'{r["film"]} {r["note"]}' for r in mine if (r['film'], r['note']) not in known]
    if bad:
        return 'not in the films\' Notes tables: ' + ', '.join(bad)
    todo = [f'{r["film"]} {r["note"]}' for r in mine if r['caught'] == 'untried']
    if todo:
        return 'not tried yet on: ' + ', '.join(todo)
    if not counted(job, rows, known):
        return 'tried, and it would have prevented none of them'
    return None


def rank(rows=None, known=None):
    rows, known = table() if rows is None else rows, notes() if known is None else known
    jobs = sorted({r['job'] for r in rows if r['state'] == 'plan'})
    return sorted(((len(counted(j, rows, known)), j, fault(j, rows, known)) for j in jobs), key=lambda x: (x[2] is not None, -x[0], x[1]))


def lines(notes_path, rows=None, known=None):
    """For handover.py start: a job's page only (a film has a Notes table or a story)."""
    job = os.path.basename(notes_path or '')[:-3]
    if not job.endswith('-job'):
        return []
    rows = table() if rows is None else rows
    if any(r['job'] == job and r['state'] in ('running', 'built') for r in rows):
        return []
    why = fault(job, rows, known)
    if why:
        return [f'TOOL JOB, before building ({job}): {why}. Sam, 23 Dec: a tool job names the past notes it would have prevented, tried on '
                'those saved cases, before it starts (source/prevents.py). A job that is no tool (a set, a cast, costs): '
                f'`prevents.py state {job} running` and say so in its page.']
    first = [j for n, j, w in rank(rows, known) if w is None]
    if first and first[0] != job and job in first:
        return [f'TOOL JOB: {first[0]} would have prevented more of Sam\'s notes than {job}; it goes first unless Sam chose this one.']
    return []


def main(a):
    if not a:
        print(__doc__)
        return 1
    rows = table()
    if a[0] == 'find':
        for (f, i), (shot, w, ch) in notes().items():
            if any(x.lower() in w.lower() for x in a[1:]):
                print(f'{f} {i} [{shot}]{" (choice)" if ch else ""}: {w[:220]}')
    elif a[0] == 'add' and len(a) == 6 and a[4] in CAUGHT:
        job, film, i, got, how = a[1:]
        if (film, i) not in notes():
            sys.exit(f'prevents: no note {i} in the Notes table of {film}')
        if got != 'untried' and len(how.split()) < 4:
            sys.exit('prevents: say what was run on the saved case and what it said')
        state = next((r['state'] for r in rows if r['job'] == job), 'plan')
        rows = [r for r in rows if not (r['job'] == job and (r['film'], r['note']) in ((film, i), ('', '')))]
        save(rows + [dict(job=job, state=state, film=film, note=i, caught=got, how=how)])
    elif a[0] == 'state' and len(a) == 3 and a[2] in STATES:
        mine = [r for r in rows if r['job'] == a[1]] or [dict(job=a[1], state='', film='', note='', caught='', how='')]
        for r in mine:
            r['state'] = a[2]
        save([r for r in rows if r['job'] != a[1]] + mine)
    elif a[0] == 'rank':
        for n, j, why in rank(rows):
            print(f'{j}: would have prevented {n}' + (f'; may not start: {why}' if why else ''))
    elif a[0] == 'check' and len(a) == 2:
        why = fault(a[1], rows)
        print(f'{a[1]}: ' + (why or 'may start'))
        return 1 if why else 0
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
