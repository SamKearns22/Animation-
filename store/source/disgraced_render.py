#!/usr/bin/env python3
"""MAP: Huwbris's clean render (no captions, no Hook Text, no sign-off): draws frame_at(i/12) for the whole film on
all cores, with the body check on every frame (humancheck.Writer: writes the .bodycheck.json the send gate asks for),
lays Sam's voices under it (disgraced.voice_track), writes the readable side file, then finish.py adds the rest.
    python3 source/disgraced_render.py OUT_CLEAN.mp4      (about 10 minutes)
Was a by-hand recipe in notes/disgraced.md (chats 6-9); a tool since round 2 of animatic 4."""
import os
import subprocess
import sys
import tempfile
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import disgraced as D      # noqa: E402
from hook_text import FF   # noqa: E402

FPS = 12


def _draw(i):
    import humancheck as HC
    HC.frame_begin()
    t = i / FPS
    import house_look                       # rule S7: the paper look on every drawing, once, before captions (film_engine does this; this render missed it until Sam asked, 30 Nov)
    px = house_look.apply(D.frame_at(t)).convert('RGB').tobytes()
    return px, HC.frame_end(t)


def main(out):
    tmp = tempfile.mkdtemp()
    n = int(round(D.DUR * FPS))
    silent = os.path.join(tmp, 'pic.mp4')
    p = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', silent],
                         stdin=subprocess.PIPE)
    import humancheck as HC
    w = HC.Writer(f'disgraced 0-{D.DUR}')
    with Pool(os.cpu_count()) as pool:
        for k, (fr, faults) in enumerate(pool.imap(_draw, range(n))):
            p.stdin.write(fr)
            w.frame(k / FPS, faults)
    p.stdin.close()
    p.wait()
    wav = D.voice_track(os.path.join(tmp, 'voices.m4a'))
    subprocess.run([FF, '-v', 'error', '-y', '-i', silent, '-i', wav, '-c:v', 'copy', '-c:a', 'copy', '-shortest',
                    '-movflags', '+faststart', out], check=True)
    w.finish(out, notes=open(os.path.join(HERE, '..', 'notes', 'disgraced.md')).read())
    import cover
    cover.write_side_no_text(D, out, FPS)
    print('wrote', out, f'{os.path.getsize(out) / 1e6:.1f} MB', f'{D.DUR:.2f} s')


if __name__ == '__main__':
    main(sys.argv[1])
