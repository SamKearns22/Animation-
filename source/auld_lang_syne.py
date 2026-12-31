#!/usr/bin/env python3
"""Auld Lang Syne, joined (31 Dec): the nine scene chats' clips, in Sam's order, each cut to its exact frames, with its sung words put on, the song laid once, whole, underneath and each scene's own effects over it. A scene whose clip is not there
yet is a card with its name. Lengths and order: the table "Make your own scene" in notes/auld-lang-syne-scenes.md.

    python3 source/auld_lang_syne.py state                 which clips are there, how long they are, what is wrong with them
    python3 source/auld_lang_syne.py join OUT.mp4 [full]   the joined film, 540 x 960 (full: 1080 x 1920, from animations/parts/auld-PART-full.mp4)
"""
import importlib
import os
import re
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
FPS = 12
SONG, FROM = 'auld-lang-syne', 28.34
TAIL = 5.5                       # seconds of the song after the last scene, until Sam's ending is there
NAME = dict(trump='Trump, Epstein and Hegseth', moscow='Putin and Kim', kyiv='Zelensky and his General Staff', boats="The Patriot's gang", binface='Farage and Count Binface', hutt='Prince Andrew', blessed='Russell Brand and Jesus',
            protest='The old lady, Trafalgar Square', musk='Musk, Jensen and Cortana')


def table():
    """[(part, frames)] in the film's order."""
    t = open(os.path.join(ROOT, 'notes', 'auld-lang-syne-scenes.md'), encoding='utf-8').read()
    return [(k, int(n)) for k, n in re.findall(r'^\| (\w+) \| [\d.]+ s \| [\d.]+ s = (\d+) frames \|', t[t.index('## Make your own scene'):], re.M)]


def clip(part, full=False):
    f = os.path.join(ROOT, 'animations', 'parts', f'auld-{part}{"-full" if full else ""}.mp4')
    return f if os.path.exists(f) else None


def seconds(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=duration', '-of', 'csv=p=0', f], capture_output=True, text=True, check=True).stdout.strip().strip(','))


def state(full=False):
    good = {}
    for k, n in table():
        f = clip(k, full)
        d = seconds(f) if f else None
        good[k] = bool(f) and abs(d - n / FPS) < .5 / FPS
        print(f'{k:9s} {"not there yet" if not f else f"{d:.2f} s, wanted {n / FPS:.2f}: " + ("ok" if good[k] else "WRONG LENGTH")}')
    return good


def card(path, title, line, size):
    from PIL import Image, ImageDraw, ImageFont
    W, H = size
    im = Image.new('RGB', size, '#efe6d2')
    d = ImageDraw.Draw(im)
    for y, s, k, c in ((.46, title, .052, '#7a2e2e'), (.53, line, .036, '#2b2622')):
        d.text((W / 2, H * y), s, font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', int(W * k)), fill=c, anchor='mm')
    im.save(path)


def effects(part, n, sr):
    """The scene's own effects (splashes, fireworks), without the song: from its film file. Nothing, said out loud, if they can't be read."""
    try:
        if not re.search(r'^sound:', open(os.path.join(ROOT, 'story', f'auld_{part}-plan.txt'), encoding='utf-8').read(), re.M):
            return np.zeros(n)
        rest = np.asarray(importlib.import_module(f'auld_{part}').soundtrack(stems=True)[2], float)[:n]
        return np.pad(rest, (0, n - len(rest)))
    except Exception as e:                                                                    # noqa: BLE001  (the film still joins; it says what is missing)
        print(f'NO EFFECTS from {part}: {type(e).__name__}: {str(e)[:120]}')
        return np.zeros(n)


def burn(film, f, to):
    """finish.py's own subtitles on the clip; words that would show for under .8 s ("my dear," as Andrew's scene ends) join the words before them, so they can be read."""
    import finish
    M = importlib.import_module(film)
    L = finish.subtitle_list(M, round(seconds(f) * FPS), FPS)
    for a, b in zip(L, L[1:]):
        if b[1] - b[0] < .8 * FPS and a[1] == b[0]:
            both = f'{a[2]} {b[2]}'
            M.caption_at = lambda t, w=(a[2], b[2]), both=both, was=M.caption_at: both if was(t) in w else was(t)
    finish.burn_subtitles(M, f, to)


def worded(part, f, tmp):
    """The clip with its own sung words on it (a scene's whole render leaves them off: rules 62 and 70). One process a scene: nine films' settings never meet. No words, said out loud, if they can't be read."""
    to = os.path.join(tmp, part + '.mp4')
    r = subprocess.run([sys.executable, '-c', 'import sys, auld_lang_syne as A; A.burn(*sys.argv[1:])', f'auld_{part}', f, to], cwd=HERE, capture_output=True, text=True)
    if r.returncode or not os.path.exists(to):
        print(f'NO WORDS on {part}: {(r.stderr.strip().splitlines() or ["no reason given"])[-1][:200]}')
        return f
    print(f'{part}: ' + ' / '.join(x.strip() for x in r.stdout.splitlines() if re.match(r'^ +[\d.]+- *[\d.]+ s', x)))
    return to


def join(out, full=False):
    import audiokit as MA
    import soundfile
    import songs
    size = (1080, 1920) if full else (540, 960)
    T, tmp = table(), tempfile.mkdtemp()
    frames = sum(n for _, n in T) + round(TAIL * FPS)
    sr = MA.SR
    dur = frames / FPS
    x = songs.Song(SONG, FROM, fade=2.5).whole(dur, int(dur * sr))
    ins, fl, at = [], [], 0
    for i, (k, n) in enumerate([*T, ('ending', round(TAIL * FPS))]):
        f = clip(k, full)
        if f:
            ins += ['-i', worded(k, f, tmp)]
            e = effects(k, int(n / FPS * sr), sr)
            a = int(at / FPS * sr)
            x[a:a + len(e)] += e[:len(x) - a]
        else:
            c = os.path.join(tmp, k + '.png')
            card(c, NAME.get(k, 'Kemi Badenoch and Andy Burnham'), 'still being drawn' if k in NAME else 'the ending: yours to write', size)
            ins += ['-loop', '1', '-framerate', str(FPS), '-t', f'{n / FPS + 1:.3f}', '-i', c]
        fl.append(f'[{i}:v]fps={FPS},scale={size[0]}:{size[1]}:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=2,trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v{i}]')
        at += n
    x, _ = MA.master(x, len(x))
    wav = os.path.join(tmp, 'a.wav')
    soundfile.write(wav, x, sr)
    fl.append(''.join(f'[v{i}]' for i in range(len(T) + 1)) + f'concat=n={len(T) + 1}:v=1[v]')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-i', wav, '-filter_complex', ';'.join(fl), '-map', '[v]', '-map', f'{len(T) + 1}:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k',
                    '-shortest', '-movflags', '+faststart', out], check=True)
    print(f'{out}: {seconds(out):.2f} s, wanted {dur:.2f}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['join']:
        state('full' in a)
        join(a[1], 'full' in a)
    else:
        state('full' in a)
