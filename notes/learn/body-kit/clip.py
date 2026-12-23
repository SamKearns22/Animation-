# clip.py OUT.mp4 : the stage 4 clip. Each of the seven does one move, then all seven turn right round.
import sys, os, subprocess, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', '..', 'source'))
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_reel as RL, blocks_moves as M, blocks_body as B
from PIL import Image
from multiprocessing import get_context
S = (1080, 1350)
SHOTS = [('sit', 'burnham', 0, 69), ('point', 'badenoch', 6, 51), ('laugh', 'farage', 0, 96), ('stop', 'thor', 0, 87), ('stagger', 'harry', 0, 81), ('spin', 'ron', 0, 63), ('walk_34', 'patriot', 0, 84)]
TURN = 120                                                       # five seconds for the whole circle
TINT = (222, 214, 200)


def job(a):
    kind, out = a[0], a[-1]
    if kind == 'move':
        cam, J, pr = a[1:4]; im = B.small(M._pic(cam, [J], pr, None))
    else:
        i = a[1]; im = Image.new('RGB', S, TINT)
        for n, who in enumerate(B.SEVEN):
            w = 270 if n < 4 else 360; x = n * 270 if n < 4 else (n - 4) * 360; y = 0 if n < 4 else 675
            J = B.joints(who, B.frame()); f = J['F']; f['root'] = J['P'] - [0, min(J['ball' + q][1] for q in 'LR'), 0]; J = B.joints(who, f)
            B.Loose(who).step(J, 0)
            cam = B.Cam.round((0, 1.0, 0), 360 * i / TURN, 2.2, (w, 675), up=.05); b = np.empty((cam.H, cam.W, 3), np.uint8); b[:] = TINT; b[int(cam.H * .90):] = (188, 178, 162)
            B._shadow(cam, J, b, (None, 0.)); im.paste(B.small(B.draw(cam, [J], bg=b)), (x, y))
    im = B.paper(im); im.save(out); return out


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as T:
        jobs, wavs, k = [], [], 0
        for mv, who, a, b in SHOTS:
            d, w, m, F, pr = RL.ready(mv, who); Js, pr, wav = RL.dressed(d, w, m, F, pr); cam = RL.cams(dict(d, tall=2.35), F, S)
            print(mv, who, M.check(w, F, m), flush=True)
            for i in range(a, min(b, len(F)), 2):
                jobs.append(('move', cam(i), Js[i], (pr(i) if callable(pr) else pr) or [], f'{T}/{k:05d}.png')); k += 1
            q = f'{T}/{len(wavs)}.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-af', f'atrim={a / 24}:{b / 24},asetpts=PTS-STARTPTS,apad=whole_dur={len(range(a, min(b, len(F)), 2)) / 12}', '-ar', '44100', '-ac', '1', q], check=True); wavs.append(q)
        for i in range(0, TURN, 2):
            jobs.append(('turn', i, f'{T}/{k:05d}.png')); k += 1
        print('drawings', k, flush=True); said = 0
        with get_context('fork').Pool(4) as po:
            for n, _ in enumerate(po.imap(job, jobs, chunksize=2), 1):
                if n * 4 // k > said:
                    said = n * 4 // k; print(f'PROGRESS {said * 25}%', flush=True)
        open(f'{T}/w.txt', 'w').write(''.join(f"file '{q}'\n" for q in wavs))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '12', '-i', f'{T}/%05d.png', '-f', 'concat', '-safe', '0', '-i', f'{T}/w.txt', '-af', 'apad', '-shortest', '-c:a', 'aac', '-r', '24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', sys.argv[1]], check=True)
        print('done', flush=True)
