"""kittests_sound: the four sound fixes (Sam's Y, 24 Dec 2026), each on the recordings and films that showed the fault.

MAP
  takes_get_softer_voice() ... takes.clean gives every take the softer voice (rule S11), which it left out until 24 Dec
  word_ends_kept() ........... a late last consonant survives the clean-up ("the k in jerk"); Cry Minister's crackle stays pressed
  one_loudness() ............. loudness.level brings a quiet and an over-the-limit file to the target, both sides the same, picture kept
  join_keeps_loudness() ...... joining one-channel pieces takes nothing off their loudness (Brexit Is Done lost 3 dB)
  beep_seen_in_any_take() .... swearcheck hears a swear in a take kept outside source/audio, beeped or not
  kept_drawings_know_timing()  a line said later or a shot made longer never shows drawings kept from the old timing
"""
import os
import subprocess
import tempfile

from kittests import HERE, test


def _voice(name='disgraced-h1'):
    import audiokit as A
    return A.load(os.path.join(HERE, 'audio', name + '.m4a'))


def _video(path, x, vf='testsrc=s=64x64:r=24'):
    import audiokit as A
    import loudness as L
    A.write_wav(path + '.wav', x)
    subprocess.run([L._ff(), '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', vf, '-i', path + '.wav', '-shortest', '-c:v', 'libx264',
                    '-c:a', 'aac', '-b:a', '192k', path], check=True)
    return path


@test
def takes_get_softer_voice():
    """Sam approved the softer voice for every film (9 Nov); the shared cleaner of the newer films never had it (found 24 Dec: Milburn,
    Vetoed, Brexit Is Done, Coplifting, Disgraced, DWP'd). A bright DWP'd take must come out with less edge and hiss than without it."""
    import audiokit as A
    import takes
    rel = os.path.join('..', '..', 'sounds', 'dwpd', '')
    soft = A._bands(takes.clean(rel, {1: ['Coach_1']})[0][1])
    A.POLISH = False
    try:
        bare = A._bands(takes.clean(rel, {1: ['Coach_1']})[0][1])
    finally:
        A.POLISH = True
    return soft[0] < bare[0] - 3 and soft[1] < bare[1] - 3, f'edge {bare[0]:.1f} to {soft[0]:.1f}, hiss {bare[1]:.1f} to {soft[1]:.1f}'


@test
def word_ends_kept():
    """Ad-Vanced Notice 9 (Sam, 9 Nov: "the k in jerk is cut off") and Dumbsday 2 keep their last consonant; Cry Minister 1, 12, 13 and 15
    (note 38: the phone's chopped hiss) are pressed exactly as before."""
    import numpy as np
    import audiokit as A
    from scipy.signal import butter, sosfiltfilt
    hi = butter(4, [3000, 10000], 'band', fs=A.SR, output='sos')

    def cut(name, a, b):
        y = A.denoise(A.dehum(_voice(name)))
        s = A.smooth_tail(y)
        A.KEEP_ENDS = False
        old = A.smooth_tail(y)
        A.KEEP_ENDS = True
        p = [np.sqrt(np.mean(sosfiltfilt(hi, v)[int(a * A.SR):int(b * A.SR)] ** 2)) for v in (y, s, old)]
        return 20 * np.log10(p[0] / p[1]), 20 * np.log10(p[0] / p[2]), 20 * np.log10(np.abs(s - old).max() + 1e-9)
    jerk, dumb = cut('ad-vanced-notice-9', 7.93, 8.0), cut('dumbsday-2', 4.55, 4.62)
    crackle = [cut(n, 0, 1)[2] for n in ('cry-1', 'cry-12', 'cry-13', 'cry-15')]
    ok = jerk[0] < 3 < 15 < jerk[1] and dumb[0] < 3 < 15 < dumb[1] and max(crackle) < -30
    return ok, f'jerk cut {jerk[1]:.0f} dB before, {jerk[0]:.0f} now; Dumbsday {dumb[1]:.0f}, {dumb[0]:.0f}; crackle takes differ by {max(crackle):.0f} dB at most'


@test
def one_loudness():
    """41 finished films ran from -11 to -27 as a phone plays them, 8 with peaks over the most a file can hold (24 Dec)."""
    import numpy as np
    import loudness as L
    v, out = _voice(), []
    with tempfile.TemporaryDirectory() as d:
        for i, x in enumerate((v * .12, np.clip(v * 9, -1, 1))):
            p = _video(os.path.join(d, f'{i}.mp4'), x)
            line = L.level(p)
            now, high, ch = L.measure(p)
            a, _ = L.read(p)
            pic = subprocess.run([L._ff(), '-i', p], capture_output=True, text=True).stderr
            out.append((high <= -.9 and ch == 2 and np.allclose(a[0], a[1], atol=.02) and 'Video: h264' in pic and
                        (abs(now + 14) <= L.NEAR or 'under' in line), round(now, 1), round(high, 1)))
        quiet = _video(os.path.join(d, 'q.mp4'), v * 0)
        silent = L.level(quiet) == '' and not L.faults(quiet)
    return all(o[0] for o in out) and silent, f'{out}; a silent film left alone: {silent}'


@test
def join_keeps_loudness():
    """Brexit Is Done came out of the join 3 dB quieter than its own sound: one-channel sound spread over two channels."""
    import join
    import loudness as L
    with tempfile.TemporaryDirectory() as d:
        p = _video(os.path.join(d, 'a.mp4'), _voice() * 3)
        out = join.join([p, p], os.path.join(d, 'j.mp4'), preset='ultrafast')
        a, b = L.measure(p)[0], L.measure(out)[0]
    return abs(a - b) < .7, f'one piece {a:.1f}, joined {b:.1f}'


@test
def beep_seen_in_any_take():
    """The swear gate only knew takes in source/audio: Patriot Christmas's (sounds/) would have passed unheard (24 Dec)."""
    import types
    import numpy as np
    import swearcheck
    ln = dict(n=1, text='get the fuck off', sub='get the f*** off', heard=[(0, .3), (.3, .5), (.5, 1.0), (1.0, 1.4)],
              words=[(0, .3), (.3, .5), (.5, 1.0), (1.0, 1.4)], start=0.0)
    film = types.SimpleNamespace(LINES=[ln])
    v = _voice()[48000:48000 * 4].copy()
    with tempfile.TemporaryDirectory() as d:
        raw = swearcheck.faults(film, _video(os.path.join(d, 'r.mp4'), v))
        k = np.arange(int(.6 * 48000), int(.9 * 48000))
        v[k] = .2 * np.sin(2 * np.pi * 1000 * k / 48000)
        beeped = swearcheck.faults(film, _video(os.path.join(d, 'b.mp4'), v))
    return len(raw) == 1 and not beeped, f'unbeeped: {len(raw)} fault, beeped: {len(beeped)}'


@test
def kept_drawings_know_timing():
    """Patriot Christmas animatic 6 started on animatic 5's drawings: kept by frame number, they outlived the retiming (24 Dec)."""
    import patriot_christmas as P
    P.one_film()
    was, lines, shots = P._kept(), P.LINES, P.SHOTS
    try:
        P.LINES = [dict(ln, words=[(a + .1, b + .1) for a, b in ln['words']]) if k == 3 else ln for k, ln in enumerate(lines)]
        said_later = P._kept()
        P.LINES, P.SHOTS = lines, [(s, a, b + .5 * (s == '12')) for s, a, b in shots]
        longer = P._kept()
    finally:
        P.LINES, P.SHOTS = lines, shots
    return len({was, said_later, longer}) == 3 and P._kept() == was, 'a line moved and a shot lengthened each start a new folder'
