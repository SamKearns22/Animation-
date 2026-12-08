#!/usr/bin/env python3
"""MAP  framestore: drawn frames kept BETWEEN chats (Sam's Y, 4 Dec, DWP'd chat 14: "we have a rule about animatic
frames being saved to save time"). Rule 95 keeps every drawn frame in the machine's picture cache, but each chat
starts on a fresh, empty machine, so the rule only ever saved time inside one chat: animatic 4 of DWP'd redrew all
656 frames (about 50 min) for fixes in three shots.

Now the cache of a film's render is also kept in the project's online store: one branch per film and size,
`frames/<cache folder name>`, holding ONE commit (no history, so it never grows; pushed over the last one). A render
whose cache is empty fetches it first. The frames keep their stamps (rule 95), so after a code change the render
says how many are out of date; name the changed shots with `--redo SHOT` and every other shot is reused.

    fetch(cache, film) .... into an empty cache, the film's kept frames (how many came, 0 if none)
    save(cache, film) ..... the cache pushed over the film's kept frames (True when it went)
    python3 source/framestore.py save|fetch FILM [FOLDER]   by hand (FOLDER default FILM-540x960-ss1, the animatic)
    key(cache) ............ the branch name

Only for real films (notes/<film>.md exists) and never when FRAMESTORE=0 (kit tests render made-up films).
`branches.py scan` skips frames/ branches: they hold pictures, never work to merge.
"""
import os
import subprocess
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PREFIX = 'frames/'
MAX_MB = 400                     # a cache bigger than this is not pushed (a final at full size: say so, keep local)


def key(cache):
    return PREFIX + os.path.basename(os.path.normpath(cache))


def _on(film, root):
    names = {film, film.replace('_', '-'), film.replace('-', '_')}
    return os.environ.get('FRAMESTORE', '1') != '0' and any(
        os.path.exists(os.path.join(root, 'notes', f'{n}.md')) for n in names)


def _git(root, *a, env=None, inp=None):
    return subprocess.run(['git', '-C', root, *a], capture_output=True, text=inp is None, input=inp,
                          env={**os.environ, **(env or {})})


def _clear_stale_locks(root):
    """Remove git's lock files when no git job is running (a killed fetch leaves one). True if any went."""
    ps = subprocess.run(['ps', '-eo', 'stat=,comm='], capture_output=True, text=True).stdout.splitlines()
    if any(l.split()[1:2] == ['git'] and not l.split()[0].startswith('Z') for l in ps if l.split()):
        return False                              # a git job really is running (a finished, uncollected one is 'Z')
    gd = _git(root, 'rev-parse', '--absolute-git-dir').stdout.strip()
    gone = False
    for dp, _, fs in os.walk(gd):
        for f in fs:
            if f.endswith('.lock'):
                os.remove(os.path.join(dp, f))
                gone = True
    return gone


def fetch(cache, film, root=None, remote='origin'):
    """Into an empty cache: the film's kept frames from the online store. Returns how many pictures came."""
    root = root or ROOT
    if not _on(film, root):
        return 0
    have = sum(1 for f in os.listdir(cache) if f.endswith('.png')) if os.path.isdir(cache) else 0
    if have > 5:
        return 0
    ref = f'+refs/heads/{key(cache)}:refs/framestore/{os.path.basename(cache)}'
    there = _git(root, 'ls-remote', '--heads', remote, key(cache))
    if there.returncode == 0 and not there.stdout.strip():
        print(f'kept frames: none online for {key(cache)} (all frames will be drawn)', flush=True)
        return 0
    r = _git(root, 'fetch', '--depth', '1', remote, ref)
    if r.returncode:                              # chat 17: a stale git lock made this fail and it read as "none online"
        if _clear_stale_locks(root):
            r = _git(root, 'fetch', '--depth', '1', remote, ref)
    if r.returncode:
        raise SystemExit(f'STOP: the online store has frames for {key(cache)} but they could not be fetched '
                         f'({(r.stderr or "")[-200:].strip()}). Fix this first (a full redraw is about an hour); '
                         'FRAMESTORE=0 skips the store on purpose.')
    os.makedirs(cache, exist_ok=True)
    arc = subprocess.run(['git', '-C', root, 'archive', f'refs/framestore/{os.path.basename(cache)}'],
                         capture_output=True)
    if arc.returncode:
        return 0
    subprocess.run(['tar', '-x', '-C', cache], input=arc.stdout, check=False)
    got = sum(1 for f in os.listdir(cache) if f.endswith('.png'))
    print(f'kept frames: {got} fetched from the online store ({key(cache)})', flush=True)
    return got


def save(cache, film, root=None, remote='origin', tries=4):
    """The whole cache pushed as the one commit of the film's frames branch (over the last one). Never raises."""
    root = root or ROOT
    try:
        if not _on(film, root) or not os.path.isdir(cache):
            return False
        mb = sum(os.path.getsize(os.path.join(cache, f)) for f in os.listdir(cache)) / 1e6
        if mb > MAX_MB:
            print(f'kept frames: not saved online ({mb:.0f} MB, over {MAX_MB}); kept on this machine only', flush=True)
            return False
        with tempfile.TemporaryDirectory() as tmp:
            gd = _git(root, 'rev-parse', '--absolute-git-dir').stdout.strip()
            env = {**os.environ, 'GIT_INDEX_FILE': os.path.join(tmp, 'index'), 'GIT_DIR': gd, 'GIT_WORK_TREE': cache}
            if subprocess.run(['git', 'add', '-A', '-f', '.'], cwd=cache, env=env, capture_output=True).returncode:
                return False
            tree = subprocess.run(['git', 'write-tree'], cwd=cache, env=env, capture_output=True,
                                  text=True).stdout.strip()
        msg = f'Kept frames for {film} ({os.path.basename(cache)}), {time.strftime("%d %b %H:%M")}'
        sha = _git(root, 'commit-tree', tree, '-m', msg).stdout.strip()
        if not sha:
            return False
        for k in range(tries):
            if _git(root, 'push', '-q', '-f', remote, f'{sha}:refs/heads/{key(cache)}').returncode == 0:
                print(f'kept frames: saved online ({mb:.0f} MB) as {key(cache)}', flush=True)
                return True
            time.sleep(2 ** (k + 1))
        print(f'kept frames: the push to {key(cache)} was refused; kept on this machine only', flush=True)
    except Exception as e:                       # a store that fails never costs the render
        print(f'kept frames: not saved online ({e})', flush=True)
    return False


if __name__ == '__main__':          # python3 source/framestore.py save|fetch FILM [SIZE-FOLDER, default FILM-540x960-ss1]
    import sys
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ('save', 'fetch'):
        raise SystemExit(__doc__)
    folder = a[2] if len(a) > 2 else f'{a[1]}-540x960-ss1'
    c = os.path.join(os.environ.get('FILM_CACHE', os.path.expanduser('~/.cache/filmcache')), folder)
    print(save(c, a[1]) if a[0] == 'save' else fetch(c, a[1]))
