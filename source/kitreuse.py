#!/usr/bin/env python3
"""kitreuse: practice work calls the shared parts (Vetoed lessons fix 10; Sam's Y, 18 Dec).

Vetoed's first axe and pour practice were built around the proven movement tools and Sam rejected all of them; the pour
practice then set its own grip and lost held3d's 'wrap', so the arm was drawn over the bottle it held (a fault the kit
had fixed on The Patriot 3). A part the kit lacks is built INTO the kit (held3d, moveplan, film_engine), never into a
one-off file. This check reads the practice code a chat changed and says where it went around the kit:

  own hold ....... a function sets j['grip'] or j['wrap'] itself and never calls held3d.hold / held3d.carried
                   (carried: the marks for hands put by a move's own keys; it sets 'wrap' from the camera)
  own copy ....... a function named as a shared kit part (held3d's, moveplan's arm/plan parts, film_engine's render)
                   that does not call that part
  own render ..... a parallel render of its own (a Pool: Vetoed's split render drew 4 frames from the wrong camera,
                   fix 3); a practice clip draws through film_engine.render (span=..., lock=False for practice)

handover.py end runs `end_faults()`: STOP lines for practice files this chat changed (notes/learn/**.py and
source/*practice*.py). Old practice files are read only when a chat changes them.

    python3 source/kitreuse.py FILE...      the faults in those files
    python3 source/kitreuse.py              the practice files this chat changed
"""
import ast
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAIN = 'origin/claude/create-claude-md-oe8z4g'

# the shared parts a practice must call rather than copy (module: names); held3d's whole public list is read live
PARTS = {'moveplan': ('arm_to', 'rest_on', 'timeline', 'steps_between', 'pose_of', 'planned', 'assign'),
         'film_engine': ('render', 'one_copy', 'frame_kept'),
         'grips': ('held',)}
HOLD_CALLS = ('hold', 'carried')
MARKS = ('grip', 'wrap')


def _public(module):
    try:
        tree = ast.parse(open(os.path.join(HERE, module + '.py'), encoding='utf-8').read())
    except OSError:
        return ()
    return tuple(n.name for n in tree.body if isinstance(n, ast.FunctionDef) and not n.name.startswith('_'))


def shared_parts():
    out = {'held3d': _public('held3d')}
    out.update(PARTS)
    return out


def _calls(fn):
    """(module alias or '', name) of every call inside fn."""
    out = set()
    for n in ast.walk(fn):
        if isinstance(n, ast.Call):
            f = n.func
            if isinstance(f, ast.Attribute):
                base = f.value.id if isinstance(f.value, ast.Name) else ''
                out.add((base, f.attr))
            elif isinstance(f, ast.Name):
                out.add(('', f.id))
    return out


def _aliases(tree):
    """{alias: module} for `import held3d`, `import moveplan as MP`, `import film_engine as E` anywhere in the file."""
    al = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                al[a.asname or a.name] = a.name
    return al


def _sets_mark(fn):
    """Lines where fn assigns X['grip'] / X['wrap'] (also in a tuple: j['grip'], j['wrap'] = ...)."""
    lines = []
    for n in ast.walk(fn):
        if isinstance(n, (ast.Assign, ast.AugAssign)):
            targets = n.targets if isinstance(n, ast.Assign) else [n.target]
            for t in targets:
                for s in ast.walk(t):
                    if isinstance(s, ast.Subscript) and isinstance(s.slice, ast.Constant) and s.slice.value in MARKS:
                        lines.append(n.lineno)
    return sorted(set(lines))


def faults(path, text=None):
    """Where one practice file goes around the shared kit (plain lines; [] when it calls the kit)."""
    rel = os.path.relpath(path, ROOT)
    try:
        text = text if text is not None else open(path, encoding='utf-8').read()
        tree = ast.parse(text)
    except (OSError, SyntaxError) as e:
        return [f'{rel}: could not be read ({type(e).__name__}); fix it, then run again']
    al = _aliases(tree)
    parts = shared_parts()
    out = []
    fns = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    for fn in fns:
        calls = _calls(fn)
        kit_calls = {(al.get(b, b), name) for b, name in calls}
        held = any(('held3d', h) in kit_calls for h in HOLD_CALLS)
        marks = _sets_mark(fn)
        if marks and not held:
            out.append(f'{rel}:{marks[0]} own hold in {fn.name}(): it sets j[\'grip\']/j[\'wrap\'] itself; put the '
                       'hands with held3d.hold, or mark a hold the move keys itself with held3d.carried (it sets '
                       "'wrap' from the camera: the pour practice lost it). A missing hold is built into held3d")
        if fn in tree.body:
            for mod, names in parts.items():
                if fn.name in names and (mod, fn.name) not in kit_calls:
                    out.append(f'{rel}:{fn.lineno} own copy of {mod}.{fn.name}(): call the shared one, or build the '
                               f'change into {mod}.py')
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            f = n.func
            name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else '')
            if name == 'Pool':
                out.append(f'{rel}:{n.lineno} own render: a parallel Pool of its own (Vetoed\'s split render drew 4 '
                           'frames from the wrong camera); draw the clip through film_engine.render (span=..., '
                           'lock=False for practice)')
    return out


def is_practice(rel):
    rel = rel.replace(os.sep, '/')
    return rel.endswith('.py') and (rel.startswith('notes/learn/') or
                                    bool(re.match(r'source/[^/]*practice[^/]*\.py$', rel)))


def changed(root=ROOT, main=MAIN):
    """Practice .py files this chat changed: uncommitted, or committed on this branch and not on the main line."""
    out = subprocess.run(['git', '-C', root, 'diff', '--name-only', f'{main}...HEAD'], capture_output=True,
                         text=True).stdout.split()
    for ln in subprocess.run(['git', '-C', root, 'status', '--porcelain'], capture_output=True,
                             text=True).stdout.splitlines():
        out.append(ln[3:].split(' -> ')[-1].strip())
    return sorted({p for p in out if is_practice(p) and os.path.exists(os.path.join(root, p))})


def end_faults(root=ROOT, main=MAIN):
    """handover end: STOP lines for the practice files this chat changed that go around the shared kit."""
    return ['STOP: KIT REUSE ' + f for p in changed(root, main) for f in faults(os.path.join(root, p))]


def main(argv):
    if argv and argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    paths = argv or [os.path.join(ROOT, p) for p in changed()]
    got = [f for p in paths for f in faults(p)]
    print('\n'.join(got) or f'kitreuse: {len(paths)} practice file(s), all call the shared kit')
    return 1 if got else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
