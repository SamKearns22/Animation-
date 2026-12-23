#!/usr/bin/env python3
"""The process breakdown's numbers, rebuilt from the cost records (Sam's Y, 2 Dec).

MAP
  the document ..... notes/process-breakdown.md: the hand-written part (stages, tools, ratings by judgement) and,
                     between the NUMBERS markers, the part this tool rewrites from notes/ledger/*.json
  kinds ............ notes/ledger/kinds.tsv: which record is a film, which is process work (costed apart, never part of
                     a film's 15%, Sam 2 Dec), and the line each process job adds into; unlisted records are guessed
                     and named so a chat lists them
  build() .......... the tables: each film (dates, plan, spent, chats, notes, repeated notes, how much has a stage),
                     cost per stage per film with its worked-out Low/Medium/High usage, process jobs on their own lines
                     (and the last 7 days), cost per account (A, B, C)
  rating_lines() ... where a worked-out usage rating differs from the one written in the document's at-a-glance table:
                     the chat rechecks those by judgement (and the effectiveness ratings from the film's notes)
  when ............. at each film's end (kitfilm.py lessons runs it) and weekly for process work (handover.py start
                     says when the numbers are over 7 days old); then the chat sends Sam the file in the chat
  test ............. selftest() (kittest process_numbers_rebuilt)

    python3 source/costbook.py            rebuild the numbers in notes/process-breakdown.md, print what to recheck
    python3 source/costbook.py --dry      print the numbers, change nothing
"""
import glob
import json
import os
import re
import sys
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ledger  # noqa: E402
import meter  # noqa: E402

DOC = os.path.join(ROOT, 'notes', 'process-breakdown.md')
KINDS = os.path.join(ROOT, 'notes', 'ledger', 'kinds.tsv')
START, END = '<!-- NUMBERS: rebuilt by source/costbook.py; do not edit by hand -->', '<!-- /NUMBERS -->'
STAGE_TITLES = ('The script arrives', 'Planning and questions', 'Acting notes and group ideas', 'Reference photos',
                'Learning something new first', 'Cast', 'Sets and props', 'Shot board', 'Building the movement',
                'Fresh-eye critique', 'Pre-flight checks', 'Animatic', 'Notes rounds', 'Final and posting',
                'Process work')
STALE_DAYS = 7


def usage_rating(pct):
    """The document's usage scale, per film as a share of a week: Low under 1%, Medium 1-5%, High over 5%."""
    return 'Low' if pct < 1 else ('Medium' if pct <= 5 else 'High')


def kinds(path=KINDS):
    out = {}
    if os.path.exists(path):
        for ln in open(path, encoding='utf-8'):
            f = ln.rstrip('\n').split('\t')
            if ln.startswith('#') or len(f) < 2:
                continue
            out[f[0]] = (f[1], f[2] if len(f) > 2 else f[0])
    return out


def _guess(name, notes_dir):
    try:
        import kitfilm
        return 'film' if kitfilm.begun(name, notes_dir) else 'process'
    except Exception:
        return 'process'


def records(ledger_dir=None, kinds_path=KINDS, notes_dir=None):
    """Every cost record with chats: (name, kind, title, data). Unlisted names are guessed (third item of the
    returned pair lists them)."""
    k, guessed, out = kinds(kinds_path), [], []
    for p in sorted(glob.glob(os.path.join(ledger_dir or ledger.DIR, '*.json'))):
        name = os.path.basename(p)[:-5]
        try:
            d = json.load(open(p, encoding='utf-8'))
        except Exception:
            continue
        if not d.get('chats'):
            continue
        if name in k:
            kind, title = k[name]
        else:
            kind, title = _guess(name, notes_dir), name
            guessed.append(f'{name} ({kind})')
        out.append((name, kind, title, d))
    return out, guessed


def _cost(c):
    return c.get('cost') or 0.0


def build(ledger_dir=None, kinds_path=KINDS, notes_dir=None, today=None):
    """All the numbers, as a dict (films, stages, process, accounts, guessed)."""
    today = today or date.today()
    recs, guessed = records(ledger_dir, kinds_path, notes_dir)
    films, process, accounts = {}, {}, {}
    stage_cost = {s: {} for s in ledger.STAGES}     # stage -> {film title: % of a week}
    week_ago = str(today - timedelta(days=7))
    for name, kind, title, d in recs:
        for c in d['chats']:
            a = c.get('account') or 'not recorded'
            acc = accounts.setdefault(a, [0, 0.0])
            acc[0] += 1
            acc[1] += _cost(c)
        if kind == 'film':
            f = films.setdefault(title, {'chats': 0, 'cost': 0.0, 'notes': 0, 'repeats': 0, 'staged': 0.0,
                                         'first': '9999', 'last': '', 'estimate': 0.0, 'process': 0.0})
            f['estimate'] = max(f['estimate'], d.get('estimate') or 0.0)
            for c in d['chats']:
                st = ledger.stage_name(c.get('stage'))
                if st == 'process':                  # process work done inside a film's chat: costed apart
                    process.setdefault('Process work inside film chats', []).append((title, c))
                    f['process'] += _cost(c)
                    continue
                f['chats'] += 1
                f['cost'] += _cost(c)
                f['notes'] += c.get('notes') or 0
                f['repeats'] += len(c.get('repeats') or [])
                f['first'], f['last'] = min(f['first'], c['date']), max(f['last'], c['date'])
                if st:
                    f['staged'] += _cost(c)
                    stage_cost[st][title] = stage_cost[st].get(title, 0.0) + _cost(c)
        elif kind == 'process':
            for c in d['chats']:
                process.setdefault(title, []).append((name, c))
    stages = []
    for i, s in enumerate(ledger.STAGES[:-1]):
        per = stage_cost[s]
        avg = sum(per.values()) / len(per) if per else None
        stages.append({'n': i + 1, 'stage': s, 'title': STAGE_TITLES[i], 'films': len(per),
                       'avg': avg, 'rating': usage_rating(avg) if per else ''})
    proc = []
    for title, rows in process.items():
        dates = [c['date'] for _, c in rows]
        proc.append({'job': title, 'chats': len(rows), 'cost': sum(_cost(c) for _, c in rows),
                     'first': min(dates), 'last': max(dates),
                     'week': sum(_cost(c) for _, c in rows if c['date'] >= week_ago)})
    proc.sort(key=lambda r: -r['cost'])
    names = {name: title for name, _, title, _ in recs}
    return {'films': films, 'stages': stages, 'process': proc, 'accounts': accounts, 'guessed': guessed,
            'today': str(today), 'meter': meter.lines(meter.measured(), lambda j: names.get(j, j))}


def _p(x):
    return f'{x:.0f}%' if x >= 10 else f'{x:.1f}%'


def _d(a, b):
    fa, fb = date.fromisoformat(a), date.fromisoformat(b)
    return f'{fa.day} {fa:%b}' if a == b else f'{fa.day}-{fb.day} {fb:%b}' if fa.month == fb.month else \
        f'{fa.day} {fa:%b}-{fb.day} {fb:%b}'


def render(n):
    """The NUMBERS part of the document, in markdown."""
    L = [START, '## The numbers, rebuilt from the cost records', '',
         f'_Rebuilt {n["today"]} from every chat\'s record, on every account. Work on the process between films is counted on its own and never toward a film\'s 15% '
         '(Sam, 2 Dec). The ratings in the stage pages above are judged by a chat each time these numbers change; '
         'the worked-out usage below is only a guide for that._', '',
         '### Real cost, read off the weekly meter', '',
         'The app\'s own weekly percentage on each account, recorded since 23 Dec 2026. A rise while two jobs ran at '
         'once is shown as shared, never split by guess.', ''] + n['meter'] + ['',
         '### Films: our own estimates', '',
         '**Every percentage from here down is our own estimate, good only for comparing one chat with another. It has '
         'often been wrong and is not the real cost (Sam, 23 Dec).**', '',
         '| Film | Dates | Planned (estimate) | Spent (estimate) | Chats | Notes from Sam | Notes given before | Cost with a stage named |',
         '| --- | --- | --- | --- | --- | --- | --- | --- |']
    for t, f in sorted(n['films'].items(), key=lambda x: x[1]['first']):
        L.append(f'| {t} | {_d(f["first"], f["last"])} | {_p(f["estimate"]) if f["estimate"] else "none"} | '
                 f'{_p(f["cost"])} | {f["chats"]} | {f["notes"] or "not counted"} | {f["repeats"] or "not counted"} | '
                 f'{_p(100 * f["staged"] / f["cost"]) if f["cost"] else "-"} |')
    tot = sum(f['cost'] for f in n['films'].values())
    nf = len(n['films']) or 1
    L += ['', f'All films, by the same estimate: {_p(tot)} of a week, about {_p(tot / nf)} each against the 15% aim.', '',
          '### Cost per stage', '',
          'Only chats whose stage was written down count here; older chats were often written down only as "auto".', '',
          '| # | Stage | Films with it recorded | Average per film | Usage, worked out |',
          '| --- | --- | --- | --- | --- |']
    for s in n['stages']:
        L.append(f'| {s["n"]} | {s["title"]} | {s["films"]} | {_p(s["avg"]) if s["avg"] is not None else "-"} | '
                 f'{s["rating"] or "not enough records"} |')
    ptot = sum(r['cost'] for r in n['process'])
    pweek = sum(r['week'] for r in n['process'])
    L += ['', '### Process work between films (on its own line, never part of a film\'s 15%)', '',
          '| Job | Dates | Chats | Cost (share of a week) | In the last 7 days |', '| --- | --- | --- | --- | --- |']
    for r in n['process']:
        L.append(f'| {r["job"]} | {_d(r["first"], r["last"])} | {r["chats"]} | {_p(r["cost"])} | '
                 f'{_p(r["week"]) if r["week"] else "-"} |')
    L += ['', f'All process work: {_p(ptot)} of a week; {_p(pweek)} in the last 7 days.', '',
          '### By account', '', 'A, B and C are Sam\'s three Claude accounts, in the order he began using them.', '',
          '| Account | Chats | Cost |', '| --- | --- | --- |']
    for a, (c, x) in sorted(n['accounts'].items(), key=lambda i: (i[0] == 'not recorded', i[0])):
        L.append(f'| {a} | {c} | {_p(x)} |')
    L += ['', END]
    return '\n'.join(L)


def doc_ratings(text):
    """The usage ratings written in the document's at-a-glance table: {stage number: 'Low'|'Medium'|'High'}."""
    out = {}
    for m in re.finditer(r'^\| (\d+) \| [^|]+\| [^|]+\| (Low|Medium|High) \| (Low|Medium|High) \|', text, re.M):
        out[int(m.group(1))] = m.group(2)
    return out


def rating_lines(n, text):
    """Where the worked-out usage differs from the written one (two or more films recorded): to recheck. A chat that
    judged the written rating right after all leaves '<!-- kept: stage N RATING -->' on that stage's page."""
    written = doc_ratings(text)
    out = []
    for s in n['stages']:
        w = written.get(s['n'])
        if s['films'] >= 2 and w and s['rating'] != w and f'<!-- kept: stage {s["n"]} {w} -->' not in text:
            out.append(f'RECHECK: stage {s["n"]} ({s["title"]}) is written as {w} usage; the records now give '
                       f'{_p(s["avg"])} a film ({s["rating"]}). Judge it again and change the page if it is right.')
    return out


def rebuild(doc=DOC, dry=False, **kw):
    """Rewrite the NUMBERS part of the document; return the lines to print."""
    n = build(**kw)
    text = open(doc, encoding='utf-8').read() if os.path.exists(doc) else ''
    block = render(n)
    if START in text and END in text:
        new = text[:text.index(START)] + block + text[text.index(END) + len(END):]
    else:
        new = text.rstrip('\n') + '\n\n' + block + '\n'
    if not dry:
        with open(doc, 'w', encoding='utf-8') as f:
            f.write(new)
    out = [f'costbook: numbers {"worked out" if dry else "rebuilt"} in {os.path.relpath(doc, ROOT)} '
           f'({len(n["films"])} films, {len(n["process"])} process lines)']
    out += rating_lines(n, new)
    if n['guessed']:
        out.append('KINDS: not in notes/ledger/kinds.tsv, guessed: ' + ', '.join(n['guessed']) +
                   ' (add each as film or process)')
    out.append('costbook: now recheck the Low/Medium/High ratings by judgement and send Sam the file in the chat')
    return out


def stale_line(doc=DOC, today=None):
    """handover.py start: the weekly rebuild for process work, when the numbers are over 7 days old."""
    try:
        m = re.search(r'_Rebuilt (\d{4}-\d\d-\d\d)', open(doc, encoding='utf-8').read())
    except OSError:
        return ''
    if not m:
        return 'costbook: the process breakdown has no numbers yet: python3 source/costbook.py'
    age = ((today or date.today()) - date.fromisoformat(m.group(1))).days
    if age > STALE_DAYS:
        return (f'costbook: the process breakdown\'s numbers are {age} days old (weekly for process work): run '
                'python3 source/costbook.py, recheck the ratings, send Sam the file')
    return ''


def selftest():
    """Two films and a process job in a scratch folder: the numbers come out right, process work stays off the films,
    a stage written as High that the records put at Low is named for a recheck, the weekly reminder fires at 8 days."""
    import tempfile
    d = tempfile.mkdtemp()
    led, nd = os.path.join(d, 'ledger'), os.path.join(d, 'notes')
    os.makedirs(led)
    os.makedirs(nd)
    ch = lambda day, cost, stage, **k: dict({'date': day, 'chat': 'x', 'cost': cost, 'stage': stage, 'notes': 0,
                                             'repeats': []}, **k)
    json.dump({'film': 'f1', 'estimate': 15, 'chats': [ch('2026-12-01', 4, 'cast', account='A', notes=5,
                                                          repeats=['n']),
                                                       ch('2026-12-02', 6, 'auto', account='B'),
                                                       ch('2026-12-02', 3, 'process', account='B')]},
              open(os.path.join(led, 'f1.json'), 'w'))
    json.dump({'film': 'f2', 'estimate': 15, 'chats': [ch('2026-12-02', 0.5, 'cast', account='C')]},
              open(os.path.join(led, 'f2.json'), 'w'))
    json.dump({'film': 'tools', 'chats': [ch('2026-11-20', 7, 'process')]}, open(os.path.join(led, 'tools.json'), 'w'))
    json.dump({'film': 'mystery', 'chats': [ch('2026-12-02', 1, 'auto')]}, open(os.path.join(led, 'mystery.json'), 'w'))
    kp = os.path.join(d, 'kinds.tsv')
    open(kp, 'w').write('# x\nf1\tfilm\tFilm One\nf2\tfilm\tFilm Two\ntools\tprocess\tTool jobs\n')
    doc = os.path.join(d, 'doc.md')
    open(doc, 'w').write('| # | Stage | What | Usage | Effectiveness |\n| 6 | Cast | x | High | Medium |\n')
    lines = rebuild(doc, ledger_dir=led, kinds_path=kp, notes_dir=nd, today=date(2026, 12, 2))
    text = open(doc).read()
    bad = []
    if '| Film One | 1-2 Dec | 15% | 10% | 2 | 5 | 1 | 40% |' not in text:
        bad.append('film row wrong')
    if '| 6 | Cast | 2 | 2.2% | Medium |' not in text:
        bad.append('stage row wrong')
    if '| Tool jobs | 20 Nov | 1 | 7.0% | - |' not in text or 'Process work inside film chats | 2 Dec | 1 | 3.0%' not in text:
        bad.append('process lines wrong')
    if '| B | 2 | 9.0% |' not in text or 'mystery (process)' not in ' '.join(lines):
        bad.append('accounts or guessed record wrong')
    if not any(ln.startswith('RECHECK: stage 6') for ln in lines):
        bad.append('the High-written cast stage was not named for a recheck')
    open(doc, 'a').write('<!-- kept: stage 6 High -->\n')
    if any(ln.startswith('RECHECK') for ln in rebuild(doc, ledger_dir=led, kinds_path=kp, notes_dir=nd)):
        bad.append('a rating a chat judged and kept was named again')
    rebuild(doc, ledger_dir=led, kinds_path=kp, notes_dir=nd, today=date(2026, 12, 2))
    if open(doc).read().count(START) != 1:
        bad.append('a second rebuild doubled the numbers')
    if stale_line(doc, date(2026, 12, 9)) or not stale_line(doc, date(2026, 12, 10)):
        bad.append('the weekly reminder came at the wrong age')
    return not bad, '; '.join(bad) or ('films, stages, process lines (also inside a film chat) and accounts right; a '
                                       'written rating the records contradict is named; rebuild replaces, never adds; '
                                       'weekly reminder after 7 days')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--test']:
        ok, msg = selftest()
        print(('PASS ' if ok else 'FAIL ') + msg)
        sys.exit(0 if ok else 1)
    for ln in rebuild(dry='--dry' in sys.argv):
        print(ln)
