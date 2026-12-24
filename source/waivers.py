#!/usr/bin/env python3
"""waivers: rule 13's list of exceptions and its house look (tool chat, Sam Y 12 Nov; Blessed notes 45, 52: the
newsreader was skipped in a code comment and had no mouth; rule 80's knees-and-lap check never ran in the TV room).

MAP (rule 61):
  LIST_NAME 40       which film settings are exceptions to a check (HANDS_OK, LINE_OK, ALLOWED_POPS ... any *_OK)
  rows 55            the film's list of exceptions: the notes' "## Exceptions" table (check | who | why | looked at)
  waived 85          is (check, who) written in that table, with a reason and where it was looked at full size
  entries 100        every exception the film's settings make, as (check, who)
  gate_faults 120    pre-flight's gate: each one with no written reason (refuses), and the whole list printed
  install 145        the house look: logs, every front head drawn, whether the house head (burnham's own) drew it
  look_faults 180    everyone on the film's face system: no one on the house head while anyone has their own face
  lap_faults 205     rule 80: anyone seated front on (front or three-quarter) shows knees and lap
  unseen_faults 225  everyone in CAST is seen by the drawing checks (hands, facing, look, lap) at least once
  ANSWERS            named-lines change 2 (Sam's Y, 23 Nov; rule 59): each warning left has its own written answer
  answers            the notes' answered warnings: | `the warning's exact words` | - | why | looked at | kind | owner |
  is_blind           a warning whose check could not see the film: it can never be answered, only cured
  split              (answered, left): the render and pre-flight's stamp count only what is left
  release            a render held for its picture checks goes through once every line is answered (no second render)
  main 245           python3 source/waivers.py FILM: the film's exceptions and which have no written reason;
                     python3 source/waivers.py todo FILM: the rows to fill for every warning still unanswered

The list of exceptions lives in the film's notes (notes/NAME.md), never in code (a code comment, or a 'why' in an
allow-list, is never the reason). Rows: | check | who | why | looked at full size |, one per person or thing left out
of a check; `who` may be a pattern (Journalist*). The check is the setting's name (HANDS_OK) or the check's own name
('house look', 'lap', 'drawing checks', 'camera feel').
"""
import fnmatch
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# A film setting is an exception list when its name ends _OK, or it is one of these. Not exceptions: ALLOWED,
# ALLOWED_CONTACTS and TOUCHES (the touches the staging means, each checked for depth), LINE_OK_WHY (reasons).
def rows(text):
    """The notes' "## Exceptions" table: [(check, who, why, looked)]."""
    m = re.search(r'^##+ *(The )?(list of )?exceptions.*?$(.*?)(?=^## |\Z)', text, re.M | re.S | re.I)
    out = []
    for ln in (m.group(3).splitlines() if m else []):
        if not ln.strip().startswith('|') or re.match(r'^\s*\|[\s:|-]+\|\s*$', ln):
            continue
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c) < 4 or c[0].lower() == 'check':
            continue
        out.append((c[0], c[1], c[2], c[3]))
    return out


def _who_matches(pattern, who):
    p, w = pattern.strip('`*_ ').lower() or '*', str(who).lower()
    return fnmatch.fnmatchcase(w, pattern.lower().strip('` ')) or fnmatch.fnmatchcase(w, p) or p == w


def waived(table, check, who):
    """The row that excuses `who` from `check`, if it has a reason and a full-size look; else None."""
    for c, w, why, looked in table:
        if c.strip('` ').lower() == check.lower() and _who_matches(w, who) and why and looked:
            return (c, w, why, looked)
    return None


# ------------------------------------------------------------------------------------------------- the house look
# ------------------------------------------------------------------------------- answered warnings (named-lines)
# named-lines change 2 (Sam's Y, 23 Nov; rule 59). Before: one switch (--faults-named) waved a film's whole warning list
# through, so Milburn's same 61 lines went past every round and the name-card fault hid among them. Now each warning
# left needs its own row in the notes' "## Exceptions": | `the warning's exact words` | - | why | where it was looked
# at full size | chosen or real | who fixes it |. The words must match exactly, so a warning whose numbers change comes
# back. A warning from a check that could not see the film (blind) cannot be answered: hand the check what it needs.
ANSWER_KINDS = ('chosen', 'real')
BLIND = re.compile(r"COULD NOT TEST|could not (test|run|see)|did not run|cannot run|can't run|not checked|"
                   r"\bskipped\b|the film (has|gives|defines) no |has no facing|no camera in the plan|looks at nothing|"
                   r"so the [a-z' -]+ (check|test)s? cannot run", re.I)


def _norm(line):
    # the pixel count of a depth-order line varies a little run to run (chat 19, Open Wounds: 26389 then 25235 px for
    # the same overlap), so an answer matches the line whatever the count
    s = re.sub(r'\s+', ' ', str(line).replace('|', '/').strip().lstrip('-').strip().strip('`')).strip()
    return re.sub(r'up to \d+ px\)', 'up to N px)', s)


def is_blind(line, film=None):
    """A warning whose check could not see the film. SHOT CAST's 'never on screen' is blind when the film has no
    scene(t) for it to read (Milburn: 21 such lines)."""
    if BLIND.search(str(line)):
        return True
    return (film is not None and str(line).startswith('SHOT CAST') and 'never on screen' in str(line)
            and not hasattr(film, 'scene'))


def answers(text):
    """{exact words: (why, looked, kind, owner)} for the answered-warning rows, and the faults of rows that are not
    complete (no reason, no look, a kind other than chosen or real, no owner)."""
    m = re.search(r'^##+ *(The )?(list of )?exceptions.*?$(.*?)(?=^## |\Z)', text or '', re.M | re.S | re.I)
    out, bad = {}, []
    for ln in (m.group(3).splitlines() if m else []):
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if not ln.strip().startswith('|') or not c or not c[0].startswith('`'):
            continue
        c += [''] * (6 - len(c))
        words, why, looked, kind, owner = _norm(c[0]), c[2], c[3], c[4].lower().strip('* '), c[5]
        miss = [n for n, v in (('why', why), ('looked at', looked), ('owner', owner)) if not v]
        if kind not in ANSWER_KINDS:
            miss.append('kind (chosen or real)')
        if miss:
            bad.append(f'ANSWER incomplete for "{words[:80]}": no {", no ".join(miss)}')
            continue
        out[words] = (why, looked, kind, owner)
    return out, bad


def split(lines, text, film=None):
    """(answered [(line, row)], left [line]). Blind lines are always left, marked, even when a row answers them."""
    table, bad = answers(text)
    done, left = [], list(bad)
    for x in lines:
        row = table.get(_norm(x)) or next((r for k, r in table.items() if '*' in k and fnmatch.fnmatchcase(_norm(x), k)),
                                          None)   # a pattern answers a family of lines with one reason (chat 19)
        if is_blind(x, film):
            left.append(x if not row else f'{x} [BLIND: a check that could not see the film cannot be answered; '
                                          'hand it what it needs]')
        elif row:
            done.append((x, row))
        else:
            left.append(x)
    return done, left


def todo_rows(left):
    """The rows to paste into "## Exceptions" and fill (blind ones are not offered: they are cured, not answered)."""
    return [f'| `{_norm(x)}` | - | WHY | WHERE LOOKED AT FULL SIZE | chosen or real | WHO FIXES IT |'
            for x in left if not is_blind(x) and not x.startswith('ANSWER incomplete')]


if __name__ == '__main__':
    main()
