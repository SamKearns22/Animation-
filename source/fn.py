#!/usr/bin/env python3
"""fn: one function's code by its name, in one step (tool cost job, chat 2, Sam's Y 29 Nov). Measured on the last
film's two dearest fixing chats: a third of all steps were hand searches of the code (grep to find a def's line, then
sed to print a range, often 60-100 lines wider than the def), 55-60% of everything the tools printed. This prints
exactly the def asked for, with its line numbers, so the edit can follow at once.

MAP
  find(name) .... every def or class whose name matches: `name`, `MODULE.name`, `Class.method` or
                  `MODULE.Class.method`, in source/ and the films' set files under notes/ (text search first, then
                  the parse, so it stays fast)
  show(hit) ..... FILE:START-END, then the numbered lines; past MAX lines it stops and prints the sed line for the rest
  main() ........ several names in one call; a bare name found in more than 3 files lists where (add MODULE. to pick)

    python3 source/fn.py NAME [NAME ...] [--all]      e.g. fn.py cover._excused look.sheet
    python3 source/fn.py test
"""
import ast
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAX = 80              # lines shown per def without --all
MANY = 3              # a bare name in more files than this: list where, print none


def _files(module=None):
    if module:
        return [p for p in (os.path.join(HERE, module + '.py'),) if os.path.exists(p)] or \
            glob.glob(os.path.join(ROOT, 'notes', '**', module + '.py'), recursive=True)
    return sorted(glob.glob(os.path.join(HERE, '*.py'))) + \
        sorted(glob.glob(os.path.join(ROOT, 'notes', '**', '*.py'), recursive=True))


def find(name):
    """[(path, start, end, qualified name)] for a def/class matching name."""
    parts = name.split('.')
    module = None
    if len(parts) > 1 and (os.path.exists(os.path.join(HERE, parts[0] + '.py')) or
                           glob.glob(os.path.join(ROOT, 'notes', '**', parts[0] + '.py'), recursive=True)):
        module, parts = parts[0], parts[1:]
    last = parts[-1]
    pat = re.compile(r'^\s*(?:async\s+)?(?:def|class)\s+' + re.escape(last) + r'\b', re.M)
    hits = []
    for p in _files(module):
        try:
            src = open(p, encoding='utf-8').read()
        except OSError:
            continue
        if not pat.search(src):
            continue
        try:
            tree = ast.parse(src)
        except SyntaxError:
            continue

        def walk(node, prefix):
            for n in ast.iter_child_nodes(node):
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    q = prefix + [n.name]
                    if q[-len(parts):] == parts:
                        start = min([n.lineno] + [d.lineno for d in n.decorator_list])
                        hits.append((p, start, n.end_lineno, '.'.join(q)))
                    walk(n, q)
        walk(tree, [])
    return hits


def show(hit, full=False):
    p, a, b, q = hit
    rel = os.path.relpath(p, ROOT)
    lines = open(p, encoding='utf-8').read().split('\n')[a - 1:b]
    out = [f'{rel}:{a}-{b} {q}']
    cut = len(lines) if full else min(len(lines), MAX)
    out += [f'{a + i:>5}  {l}' for i, l in enumerate(lines[:cut])]
    if cut < len(lines):
        out.append(f'  ... {len(lines) - cut} more lines: fn.py {q} --all, or sed -n {a + cut},{b}p {rel}')
    return out


def run(names, full=False):
    out = []
    for name in names:
        hits = find(name)
        if not hits:
            out.append(f'fn: no def or class named {name} (source/, notes/**)')
            continue
        files = {h[0] for h in hits}
        if len(files) > MANY and '.' not in name:
            out.append(f'fn: {name} is defined in {len(files)} files; add MODULE. to pick one:')
            out += [f'  {os.path.relpath(h[0], ROOT)}:{h[1]} {h[3]}' for h in hits]
            continue
        for h in hits:
            out += show(h, full)
    return out


def test():
    """Prints exactly one def (its first line is the def, its last line is the def's own last line, never the next
    def); MODULE.name picks the module; a long def stops at MAX with the sed line; a name in many files lists them."""
    out = []
    r = run(['cover._excused'])
    src = open(os.path.join(HERE, 'cover.py')).read().split('\n')
    head = r[0].split()[0]
    a, b = (int(x) for x in head.split(':')[1].split('-'))
    if not r[1].split(None, 1)[1].startswith('def _excused') or len(r) != 1 + (b - a + 1):
        out.append(f'cover._excused not printed whole: {r[:2]}')
    if b < len(src) and src[b].strip().startswith('def '):
        out.append('ran into the next def')
    if not all(h[0].endswith('cover.py') for h in find('cover._excused')):
        out.append('MODULE. did not pick the module')
    long = [h for h in find('stepcost.split')]
    if long and long[0][2] - long[0][1] + 1 > MAX:
        rr = run(['stepcost.split'])
        if len(rr) != 1 + MAX + 1 or 'more lines' not in rr[-1]:
            out.append(f'a long def not capped at {MAX}: {len(rr)} lines')
        if len(run(['stepcost.split'], full=True)) != 1 + long[0][2] - long[0][1] + 1:
            out.append('--all does not print it whole')
    else:
        out.append('stepcost.split is no longer long: pick another long def for this test')
    many = run(['main'])
    if not many[0].startswith('fn: main is defined in'):
        out.append(f'a bare name in many files not listed: {many[0]}')
    meth = run(['look.test'])
    if not meth or 'look.py' not in meth[0]:
        out.append('look.test not found')
    return not out, '; '.join(out) or (f'cover._excused printed whole ({b - a + 1} lines); a long def capped at {MAX} '
                                       f'with its sed line; a name in many files listed')


def main(a):
    if not a or a[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if a == ['test']:
        ok, d = test()
        print('PASS' if ok else 'FAIL', d)
        return 0 if ok else 1
    out = run([x for x in a if x != '--all'], '--all' in a)
    print('\n'.join(out))
    return 1 if out and out[0].startswith('fn: no def') else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
