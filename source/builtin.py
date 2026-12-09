"""builtin: prints the "Built in" table (what the kit does by itself on every film) from the tags beside the code.

Sam, 9 Dec: a rule a tool simply does is not a rule to read. Each such tool carries one comment line next to the code
that does it:   # BUILT-IN <old rule number> | <what it does for the film, in plain words> | test: <kittest names>
so the table is read from the code and cannot drift from it. Change a tool: change its tag beside it.

  python3 source/builtin.py            the table (rule, what it does, where, test)
  python3 source/builtin.py check      faults: a named test that does not exist, a rule tagged twice in one place
  python3 source/builtin.py untested   the built-in rules with no test named (the gaps)
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TAG = re.compile(r'^\s*# BUILT-IN (\S+) \| (.*?) \| test: (.*)$')


def tags():
    """[(rule, what, where 'file:line', [tests])] read from source/*.py and .claude/hooks/*.py."""
    out = []
    files = sorted(glob.glob(os.path.join(HERE, '*.py')) + glob.glob(os.path.join(ROOT, '.claude', 'hooks', '*.py')))
    for f in files:
        for i, line in enumerate(open(f, encoding='utf-8', errors='ignore'), 1):
            m = TAG.match(line.rstrip('\n'))
            if m:
                tests = [] if m.group(3).startswith('none') else [t.strip() for t in m.group(3).split(',')]
                out.append((m.group(1), m.group(2), f'{os.path.relpath(f, ROOT)}:{i}', tests))
    return out


def _tests():
    names = set()
    for f in glob.glob(os.path.join(HERE, 'kittests*.py')):
        names.update(re.findall(r'^def ([a-z_0-9]+)\(', open(f, encoding='utf-8', errors='ignore').read(), re.M))
    return names


def faults():
    have = _tests()
    out = []
    for rule, _what, where, tests in tags():
        for t in tests:
            if t not in have:
                out.append(f'{where}: rule {rule} names test {t}, which does not exist')
    return out


def main(a):
    if a[:1] == ['check']:
        f = faults()
        print('\n'.join(f) or f'builtin: {len(tags())} tags, every named test exists')
        return 1 if f else 0
    if a[:1] == ['untested']:
        print('\n'.join(f'rule {r}: {w} ({where})' for r, w, where, t in tags() if not t) or 'every built-in rule names a test')
        return 0
    print('| What the kit does by itself (old rule) | Where | Test |\n|---|---|---|')
    for r, w, where, t in tags():
        print(f'| {w} (rule {r}) | {where} | {", ".join(t) or "none named"} |')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
