"""The sitting proof film as a small clip for Sam (story/sitting-proof-plan.txt), with the house look.  python3 notes/lap-kit-pics/gaps_clip.py OUT.mp4"""
import os
import shutil
import subprocess
import sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'source'))
os.chdir(ROOT)
import film_plan as FP                                                         # noqa: E402
import house_look                                                              # noqa: E402

import body                                                                    # noqa: E402
body.SS = 1                                                                    # an animatic's size: a quarter of the work
F = FP.Film('sitting-proof')
DIR = '/tmp/gaps_clip'


def one(i):
    """Drawing i, once for all the drawings that are the same as it; the crop is in the film's own 1080 x 1920 dots, whatever size it is painted at."""
    t = i / 12.
    im = F.paint(F.state(t), t).convert('RGB').resize((1080, 1920))
    house_look.for_sam(im).convert('RGB').crop((60, 480, 1020, 1760)).resize((720, 960)).save(f'{DIR}/{i:04d}.jpg', quality=93)
    return i


if __name__ == '__main__':
    from multiprocessing import Pool
    os.makedirs(DIR, exist_ok=True)
    n, said = int(F.dur * 12), 0
    first = {}
    same = [first.setdefault(F.key(i / 12.), i) for i in range(n)]              # a drawing that stays the same is painted once
    todo = sorted(first.values())
    only = [tuple(float(v) for v in q.split('-')) for q in sys.argv[2:]]          # `14-16 29-34`: only the shots that changed, over the drawings already there
    todo = [i for i in todo if not only or i == 0 or any(a - 1e-6 <= i / 12. < b for a, b in only)]
    one(0)
    print('FIRST', DIR + '/0000.jpg', len(todo), 'of', n, 'drawings to paint', flush=True)
    with Pool(4) as p:
        for k, _ in enumerate(p.imap_unordered(one, todo[1:], chunksize=4), 1):
            if k * 100 // len(todo) >= said + 25:
                said = k * 100 // len(todo) // 25 * 25
                print(f'PROGRESS {said}%', flush=True)
    for i, j in enumerate(same):
        if i != j:
            shutil.copy(f'{DIR}/{j:04d}.jpg', f'{DIR}/{i:04d}.jpg')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '12', '-i', f'{DIR}/%04d.jpg', '-vf', 'fps=24', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '20', sys.argv[1]], check=True)
    print('DONE', sys.argv[1])
