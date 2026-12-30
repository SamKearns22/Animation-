#!/usr/bin/env python3
"""meter: the real weekly allowance meter, on every one of Sam's accounts (cost-cutting job A, Sam's Y, 23 Dec: "I have
a few different accounts working on the films and they all need to maintain an accurate record").

WHY: our own prices were wrong again and again ("Real cost measures in the past have proven consistently inaccurate").
The only true figure is the app's weekly percentage. It is in no file on the machine; a chat sees it by calling
list_events (its session id, kinds ["rate_limit_event"], limit 100), so the start card asks for that one call.

MAP
  the record ....... notes/ledger/meter.tsv, one file for all accounts, on the main line, only ever added to
                     (merge=union): kind, time (UTC), account, session, job, value, until
                       meter   a reading: value = percent of the week used, until = when that week resets
                       worked  a stretch a chat was at work (no gap over GAP): from time to until; value empty. Written
                               by ledger.py auto with its own row, so chats that never call for a reading still show
                     account = the letter, or ?code while Sam has not named it (found again once he does)
  parse() .......... the readings in a list_events answer (JSON only; nothing else in another chat's record is used)
  hook() ........... PostToolUse on list_events: files the readings by itself, thinned to where the figure changed
  bursts() ......... the stretches of work in this chat's own record; worked_rows() makes rows of them
  tally() .......... per account, in time order, each rise between two readings goes to the job at work then; more than
                     one job at work: SHARED between them, never split; nobody on record: NOT KNOWN; a reset starts a
                     new count, and what was used after the last reading before it cannot be seen (gaps, said so)
  films_measured() . films followed from start to end; under NEED (3) of them, ledger.py estimate refuses a price
  lines() .......... the figures in words, for costbook.py and `python3 source/meter.py`
  selftest() ....... two accounts, a reset, two jobs at once, replayed (kittest weekly_meter)

LIMITS, honestly: the app gives whole percents, so one chat can read 0 or 1 too many; only a film's total is worth
quoting. A chat can read only chats of its own account.

    python3 source/meter.py             what the meter has measured, per job
    python3 source/meter.py ask [SID]   the line the start card prints
    python3 source/meter.py hook        the hook
"""
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ledger  # noqa: E402

REL = 'notes/ledger/meter.tsv'
FILE = os.path.join(ROOT, REL)
HEAD = '# kind\ttime (UTC)\taccount\tsession\tjob\tpercent of the week\tuntil (meter: the reset; worked: its end)\n'
GAP = timedelta(minutes=30)
WEEK = timedelta(days=7)
SAME = timedelta(hours=1)        # two reset times this close are the same week


def _t(x):
    if isinstance(x, (int, float)):
        return datetime.fromtimestamp(x, timezone.utc).replace(microsecond=0)
    x = re.sub(r'\.\d+', '', str(x)).replace('Z', '+00:00')
    return datetime.fromisoformat(x).astimezone(timezone.utc)


def _s(t):
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')


def _sid(x):
    return (x or '').split('_')[-1]


# ---------- reading the app's answer

def _texts(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for i in x:
            yield from _texts(i)
    elif isinstance(x, dict):
        for k in ('text', 'content', 'result', 'output'):
            if k in x:
                yield from _texts(x[k])


def parse(resp):
    """[(time, percent, reset time)] from a list_events answer, oldest first."""
    out = set()
    for text in _texts(resp):
        d, at = None, text.find('{')
        while at >= 0 and d is None:
            try:
                d, _ = json.JSONDecoder().raw_decode(text[at:])
            except ValueError:
                at = text.find('{', at + 1)
        if not isinstance(d, dict):
            continue
        d = d.get('ccr', d)
        for ev in (d.get('data') or []) if isinstance(d, dict) else []:
            try:
                e = ev['rate_limit_event']
                info = (e.get('internal_anthropic_catchall') or e)['rate_limit_info']
                w = info['unifiedWindows']['seven_day']
                out.add((_t(ev['created_at']), round(float(w['utilization']) * 100), _t(w['resetsAt'])))
            except (KeyError, TypeError, ValueError, AttributeError):
                continue
    return sorted(out)


def thin(reads):
    """Only where the figure or the week changed, plus the newest."""
    keep = []
    for r in reads:
        if not keep or r[1:] != keep[-1][1:]:
            keep.append(r)
    if reads and keep[-1] != reads[-1]:
        keep.append(reads[-1])
    return keep


# ---------- the shared file

def row(kind, t, account, sid, job, value, until):
    return '\t'.join((kind, _s(t), account, _sid(sid), job or '', str(value), _s(until)))


def read(text):
    """{'meter': [(t, account, sid, job, percent, reset)], 'worked': [(t, account, sid, job, end)]}"""
    out = {'meter': [], 'worked': []}
    for ln in sorted({x for x in text.splitlines() if x.strip() and not x.startswith('#')}):
        f = ln.split('\t')
        try:
            if f[0] == 'meter':
                out['meter'].append((_t(f[1]), f[2], f[3], f[4], int(f[5]), _t(f[6])))
            elif f[0] == 'worked':
                out['worked'].append((_t(f[1]), f[2], f[3], f[4], _t(f[6])))
        except (IndexError, ValueError):
            continue
    return out


def add(old, rows):
    """The file with rows added; None when it already holds them all."""
    have = set((old or '').splitlines())
    new = [r for r in rows if r not in have]
    return None if not new else (old or HEAD).rstrip('\n') + '\n' + '\n'.join(new) + '\n'


def account():
    a = ledger.account_letter()
    code = ledger.account_code() or ledger.email_code()
    return a or ('?' + code if code else '?')


def _write_here(rows, path=None):
    path = path or FILE
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    new = add(old, rows)
    if new:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new)
    return bool(new)


def _commit_here(msg):
    import subprocess
    if any(os.path.exists(os.path.join(ROOT, '.git', x)) for x in ('MERGE_HEAD', 'rebase-merge', 'rebase-apply')):
        return
    for a in (['add', REL], ['commit', '-q', '-m', msg, '--', REL]):
        subprocess.run(['git', '-C', ROOT] + a, capture_output=True, timeout=60)
    __import__('mainline').push_own(ROOT)       # never left unsent (Sam, 30 Dec)


def save(rows, msg):
    """Kept here and put on the main line at once, so every account's next chat has it."""
    import mainline
    _write_here(rows)
    res = mainline.to_main({REL: lambda old: add(old, rows)}, msg, root=ROOT)
    _commit_here(msg)
    return res


# ---------- the hook

def reading_rows(resp, asked, acct, job):
    return [row('meter', t, acct, asked, job, p, r) for t, p, r in thin(parse(resp))]


def hook(inp):
    if not str(inp.get('tool_name', '')).endswith('list_events'):
        return None
    asked = (inp.get('tool_input') or {}).get('session_id') or ''
    reads = parse(inp.get('tool_response'))
    if not reads or not asked:
        return None
    own = _sid(asked) == _sid(ledger.this_sid())
    job = jobs_by_sid().get(_sid(asked), '')
    if not job and own and os.path.exists(inp.get('transcript_path') or ''):
        job = ledger.film_of(inp['transcript_path']) or ''
    acct = account()
    res = save(reading_rows(inp.get('tool_response'), asked, acct, job), f'Meter: account {acct} at {reads[-1][1]}% (automatic)')
    say = f'METER: filed: account {acct} at {reads[-1][1]}% of its week ({"this" if own else "another"} chat\'s readings).'
    if res is None:
        say += ' It did NOT reach the main line (3 tries); it is committed here: push it with your next push.'
    if acct.startswith('?'):
        say += (' This account has no letter: ask Sam once which of his accounts this is, then python3 '
                'source/ledger.py account set LETTER; the readings already filed then count under it.')
    return say


# ---------- who was at work

def bursts(times):
    out = []
    for t in sorted(times):
        if out and t - out[-1][1] <= GAP:
            out[-1][1] = t
        else:
            out.append([t, t])
    return [tuple(b) for b in out]


def worked_rows(transcript, job):
    """This chat's own stretches of work, from its record on this machine (called by ledger.py auto)."""
    sid, times = ledger.this_sid(), []
    if not sid:
        return []
    for raw in open(transcript, encoding='utf-8', errors='replace'):
        if '"assistant"' not in raw:
            continue
        try:
            d = json.loads(raw)
            if d.get('type') == 'assistant':
                times.append(_t(d['timestamp']))
        except (ValueError, KeyError, TypeError):
            continue
    acct = account()
    return [row('worked', a, acct, sid, job, '', b) for a, b in bursts(times)]


def jobs_by_sid():
    """The job each chat was filed under in the cost records (a chat's job can be corrected after its reading)."""
    import glob
    out = {}
    for f in glob.glob(os.path.join(ledger.DIR, '*.json')):
        try:
            d = json.load(open(f, encoding='utf-8'))
        except (ValueError, OSError):
            continue
        for c in d.get('chats', []) if isinstance(d, dict) else []:
            if c.get('sid'):
                out[_sid(c['sid'])] = d.get('film') or os.path.splitext(os.path.basename(f))[0]
    return out


# ---------- what it adds up to

def tally(rec, jobs=None, letters=None):
    """{'jobs': {job: {account: points}}, 'shared': {(jobs): points}, 'unknown': {account: points},
        'gaps': [(account, last reading before a reset, its percent)], 'now': {account: (time, percent, reset)}}"""
    jobs, letters = jobs or {}, letters or {}
    A = lambda a: letters.get(a[1:], a) if a.startswith('?') else a
    J = lambda sid, job: jobs.get(sid) or job or 'chat ' + sid[-6:]
    out = {'jobs': {}, 'shared': {}, 'unknown': {}, 'gaps': [], 'now': {}}
    by = {}
    for t, a, sid, job, p, r in rec['meter']:
        by.setdefault(A(a), {}).setdefault((t, p, r), []).append(J(sid, job))
    work = [(t, end, A(a), J(sid, job)) for t, a, sid, job, end in rec['worked']]
    work += [(t, t, A(a), J(sid, job)) for t, a, sid, job, p, r in rec['meter']]
    for a, reads in sorted(by.items()):
        prev = None                                  # (time, highest percent this week, reset)
        for t, p, r in sorted(reads):
            if prev is None:
                prev = (t, p, r)                     # the first reading ever: used before we began counting
                continue
            start, base = prev[0], prev[1]
            if abs(r - prev[2]) > SAME:
                if r < prev[2]:
                    continue                         # an old week's reading, arriving late
                out['gaps'].append((a, prev[0], prev[1]))
                start, base = max(prev[0], r - WEEK), 0
            elif p < base - 1:
                base = p                             # the app lowered the figure inside a week: count on from there
            rise = p - base
            if rise > 0:
                who = tuple(sorted({j for s, e, b, j in work if b == a and e > start and s <= t}))
                if len(who) == 1:
                    d = out['jobs'].setdefault(who[0], {})
                    d[a] = d.get(a, 0) + rise
                elif who:
                    out['shared'][who] = out['shared'].get(who, 0) + rise
                else:
                    out['unknown'][a] = out['unknown'].get(a, 0) + rise
            prev = (t, max(p, base), r)
        out['now'][a] = prev
    return out


NEED = 3                         # Sam's Y, 23 Dec: no predicted price until this many films are measured


def films_measured(starts=None, m=None):
    """Films started and ended (notes/kittest-films.tsv) since the meter began, with a figure of their own on it."""
    m = m or measured()
    p = starts or os.path.join(ROOT, 'notes', 'kittest-films.tsv')
    seen = {}
    for ln in open(p, encoding='utf-8') if os.path.exists(p) else []:
        f = ln.rstrip('\n').split('\t')
        if len(f) > 2 and f[1] in ('start', 'end'):
            t = f[2][:10]
            seen.setdefault(f[0], {}).setdefault(f[1], t)
            if f[1] == 'end':
                seen[f[0]]['end'] = t
    return sorted(k for k, v in seen.items() if v.get('start', '') >= '2026-12-23' and v.get('end', '') >= v['start']
                  and m['jobs'].get(k))


def _letters():
    out = {}
    if os.path.exists(ledger.ACCOUNTS):
        for ln in open(ledger.ACCOUNTS, encoding='utf-8'):
            f = ln.rstrip('\n').split('\t')
            if not ln.startswith('#') and len(f) > 1:
                out[f[0]] = f[1]
    return out


def measured(path=None):
    path = path or FILE
    text = open(path, encoding='utf-8').read() if os.path.exists(path) else ''
    return tally(read(text), jobs_by_sid(), _letters())


def lines(m, title=lambda j: j):
    out = []
    if not m['now']:
        return ['No reading of the weekly meter yet.']
    for a, (t, p, r) in sorted(m['now'].items()):
        out.append(f'- Account {a}: {p}% of its week used at {t:%d %b %H:%M} UTC; resets {r:%d %b %H:%M} UTC')
    for j, d in sorted(m['jobs'].items(), key=lambda x: -sum(x[1].values())):
        out.append(f'- {title(j)}: {sum(d.values())}% measured (' + ', '.join(f'{a} {n}' for a, n in sorted(d.items())) + ')')
    for who, n in sorted(m['shared'].items(), key=lambda x: -x[1]):
        out.append(f'- Shared, not split: {n}% while these ran together: ' + ', '.join(title(j) for j in who))
    for a, n in sorted(m['unknown'].items()):
        out.append(f'- Not known: {n}% on account {a} while no recorded chat was at work')
    for a, t, p in m['gaps']:
        out.append(f'- Account {a} was last read at {p}% ({t:%d %b %H:%M} UTC) before its week reset; anything used '
                   'between is not counted')
    return out


def ask(parent=None):
    """The start card's one line."""
    me = ledger.this_sid()
    if not me:
        return ''
    call = 'list_events (claude-code-remote) with kinds ["rate_limit_event"], limit 100, session_id '
    return (f'METER (one step, now; it files itself): {call}{me}' +
            (f'; and in the same step again with session_id {parent} (the last chat; if it cannot be read, leave it: '
             'it ran on another account)' if parent and _sid(parent) != _sid(me) else ''))


def selftest():
    bad = []
    day = lambda n, h=0, m=0: datetime(2026, 12, n, h, m, tzinfo=timezone.utc)
    ev = lambda t, p, r: {'created_at': t.strftime('%Y-%m-%dT%H:%M:%S.123456Z'), 'rate_limit_event': {
        'internal_anthropic_catchall': {'rate_limit_info': {'unifiedWindows': {
            'five_hour': {'resetsAt': 1, 'utilization': 0.9},
            'seven_day': {'resetsAt': r.timestamp(), 'utilization': p}}}}}}
    ans = lambda *e: json.dumps({'ccr': {'data': list(e), 'has_more': True}})
    r1, r2 = day(10), day(17)
    # the app's answer: own chat (list of text blocks), another chat's (wrapped), rubbish, a page with no reading
    own = [{'type': 'text', 'text': ans(ev(day(8, 1), .28, r1), ev(day(8, 2), .28, r1), ev(day(8, 3), .28, r1),
                                        ev(day(8, 4), .29, r1))}]
    if [x[1] for x in thin(parse(own))] != [28, 29]:
        bad.append(f'own answer: {thin(parse(own))}')
    wrapped = '<other-session nonce="{x}">\nDATA {not json}\n    ' + ans(ev(day(8, 1), .3, r1)) + '\n</other-session>'
    if [x[1] for x in parse(wrapped)] != [30] or parse('{"broken') or parse(ans({'user': {}})):
        bad.append('a wrapped, broken or empty answer read wrongly')
    M = lambda t, a, s, j, p, r: row('meter', t, a, s, j, p, r)
    W = lambda t, e, a, s, j: row('worked', t, a, s, j, '', e)
    text = HEAD + '\n'.join([
        M(day(8, 9), 'A', 's1', 'film', 20, r1), W(day(8, 9), day(8, 12), 'A', 's1', 'film'),
        M(day(8, 12), 'A', 's1', 'film', 26, r1),                                        # film +6 on A
        W(day(8, 13), day(8, 15), 'A', 's2', 'film'), W(day(8, 14), day(8, 16), 'A', 's3', 'kit'),
        M(day(8, 16), 'A', 's3', 'kit', 30, r1),                                         # +4 while both ran
        M(day(8, 9), 'B', 's4', 'film', 50, r2), M(day(8, 11), 'B', 's4', 'film', 55, r2),   # film +5 on B
        M(day(11, 9), 'A', 's5', 'film', 3, r2),                                         # A reset on the 10th: +3
        M(day(9, 9), 'A', 's3', 'kit', 30, r1),                                          # late, no rise
        M(day(12, 9), '?codeC', 's6', 'guess', 10, r2), M(day(12, 10), '?codeC', 's6', 'guess', 12, r2),
        M(day(12, 11), 'A', 's5', 'film', 2, r2)])                                       # rounding down: no change
    m = tally(read(text + '\n' + text), {'s6': 'kit'}, {'codeC': 'C'})                   # a union merge doubles lines
    if m['jobs'] != {'film': {'A': 9, 'B': 5}, 'kit': {'C': 2}}:
        bad.append(f'jobs {m["jobs"]}')
    if m['shared'] != {('film', 'kit'): 4} or m['unknown']:
        bad.append(f'shared {m["shared"]}, unknown {m["unknown"]}')
    if [(a, p) for a, _, p in m['gaps']] != [('A', 30)]:
        bad.append(f'gaps {m["gaps"]}')
    if add(text, text.splitlines()[1:3]) is not None:
        bad.append('a reading filed twice')
    import tempfile
    p = os.path.join(tempfile.mkdtemp(), 'films.tsv')
    open(p, 'w').write('a\tstart\t2026-12-01T1\na\tend\t2026-12-24T1\nb\tstart\t2026-12-24T1\nb\tend\t2026-12-28T1\n'
                       'c\tstart\t2026-12-24T1\n')
    if films_measured(p, {'jobs': {x: {'A': 5} for x in 'abc'}}) != ['b']:
        bad.append('a film begun before the meter, or not ended, counted as measured')
    b = bursts([day(8, 9), day(8, 9, 20), day(8, 11), day(8, 11, 5)])
    if b != [(day(8, 9), day(8, 9, 20)), (day(8, 11), day(8, 11, 5))]:
        bad.append(f'bursts {b}')
    return not bad, '; '.join(bad) or ('two accounts added up (film 14 = A 9 + B 5), a reset starts a new count, 4 '
                                       'points while two jobs ran kept shared, an unnamed account found once named')


def main():
    a = sys.argv[1:]
    if a[:1] == ['hook']:
        try:
            import hookran
            hookran.ran('meter.py hook')
            say = hook(json.load(sys.stdin))
        except Exception as e:                       # never break a chat over a reading, but say it failed
            say = f'METER: the reading could not be filed ({type(e).__name__}: {e}); say so and mend source/meter.py'
        if say:
            print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PostToolUse', 'additionalContext': say}}))
    elif a[:1] == ['ask']:
        print(ask(a[1] if len(a) > 1 else None))
    elif a[:1] == ['test']:
        ok, say = selftest()
        print(('OK: ' if ok else 'FAILED: ') + say)
        sys.exit(not ok)
    else:
        print('\n'.join(lines(measured())))


if __name__ == '__main__':
    main()
