#!/usr/bin/env python3
"""rounds: medium effort on the next four notes rounds, and whether Sam then had to give a note again (cost-cutting job
E, Sam's Y, 23 Dec). The rulebook already said medium; nothing set it, and Birthday's notes chat ran on high.

MAP
  is_round() ... an Opus chat being opened on a film to answer Sam's notes (its title, the handover's Next line, the
                 first lines of its opening message); planning and building chats are not
  (the hook) ... chainguard.py sets effort "medium" on such a chat as it is opened; Sam's "override" leaves it alone
  the record ... ledger.py auto writes each chat's own effort (CLAUDE_EFFORT) on its cost row, on every account
  table() ...... each film chat that answered notes since 23 Dec: effort, notes, and how many of them he had to give
                 again in that film's next chats (counted by ledger.count_notes; a possible repeat is read by a person)
  due() ........ handover start says it once four rounds at medium are done: compare them for Sam

    python3 source/rounds.py            the table
    python3 source/rounds.py told       Sam has had the comparison: stop saying it
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NEED, SINCE = 4, '2026-12-23'
TOLD = os.path.join(ROOT, 'notes', 'ledger', 'rounds-told.txt')
NOTES = re.compile(r"\bnotes?[ -]round|\bround of (?:sam's )?notes|\bsam(?:'s|\u2019s)?\s+(?:\w+\s+){0,2}notes?\b(?! file)|"
                   r"\bnotes? on (?:the )?(?:animatic|final|clip|film)", re.I)
OTHER = re.compile(r'\bplan(?:ning)?\b|\bquestions\b|\bshot board\b|\bcast (?:sheet|chat)\b|\bbuild(?:ing)? (?:chat|the)\b|'
                   r"\bwait(?:s|ing)? for sam", re.I)


def is_round(title, prompt, line, film, root=None):
    f = os.path.join(root or ROOT, 'source', (film or '-').replace('-', '_') + '.py')
    if not film or not os.path.exists(f):
        return False                                  # not a film with code yet: nothing to fix
    for words in (title, line, (prompt or '')[:400]):  # the first of these that says what the chat is for decides
        words = words or ''
        a, b = NOTES.search(words), OTHER.search(words)
        if a or b:
            return bool(a) and not (b and b.start() < a.start())
    return False


def table(ledger_dir=None, since=SINCE):
    """[(film, chat, effort, notes, given again later)], oldest first within a film."""
    out = []
    for p in sorted(glob.glob(os.path.join(ledger_dir or os.path.join(ROOT, 'notes', 'ledger'), '*.json'))):
        try:
            d = json.load(open(p, encoding='utf-8'))
        except (ValueError, OSError):
            continue
        film = d.get('film') if isinstance(d, dict) else None
        rows = [c for c in (d.get('chats') or []) if c.get('date', '') >= since] if film else []
        if ledger_dir is None and film and not os.path.exists(os.path.join(HERE, film.replace('-', '_') + '.py')):
            continue
        for i, c in enumerate(rows):
            if not c.get('effort') or c.get('model') != 'opus' or not (c.get('notes') or c.get('notes_auto')):
                continue
            nxt = next((r for r in rows[i + 1:] if r.get('notes') or r.get('notes_auto')), None)
            again = None if nxt is None else max(len(nxt.get('repeats') or []), len(nxt.get('repeats_maybe') or []))
            out.append((film, c.get('sid') or c['chat'], c['effort'], c.get('notes') or c.get('notes_auto'), again))
    return out


def lines(rows):
    out = ['| film | chat | effort | notes answered | possibly given again next time |', '|---|---|---|---|---|']
    for f, c, e, n, a in rows:
        out.append(f'| {f} | {c[-8:]} | {e} | {n} | {"not known yet" if a is None else a} |')
    return out


def due(rows=None, told=TOLD):
    done = [r for r in (table() if rows is None else rows) if r[2] == 'medium' and r[4] is not None]
    if len(done) < NEED or os.path.exists(told):
        return ''
    return (f'ROUNDS: {len(done)} notes rounds are done at medium effort (Sam\'s Y, 23 Dec: four, then compare): run python3 '
            'source/rounds.py, read which notes he really gave again, tell him in two plain lines whether medium held '
            '(back to high if fixes failed), then python3 source/rounds.py told')


def selftest():
    import tempfile
    bad, d = [], tempfile.mkdtemp()
    os.makedirs(os.path.join(d, 'source'))
    open(os.path.join(d, 'source', 'kt_film.py'), 'w').close()
    R = lambda t, p='', ln='': is_round(t, p, ln, 'kt-film', d)
    for t, p, ln, want in (("Kt chat 14", "Sam's notes on animatic 3", '', True),
                           ('Kt chat 11', 'go', "- **Next (Opus, medium; chat 11):** Sam's notes on animatic 3 are mended", True),
                           ('Kt film: notes round 2', '', '', True),
                           ('Kt chat 3: planning', "Sam's notes came with the script", '', False),
                           ('Kt chat 4', '', '- **Next (Opus, high):** build the cast; then Sam\'s notes', False),
                           ('Kt chat 5: animatic', '', '- **Next:** final sent. Waiting for Sam\'s notes', False)):
        if R(t, p, ln) != want:
            bad.append(f'{t!r} / {ln or p!r}: wanted {want}')
    if is_round("Sam's notes", '', '', 'a-tool-job', d):
        bad.append('a tool job taken for a film')
    row = lambda c, e, n, rep=0, **k: dict(date='2026-12-24', chat=c, model='opus', effort=e, notes=n, repeats_maybe=['x'] * rep, **k)
    json.dump({'film': 'kt', 'chats': [row('a', 'medium', 3), row('b', 'medium', 4, 2), row('c', 'high', 1), row('d', 'medium', 0),
                                       dict(row('z', 'medium', 9), date='2026-12-01')]}, open(os.path.join(d, 'kt.json'), 'w'))
    t = table(d)
    if [(x[1], x[2], x[3], x[4]) for x in t] != [('a', 'medium', 3, 2), ('b', 'medium', 4, 0), ('c', 'high', 1, None)]:
        bad.append(f'table {t}')
    four = [('f', 'c', 'medium', 1, 0)] * 4
    if not due(four, d + '/no') or due(four[:3], d + '/no') or due(four, os.path.join(d, 'kt.json')):
        bad.append('the comparison was not asked for at four, or asked again once told')
    return not bad, '; '.join(bad) or ('notes rounds told from planning, building and tool jobs; repeats counted from the '
                                       'next chat; the comparison asked for at four, once')


if __name__ == '__main__':
    if sys.argv[1:2] == ['test']:
        ok, say = selftest()
        print(('OK: ' if ok else 'FAILED: ') + say)
        sys.exit(not ok)
    elif sys.argv[1:2] == ['told']:
        open(TOLD, 'w').write('Sam has had the comparison of the medium-effort rounds.\n')
    else:
        print('\n'.join(lines(table())))
