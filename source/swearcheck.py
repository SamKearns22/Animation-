#!/usr/bin/env python3
"""The swear gate (Sam, 19 Dec: "make sure these profanity rules are ironclad ... investigate why they were dropped").

WHAT WENT WRONG: the bleep (rule 26) was only ever coded by hand inside each film's own sound mix, and the check
(voices.bleep_check) read the script's text, never the sound. Dumbsday's mix was built without a bleep, its text carried
no bleep marks, and no step looked at the finished sound, so a raw "wank" went out.

WHAT THIS DOES: finish.py (every animatic and final) listens to the film's own sound. For every swear heard in a take
(the saved word times beside the recording: words.py), it needs
  1. a 1 kHz beep over the middle of the word in the sound being finished (so w**k or f***ing is heard, not the
     swear): measured on the audio itself, whatever way the film made it;
  2. the subtitle text starred in the middle (w**k, f***ing), never the written-out word.
A film with no word times for a swear cannot be tested for it, which stops the finish the same way.

    python3 source/swearcheck.py FILM CLEAN.mp4          print the faults
"""
import math
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 16000
SWEAR = re.compile(r"^(\w*fuck\w*|f\*+\w*|shit\w*|s\*+t?|bullshit|cunt\w*|c\*+t|wank\w*|twat\w*|bastard\w*|"
                   r"bitch\w*|bollock\w*|dickhead\w*|prick\w*|cock(sucker|head)\w*|pussy|pussies|arsehole\w*|"
                   r"asshole\w*|motherf\w*)$")


def _bare(w):
    return re.sub(r"[^a-z*]", '', w.lower())


def _audio(path):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                         capture_output=True).stdout
    return np.frombuffer(out, dtype=np.int16).astype(np.float64) / 32768.0


def _tone_share(x):
    """How much of a stretch of sound is one 1 kHz tone (1.0 = a pure beep, about 0 = speech)."""
    if len(x) < 200:
        return 0.0
    k = np.arange(len(x))
    c = abs(np.sum(x * np.exp(-2j * math.pi * 1000 * k / SR))) * 2 / len(x)      # the 1 kHz amplitude
    rms = math.sqrt(float(np.mean(x ** 2))) or 1e-9
    return min(1.0, (c / math.sqrt(2)) / rms)


def hidden(w):
    """(first, last) letter index (last exclusive) of the middle of swear w that the bleep covers and the subtitle stars:
    the first and last letters stay; for -ing the 'ing' stays too (w**k, s**t, f***ing)."""
    n = len(w)
    i1 = n - 3 if w.lower().endswith('ing') and n > 5 else n - 1
    return 1, max(2, i1)


def starred(text):
    """A subtitle with every swear in it starred in the middle (F**k you, f***ing): the caption itself does it, take or no take (rule 26)."""
    def one(m):
        w = m.group(0)
        if '*' in w or not SWEAR.match(_bare(w) or '-'):
            return w
        a, b = hidden(w)
        return w[:a] + '*' * (b - a) + w[b:]
    return re.sub(r"[A-Za-z*]+", one, text) if text else text


def spans(v, sr, said):
    """[(start, end)] seconds into the take `v` where the bleep goes: over the VOWEL of each swear in `said` [(start, end, word)], found in the sound itself (a heard word is up to .1 s out, and
    a short swear is not much longer), with its first and last letters left to be heard, as the subtitle stars it (f**k)."""
    out, hop = [], int(.01 * sr)
    for a, b, w in said:
        w = _bare(w)
        if not SWEAR.match(w or '-'):
            continue
        i0, i1 = hidden(w)
        m0, m1 = a + (b - a) * i0 / len(w), a + (b - a) * i1 / len(w)
        k0, k1 = max(0, int((a - .12) * 100)), int((b + .12) * 100)
        low = []
        for k in range(k0, k1):
            x = v[k * hop:k * hop + 2 * hop]
            f = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2 if len(x) == 2 * hop else np.zeros(1)
            low.append(10 * math.log10(f[int(80 * .02):int(900 * .02) + 1].sum() + 1e-9))
        near = [k for k in range(len(low)) if a - .04 <= (k0 + k) / 100 <= b + .04]
        if near:
            top = i = j = max(near, key=lambda k: low[k])
            while i > 0 and low[i - 1] > low[top] - 12:
                i -= 1
            while j < len(low) - 1 and low[j + 1] > low[top] - 12:
                j += 1
            v0, v1 = (k0 + i) / 100, (k0 + j) / 100 + .02
            m0 = v0 if w[0] in 'fsptckh' else max(m0, v0)                 # a voiced first letter (w, b, d) runs into the vowel: its share of the word is left
            m1 = v1 if i1 == len(w) - 1 and w[-1] in 'ptkcsh' else max(m1, m0 + .08)
        if w[-1] in 'ptkc':                                               # long enough to be heard as a bleep: on through the shut mouth before the last k or t
            m1 = max(m1, min(m0 + .17, b - .01))
        out.append((max(0., m0), m1))
    return out


def bleeped(v, sr, said, pad=.01):
    """The take with a 1 kHz tone over every swear in it (rule 26)."""
    v = v.copy()
    for a, b in spans(v, sr, said):
        i, j = max(0, int((a - pad) * sr)), min(len(v), int((b + pad) * sr))
        k = np.arange(j - i)
        r = np.clip(np.minimum(k, len(k) - 1 - k) / (.006 * sr), 0, 1)
        v[i:j] = v[i:j] * (1 - r) + .18 * np.sin(2 * math.pi * 1000 * k / sr) * r
    return v


def swears_heard(film):
    """[(line, word, film start, film end)] for each swear heard in the film's takes (saved word times)."""
    import words
    out, fine = [], {(n, w.lower()) for n, w, *_ in getattr(film, 'SWEARS_OK', ())}      # a word Sam let through on that line
    for ln in getattr(film, 'LINES', ()):
        if ln.get('heard') and ln.get('words'):         # a take kept outside source/audio, its words placed on the film's clock
            for w, (a, b) in zip(ln['text'].split(), ln['words']):      # (Patriot Christmas, 24 Dec: this gate saw no take and said nothing)
                if SWEAR.match(_bare(w) or '-') and (ln.get('n'), _bare(w)) not in fine:
                    out.append((ln, _bare(w), a, b))
            continue
        if ln.get('_said') and ln.get('start') is not None:                    # a plan's take, its silence cut off: the words where they are in what is played
            out += [(ln, _bare(w), ln['start'] + a, ln['start'] + b) for a, b, w in ln['_said'] if SWEAR.match(_bare(w) or '-') and (ln.get('n'), _bare(w)) not in fine]
            continue
        if not ln.get('audio') or ln.get('start') is None:
            continue
        path = os.path.join(HERE, 'audio', ln['audio'] + '.m4a')
        if not os.path.exists(path):
            continue
        for a, b, w in words.times(path):
            if SWEAR.match(_bare(w) or '-') and (ln.get('n'), _bare(w)) not in fine:
                out.append((ln, _bare(w), ln['start'] + a, ln['start'] + b))
    return out


def faults(film, clean):
    """The faults (lines of text) in the film's sound and subtitles, for finish.py to refuse on."""
    heard = swears_heard(film)
    if not heard:
        return []
    x = _audio(clean)
    out = []
    for ln, w, a, b in heard:
        i0, i1 = hidden(w)
        n = len(w)
        m0, m1 = a + (b - a) * i0 / n, a + (b - a) * i1 / n          # the middle of the word, by its letters' share
        c0, c1 = (m0 + m1) / 2 - 0.04, (m0 + m1) / 2 + 0.04           # the heart of that middle
        seg = x[int(c0 * SR):int(c1 * SR)]
        share = _tone_share(seg)
        if share < 0.5:
            out.append(f'SWEAR HEARD, NOT BLEEPED: line {ln.get("n", "?")} says "{w}" at {m0:.2f} s: no 1 kHz beep there '
                       f'(tone {share:.2f} of the sound); every swear gets a beep over its middle (rule 26)')
        written = re.findall(r"[A-Za-z*]+", ln.get('sub') or ln.get('text', ''))
        if hasattr(film, 'FROM_PLAN'):                             # its captions star themselves (starred)
            written = []
        if any(SWEAR.match(_bare(t) or '-') and '*' not in t for t in written):
            out.append(f'SWEAR WRITTEN OUT: line {ln.get("n", "?")} shows "{w}" in full in the subtitles; star its middle '
                       f'(w**k, f***ing)')
    return out


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    import importlib
    f = importlib.import_module(sys.argv[1])
    res = faults(f, sys.argv[2])
    print('\n'.join(res) or 'swear check: every swear heard is beeped and starred')
