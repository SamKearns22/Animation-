"""The sitting proof film as a small clip for Sam (story/sitting-proof-plan.txt), with the house look.  python3 notes/lap-kit-pics/gaps_clip.py OUT.mp4"""
import os
import subprocess
import sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'source'))
os.chdir(ROOT)
import film_plan as FP                                                         # noqa: E402
import house_look                                                              # noqa: E402

F = FP.Film('sitting-proof')
DIR = '/tmp/gaps_clip'


def one(i):
    t = i / 12.
    house_look.for_sam(F.paint(F.state(t), t).convert('RGB')).convert('RGB').crop((60, 340, 1020, 1860)).resize((720, 1140)).save(f'{DIR}/{i:04d}.jpg', quality=93)
    return i


if __name__ == '__main__':
    from multiprocessing import Pool
    os.makedirs(DIR, exist_ok=True)
    n, said = int(F.dur * 12), 0
    with Pool(3, maxtasksperchild=60) as p:
        for k, _ in enumerate(p.imap_unordered(one, range(n), chunksize=6), 1):
            if k * 100 // n >= said + 25:
                said = k * 100 // n // 25 * 25
                print(f'PROGRESS {said}%', flush=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '12', '-i', f'{DIR}/%04d.jpg', '-vf', 'fps=24', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '20', sys.argv[1]], check=True)
    print('DONE', sys.argv[1])
