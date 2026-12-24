#!/usr/bin/env python3
"""loudness: every finished video at one loudness, measured on the finished file itself (Sam's Y, 24 Dec 2026).

WHAT WENT WRONG: each film set its own sound before the last steps, and nothing listened to the file that went out. 41 finished
films ran from -11 to -27 as a phone plays them; Brexit Is Done lost 3 dB when its parts were joined (one-channel sound spread over
two), Vetoed never had the last loudness step, and in 8 films the loudest moments passed the most a file can hold.

MAP
  TARGET, CEILING .... -14 LUFS as a phone plays it (both speakers), the loudest moment at most -1 dBTP
  MAX_LIMIT_DB ....... never more than 3 dB of peak-taming (more is crackle: Cry Minister): a film that would need more stays quieter
  measure(path) ...... (loudness, loudest moment, channels), as played: one-channel sound counts from both speakers
  level(path) ........ sets the file in place: one slow gain for the whole film, peaks eased, two equal channels, picture untouched;
                       measured again on the file it wrote. Returns the line for Sam's message ('' for a silent film)
  faults(path) ....... a finished file off the target or over the ceiling (finish.py prints them)

    python3 source/loudness.py VIDEO [VIDEO ...]       measure only
"""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audiokit as A                    # noqa: E402

TARGET, CEILING, MAX_LIMIT_DB = -14.0, -1.0, 3.0
SILENT = -60.0
NEAR = 0.7                              # how far off the target still counts as on it


def _ff():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def _channels(path):
    err = subprocess.run([_ff(), '-hide_banner', '-i', path], capture_output=True, text=True).stderr
    ln = next((q for q in err.split('\n') if 'Audio:' in q), '')
    return 0 if not ln else 1 if ' mono' in ln else 2


def read(path):
    """The sound as two channels at full level: one-channel sound is the same in both, never the 3 dB quieter ffmpeg makes it."""
    ch = _channels(path)
    if not ch:
        return None, 0
    raw = subprocess.run([_ff(), '-v', 'error', '-i', path, '-vn', '-ac', str(ch), '-ar', str(A.SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64).reshape(-1, ch).T
    return (np.vstack([x, x]) if ch == 1 else x), ch


def loud(x):
    """Loudness (LUFS) of two channels played together (ITU-R BS.1770-4: the channels' energies add)."""
    a, b = x
    if np.array_equal(a, b):
        return A.lufs(a) + 3.01
    from scipy.signal import sosfilt, tf2sos
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    y = sosfilt(np.vstack([tf2sos(b1, a1), tf2sos(b2, a2)]), x, axis=1)
    c = np.concatenate([[0.0], np.cumsum((y ** 2).sum(0))])
    blk, hop = int(.4 * A.SR), int(.1 * A.SR)
    i = np.arange(0, max(1, x.shape[1] - blk + 1), hop)
    z = (c[np.minimum(i + blk, x.shape[1])] - c[i]) / blk + 1e-15
    db = -.691 + 10 * np.log10(z)
    z = z[db > -70]
    if not len(z):
        return -70.0
    z = z[-.691 + 10 * np.log10(z) > -.691 + 10 * np.log10(z.mean()) - 10]
    return float(-.691 + 10 * np.log10(z.mean()))


def peak(x):
    return max(A.true_peak_db(c) for c in x) if np.abs(x).max() > 1e-6 else -120.0


def measure(path):
    x, ch = read(path)
    if x is None or np.abs(x).max() < 1e-5:
        return -70.0, -120.0, ch
    return loud(x), peak(x), ch


def _limit(x, ceiling_db):
    """Both channels eased by one gain, so the sound never shifts from side to side."""
    top = np.abs(x).max(0)
    eased = A.smooth_limit(top, ceiling_db)
    g = np.where(top > 1e-9, eased / np.maximum(top, 1e-9), 1.0)
    return np.clip(x * g, -10 ** (ceiling_db / 20), 10 ** (ceiling_db / 20))


def level(path):
    import wave
    x, ch = read(path)
    if x is None or np.abs(x).max() < 1e-5 or loud(x) < SILENT:
        return ''
    was, top = loud(x), peak(x)
    gain = min(TARGET - was, CEILING + MAX_LIMIT_DB - top)     # (easing the loud stretches first was tried, 24 Dec: it cost more than it gave)
    wav, new = path + '.level.wav', path + '.level.mp4'
    ceiling, now, high = CEILING - .3, None, None
    for _ in range(4):                                     # the file's own packing lifts peaks a little: listen to what was written
        y = _limit(x * 10 ** (gain / 20), ceiling)
        with wave.open(wav, 'wb') as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(A.SR)
            w.writeframes((np.clip(y.T, -1, 1) * 32767).astype(np.int16).tobytes())
        subprocess.run([_ff(), '-y', '-loglevel', 'error', '-i', path, '-i', wav, '-map', '0:v?', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', new], check=True)
        now, high, _ = measure(new)
        if high <= CEILING + .05:
            break
        ceiling -= high - CEILING + .1
    os.remove(wav)
    os.replace(new, path)
    line = f'Loudness: {now:.1f} (every film aims at {TARGET:.0f}; was {was:.1f}), loudest moment {high:.1f} (limit {CEILING:.0f}; was {top:.1f})'
    if now < TARGET - NEAR:
        line += f': {TARGET - now:.1f} under, because one loud moment holds it down (taming it harder would crackle)'
    return line


def faults(path):
    now, high, ch = measure(path)
    if not ch or now < SILENT:
        return []
    out = [f'the finished sound is {now:.1f}, {now - TARGET:+.1f} from every other film ({TARGET:.0f})'] if abs(now - TARGET) > NEAR else []
    return out + ([f'the loudest moment is {high:.1f}, over the {CEILING:.0f} limit: it can crackle'] if high > CEILING + .1 else [])


if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(os.path.basename(p), 'loudness %.1f, loudest moment %.1f, %d channel(s)' % measure(p), *faults(p), sep=' | ')
