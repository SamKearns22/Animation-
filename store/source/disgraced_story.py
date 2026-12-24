#!/usr/bin/env python3
"""MAP: story post for Huwbris (Sam, 30 Nov): the opening two-shot (shot 1: the journalist asks "Huw, would you
describe yourself as a paedophile?", Huw listens and lifts his chin), drawn full size from the film's own code, NO
subtitles, with Sam's own take of the line (j1) and the lips and beats retimed to it, Sam's Hook Text on the whole time.
    python3 source/disgraced_story.py animations/huwbris-story.mp4 [--frame OUT.jpg T]
  TAKE ........ Sam's recording (source/audio/disgraced-j1.m4a), cleaned the film's way (takes.clean); its heard word
                times (disgraced-j1.words.json) replace line 1's stand-in times, so mouth and moves land on his words
  T0, T1 ...... shot 1 on the film's clock (0 - 3.8 s)
  TEXT/TILT/Y . the Hook Text (hook_text.card, TikTok white boxes), tilted, on the wall above the two heads"""
import json
import os
import subprocess
import sys
import tempfile
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import disgraced as D      # noqa: E402
import words as W          # noqa: E402
from hook_text import card, FF    # noqa: E402

TEXT = "Tonight's Film: Huwbris"
TILT, Y = -4.0, 430
T0, T1 = D.SHOTS[0][1], D.SHOTS[0][2]
FPS = 12                    # drawings a second, as the film (on twos at 24)
SPEAK_AT = 0.4              # line 1 starts here on the film's clock (unchanged from the film)

_heard = json.load(open(os.path.join(HERE, 'audio', 'disgraced-j1.words.json')))['words']
SHIFT = SPEAK_AT - _heard[0][0]                     # take seconds -> film seconds
HEARD = [(a + SHIFT, b + SHIFT, w) for a, b, w in _heard]


def _retime():
    """Line 1 on Sam's take: its words, start, end, the lip track and the moves' word beats."""
    ln = D.LINES[0]
    ln.update(text='Huw, would you describe yourself as a paedophile?', start=HEARD[0][0], end=HEARD[-1][1])
    D.T['s1'] = ln['start']
    rest = [x for x in D.TRACK['j'] if x[0] >= D.LINES[1]['start']]
    D.TRACK['j'][:] = sorted(W.track(HEARD) + rest)
    orig = D.word_at

    def word_at(n, words, k=1):
        if n != 1:
            return orig(n, words, k)
        return W.at_word(HEARD, words.replace('paedophile', 'pedophile').replace('Huw', 'Hugh'), k)
    D.word_at = word_at


_retime()


def _draw(i):
    import humancheck as HC
    HC.frame_begin()
    t = T0 + i / FPS
    px = D.frame_at(t).convert('RGB').resize((1080, 1920)).tobytes()
    return px, HC.frame_end(t)


def _sound(tmp, dur):
    """Sam's take cleaned as the film plays takes, placed so his first word starts at SPEAK_AT."""
    import numpy as np
    import takes
    voices, cut = takes.clean('disgraced-', {1: ['j1']})
    y = voices[1]
    lead = SPEAK_AT - (_heard[0][0] - cut[(1, 'j1')])
    n = int(dur * takes.SR)
    out = np.zeros(n)
    s = int(round(lead * takes.SR))
    a = max(0, -s)
    seg = y[a:a + n - max(s, 0)]
    out[max(s, 0):max(s, 0) + len(seg)] = seg
    raw = os.path.join(tmp, 'voice.f32')
    out.astype(np.float32).tofile(raw)
    wav = os.path.join(tmp, 'voice.wav')
    subprocess.run([FF, '-v', 'error', '-y', '-f', 'f32le', '-ar', str(takes.SR), '-ac', '1', '-i', raw, wav],
                   check=True)
    return wav


def main(out):
    tmp = tempfile.mkdtemp()
    n = int(round((T1 - T0) * FPS))
    dur = n / FPS
    silent = os.path.join(tmp, 'pic.mp4')
    p = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920',
                          '-r', str(FPS), '-i', '-', '-r', '24', '-c:v', 'libx264', '-crf', '18', '-pix_fmt',
                          'yuv420p', silent], stdin=subprocess.PIPE)
    import humancheck as HC
    w = HC.Writer(f'story {T0}-{T1}')
    with Pool(os.cpu_count()) as pool:
        for k, (fr, faults) in enumerate(pool.imap(_draw, range(n))):
            p.stdin.write(fr)
            w.frame(T0 + k / FPS, faults)
    p.stdin.close()
    p.wait()
    wav = _sound(tmp, dur)
    png = os.path.join(tmp, 'hook.png')
    card(1080, 1920, TEXT, Y, png, centre=True, tilt=TILT)
    subprocess.run([FF, '-v', 'error', '-y', '-i', silent, '-i', wav, '-i', png, '-filter_complex',
                    f'[0:v][2:v]overlay=0:0,format=yuv420p[v];[1:a]afade=t=out:st={dur - 0.25:.2f}:d=0.25[a]',
                    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-preset', 'slow',
                    '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
    w.finish(out, notes=open(os.path.join(HERE, '..', 'notes', 'disgraced.md')).read())
    print('wrote', out, f'{os.path.getsize(out) / 1e6:.1f} MB', f'{dur:.2f} s')


def still(out, t):
    from PIL import Image
    tmp = tempfile.mkdtemp()
    png = os.path.join(tmp, 'hook.png')
    card(1080, 1920, TEXT, Y, png, centre=True, tilt=TILT)
    im = D.frame_at(t).convert('RGBA')
    im.alpha_composite(Image.open(png).convert('RGBA'))
    im.convert('RGB').save(out, quality=92)


if __name__ == '__main__':
    if sys.argv[1] == '--frame':
        still(sys.argv[2], float(sys.argv[3]))
    else:
        main(sys.argv[1])
