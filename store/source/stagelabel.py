#!/usr/bin/env python3
"""Stage labels for the dear chats (reserve job R15, 5 Dec; the session-value Learn (c) step done chat by chat).

Why: the cost records file most Opus chats under stage "auto", so nobody could say which kinds of film job the dear
model really spends on, nor which could move to Sonnet. Each chat's handover says what it was for: the Next line of
its film's (or job's) notes as it stood just before the chat's first save is the job it was handed; its own last
notes have a Done line. This reads both from git history and gives each Opus chat one job kind.

MAP
  sessions() .... every commit's Claude-Session id -> its commits (oldest first), from one git log pass
  handed() ...... the notes' Next line before the chat's first commit, and the Done line after its last
  kind_of() ..... the head of a Next/Done line -> one job kind (KINDS, first match wins: narrow kinds first)
  handed_model()  the model the Next line hands the chat to (an Opus chat handed Sonnet work is counted apart)
  table() ....... every ledger row on Opus -> film, chat, cost, kind, handed model, the words read
  report() ...... the plain table, written to notes/model-test/opus-stages.md

    python3 source/stagelabel.py              (writes the table)
    python3 source/stagelabel.py test         (kittest: the kinds of a few known lines)
"""
import collections, glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'notes', 'model-test', 'opus-stages.md')
SID = re.compile(r'session_[A-Za-z0-9]{12,}')

# (kind, plain meaning, words). A Next line often names the main job, then what comes after it ("then the Sonnet
# chat renders the animatic"), so only its head (WINDOW letters) is read, and the first kind that matches wins: the
# narrow, hard kinds (a new way of drawing, a notes round) before the broad ones (build, routine).
WINDOW = 170
KINDS = [
    ('learn', 'learn a new way of drawing inside a film (practice clip first)',
     r'new way of drawing|\blearn|\bpracti[cs]e\b|grey practice|\bbench'),
    ('notes-fix', "fix drawings from a clear list of Sam's notes (one notes round)",
     r"notes? round|\bround \d|\bnotes? \d|\bfix|\bredraw|\btuning|sam'?s notes|\bfaults?\b"),
    ('people', 'add people to the people file (who someone is, their face and look)',
     r'people file|people-file|\bcast\b|likeness|\bfaces?\b'),
    ('build', 'build shots, sets or moves from an agreed plan',
     r'\bbuild|\brebuild|new moves|re-place|\bmoves\b|\bsets?\b|\bshots? \d|acting plan|\bblocking|\bboard\b'),
    ('routine', 'checks, animatic or final render, splicing, filing, sending (Sonnet work by the rules already)',
     r'\bsonnet\b|\broutine|critique|pre-?flight|check sheet|\banimatic|\brender|finish\.py|\bsplice|\bsend|\bfinal\b'),
    ('plan', 'script, planning, questions, references',
     r'\bscript|\bplan\b|\bplanning|\bquestions?\b|\breferences?\b|\bphotos?\b'),
    ('process', 'work on the tools and rules (between films, or inside a film chat)',
     r'\btools?\b|\bkit\b|\bkittest|\bhook|\brules?\b|\bcost|\bledger|\bproposal|\baudit|\bhandover|\bcatalogue'),
]
# Which cost records are films. Jobs that teach the kit a new way to draw are 'kit'; every other job is 'process'.
FILMS = {'blessed', 'brexit-is-done', 'disgraced', 'dwpd', 'grand-theft-autism', 'huang', 'huangderful', 'milburn',
         'patriots5', 'protest-tiers', 'remakes', 'remakes-final-handover', 'trial_lineup', 'trial_link'}
KIT = {'acting-learning', 'acting-learning-handover', 'bare-seated-body-job', 'bob-3d-job', 'crowd-pool', 'r7',
       'house-look', 'pose-test', 'model-body-all'}
EXTRA = {'kit': 'job between films: teach the kit a new way to draw (a seated body, a haircut, acting)',
         'process': 'job between films, or a film chat mainly on tools and rules',
         'unknown': 'film chat with no handover line found (no chat id, or no saves)'}


def _head(text):
    return re.sub(r'^[-*\s]*(next|done)\b', '', (text or '').strip(), flags=re.I)[:WINDOW]


# Most Next lines open with the model and a short tag saying what kind of chat it is ("Opus high: building",
# "Sonnet (routine: render, finish, send)", "Opus medium (a notes round from a clear plan)"). The tag wins.
TAGS = [('routine', r'\broutine'), ('learn', r'new way of drawing|\blearning'),
        ('notes-fix', r'notes round|fixing|clear list|notes on'), ('build', r'\bbuild')]


def kind_of(text):
    t = _head(text).lower()
    tag = t[:80]
    for k, rx in TAGS:
        if re.search(rx, tag):
            return k
    for k, _, rx in KINDS:
        if re.search(rx, t):
            return k
    return ''


def handed_model(text):
    m = re.search(r'opus|sonnet|fable', _head(text), re.I)
    return m.group(0).lower() if m else ''


def git(*a):
    return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True).stdout


def sessions():
    out = collections.defaultdict(list)
    for rec in git('log', '--all', '--format=%H%x1f%ct%x1f%B%x1e').split('\x1e'):
        p = rec.strip('\n').split('\x1f')
        if len(p) < 3:
            continue
        for s in set(SID.findall(p[2])):
            out[s].append((int(p[1]), p[0]))
    return {s: [h for _, h in sorted(v)] for s, v in out.items()}


def _line(text, word):
    i = text.find('## Where things stand')
    ls = (text[i:] if i >= 0 else text).splitlines()
    for j, ln in enumerate(ls):
        if ln.lstrip('- *').lower().startswith(word):
            more = [ls[j + 1].strip()] if j + 1 < len(ls) and ls[j + 1].startswith('  ') else []
            return ' '.join([ln.strip()] + more)
    return ''


def handed(film, commits):
    def at(rev):
        return git('show', f'{rev}:notes/{film}.md') or git('show', f'{rev}:notes/archive/{film}.md')
    return _line(at(commits[0] + '^'), 'next'), _line(at(commits[-1]), 'done')


def table():
    ses = sessions()
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'notes', 'ledger', '*.json'))):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        if not isinstance(d, dict):
            continue
        film = d.get('film') or os.path.splitext(os.path.basename(f))[0]
        for r in d.get('chats', []):
            if 'opus' not in str(r.get('model', '')).lower():
                continue
            sid, stage = r.get('sid') or '', str(r.get('stage') or '')
            nxt = done = ''
            how = 'no chat id' if not sid else 'no saves found'
            if sid in ses:
                nxt, done = handed(film, ses[sid])
                how = 'Next line' if kind_of(nxt) else 'Done line' if kind_of(done) else 'lines unclear'
            k = kind_of(nxt) or kind_of(done)
            if not k and stage not in ('auto', '') and not stage.startswith('est.'):
                k, how = kind_of(stage), 'cost record'
            if film not in FILMS:
                k, how = ('kit' if film in KIT else 'process'), 'a job, not a film'
            words = nxt if how == 'Next line' else done if how == 'Done line' else stage
            rows.append(dict(film=film, sid=sid, date=str(r.get('date') or ''), cost=float(r.get('cost') or 0), kind=k or 'unknown', how=how,
                             to=handed_model(nxt), words=_head(words)))
    return rows


def report(rows):
    by = collections.defaultdict(lambda: [0, 0.0, 0, 0.0])
    for r in rows:
        b = by[r['kind']]
        b[0] += 1
        b[1] += r['cost']
        if r['to'] == 'sonnet':
            b[2] += 1
            b[3] += r['cost']
    how = collections.Counter(r['how'] for r in rows)
    tot_n, tot_c = len(rows), sum(r['cost'] for r in rows)
    mean = {k: m for k, m, _ in KINDS}
    mean.update(EXTRA)
    out = ['# Which jobs the Opus chats did (reserve job R15, step 1)', '',
           'Made by `python3 source/stagelabel.py` (rerun it to refresh). '
           f'{tot_n} Opus chats are in the cost records, {tot_c:.1f}% of a week in all (summed over every film and '
           'job so far). Each film chat is labelled from the job its handover gave it (the head of the Next line in '
           'its notes just before its first save), else its own Done line, else the stage its cost record names. '
           'Jobs between films are labelled by what the job is.', '',
           '| Job kind | What it is | Opus chats | % of a week | Share of Opus cost | of which handed to Sonnet '
           '(chats, % of a week) |', '|---|---|---|---|---|---|']
    for k in [k for k, _, _ in KINDS] + ['kit', 'unknown']:
        n, c, sn, sc = by.get(k, [0, 0.0, 0, 0.0])
        out.append(f'| {k} | {mean[k]} | {n} | {c:.1f} | {c / tot_c * 100 if tot_c else 0:.0f}% | {sn}, {sc:.1f} |')
    out += ['', 'How each was labelled: ' + ', '.join(f'{v} from {k}' for k, v in how.most_common()) + '.', '',
            '## Every chat', '', '| Film or job | Chat | Date | % of a week | Kind | Handed to | From | Words read |',
            '|---|---|---|---|---|---|---|---|']
    for r in sorted(rows, key=lambda r: (r['kind'], r['film'])):
        w = r['words'].replace('|', '/').replace('\n', ' ')
        out.append(f"| {r['film']} | {r['sid'][-8:]} | {r['date']} | {r['cost']:.2f} | {r['kind']} | {r['to'] or '-'} | "
                   f"{r['how']} | {w} |")
    return '\n'.join(out) + '\n'


def test():
    cases = {'Next: Sonnet chat runs finish.py and sends the final': 'routine',
             "- **Next: Opus MEDIUM (a notes round from a clear plan, chat 52):** note 15; then Sonnet: animatic":
                 'notes-fix',
             'Next: build shots 3-5 from the board, then the Sonnet chat renders the animatic': 'build',
             'Next: add Walliams to the people file': 'people',
             'Next: pre-flight checks, then the animatic offer': 'routine',
             "Next: chat 39 (OPUS, HIGH: a new way of drawing): note 26 first": 'learn',
             'Next: kittest for the new hook': 'process'}
    bad = [(t, kind_of(t), k) for t, k in cases.items() if kind_of(t) != k]
    bad += [] if handed_model('Next: chat 41 (SONNET): pre-flight') == 'sonnet' else ['handed_model']
    print('stagelabel test:', 'OK' if not bad else f'FAIL {bad}')
    return not bad


if __name__ == '__main__':
    if sys.argv[1:2] == ['test']:
        sys.exit(0 if test() else 1)
    text = report(table())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w').write(text)
    print(text.split('## Every chat')[0])
