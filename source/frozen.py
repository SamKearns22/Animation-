#!/usr/bin/env python3
"""MAP  Frozen copies (Sam, 3 Dec, on Jensen Huang's cast: "new pieces in BOTH the shared code and a frozen copy in
the film's own files"; rule 97). A new piece built for a film lives in the shared kit (so later films can use it) AND
as a copy in the film's own files (source/FILM_*.py), so a later change to the shared kit can never change the film.
The code finder (page.py) already counts source/FILM_*.py as the film's own and the rest as shared; this tool says,
piece by piece, which is which and whether the shared code has moved on since the copy was made.

    python3 source/frozen.py freeze FILM     write the film's copies of its pieces (PIECES) from the shared code now
    python3 source/frozen.py status FILM     each piece: the film's own copy, the shared original, same or changed

A copy is a whole module (hair3d.py) or named functions out of a bigger shared file (people_famous.py:leather_top),
with a header naming where it came from and the shared code's fingerprint at that moment.
Not yet (its own job, stage "process", Sam's 6 and 7): the film's drawing routed through its own copies, and the
same for finished films.
"""
import ast
import datetime
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

PIECES = {   # film: [(shared source, the film's own copy)]
    'huang': [('hair3d.py', 'huang_hair3d.py'),
              ('people_famous.py:leather_top,leather_back,B_lt', 'huang_jacket.py'),
              ('faces.py:GRIN_REF,house_mouth', 'huang_mouth.py')],
}


def _source(spec):
    """The shared code a piece names: a whole file, or 'FILE:f1,f2' (those functions with the file's imports)."""
    path, _, names = spec.partition(':')
    src = open(os.path.join(HERE, path), encoding='utf-8').read()
    if not names:
        return src
    tree = ast.parse(src)
    lines = src.splitlines()
    want = names.split(',')
    imports = [ast.get_source_segment(src, n) for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))]
    bodies = {n.name: '\n'.join(lines[n.lineno - 1:n.end_lineno]) for n in tree.body
              if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in want}
    bodies.update({n.targets[0].id: '\n'.join(lines[n.lineno - 1:n.end_lineno]) for n in tree.body   # a constant
                   if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in want})
    missing = [w for w in want if w not in bodies]
    if missing:
        raise SystemExit(f'frozen: {path} has no {", ".join(missing)}')
    return '\n'.join(imports) + '\n\n\n' + '\n\n\n'.join(bodies[w] for w in want) + '\n'


def _print(src):
    return hashlib.sha1(src.encode()).hexdigest()[:12]


def _header(film, spec, fp):
    return (f'"""FROZEN COPY for the film \'{film}\' (frozen.py; rule 97, Sam 3 Dec): {spec} as it was on '
            f'{datetime.date.today()} (shared fingerprint {fp}). The film\'s own: never edited for another film; the '
            f'shared original may move on."""\n')


def freeze(film):
    for spec, own in PIECES[film]:
        src = _source(spec)
        body = src
        if body.startswith('#!'):
            body = body.split('\n', 1)[1]
        with open(os.path.join(HERE, own), 'w', encoding='utf-8') as f:
            f.write(_header(film, spec, _print(src)) + body)
        print(f'{own}: frozen from {spec}')


def status(film):
    """[(own copy, shared spec, 'same' | 'shared changed since' | 'no copy yet')]."""
    out = []
    for spec, own in PIECES.get(film, []):
        p = os.path.join(HERE, own)
        if not os.path.exists(p):
            out.append((own, spec, 'no copy yet'))
            continue
        head = open(p, encoding='utf-8').readline()
        fp = head.split('shared fingerprint ')[-1][:12]
        out.append((own, spec, 'same' if fp == _print(_source(spec)) else 'shared changed since (the film keeps its own)'))
    return out


if __name__ == '__main__':
    cmd, film = sys.argv[1], sys.argv[2]
    if cmd == 'freeze':
        freeze(film)
    for own, spec, st in status(film):
        print(f'film\'s own: {own}  |  shared: {spec}  |  {st}')
