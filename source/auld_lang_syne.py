#!/usr/bin/env python3
"""Auld Lang Syne, joined (31 Dec): the nine scene chats' clips, in Sam's order, each cut to its exact frames, with the song laid once, whole, underneath, each scene's own effects over it, and one set of subtitles for the whole film by the track's own word times. A scene whose clip is not there
yet is a card with its name. Lengths and order: the table in notes/auld-lang-syne-round2.md.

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
SONG, FROM = 'auld-lang-syne-film', 0.
TAIL = 0                         # Sam's ending is drawn (ending1, ending2): nothing after the last scene
MORE = (('glasses clink', 7.70, .5), ('glasses clink', 84.05, .6), ('fireworks', 0., .12), ('fireworks', 36., .10), ('fireworks', 77.4, .12),
        ('pat on the back', 69.08, .45), ('pat on the back', 69.66, .45), ('pat on the back', 70.24, .45), ('whoosh', 92.4, .35))      # over the song, quietly: (sound in the store, film second, gain)
NAME = dict(trump='Trump, Epstein and Hegseth', moscow='Putin and Kim', kyiv='Zelensky and his General Staff', boats="The Patriot's gang", binface='Farage and Count Binface', hutt='Prince Andrew', blessed='Russell Brand and Jesus',
            protest='The old lady, Trafalgar Square', musk='Musk, Jensen and Cortana', ending1='Kemi Badenoch and Andy Burnham', ending2='London, the Earth, the beaver')


def table():
    """[(part, frames)] in the film's order."""
    t = open(os.path.join(ROOT, 'notes', 'auld-lang-syne-round2.md'), encoding='utf-8').read()
    return [(k, int(n)) for k, n in re.findall(r'^\| (\w+) \| [\d.]+ s \| [\d.]+ s = (\d+) frames \|', t[t.index('## The table'):], re.M)]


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


def lines(end):
    """The sung lines of the whole film: [(from, to, [(second, word)])], film seconds, by the track's own word times (Sam, 31 Dec: "match the Auld Lang Syne track"). A line begins at a word with a capital."""
    import songs
    L = []
    for a, b, w in songs.Song(SONG, FROM).words:
        if FROM - .02 <= a < FROM + end:
            if w[0].isupper() or not L or L[-1][2][-1][1] == 'forgot,':
                L.append([a - FROM, 0., []])
            L[-1][2].append((a - FROM, w))
            L[-1][1] = b - FROM + .25
    for a, b in zip(L, L[1:]):
        a[1] = min(a[1], b[0])
    L[-1][1] = min(L[-1][1], 94.4)                         # gone by the cut to black
    return L


LOW = {0: -185}              # a line whose words would lie over somebody's head, and how far down (up: -) it goes for its whole length, dots of 1920 (1 Jan: the first line covered Putin's head, seen from behind)


def words_on(L, t, size, kept={}):
    """The subtitle at a film second: the line in its place from its first word, each word there from the moment it is sung, over the cuts between scenes. The kit's own subtitle (subtitles.py), drawn whole, then shown
    word by word, so that nothing shifts as it grows."""
    import subtitles as SUB
    from PIL import Image, ImageDraw
    for n, (a, b, W) in enumerate(L):
        if a <= t < b:
            k = sum(x <= t + 1e-6 for x, _ in W)
            if (n, k) not in kept:
                text = ' '.join(w for _, w in W)
                lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
                SUB.draw(lay, text, ss=1)
                f, R, left = SUB._font(1), SUB.rows(text, 1), k
                hide = ImageDraw.Draw(lay)
                for i, row in enumerate(R):
                    w, y = row.split(), SUB.BASE - SUB.ROW * (len(R) - 1 - i)
                    here, left = min(left, len(w)), max(0, left - len(w))
                    if here < len(w):                                                   # what is not sung yet: gone, from the middle of the gap before it
                        x = 540 - f.getlength(row) / 2 + (f.getlength(' '.join(w[:here]) + ' ') - f.getlength(' ') / 2 + 4 if here else -40)
                        hide.rectangle((x, y - SUB.ROW / 2, 1080, y + SUB.ROW / 2 + (0 if i + 1 < len(R) else 40)), fill=(0, 0, 0, 0))
                if LOW.get(n):
                    low = Image.new('RGBA', lay.size, (0, 0, 0, 0))
                    low.paste(lay, (0, LOW[n]))
                    lay = low
                kept[n, k] = lay if size == (1080, 1920) else lay.resize(size, Image.LANCZOS)
            return kept[n, k]
    return None


def subtitled(src, out, wav, size):
    """The joined picture with the sung words on it, and the sound."""
    from PIL import Image
    w, h = size
    n = round(seconds(src) * FPS)
    L = lines(n / FPS)
    for a, b, W in L:
        print(f'  {a:6.2f} to {b:6.2f} s  ' + ' '.join(f'{q}' for _, q in W))
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(n):
        raw = dec.stdout.read(w * h * 3)
        lay = words_on(L, (i + .5) / FPS, size)
        if lay is not None:
            im = Image.frombuffer('RGB', size, raw, 'raw', 'RGB', 0, 1).convert('RGBA')
            im.alpha_composite(lay)
            raw = im.convert('RGB').tobytes()
        enc.stdin.write(raw)
    enc.stdin.close()
    if enc.wait() or dec.wait():
        sys.exit('the subtitles could not be put on')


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
    for i, (k, n) in enumerate(T):
        f = clip(k, full) or clip(k)                      # full size not there yet: the small one, made bigger (said by `state`)
        if f:
            ins += ['-i', f]
            e = effects(k, int(n / FPS * sr), sr)
            a = int(at / FPS * sr)
            x[a:a + len(e)] += e[:len(x) - a]
        else:
            c = os.path.join(tmp, k + '.png')
            card(c, NAME.get(k, 'Kemi Badenoch and Andy Burnham'), 'still being drawn' if k in NAME else 'the ending: yours to write', size)
            ins += ['-loop', '1', '-framerate', str(FPS), '-t', f'{n / FPS + 1:.3f}', '-i', c]
        fl.append(f'[{i}:v]fps={FPS},scale={size[0]}:{size[1]}:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=30,trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v{i}]')
        at += n
    for name, t, g in MORE:
        import sounds
        y, a = np.asarray(MA.load(sounds.path(name)), float)[:int(11 * sr)] * g, int(t * sr)
        k = min(len(y), int(.8 * sr))
        y[-k:] *= np.linspace(1, 0, k)
        x[a:a + len(y)] += y[:len(x) - a]
    x, _ = MA.master(x, len(x))
    wav = os.path.join(tmp, 'a.wav')
    soundfile.write(wav, x, sr)
    fl.append(''.join(f'[v{i}]' for i in range(len(T))) + f'concat=n={len(T)}:v=1[v]')
    bare = os.path.join(tmp, 'bare.mp4')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', ';'.join(fl), '-map', '[v]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-r', str(FPS), bare], check=True)
    subtitled(bare, out, wav, size)
    print(f'{out}: {seconds(out):.2f} s, wanted {dur:.2f}')
    if abs(seconds(out) - dur) > .1:
        sys.exit('THE FILM IS THE WRONG LENGTH: a scene is short and the song has slipped; do not send it')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['join']:
        state('full' in a)
        join(a[1], 'full' in a)
    else:
        state('full' in a)
