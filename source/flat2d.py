#!/usr/bin/env python3
"""flat2d: Statement Three, house style first (Sam, 23 Dec): people, places and props are flat 2D drawings with plain
circle hands; solid 3D only for a shot Sam has been told about. EVERY tool that draws a solid thing reports here as it
draws, so nothing solid can reach a film or Sam unseen (until 24 Dec only blocks_body.draw did, and the flat people's heads,
turned round a hidden solid by blocks_face, went by unseen; Sam: "make sure that 3D isn't infiltrating our style").

    solid(what) .... called by each of them: blocks_face (a head turned or tipped), hair3d, bob3d, turnhead, hands3d, lying,
                     solid_seat, santa_hat.draw3d, gta_cars. A new solid tool calls it too

    drawn() ........ called by blocks_body.draw: one printed line and one row in LOG for each program that draws solids
    send_faults() .. humancheck.sendgate: this file was drawn with solids, or made just after them
    allowed() ...... the shots Sam has said yes to: notes/solid-allowed.tsv (film or script, shot, why, his words and date)

LOG is this chat's own (one machine a chat). Advice only (rule 93). Kittest house_style_first.
"""
import atexit
import hashlib
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = '/tmp/claude-solid-drawn.jsonl'
ALLOWED = os.path.join(ROOT, 'notes', 'solid-allowed.tsv')
MEDIA = ('.png', '.jpg', '.jpeg', '.webp', '.mp4', '.mov', '.gif', '.webm')
AFTER = 30 * 60                                  # a file made this soon after solids were drawn may hold them
_ROW = {}


def _sha(path):
    h = hashlib.sha1()
    with open(path, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def _write(row):
    with open(LOG, 'a') as fh:
        fh.write(json.dumps(row) + '\n')


_SAID = set()


def solid(what):
    """A solid thing has been drawn: said once for each kind of thing in a program, and kept in the record."""
    if what in _SAID:
        return
    _SAID.add(what)
    drawn(0, what=what)


def drawn(people, fingers=False, what=None):
    """The solid step has drawn. The first time in a program: say so and write a row; at its end: the files it made."""
    if _ROW.get('pid') in (os.getpid(), os.getppid()):
        if what and what not in _ROW['what']:
            _ROW['what'].append(what)
            _write(_ROW)
            print(f'HOUSE STYLE (Statement Three): and solid 3D here too: {what}', file=sys.stderr, flush=True)
        if fingers and not _ROW['fingers']:
            _ROW['fingers'] = True
            _write(_ROW)
        return
    _ROW.clear()
    _ROW.update(pid=os.getpid(), ppid=os.getppid(), start=time.time(), end=None, argv=list(sys.argv),
                people=people, fingers=bool(fingers), files=[], what=[what] if what else [])
    _write(_ROW)
    print(f'HOUSE STYLE (Statement Three): this draws solid 3D shapes{" (" + what + ")" if what else ""}. Films are flat 2D with circle hands: use it only as '
          'a hidden guide, or for a shot Sam has said yes to (notes/solid-allowed.tsv).', file=sys.stderr, flush=True)
    atexit.register(_done, os.getpid())


def _done(pid):
    if os.getpid() != pid:
        return
    made = []
    for a in sys.argv[1:]:
        if os.path.isdir(a):
            made += [os.path.join(a, f) for f in sorted(os.listdir(a))[:200]]
        else:
            made.append(a)
    _ROW['files'] = [_sha(f) for f in made if f.lower().endswith(MEDIA) and os.path.isfile(f)
                     and os.path.getmtime(f) >= _ROW['start'] - 1]
    _ROW['end'] = time.time()
    _write(_ROW)


def rows(path=None):
    """One row a program: its last one."""
    out = {}
    try:
        for line in open(path or LOG):
            r = json.loads(line)
            out[(r['pid'], r['start'])] = r
    except (OSError, ValueError):
        pass
    return list(out.values())


def allowed(argv, path=None):
    """Sam's yeses for the film or script named in argv: ['shot 5 (why; his words, date)']."""
    said = ' '.join(argv)
    out = []
    try:
        for line in open(path or ALLOWED, encoding='utf-8'):
            c = line.rstrip('\n').split('\t')
            if len(c) >= 4 and not line.startswith('#') and all(x.strip() for x in c[:4]) and c[0] in said:
                out.append(f'{c[1]} ({c[2]}; {c[3]})')
    except OSError:
        pass
    return out


def _say(what, r, path=None):
    ok = allowed(r['argv'], path)
    who = os.path.basename(r['argv'][0]) if r['argv'] and r['argv'][0] else 'a program'
    tail = f'Sam said yes to 3D only for: {"; ".join(ok)}. Look that nothing else is' if ok else \
        'the house style is flat 2D: redraw it flat, or tell Sam in the message that it is 3D, which shot and why'
    return (f'house style: {what} solid 3D shapes ({who}, {", ".join(r.get("what") or []) or str(r["people"]) + " people"}'
            f'{", with fingers, not circle hands" if r["fingers"] else ""}): {tail}')


def send_faults(path, log=None, ok=None):
    if not path.lower().endswith(MEDIA) or not os.path.isfile(path):
        return []
    rs = rows(log)
    if not rs:
        return []
    sha, at = _sha(path), os.path.getmtime(path)
    for r in rs:
        if sha in r['files']:
            return [_say(f'{os.path.basename(path)} is drawn with', r, ok)]
    for r in reversed(rs):
        if r['start'] <= at <= (r['end'] or r['start']) + AFTER:
            return [_say(f'{os.path.basename(path)} was made just after a program drew, so may show,', r, ok)]
    return []


if __name__ == '__main__':
    for f_ in sys.argv[1:]:
        print(f_, send_faults(f_) or 'no solid shapes known in it')
