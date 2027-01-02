#!/usr/bin/env python3
"""splice: some shots of a finished film drawn again and put into it, the others left dot for dot as Sam passed them (rule 47; This Again, 2 Jan: the kept drawings of the other six shots were gone, and a whole
redraw was an hour and could have changed them).

MAP  splice(film, old, out, clips) ... old: the finished video; clips: {shot's name: its stretch, drawn with `final CLIP --nostamp --nosubs --span T0 T1`}. Each clip gets its subtitles and place names as finish.py
                                       lays them, the other shots' pictures are copied out of `old` without being encoded again, and the sound is the film's own, made once and whole. Only the last shot may have
                                       another length than it had; the cuts must be whole pictures in `old` (they are: a hard cut starts a new one). Refuses with the reason otherwise.

    python3 source/splice.py FILM OLD.mp4 OUT.mp4 "SHOT=CLIP.mp4" ["SHOT=CLIP.mp4" ...]
"""
import os
import shutil
import subprocess
import sys
import tempfile
import types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import finish as FI                    # noqa: E402


def _probe(path, what, *more):
    return subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', *more, '-show_entries', what, '-of', 'csv=p=0', path], capture_output=True, text=True, check=True).stdout.split()


def splice(film, old, out, clips):
    import clipstamp
    import loudness
    shots = [(s['name'], s['t0'], min(s['t1'], film.DUR)) for s in film.FROM_PLAN.D['shots']]
    lost = [c for c in clips if c not in [s[0] for s in shots]]
    if lost:
        raise SystemExit(f'splice: no shot is called {", ".join(lost)}. The shots: {", ".join(s[0] for s in shots)}')
    fps = FI.video_info(old)[2]
    whole = [float(v.strip(',')) for v in _probe(old, 'frame=pts_time', '-skip_frame', 'nokey')]
    with tempfile.TemporaryDirectory() as tmp:
        parts, i = [], 0
        while i < len(shots):
            name, t0, t1 = shots[i]
            p = os.path.join(tmp, f'{i:02d}')
            if name in clips:                                                                # new: its words and names laid as finish.py lays them, at this stretch's own time
                n, want = len(_probe(clips[name], 'packet=pts_time')), int(round((t1 - t0) * fps))
                if n != want:
                    raise SystemExit(f'splice: {clips[name]} has {n} frames and shot {name} is {want} long')
                at = types.SimpleNamespace(caption_at=lambda t, t0=t0: film.caption_at(t + t0), DUR=t1 - t0, PLACE_NAMES=[(a - t0, b - t0, w) for a, b, w in getattr(film, 'PLACE_NAMES', ()) if t0 <= a < t1])
                if hasattr(film, 'draw_subtitle'):
                    at.draw_subtitle = film.draw_subtitle
                FI.burn_subtitles(at, clips[name], p + 'a.mp4')
                FI.speed_up(p + 'a.mp4', p + '.mp4', 1.)
                i += 1
            else:                                                                            # old: every shot in a row that stays, copied
                j = i
                while j + 1 < len(shots) and shots[j + 1][0] not in clips:
                    j += 1
                t1 = shots[j][2]
                for t in (t0, t1):
                    if min(abs(v - t) for v in whole) > .5 / fps and not (t == t1 and j + 1 == len(shots)):
                        raise SystemExit(f'splice: {old} has no whole picture at {t:.3f} s (is the cut where it was?)')
                subprocess.run([FI.FF, '-y', '-loglevel', 'error', '-ss', f'{t0:.6f}', '-i', old, '-frames:v', str(int(round((t1 - t0) * fps))), '-an', '-c:v', 'copy', p + '.mp4'], check=True)
                i = j + 1
            parts.append(p + '.mp4')
        heads = {tuple(_probe(q, 'stream=width,height,profile,level,pix_fmt,has_b_frames,refs,extradata_hash', '-show_data_hash', 'md5')) for q in parts}
        ts = []
        for q in parts:                                                                      # each with its own headers in it, so that none is read with another's
            subprocess.run([FI.FF, '-y', '-loglevel', 'error', '-i', q, '-an', '-c:v', 'copy', '-bsf:v', 'h264_mp4toannexb', '-f', 'mpegts', q[:-4] + '.ts'], check=True)
            ts.append(q[:-4] + '.ts')
        print(f'splice: {len(parts)} pieces, ' + ('one kind of stream: joined as they are' if len(heads) == 1 else 'made differently: encoded once more, finely'))
        import audiokit as MA
        wav, joined = os.path.join(tmp, 's.wav'), os.path.join(tmp, 'j.mp4')
        MA.write_wav(wav, film.soundtrack())
        subprocess.run([FI.FF, '-y', '-loglevel', 'error', '-i', 'concat:' + '|'.join(ts), '-i', wav, '-map', '0:v', '-map', '1:a', *(('-c:v', 'copy') if len(heads) == 1 else ('-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-pix_fmt', 'yuv420p')),
                        '-c:a', 'aac', '-b:a', '224k', '-ar', '48000', '-t', f'{film.DUR:.6f}', '-movflags', '+faststart', joined], check=True)
        n, want = len(_probe(joined, 'packet=pts_time')), int(round(film.DUR * fps))
        if n != want:
            raise SystemExit(f'splice: {n} frames came out, {want} wanted')
        was = clipstamp.load(old) or {}
        shutil.copy(joined, out)
    print(loudness.level(out) or 'Loudness: a silent film, nothing to set', flush=True)
    for f in loudness.faults(out):
        print('LOUDNESS: ' + f, flush=True)
    got = [clipstamp.load(c) or dict(faults=[], untested=[f'{os.path.basename(c)}: no clipping stamp']) for c in clips.values()]      # the new shots were checked as they were drawn (again, it was five minutes for nothing)
    rec = dict(kind='checked', faults=[x for g in got for x in g.get('faults', ())], untested=[x for g in got for x in g.get('untested', ())],
               limits=[f'the other shots are the pictures of {os.path.basename(old)}, whose own stamp said: {len(was.get("faults", ()))} faults, {len(was.get("untested", ()))} untested'], world=[x for g in got for x in g.get('world') or ()])
    print(clipstamp.checks_line(clipstamp.write(out, rec)), flush=True)
    for x in rec['faults'] + rec['untested']:
        print('  ' + x, flush=True)


if __name__ == '__main__':
    if len(sys.argv) < 5:
        raise SystemExit(__doc__)
    splice(FI.load_film(sys.argv[1]), sys.argv[2], sys.argv[3], dict(a.rsplit('=', 1) for a in sys.argv[4:]))
