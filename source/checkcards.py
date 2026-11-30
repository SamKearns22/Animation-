#!/usr/bin/env python3
"""checkcards: a report card for every check (check-audit stage 1, Sam's Y, 29 Nov; notes/check-audit-29-nov.md).
Read-only: it changes and deletes nothing.

MAP
  cards() ...... one row per check in notes/checks/audit.tsv (kit tests themselves are the proofs, not checks):
                 test    the kit tests whose calls reach the check (touch.py's index), and the slowest of their last
                         times (kittest-stamps); 'none' = no saved example proves it catches its fault
                 serves  the rules whose proof lists one of those tests (rule_proofs.json), else a rule or note the
                         check's own words name ('rule 17', 'Sam, 26 Nov'), else 'none'
                 said    its fault lines on Open Wounds' record (notes/ledger/*/checks.jsonl), the only per-check
                         record there is
                 verdict NO TEST, NO LABEL, or ok (both present); a hook/rule row is judged by its own kit test name
  main ......... `python3 source/checkcards.py` writes notes/checks/cards.tsv and prints the counts
"""
import collections, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import touch  # noqa: E402
import checkverdicts  # noqa: E402

SKIP = {'kit test', 'kit tests per film'}


def _secs():
    out = {}
    for l in open(os.path.join(ROOT, 'notes', 'kittest-stamps.tsv'), encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if not l.startswith('#') and len(p) > 3:
            out[p[0]] = float(p[2])
    return out


def _rules():
    r = json.load(open(os.path.join(HERE, 'rule_proofs.json')))['rules']
    by = collections.defaultdict(set)
    for k, v in r.items():
        for t in v.get('tests', []):
            by[t].add(k)
    return by


def _said():
    c = collections.Counter()
    for f in glob.glob(os.path.join(ROOT, 'notes', 'ledger', '*', 'checks.jsonl')):
        for l in open(f, encoding='utf-8'):
            try:
                j = json.loads(l)
            except ValueError:
                continue
            c[str(j.get('check') or '').lower()] += len(j.get('faults') or [])
    return c


KT = ''.join(open(f, encoding='utf-8', errors='replace').read() for f in glob.glob(os.path.join(HERE, 'kittests*.py')))


def _promise(name):
    """The watcher's own proof for a hook or system (kittest NAME, or a live check): its promise table."""
    import watcher
    key = name.replace('.py', '.py')
    for k, v in watcher.PROMISES.items():
        if k == name or k == name.split('.')[-1] or k.split()[0] == name.split()[0]:
            proof = v[1] if isinstance(v, tuple) else str(v)
            return (proof if not proof.startswith('named') else '', v[0][:60] if isinstance(v, tuple) else '')
    return ('', '')


def why_of(name):
    return _promise(name)[1]


def _rule_row(name):
    r = json.load(open(os.path.join(HERE, 'rule_proofs.json')))['rules']
    m = re.search(r'(?:rule\s*)?([A-Z]?\d+)\b', name)
    return r.get(m.group(1)) if m else None


NAMED = re.compile(r'\b(rule\s+\d+|Sam,? \d+ \w+|Sam\'s (?:note|Y)|note \d+|lesson \d+)', re.I)


def _archived():
    p = os.path.join(ROOT, 'notes', 'checks', 'archived-checks.tsv')
    if not os.path.exists(p):
        return set()
    return {l.split('\t')[0] for l in open(p, encoding='utf-8') if l.strip() and not l.startswith('#')}


def cards():
    idx = touch.load()
    secs, by_rule, said = _secs(), _rules(), _said()
    ver = checkverdicts.by_check()
    gone = _archived()
    rows = []
    for line in open(os.path.join(ROOT, 'notes', 'checks', 'audit.tsv'), encoding='utf-8').read().splitlines()[1:]:
        p = line.split('\t') + [''] * 8
        kind, name, where, doc = p[0], p[1], p[2], p[7]
        if kind in SKIP or name in gone:
            continue
        ex, near = touch.lookup(idx, name)
        tests = {}
        if ex:
            tests = touch.tests_for(idx, ex[:3])
        short = name.split('.')[-1]
        if not tests and ex and len(short) > 5 and re.search(r'\b' + re.escape(short) + r'\b', KT):
            tests = {'(named in a kit test)': 0}       # weaker: a kit test names it, no call path found
        if kind in ('hook', 'watcher', 'handover') or not ex or not tests:
            pr, why = _promise(name)
            if pr:
                tests = {pr: 0}
                ex = ex or ['promise']
        rules = sorted({r for t in tests for r in by_rule.get(t, ())})
        if why_of(name) and not rules:
            rules = [why_of(name)]
        if not rules:
            m = NAMED.search(doc)
            rules = [m.group(1)] if m else []
        slow = max([secs.get(t, 0) for t in tests] or [0])
        sd = sum(n for k, n in said.items() if k and k in name.lower())
        if kind.startswith('rule'):
            rr = _rule_row(name)
            tests = {t: 0 for t in (rr or {}).get('tests', [])} or ({'(rule status: ' + rr['status'] + ')': 0} if rr and rr['status'] in ('judge',) else {})
            rules, ex = ([name], ['rule']) if rr else ([], [])
        v = 'NO TEST' if not tests else ('NO LABEL' if not rules else 'ok')
        if not ex:
            v = 'NOT FOUND'
        vv = {k: v for k, v in ver.items() if k and k in name.lower().replace('_', ' ')}
        real = sum(x['real'] for x in vv.values())
        meant = sum(x['meant'] for x in vv.values())
        rows.append((kind, name, where, ','.join(list(tests)[:3]) or 'none', f'{slow:.0f}', ','.join(rules[:4]) or 'none', str(sd), f'{real}/{meant}', v))
    return rows


def main(argv):
    rows = cards()
    out = os.path.join(ROOT, 'notes', 'checks', 'cards.tsv')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('kind\tcheck\twhere\tkit tests that reach it\tslowest s\tserves\tfault lines on record\treal/meant answered\tverdict\n')
        for r in rows:
            f.write('\t'.join(r) + '\n')
    c = collections.Counter(r[-1] for r in rows)
    k = collections.defaultdict(collections.Counter)
    for r in rows:
        k[r[0]][r[-1]] += 1
    print(len(rows), 'checks:', dict(c))
    for a, b in sorted(k.items(), key=lambda x: -sum(x[1].values())):
        print(f'  {a}: {dict(b)}')
    print('table:', out)


if __name__ == '__main__':
    main(sys.argv[1:])
