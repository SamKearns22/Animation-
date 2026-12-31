#!/usr/bin/env python3
"""MAP  songs: a film sung to one piece of music (Auld Lang Syne, 31 Dec). film_plan's `song:` reads the track here: the part of it the film uses, whole and unbroken; the words in it with their times, so every singer's
mouth goes by them; and its beats, so people sway in step (`sways:`).

    source/audio/NAME.m4a            the track
    source/audio/NAME.words.json     its words: {"words": [[start, end, "word"], ...]} in seconds of the track
    source/audio/NAME.beats.json     its beats: {"beats": [seconds of the track, ...]}

    python3 source/songs.py NAME [FROM TO]      the words and beats between two times of the track
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


class Song:
    def __init__(self, name, frm=0., fade=0.):
        import audiokit as MA
        self.name, self.frm, self.fade, self.sr = name, frm, fade, MA.SR
        at = os.path.join(HERE, 'audio', name)
        self.x = np.asarray(MA.load(at + '.m4a'), float)
        self.words = [tuple(w) for w in json.load(open(at + '.words.json', encoding='utf-8'))['words']]
        self.beats = np.array(json.load(open(at + '.beats.json', encoding='utf-8'))['beats'], float)

    def cut(self, a, b):
        """The track between two film times."""
        i, n = int((a + self.frm) * self.sr), int((b - a) * self.sr)
        y = self.x[max(0, i):i + n]
        return np.pad(y, (0, n - len(y)))

    def said(self, a, b):
        """[(start, end, word)] from a on, seconds after a: the words that begin between two film times."""
        q = [(x - self.frm - a, y - self.frm - a, w) for x, y, w in self.words if a - .02 <= x - self.frm < b - .02]
        return [(max(0., x), min(y, b - a), w) for x, y, w in q]

    def whole(self, dur, n):
        """The song under the whole film: n samples, faded out over the last `fade` seconds of dur."""
        y = self.cut(0., (n + 1) / self.sr)[:n]      # (n / sr can round to one sample short)
        t = np.arange(n) / self.sr
        return y * np.clip(t / .02, 0, 1) * (np.clip((dur - t) / self.fade, 0, 1) if self.fade else 1.)

    def beat(self, t):
        """How many beats of the track have gone by at a film time, parts of a beat too."""
        return float(np.interp(t + self.frm, self.beats, np.arange(len(self.beats))))

    def sway(self, t):
        """-1 to 1: the whole room's weight at a film time, two beats each way, furthest over on the beat."""
        return float(np.sin(np.pi * self.beat(t) / 2.))


if __name__ == '__main__':
    S = Song(sys.argv[1])
    a, b = (float(v) for v in (sys.argv[2:4] or (0, 1e9)))
    print(' '.join(f'{x:.2f} {w}' for x, _, w in S.words if a <= x < b))
    print('beats:', ' '.join(f'{v:.2f}' for v in S.beats if a <= v < b))
