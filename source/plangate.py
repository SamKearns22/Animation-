#!/usr/bin/env python3
"""plangate: the plan gate (Sam's Y, 6 Dec: "How do we prevent you from forgetting again? It doesn't work if you
don't use it."). A plan for a build or a fix is not saved unless it carries a short block answering Statement One
and each of the seven Right First Time points in CLAUDE.md, one line apiece. A point about drawing correctly (1-5)
cannot be answered with "add a check": its answer must say where the fix goes into the drawing, the kit or the tool
(a checker may be named too, but only as a backstop). Taught by the first neck plan of 6 Dec, written from habit
with a checker as the fix (notes/plangate/neck-plan-6dec.md, kept as the kit test's saved example).

The gate runs as a PreToolUse hook on Edit/Write/MultiEdit, so a chat cannot forget to use it; a plan written some
other way (a shell command) is caught at the end of the turn by the Stop hook (`stop`), which reads every plan the
chat added since the main line.

A plan: a line that starts "Plan" (as a bullet, in bold, or "Plan:"/"Fix plan"/"Staging plan"), in a plan place
(PLACES). Its section (from its "## " heading to the next) must hold the block:

    Gate (Statement One and Right first time):
    - S1 quality and cost: ...
    - 1 proven methods: ...
    - 2 tools hold the limits: ...
    - 3 look as a viewer: ...
    - 4 views the drawing can carry: ...
    - 5 physical: ...
    - 6 note given twice: ...
    - 7 choices not mistakes: ...

MAP
  PLACES ........... the files a plan is written in (next-jobs, notes, story staging and plan files)
  POINTS ........... the eight lines: S1 and 1-7, what each must answer
  is_plan_line ..... a line that starts a plan
  block_faults ..... one section's text -> [] or the reasons it is refused
  text_faults ...... a whole file's text -> faults for every section holding a plan line in `only` (or every one)
  hook ............. PreToolUse (Edit/Write/MultiEdit): deny a plan-place edit that adds a plan without the block
  stop ............. Stop hook: plans added since the main line without the block (the shell route) -> block once
  check FILE ....... python3 source/plangate.py check FILE   (every plan in a file; exit 1 on a fault)
  template ......... python3 source/plangate.py template     (prints the block to fill in)
"""
import fnmatch
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAIN = 'claude/create-claude-md-oe8z4g'

PLACES = ('notes/next-jobs.md', 'notes/*.md', 'notes/plans/*.md', 'story/*-staging.txt', 'story/*plan*')
SKIP = ('notes/ledger/*', 'notes/logs/*', 'notes/plangate/*', 'notes/archive/*', 'notes/proposals/*')

POINTS = (
    ('S1', 'Statement One: the quality Sam asks for, within 15% of a week (say how it is kept cheap: reuse, catch '
           'early, read less)'),
    ('1', 'proven methods: the tool known to work for this kind of person, place or move (or practise it first, or '
          'say plainly it cannot be done yet)'),
    ('2', 'the tools hold the limits: which tool the fix goes INTO, so the fault cannot be drawn'),
    ('3', 'look as a viewer while building: phone size first, then full size where things meet'),
    ('4', 'views the drawing can carry: which angles, and that each is one the flat style holds'),
    ('5', 'physical things behave physically: weight, contact, cause and effect, built into the tool'),
    ('6', 'a note given twice: has Sam given this note before, and why did the first fix not hold'),
    ('7', 'choices are not mistakes: is this an artistic choice (made as asked) or a mistake (a tool changes)'),
)
DRAWING = {'1', '2', '3', '4', '5'}            # Sam, 6 Dec: these cannot be answered "add a check"
HEAD = re.compile(r'^\s*\**\s*gate\b.*(statement one|right first time)', re.I)
ROW = re.compile(r'^\s*[-*]\s*\**\s*(S1|[1-7])\b[^:]{0,60}:\s*(.*)$', re.I)
PLAN = re.compile(r'^\s*(?:[-*]\s*)?(?:\*\*|__)?\s*(?:(?:fix|staging|build|neck|new)\s+)?plan\b(?!\s+gate)', re.I)
CHECKY = re.compile(r'\b(check(er|s|ing)?|flag(s|ged)?|detect(s|or|ed)?|catch(es)?|backstop|scan(s|ner)?|'
                    r'warn(s|ing)?|report(s|ed)?|test(s)?)\b', re.I)
INTO = re.compile(r'\b(in|into|inside)\s+(the\s+|every\s+|each\s+)?(\w+\s+){0,2}(drawing|kit|tool|shape|route|pose|'
                  r'outline|body|figure)s?\b|\bbuilt\s+in(to)?\b|\bcannot\s+be\s+drawn\b|\bone\s+(\w+\s+)?'
                  r'(shape|part|piece|outline)\b|\bdrawn\s+as\s+one\b|\bproven\b|\bpractis', re.I)
EMPTY = re.compile(r'^\s*(n/?a|none|tbd|todo|same|-|\?|\.\.\.|see above|later|yes|no|ok)\s*\.?\s*$', re.I)
COST = re.compile(r'\d+\s*%|\bcost|\bbudget|\bcheap|\breus|\bread(ing)?\s+less', re.I)


def in_place(rel):
    rel = rel.replace(os.sep, '/')
    return any(fnmatch.fnmatch(rel, p) for p in PLACES) and not any(fnmatch.fnmatch(rel, p) for p in SKIP)


def is_plan_line(line):
    return bool(PLAN.match(line))


def block_faults(text):
    """One section's text -> [] or why its plan is refused."""
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines) if HEAD.match(l)), None)
    if start is None:
        return ['no "Gate (Statement One and Right first time):" block: answer S1 and points 1-7, one line apiece '
                '(python3 source/plangate.py template)']
    got = {}
    for l in lines[start + 1:start + 20]:
        m = ROW.match(l)
        if m:
            got.setdefault(m.group(1).upper(), m.group(2).strip())
    why = []
    for key, what in POINTS:
        ans = got.get(key)
        name = 'Statement One' if key == 'S1' else f'point {key}'
        if ans is None:
            why.append(f'{name} not answered ({what})')
        elif EMPTY.match(ans) or len(ans.split()) < 6:
            why.append(f'{name} answered too thinly ("{ans}"): one real line ({what})')
        elif key == 'S1' and not COST.search(ans):
            why.append(f'Statement One does not say how the cost is kept within 15% of a week ("{ans[:60]}")')
        elif key in DRAWING and CHECKY.search(ans) and not INTO.search(ans):
            why.append(f'{name} is about drawing correctly and is answered with a check ("{ans[:70]}"): say where the '
                       'fix goes INTO the drawing, kit or tool so the fault cannot be drawn; a checker only as backstop')
    return why


def sections(text):
    """[(heading, section text)] split at '## ' headings (the text before the first is one section too)."""
    out, cur, head = [], [], ''
    for l in text.splitlines():
        if l.startswith('## ') or l.startswith('# '):
            if cur:
                out.append((head, '\n'.join(cur)))
            cur, head = [l], l
        else:
            cur.append(l)
    if cur:
        out.append((head, '\n'.join(cur)))
    return out


def text_faults(text, only=None):
    """Faults for every section holding a plan line (in `only`, a set of stripped lines, when given)."""
    why = []
    for head, sec in sections(text):
        plans = [l for l in sec.splitlines() if is_plan_line(l) and (only is None or l.strip() in only)]
        if plans:
            why += [f'{(head or "top").strip("# ")[:60]}: {w}' for w in block_faults(sec)]
    return why


def _after(tool, inp, path):
    """(text before, text after) of the file this Edit/Write/MultiEdit makes."""
    try:
        before = open(path, encoding='utf-8').read()
    except OSError:
        before = ''
    if tool == 'Write':
        return before, inp.get('content') or ''
    edits = inp.get('edits') if tool == 'MultiEdit' else [inp]
    after = before
    for e in edits or []:
        old, new = e.get('old_string') or '', e.get('new_string') or ''
        after = after.replace(old, new) if e.get('replace_all') else after.replace(old, new, 1)
    return before, after


def added_plans(before, after):
    old = {l.strip() for l in before.splitlines()}
    return {l.strip() for l in after.splitlines() if is_plan_line(l) and l.strip() not in old}


def decide(data):
    tool = data.get('tool_name') or ''
    if tool not in ('Edit', 'Write', 'MultiEdit'):
        return []
    inp = data.get('tool_input') or {}
    path = inp.get('file_path') or ''
    root = data.get('cwd') or ROOT
    rel = os.path.relpath(path, root) if os.path.isabs(path) else path
    if rel.startswith('..') or not in_place(rel):
        return []
    before, after = _after(tool, inp, path if os.path.isabs(path) else os.path.join(root, path))
    new = added_plans(before, after)
    return [f'{rel}: {w}' for w in text_faults(after, new)] if new else []


def hook():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return 0
    why = decide(data)
    if why and __import__('override').skip('plan gate: ' + ' | '.join(why), data.get('transcript_path'), sys.stderr):
        why = []
    if why:
        print('plan REFUSED (the plan gate, Sam 6 Dec): a plan for a build or fix first answers Statement One and '
              'the seven Right First Time points, one line apiece.\n' + '\n'.join(why) +
              '\nThe block to fill in: python3 source/plangate.py template', file=sys.stderr)
        return 2
    return 0


def _git(*a):
    r = subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def stop_faults():
    """Plans added (committed or not) since the main line, in plan places, without the block."""
    base = _git('merge-base', 'HEAD', f'origin/{MAIN}')
    base = (base or 'HEAD').strip()
    names = set((_git('diff', '--name-only', base) or '').split()) | set(
        (_git('ls-files', '--others', '--exclude-standard') or '').split())
    why = []
    for rel in sorted(n for n in names if in_place(n)):
        try:
            after = open(os.path.join(ROOT, rel), encoding='utf-8').read()
        except OSError:
            continue
        before = _git('show', f'{base}:{rel}') or ''
        new = added_plans(before, after)
        if new:
            why += [f'{rel}: {w}' for w in text_faults(after, new)]
    return why


def stop():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        data = {}
    if data.get('stop_hook_active'):
        return 0
    why = stop_faults()
    if why and __import__('override').skip('plan gate (end of turn)', data.get('transcript_path'), sys.stderr):
        why = []
    if why:
        print(json.dumps({'decision': 'block', 'reason': 'plan gate (Sam, 6 Dec): a plan was saved without its block '
                          'answering Statement One and the seven Right First Time points:\n' + '\n'.join(why) +
                          '\nAdd it (python3 source/plangate.py template) before going on.'}))
    return 0


def template():
    print('Gate (Statement One and Right first time):')
    for key, what in POINTS:
        print(f'- {key} {what.split(":")[0]}: ')


def main(a):
    sys.path.insert(0, HERE)
    if a[:1] == ['hook']:
        __import__('hookran').ran('plangate.py hook')
        sys.exit(hook())
    if a[:1] == ['stop']:
        __import__('hookran').ran('plangate.py stop')
        sys.exit(stop())
    if a[:1] == ['template']:
        return template()
    if a[:1] == ['check'] and len(a) > 1:
        why = text_faults(open(a[1], encoding='utf-8').read())
        print('\n'.join(why) or 'plan gate: every plan answers Statement One and points 1-7')
        sys.exit(1 if why else 0)
    print(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
