"""kittests_store: the tool audit's tests (Sam, 2 Dec 2026: only the newest tools for new films; old things moved to
the store, never deleted; notes/tool-audit-list.md).

MAP
  audiokit_same_as_mossad_audio() .. the kit's sound file gives exactly the sound of the finished film's file it was
                                     copied from (load, line, speech, pauses, master, limit_check, write_wav)
  new_film_kit_loads_no_old_film() .. the template, voices.py and signoff.py load no finished film's own file (the
                                     template loaded Mossad's two files until 3 Dec); the old template is caught
  caption_scale_without_old_film() .. a caption on a full-size picture is drawn at the picture's scale with no old
                                     film loaded (it read Burnham's film file for its scale: small, at the top)
"""
import ast
import os
import subprocess
import tempfile

from kittests import HERE, test

NEW_FILM_KIT = ('satire_template', 'voices', 'signoff', 'audiokit')


def film_loads(src):
    """The finished films' own files a piece of code loads by name (imports anywhere in it, import_module/__import__
    with a written name): freeze.FILM decides what is a film's own file."""
    import freeze
    got = set()
    for n in ast.walk(ast.parse(src)):
        names = []
        if isinstance(n, ast.Import):
            names = [a.name for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.module and n.level == 0:
            names = [n.module]
        elif (isinstance(n, ast.Call) and getattr(n.func, 'attr', getattr(n.func, 'id', None)) in
              ('import_module', '__import__') and n.args and isinstance(n.args[0], ast.Constant)):
            names = [str(n.args[0].value)]
        got |= {m.split('.')[0] for m in names if freeze.FILM.match(m.split('.')[0])}
    return got


@test
def audiokit_same_as_mossad_audio():
    """Tool audit stage 2 (3 Dec): the template, voices.py and signoff.py took their sound from mossad_audio.py and
    burnham_film.py, two finished films' files. audiokit now holds the same functions, copied word for word; on two
    real takes every step must give the same samples, so moving the films' files to the store changes no sound."""
    import numpy as np
    import audiokit as K
    import burnham_film
    import mossad_audio as M
    same = []
    for name in ('disgraced-h1', 'disgraced-h2'):
        path = os.path.join(HERE, 'audio', name + '.m4a')
        a, b = M.line(name), K.line(name)
        same.append(np.array_equal(burnham_film.load(path), K.load(path)))
        same.append(np.array_equal(a, b))
        same.append(M.pauses(a, 0.12) == K.pauses(b, 0.12))
        same.append(np.array_equal(M.speech(a), K.speech(b)) if hasattr(M.speech(a), 'shape')
                    else M.speech(a) == K.speech(b))
    mix = np.concatenate([M.line('disgraced-h1'), np.zeros(K.SR // 2), M.line('disgraced-h2')])
    same.append(all(np.array_equal(x, y) for x, y in zip(M.master(mix), K.master(mix))))   # (sound, gain)
    same.append(M.limit_check(mix) == K.limit_check(mix))
    d = tempfile.mkdtemp()
    M.write_wav(os.path.join(d, 'm.wav'), mix[:K.SR])
    K.write_wav(os.path.join(d, 'k.wav'), mix[:K.SR])
    same.append(open(os.path.join(d, 'm.wav'), 'rb').read() == open(os.path.join(d, 'k.wav'), 'rb').read())
    return all(same), f'{sum(same)} of {len(same)} steps give the same samples'


@test
def new_film_kit_loads_no_old_film():
    """Tool audit (Sam, 2 Dec: "ensure that all future films are not touching old ideas and old code"): the files a new
    film is built from load no finished film's own file. The template before 3 Dec loaded mossad.py and
    mossad_audio.py, voices.py and signoff.py burnham_film.py: that old template must be caught. (Only their own
    loads for now; the kit files they load are cleared one by one in stage 2: notes/tool-audit-list.md, list B.)"""
    now = {m: sorted(film_loads(open(os.path.join(HERE, m + '.py')).read())) for m in NEW_FILM_KIT}
    old = subprocess.run(['git', 'show', 'a33b8e9e:source/satire_template.py'], cwd=HERE, capture_output=True,
                         text=True).stdout
    caught = sorted(film_loads(old)) if old else None
    ok = not any(now.values()) and caught == ['mossad', 'mossad_audio']
    return ok, f'now: {now}; old template caught: {caught}'


@test
def caption_scale_without_old_film():
    """Tool audit stage 2 (3 Dec): subtitles.draw took the picture's scale from burnham.py (a finished film's file) and
    fell back to 1 without it, so the template's caption came out half size near the top once the template stopped
    loading Burnham. In a fresh process with no old film loaded, a caption on a 2x picture must match the same caption
    drawn with burnham loaded (the old way), and the old fallback (scale 1) must differ."""
    code = ('import sys; sys.path.insert(0, %r)\n'
            'import hashlib, subtitles as S\nfrom PIL import Image\n'
            '{pre}\nim = Image.new("RGBA", (2160, 3840), (200, 190, 170, 255)); S.draw(im, "This is a template line.")\n'
            'print(hashlib.md5(im.tobytes()).hexdigest())') % HERE
    run = lambda pre: subprocess.run(['python3', '-c', code.format(pre=pre)], capture_output=True, text=True).stdout.strip()
    new, old = run(''), run('import burnham')
    flat = subprocess.run(['python3', '-c', code.format(pre='').replace('S.draw(im, "This', 'S.draw(im, ss=1, text="This')],
                          capture_output=True, text=True).stdout.strip()
    ok = bool(new) and new == old and flat != new
    return ok, f'no old film = with burnham: {new == old}; scale 1 differs (the fault): {flat != new}'
