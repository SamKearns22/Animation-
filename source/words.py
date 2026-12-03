#!/usr/bin/env python3
"""Word times from Sam's own recordings (speech-to-text), for every film (chat 29 of Open Wounds, 26 Nov; Sam: "Y install").

MAP
  times(path) ........ [(start, end, word)] seconds into the take; heard once by faster-whisper and saved beside the
                       take as NAME.words.json, so a later chat (or one without the tool) reads the saved times
  text(path) ......... the words heard, as one string (to check a take is the line, or which half of it)
  track(words, env) .. the lip track for one line from its word times: each word's shapes inside its own time, so the
                       mouth moves on the real moment each word is said (was: syllables spread evenly over the line)
  at_word(words, w) .. when the k-th word matching w starts (moves and beats land on it)

    python3 source/words.py hear TAKE.m4a [TAKE ...]        print each take's words and times (saves the .words.json)

The tool: faster-whisper. The audio is decoded with the project's own ffmpeg, never PyAV's reader (its newer
versions refuse faster-whisper's call: chat 29).
KEPT IN THE PROJECT (Sam, 3 Dec: "permanently installed, no rooting for it every time"): the model 'small.en' lives in
source/data/whisper/model (model.bin split in 45 MB parts, joined once per container into ~/.cache/words-model and
checked against model.bin.sha256), and the program's install files in source/data/whisper/wheels. So it never needs
huggingface.co or PyPI (both have been refused by some chats' network setting). setup.sh does both at start; this file
does them too if setup.sh did not, so `python3 source/words.py hear` always works:
    python3 source/words.py ready      join the model and install the program if missing (prints where it is)
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KEPT = os.path.join(HERE, 'data', 'whisper')                      # the project's own copy (Sam, 3 Dec)
JOINED = os.path.expanduser('~/.cache/words-model/small.en')       # the parts joined, once per container
MODEL = os.environ.get('WORDS_MODEL', 'small.en')                  # a different model only if asked for
_M = []


def _join_model():
    """The kept model's folder, ready to load: model.bin joined from its parts and checked."""
    import glob
    import hashlib
    import shutil
    src = os.path.join(KEPT, 'model')
    want = open(os.path.join(src, 'model.bin.sha256')).read().split()[0]
    stamp = os.path.join(JOINED, 'model.bin.sha256')
    if os.path.exists(stamp) and open(stamp).read().split()[0] == want and os.path.exists(os.path.join(JOINED, 'model.bin')):
        return JOINED
    os.makedirs(JOINED, exist_ok=True)
    tmp, h = os.path.join(JOINED, 'model.bin.tmp'), hashlib.sha256()
    with open(tmp, 'wb') as out:
        for part in sorted(glob.glob(os.path.join(src, 'model.bin.part*'))):
            b = open(part, 'rb').read()
            h.update(b)
            out.write(b)
    if h.hexdigest() != want:
        os.remove(tmp)
        raise RuntimeError('words.py: the kept speech-to-text model is damaged (parts do not match model.bin.sha256)')
    os.replace(tmp, os.path.join(JOINED, 'model.bin'))
    for f in ('config.json', 'tokenizer.json', 'vocabulary.txt'):
        shutil.copy(os.path.join(src, f), JOINED)
    shutil.copy(os.path.join(src, 'model.bin.sha256'), stamp)
    return JOINED


def _install():
    """faster-whisper from the kept install files, if this container lacks it (no internet needed)."""
    try:
        import faster_whisper  # noqa: F401
        return
    except ImportError:
        pass
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--no-index', '--find-links',
                    os.path.join(KEPT, 'wheels'), 'faster-whisper'], check=True)


def ready():
    _install()
    return _join_model() if MODEL == 'small.en' else MODEL


def _model():
    if not _M:
        where = ready()
        from faster_whisper import WhisperModel
        _M.append(WhisperModel(where, device='cpu', compute_type='int8'))
    return _M[0]


def _pcm16k(path):
    import numpy as np
    import imageio_ffmpeg
    raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-loglevel', 'error', '-i', path, '-ac', '1', '-ar', '16000',
                          '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0


def _saved(path):
    return os.path.splitext(path)[0] + '.words.json'


def times(path):
    """[(start, end, word)] for one take, heard once and saved beside it."""
    sp = _saved(path)
    if os.path.exists(sp) and os.path.getmtime(sp) >= os.path.getmtime(path):
        return [tuple(w) for w in json.load(open(sp))['words']]
    segs, _ = _model().transcribe(_pcm16k(path), word_timestamps=True, language='en')
    out = [(round(w.start, 3), round(w.end, 3), w.word.strip()) for s in segs for w in s.words]
    json.dump({'take': os.path.basename(path), 'model': MODEL, 'words': out}, open(sp, 'w'), indent=0)
    return out


def text(path):
    return ' '.join(w for _, _, w in times(path))


def _bare(w):
    return re.sub(r"[^a-z0-9']", '', w.lower())


def at_word(words, w, k=1):
    """When the k-th word equal to w (punctuation and case ignored) starts; a phrase matches its first word in a run."""
    want = [_bare(x) for x in w.split()]
    n = 0
    for i in range(len(words)):
        if [_bare(x[2]) for x in words[i:i + len(want)]] == want:
            n += 1
            if n == k:
                return words[i][0]
    raise KeyError(f'{w!r} not heard in the take')


def track(words, env=None, env_rate=100, lead=1 / 12):
    """The lip track [(t0, t1, shape)] for one line: each word's shapes inside that word's own time."""
    import mouths
    out = []
    for a, b, w in words:
        b = max(b, a + 0.06)
        out += mouths.track(w, [(a, b)], env=env, env_rate=env_rate, lead=lead)
    out.sort()
    return out


def main(argv):
    if argv[:1] == ['ready']:
        print('speech-to-text ready, model at', ready())
        return 0
    if len(argv) >= 2 and argv[0] == 'hear':
        for p in argv[1:]:
            ws = times(p)
            print(f'{os.path.basename(p)}: {ws[0][0]:.2f}-{ws[-1][1]:.2f} s: ' + ' '.join(w for _, _, w in ws))
        return 0
    print(__doc__)
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
