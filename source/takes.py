#!/usr/bin/env python3
"""takes: Sam's recordings cleaned the way the film plays them, one means shared by the film and its voice check
(named-lines change 3, Sam's Y 23 Nov). Milburn's chat 18 cleaned its takes inside its own code, and the shared voice
check kept reading the raw files: 60 false script and mouth lines, removed only by handing the cleaned takes over in
milburn.py, so the next film would start without the fix. Now the cleaning lives here: a film that plays cleaned
takes makes them with clean(), every take is registered under the audio name its LINES use, and voices.py reads that
registered take, the one Sam hears. A film that plays the shared loader (mossad_audio.line, the template's way) needs
nothing. The voice check says so when it would read a raw file the film does not play (voices.prepared).

MAP
  clean(prefix, takes, gap, lufs) ... {line n: take}: each file hum and hiss out, cut to the speech (50 ms before, 80 ms
                                      after), the files of one line joined with silence, the session's tone matched
                                      (at most 4 dB), the last consonant kept, the softer voice (rule S11: audiokit.polish;
                                      missing here until 24 Dec, so six films went without it), levelled, faded; also each file's cut point (a swear's time in
                                      the file minus it gives its time in the take). Each take is REGISTERED
  PLAYED ............................ {audio name: take} for everything clean() made in this process; the audio name is
                                      prefix + the line's file names joined by '+' ('milburn-you-fucker+squid-games')
  STRETCHES ......................... {audio name: [(start, end)]}: where each registered take speaks (pauses over
                                      MIN_GAP split it), the same stretches the film times its mouths and words by
  timed_lines(sounds, script, gap) .. a film's LINES on its takes: cleaned voices, heard word times, the silences
  played(audio) ..................... the registered take for a line's audio name, or None
  plays_shared_loader(paths) ........ True when the film's code plays mossad_audio.line (raw files, cleaned the shared
                                      way: the voice check reads the same)

    python3 source/takes.py test      the cleaner and the register on a made-up take
"""
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
PLAYED = {}
STRETCHES = {}         # {audio name: [(start, end)] where the take speaks}: the film's mouths, words and captions use
MIN_GAP = 0.18         # these, so the voice check does too (a pause shorter than this does not split the speech)


def _trim(x):
    import audiokit as MA
    y = MA.denoise(MA.dehum(x))
    st = MA.pauses(y, 0.12)
    if not st:
        return y.copy(), 0.0
    s0 = max(0.0, st[0][0] - 0.05)
    s1 = min(len(y) / SR, st[-1][1] + 0.08)
    return y[int(s0 * SR):int(s1 * SR)].copy(), s0


def read(path):
    """Any sound file -> mono floats at 48 kHz (the shared reader: no finished film's file is loaded, freeze.py)."""
    import subprocess
    import imageio_ffmpeg
    raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-loglevel', 'error', '-i', path, '-ac', '1', '-ar', str(SR),
                          '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def match_tone(lines):
    """The takes made to sound like one session: each nudged towards the average tone, at most 4 dB, no echo."""
    from scipy.signal import firwin2, welch, fftconvolve
    specs = []
    for x in lines:
        f, p = welch(x, SR, nperseg=2048)
        specs.append(p + 1e-14)
    target = np.exp(np.mean([np.log(p) for p in specs], axis=0))
    out = []
    for x, p in zip(lines, specs):
        g_db = 10 * np.log10(target / p)
        sm = np.array([np.mean(g_db[(f >= fc / 2 ** (1 / 6)) & (f <= fc * 2 ** (1 / 6))]) if fc > 0 else 0.0 for fc in f])
        sm = np.clip(np.nan_to_num(sm), -4.0, 4.0)
        sm[f < 80] = sm[f > 80][0] if np.any(f > 80) else 0.0
        sm[f > 4000] = np.minimum(sm[f > 4000], 0.0)
        h = firwin2(1025, f / (SR / 2), 10 ** (sm / 20))
        out.append(fftconvolve(x, h, mode='same'))
    return out


def audio_name(prefix, files):
    return prefix + '+'.join(files)


def clean(prefix, takes, gap=None, lufs=-20.0, load=None, min_gap=MIN_GAP):
    """takes: {line n: [file names without the prefix]} (source/audio/PREFIX+NAME.m4a). Returns ({n: take},
    {(n, file name): seconds cut from the file's start})."""
    import audiokit as MA
    load = load or read
    gap = gap or {}
    order = sorted(takes)
    raw, cut = {}, {}
    for n in order:
        parts = []
        for k, name in enumerate(takes[n]):
            x, s0 = _trim(load(os.path.join(HERE, 'audio', f'{prefix}{name}.m4a')))
            cut[(n, name)] = s0
            if k:
                parts.append(np.zeros(int(gap.get(n, 0.3) * SR)))
            parts.append(x)
        raw[n] = np.concatenate(parts)
    toned = match_tone([raw[n] for n in order]) if len(order) > 1 else [raw[n] for n in order]
    voices = {}
    for n, y in zip(order, toned):
        y = MA.smooth_tail(y)
        if MA.POLISH:                                       # rule S11, on every film (Sam, 9 Nov: "It's better, definitely")
            y = MA.polish(y)
        y = y * 10 ** ((lufs - MA.lufs(y)) / 20)
        k_in, k_out = int(0.01 * SR), int(0.06 * SR)
        y[:k_in] *= np.linspace(0, 1, k_in)
        y[-k_out:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, k_out))
        voices[n] = y
        PLAYED[audio_name(prefix, takes[n])] = y
        STRETCHES[audio_name(prefix, takes[n])] = MA.pauses(y, min_gap)
    return voices, cut


def _join_alright(ws):
    """Speech-to-text hears "Alright" as two words ("All", "right"): joined, as captions spell it."""
    out = []
    for w in ws:
        if out and out[-1][2].lower() == 'all' and w[2].lower().startswith('right'):
            out[-1] = (out[-1][0], w[1], 'Al' + w[2].lower())
        else:
            out.append(w)
    return out


def timed_lines(sounds, script, gap, after=None, draft_wps=2.6):
    """A film's LINES on its recordings (DWP'd chat 7, moved here so every film builds them one way): script is
    [(key, who, text, take name or None)], each take sounds/TAKE.m4a cleaned by clean() (registered for the voice
    check), its words heard by speech-to-text (words.times, saved beside it) less what the cleaner cut from its start;
    gap {key: silence before the line}, after {key: extra silence after it}. A line with no take is laid on a draft
    clock (draft_wps words a second), silent. Each line: who, text, take, start, end, words, _voice, draft."""
    import words as WD
    after = after or {}
    rel = os.path.relpath(sounds, os.path.join(HERE, 'audio')) + os.sep
    have = {i: [tk] for i, (_, _, _, tk) in enumerate(script) if tk}
    vo = {}
    if have:
        voices, cut = clean(rel, have)
        for i, (tk,) in have.items():
            path = os.path.join(sounds, tk + '.m4a')
            a, ws = cut[(i, tk)], []
            for w0, w1, w in WD.times(path):
                w0 = max(w0, a + 0.05)                       # speech-to-text puts a take's first word at 0.00
                ws.append((w0 - a, max(w1, w0 + 0.06) - a, w))
            vo[i] = (voices[i], _join_alright(ws))
    t, out = 0.0, []
    for i, (k, who, text, tk) in enumerate(script):
        t += gap.get(k, 0.4)
        if i in vo:
            v, ws = vo[i]
            d = len(v) / SR
            ws = [(round(t + a, 3), round(t + b, 3), w) for a, b, w in ws]
        else:
            v, n = None, len(text.split())
            d = max(1.0, n / draft_wps)
            ws = [(round(t + j / n * d, 3), round(t + (j + 1) / n * d, 3), w) for j, w in enumerate(text.split())]
        out.append({'who': who, 'text': text, 'take': tk, 'start': round(t, 3), 'end': round(t + d, 3), 'words': ws,
                    '_voice': v, 'draft': v is None})
        t += d + after.get(k, 0.0)
    return out


def played(audio):
    return PLAYED.get(audio) if audio else None


def stretches(audio):
    return STRETCHES.get(audio) if audio else None


def plays_shared_loader(paths):
    """Does the film's code play its recordings through mossad_audio.line (the shared loader the voice check reads)?"""
    for p in paths:
        try:
            src = open(p).read()
        except OSError:
            continue
        names = set(re.findall(r'import\s+mossad_audio\s+as\s+(\w+)', src)) | {'mossad_audio'}
        if any(re.search(rf'\b{re.escape(a)}\.line\(', src) for a in names) or \
                re.search(r'from\s+mossad_audio\s+import\s+[^\n]*\bline\b', src):
            return True
    return False


def _test():
    t = np.arange(int(1.2 * SR)) / SR
    tone = np.where((t > 0.3) & (t < 0.9), 0.3 * np.sin(2 * np.pi * 180 * t), 0.0) + 0.001 * np.random.randn(len(t))
    v, cut = clean('test-', {1: ['a'], 2: ['a', 'a']}, gap={2: 0.25}, load=lambda path: tone.copy())
    ok = played('test-a') is v[1] and played('test-a+a') is v[2] and abs(cut[(1, 'a')] - 0.25) < 0.08
    ok = ok and len(v[2]) > len(v[1]) + 0.2 * SR
    print('PASS' if ok else 'FAIL', 'takes: cleaned, cut at', round(cut[(1, 'a')], 2), 's, registered', sorted(PLAYED))
    return ok


if __name__ == '__main__':
    import sys
    sys.exit(0 if _test() else 1)
