#!/usr/bin/env python3
"""MAP  kitfilm: the kit tests at each film's start and end, not in every chat (rule 90; Sam, 25 Nov: "Make the kit check
happen at the beginning and the end of every film. If something major changes in the kits, then you can manually
suggest making one to me. Currently, it is wasting usage and time to do this with every chat."; proposal
notes/proposals/kit-tests-per-film.md, the judged pick V2).

  FILMS ............. notes/kittest-films.tsv (committed; merge=union): one row per kit run point of a film:
                      film, kind (start | final), when, chat. A film with no 'start' row has not had its first chat.
  begun(), begin(), lessons(): where a film starts and ends (Sam, 26 Nov): the screenplay and title; the lessons.
                      kit tests at a film's start (at_start's first chat, begin) and end (lessons)
  AT_START .......... False (Sam, 5 Dec): no kit run at a film's start; only lessons (the end) runs them, JOBS at once
                      stale kit tests in the background (watcher.py kittests-bg); in every chat, saves which tests are
                      stale now (local file), so the end can tell what THIS chat's changes made stale. Tool jobs (no
                      --film) start no run.
                      put to Sam (a full kit check, run only on his Y). Never a stop.

The setup hook no longer starts any kit run (setup.sh); finish.py's gate before an animatic or final is unchanged
(Change 2, keeping it before animatics: Sam's Y, 25 Nov; ANIMATIC_GATE).

    python3 source/kitfilm.py begin FILM         Sam gave the screenplay and title: the film's start (run in that chat);
                                                 also the kit found for it (B3: lookups)
    python3 source/kitfilm.py lookups FILM       the list to fill (kitlist.py), the face tool per filed person
    python3 source/kitfilm.py lessons FILM       Sam asked for the film's lessons: the film's end (the stale tests)
    python3 source/kitfilm.py status [FILM]      the films' start / end rows
"""
# BUILT-IN 90 | The kit tests run only at a film's end, four at once. | test: kit_reds_marked
import os
import subprocess
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILMS = os.path.join(ROOT, 'notes', 'kittest-films.tsv')
#                             the end of the film ... we're doing it too much with very little benefit": no run at a film's
#                             start (its first chat neither starts nor waits for one); the end (lessons) runs them, 4 at once
#                             (was True: Change 2, 25 Nov, the kit gate before every animatic)


def sid_now():
    return os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID', '').split('_')[-1] or 'local'


def rows(path=None):
    p = path or FILMS
    if not os.path.exists(p):
        return []
    return [ln.rstrip('\n').split('\t') for ln in open(p, encoding='utf-8') if ln.count('\t') >= 3]


def _add(film, kind, sid, path=None):
    p = path or FILMS
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'a', encoding='utf-8') as f:
        f.write(f'{film}\t{kind}\t{datetime.now(timezone.utc).isoformat(timespec="minutes")}\t{sid}\n')


def _norm(film):
    return (film or '').replace('_', '-').strip().lower()


# Where a film starts and ends (Sam, 26 Nov, crowd pool chat 1: "The beginning of the film is when I give you the
# screenplay and title. The end of the film is when I ask for any lessons on the film that need to be learned."):
#   start: the film's notes carry the line 'Screenplay and title: given DATE' (the chat Sam gives them to writes it,
#          `kitfilm.py begin FILM`); a job without it (a tool, a pool, a practice clip) never starts the run
#   end:   `kitfilm.py lessons FILM`, run when Sam asks for the film's lessons: the stale tests, and the 'end' row
#          (a final render no longer runs or waits for them)
BEGUN = 'screenplay and title: given'


def begun(film, notes_dir=None):
    """True when the film's notes say Sam gave the screenplay and title (the film's start, Sam 26 Nov)."""
    p = os.path.join(notes_dir or os.path.join(ROOT, 'notes'), f'{_norm(film)}.md')
    try:
        return any(ln.strip().lower().startswith(BEGUN) for ln in open(p, encoding='utf-8'))
    except OSError:
        return False


def begin(film, notes_dir=None, sid=None, path=None):
    """Sam gave the screenplay and title in this chat: the start line in the notes, the start row, the kit looked up."""
    p = os.path.join(notes_dir or os.path.join(ROOT, 'notes'), f'{_norm(film)}.md')
    if not begun(film, notes_dir):
        with open(p, 'a', encoding='utf-8') as f:
            f.write(f'\nScreenplay and title: given {datetime.now(timezone.utc):%d %b %Y} (the film\'s start)\n')
    if any(_norm(r[0]) == _norm(film) and r[1] == 'start' for r in rows(path)):
        return f'{film} already started (its start row is on record)'
    _add(_norm(film), 'start', sid or sid_now(), path)
    print('\n'.join(lookups(film, notes_dir)))       # B3: the kit looked up for the plan chat
    return f'{film} starts (screenplay and title given)'


# B3 (replay test 2, Sam's Y, 27 Nov): the plan chat of Islamocommunism's replay spent 5-6 steps a real person
# finding the face tool route, and found the missing hair piece only on the cast sheet. At the film's start the kit
# is looked up for it: the list to fill by reading the catalogue (kitlist.py, 23 Dec), and the face tool (background, ~2 min each)
# for each real person whose photos are filed (references/faces/NAME/NN-front-WHERE.jpg) and named in the brief;
# its hair piece (or NEW), beard and sheet are written into the film's notes when it ends. Kittest start_lookups.
KIT_FOUND = '## Kit found at the start'
FACES = os.path.join(ROOT, 'references', 'faces')


def brief_lines(film, notes_dir=None):
    """The film's brief checklist rows (its notes' section whose heading names the brief and a checklist: bullets
    '- [ ] ...' or the template's table rows '| N | words | done? |')."""
    p = os.path.join(notes_dir or os.path.join(ROOT, 'notes'), f'{_norm(film)}.md')
    try:
        text = open(p, encoding='utf-8').read().splitlines()
    except OSError:
        return []
    out, inside = [], False
    for ln in text:
        if ln.startswith('## '):
            low = ln.lower()
            inside = 'brief' in low and 'checklist' in low
            continue
        if not inside:
            continue
        if ln.startswith('- '):
            w = ln[2:].strip()
            w = w[3:].strip() if w[:3] in ('[ ]', '[x]', '[X]') else w
            out.append(w)
        elif ln.startswith('|') and not ln.startswith('| #') and not ln.startswith('|--') and not ln.startswith('| ---'):
            cells = [c.strip() for c in ln.strip().strip('|').split('|')]
            if len(cells) >= 2 and cells[1]:
                out.append(cells[1])
    return [w for w in out if len(w) > 3]


def people_filed(text, faces=None):
    """[(name, front photos, picked)] for each person filed under references/faces whose folder name is a word of the
    brief: their front photos (*-front-*) and whether Sam's pick is on file (known: no face tool run)."""
    import re
    faces = faces or FACES
    words = set(re.findall(r"[a-z][a-z'-]+", text.lower().replace("\u2019", "'")))
    words = {w[:-2] if w.endswith("'s") else w for w in words}          # El-Sayed's -> el-sayed
    words |= {w.replace("'", '').replace('-', '') for w in words} | {p for w in words for p in w.split('-')}
    out = []
    for name in sorted(os.listdir(faces)) if os.path.isdir(faces) else []:
        d = os.path.join(faces, name)
        if not os.path.isdir(d) or name.lower() not in words:
            continue
        fronts = sorted(os.path.join(d, f) for f in os.listdir(d) if '-front' in f.lower()
                        and f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')))
        if fronts:
            out.append((name, fronts, os.path.exists(os.path.join(d, 'pick', f'{name}-pick.json'))))
    return out


def lookups(film, notes_dir=None, faces=None, launch_fn=None):
    """The kit looked up for a new film (B3): written under KIT_FOUND in its notes; the face tool started in the
    background for each new real person. Returns the lines written."""
    sys.path.insert(0, HERE)
    p = os.path.join(notes_dir or os.path.join(ROOT, 'notes'), f'{_norm(film)}.md')
    brief = brief_lines(film, notes_dir)
    out = ['', KIT_FOUND, f'(kitfilm begin, {datetime.now(timezone.utc):%d %b}: the empty list to fill by reading '
           'the catalogue; the face tool per real person filed under references/faces)']
    if not brief:
        out.append(f'- no brief checklist in the notes yet: write it, then `python3 source/kitfilm.py lookups {film}`')
    import kitlist                        # cost-cutting job C (Sam's Y, 23 Dec): the list is filled by reading, not by
    if brief and kitlist.HEAD not in (open(p, encoding='utf-8').read() if os.path.exists(p) else ''):   # word matching
        out += kitlist.blank(brief)
        out.append('')
        out.append('### The face tool, per real person')
    for name, fronts, picked in people_filed(' '.join(brief), faces):
        if picked:
            out.append(f'- {name}: Sam\'s pick is on file (references/faces/{name}/pick): KNOWN')
            continue
        dst = os.path.join(faces or FACES, name, 'draft')
        (launch_fn or _face_bg)(film, name, dst, fronts, p)
        out.append(f'- {name}: the face tool started in the background on {len(fronts)} front photos (about 2 min); '
                   f'its hair piece, beard and sheet are added here when it ends')
    with open(p, 'a', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    try:                                  # Right first time, step 2 (5 Dec): the proven way for each kind of thing
        import methods                    # this film has, read before planning (methods.py)
        out += methods.write(film, notes_dir)
    except Exception as e:                # never in silence
        out.append(f'- methods.py could not run: {e}')
    return out


def _face_bg(film, name, dst, fronts, notes):
    subprocess.Popen([sys.executable, os.path.join(HERE, 'kitfilm.py'), 'face', film, name, dst, notes] + list(fronts),
                     cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


def face_result(film, name, dst, notes, fronts, run_fn=None):
    """The background face tool run (B3): facepick on the person's front photos, then one line in the notes: the
    hair piece that fits (or NEW: a priced row in the estimate), the beard, the sheet to send Sam."""
    if run_fn is None:
        r = subprocess.run([sys.executable, os.path.join(HERE, 'facepick.py'), name, dst, '--satire'] + list(fronts),   # (a real person;
                           cwd=ROOT, capture_output=True, text=True)
        log = (r.stdout or '') + (r.stderr or '')
    else:
        log = run_fn()
    keep = [ln.strip() for ln in log.splitlines()
            if ln.strip().startswith((f'{name}: hair piece', f'{name}: NEW', 'beard:')) or ln.strip().endswith('-sheet.jpg')]
    line = f'- {name} (face tool done, as satire; a hero to look handsome: run facepick.py again with --hero): ' + ('; '.join(keep) if keep else 'FAILED, no result: run facepick.py by hand')
    with open(notes, 'a', encoding='utf-8') as f:
        f.write(line + '\n')
    return line


def lessons(film, sid=None, path=None):
    """Sam asked for the film's lessons (the film's end): the kit tests and the 'end' row, then the film's numbers."""
    ok = subprocess.run([sys.executable, os.path.join(HERE, 'kittests.py')], cwd=ROOT).returncode == 0
    _add(_norm(film), 'end', sid or sid_now(), path)
    try:                                         # Sam's Y, 2 Dec: the process breakdown's numbers at each film's end
        import costbook
        print('\n'.join(costbook.rebuild()))
    except Exception as e:
        print(f'BROKEN (costbook): the process breakdown\'s numbers could not be rebuilt ({e})')
    try:                                         # Vetoed lessons fix 11 (Sam's Y, 18 Dec): hand searches against
        import stepcost                          # Vetoed's 25-26%, and what they looked for
        print('\n'.join(stepcost.searched_lines(_norm(film))))
    except Exception as e:
        print(f'BROKEN (stepcost searched): the hand-search measure could not run ({e})')
    return ok


def main(argv):
    if argv[:1] == ['status']:
        film = argv[1] if len(argv) > 1 else None
        for r in rows():
            if not film or _norm(r[0]) == _norm(film):
                print('\t'.join(r))
        return 0
    if argv[:1] == ['lookups'] and len(argv) > 1:
        print('\n'.join(lookups(argv[1])))
        return 0
    if argv[:1] == ['face'] and len(argv) > 5:
        print(face_result(argv[1], argv[2], argv[3], argv[4], argv[5:]))
        return 0
    if argv[:1] == ['begin'] and len(argv) > 1:
        print(begin(argv[1]))
        return 0
    if argv[:1] == ['lessons'] and len(argv) > 1:
        ok = lessons(argv[1])
        print(f'kit tests: {argv[1]}\'s end-of-film check {"passed" if ok else "FAILED: fix or name each red before the lessons"}')
        return 0 if ok else 1
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
