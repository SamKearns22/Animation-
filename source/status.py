#!/usr/bin/env python3
"""status: the "where are we" page, story/status.md, written from the notes themselves (Sam, 24 Dec: "Surely the where we are page should update
automatically depending on...where we are"). Kept by hand it still showed films posted weeks before as waiting.

MAP
  page(read, names) .. the page. Films: every notes/FILM.md that opens with a "Title:" line, unless films.json says posted or its notes say **CLOSED;
                       its newest **Needs Sam:** and **Next:** lines, word for word. Jobs: notes/next-jobs.md, "Under way" and "Waiting for Sam".
  from_main() ........ the page from the newest main line; None when it cannot be made (and says so), so it never stops what it travels with

It is written again each time Sam's message is saved and at each chat's end (handover.py), straight onto the main line. Never edit the page: put the
truth in the film's notes or in next-jobs.md and it follows.

    python3 source/status.py        print the page from this copy's own files
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = 'story/status.md'
MAIN = 'origin/claude/create-claude-md-oe8z4g'
LONG = 260


def _short(s):
    """One line, cut at a sentence's end when it runs long."""
    s = ' '.join(s.split())
    if len(s) <= LONG:
        return s
    cut = max(s.rfind(e, 0, LONG) for e in ('. ', '; '))
    return s[:cut + 1] if cut > 60 else s[:LONG].rsplit(' ', 1)[0] + ' ...'


def _bullets(text):
    """The '- ' lines of a piece of notes, each with the lines that carry it on."""
    return [' '.join(b.split()) for b in re.findall(r'^- (.*(?:\n(?!- |#|\s*$).*)*)', text, re.M)]


def _section(text, head):
    m = re.search(r'^## ' + head + r'.*?\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    return m.group(1) if m else ''


def _line(bullets, word):
    """The first (newest) bullet that opens **word ...:**, without its label."""
    for b in bullets:
        m = re.match(r'\*\*' + word + r'\b([^*]*)\*\*:?\s*(.*)', b)
        if m:
            return _short(m.group(2) or m.group(1).strip(' :'))
    return 'not written in its notes'


def page(read, names):
    """read(path) -> a file's text; names: the files directly in notes/."""
    posted = {k.replace('_', '-') for k, v in json.loads(read('source/data/freeze/films.json')).items() if v.get('posted')}
    out = ['# Where everything stands', '',
           '(Written by `source/status.py` from the notes, each time Sam writes and at each chat\'s end. Never edit it: change the notes.)', '', '## Films']
    films = []
    for n in sorted(names):
        if not n.endswith('.md') or n.startswith('_') or n[:-3] in posted:
            continue
        t = read('notes/' + n)
        title = re.search(r'^Title: ([^\n]+)', '\n'.join(t.split('\n')[:6]), re.M)
        here = _section(t, 'Where')
        if not title or '**CLOSED' in here:
            continue
        b = _bullets(here)
        films += ['', f'**{title.group(1).split(". ")[0].rstrip(".")}** (notes/{n})', 'Needs Sam: ' + _line(b, 'Needs Sam'), 'Next: ' + _line(b, 'Next')]
    out += films or ['', 'None in the making.']
    jobs = read('notes/next-jobs.md')
    for head, said in (('Under way', 'Jobs under way'), ('Waiting for Sam', 'Waiting for Sam to say go')):
        out += ['', '## ' + said, ''] + (['- ' + _short(b) for b in _bullets(_section(jobs, head))] or ['None.'])
    return '\n'.join(out) + '\n'


def _git(*a):
    return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True, check=True).stdout


def from_main(old=None):
    try:
        return page(lambda p: _git('show', f'{MAIN}:{p}'), [x.split('/')[-1] for x in _git('ls-tree', '--name-only', MAIN, 'notes/').split('\n') if x])
    except Exception as e:                        # said, never in silence; Sam's message is saved all the same
        print(f'BROKEN (status): story/status.md could not be written again ({type(e).__name__}: {e})', file=sys.stderr)
        return None


if __name__ == '__main__':
    print(page(lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read(), os.listdir(os.path.join(ROOT, 'notes'))), end='')
