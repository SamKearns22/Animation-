# flatclip.py OUT.mp4 [WHO]  : the stage 4b clip. Top: the flat person. Bottom: the solid one, same move, same moment.
# flatclip.py OUT.jpg shot:picture ... : single pictures of it, to look at first
import sys, os, subprocess, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', '..', 'source'))
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_reel as RL, blocks_moves as M, blocks_body as B, blocks_flat as FL
from scipy.ndimage import gaussian_filter1d
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import get_context
S = (1080, 675); TALL = 2.12
WALL, GROUND = (222, 214, 200), (188, 178, 162)


def aside():
    """Front on, pointing at something beside him: a small gather, the arm out, held, a second jab."""
    def f(up=None, **k):
        q = RL.pose(root=k.pop('root', (0, .94, 0)), legL=(2, -2), legR=(0, -4), armR=k.pop('armR', (4, 14)), armL=k.pop('armL', (4, 16)), **k)
        if up is not None:
            q['R'][B.B['uarmL']] = B.Rz(up[0]); q['R'][B.B['farmL']] = B.Rz(up[1]); q['R'][B.B['handL']] = B.Rz(up[1])
        return q
    a, b = f(), f(armL=(30, 100), root=(-.03, .925, 0), roll=4, head=(3, 6, 4))
    out = lambda j=0: f(up=(4 + j, 6 + j), root=(.03, .935, 0), roll=-4, head=(-2, 16, -5))
    pull = f(up=(-22, 40), root=(.01, .935, 0), roll=-1, head=(0, 12, -2))
    m = RL.posed([(0, a), (.45, a), (.72, b), (.92, out(3), 'in'), (1.04, out(-2), 'out'), (1.5, out()), (1.68, pull), (1.82, out(3), 'in'), (1.95, out(-1), 'out'), (2.7, out())])
    return dict(who='burnham', m=m.mood([(0, RL.CALM), (.6, RL.CROSS), (.95, dict(RL.CROSS, mo=.6, teeth=1, lookx=.8)), (1.5, dict(RL.CROSS, mo=.2, lookx=.8)), (1.85, dict(RL.CROSS, mo=.7, teeth=1, lookx=.8)), (2.4, dict(RL.CROSS, lookx=.8))]), tall=2.2, stay=True, yaw=0)


def turn():
    """Standing, then right round: front, side, back, side, front."""
    q = [B.frame() for _ in range(96)]
    a = np.interp(np.arange(96), [0, 20, 24, 36, 40, 52, 56, 68, 72, 96], [0, 0, 90, 90, 180, 180, 270, 270, 360, 360])
    for i, f in enumerate(q):
        f['R'] = np.einsum('ij,njk->nik', B.Ry(a[i]), f['R']); br = .004 * np.sin(i / 24 * 2 * np.pi / 3.6); f['face'] = dict(B.FACE, open=.05 if i in (8, 9, 10, 82, 83, 84) else 1.)
        J = B.joints('burnham', f); f['root'] = f['root'] - [0, min(J['ball' + s][1] for s in 'LR'), 0]
    return q


RL.MOVES['aside'] = aside
SHOTS = [('turn', None, 0, 96), ('walk_34', None, 0, 84), ('walk_front', None, 0, 60), ('sit', None, 0, 69), ('point', None, 0, 51), ('aside', 'front', 0, 65)]


def back(cx):
    im = Image.new('RGB', S, WALL); d = ImageDraw.Draw(im); px = S[1] / TALL; y = S[1] / 2 + (.93 + .10) * px * 1. - .19 * px
    d.rectangle((0, y, S[0], S[1]), fill=GROUND); d.rectangle((0, y - .13 * px, S[0], y), fill=tuple(int(v * .9) for v in WALL))
    ln = tuple(int(v * .88) for v in GROUND); d.line((0, y, S[0], y), fill=ln, width=2)
    for k in range(-14, 15):
        x = S[0] / 2 + ((k - cx / .5 % 1) * .5) * px; d.line((x, y, x, S[1]), fill=ln, width=2)
    return np.array(im)


def ready(mv, view, who='burnham'):
    if mv == 'turn':
        F = turn(); d, w, m, pr, wav = dict(who=who, tall=2.2, stay=True, yaw=0), who, None, None, None; Js = M.loosen(who, F)
    else:
        d, w, m, F, pr = RL.ready(mv, who); Js, pr, wav = RL.dressed(d, w, m, F, pr)
    G = FL.track(who, F, view=view); x = np.array([(g['J']['P'][0] + (g['ballL'][0] + g['ballR'][0]) / 2) / 2 for g in G])
    x = gaussian_filter1d(x, 12, mode='nearest') if d.get('travel') else np.full(len(x), (x.min() + x.max()) / 2)
    if mv in ('point', 'aside'): x = x + .25
    k = int(np.argmin([f['root'][1] for f in F])) if mv == 'sit' else None
    return F, G, x, Js, pr, RL.cams(dict(d, tall=TALL), F, S), wav, G[k] if k is not None else None


def one(a):
    G, x, J, pr, cam, C, out = a
    s = FL.Sheet(S, (x, .93), S[1] / TALL, bg=back(x)); FL.shadow(s, G)
    if C is not None: FL.chair(s, C['hipR'][0] + .03 * C['face'], C['hipR'][1] - .086 * C['k'], C['face'])
    top = Image.fromarray(FL.person(s, G).done()); bot = B.small(M._pic(cam, [J], pr, None))
    im = Image.new('RGB', (S[0], S[1] * 2)); im.paste(top, (0, 0)); im.paste(bot, (0, S[1])); im = B.paper(im)
    d = ImageDraw.Draw(im); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
    for y, t in ((22, 'NEW: flat drawings'), (S[1] + 22, 'BEFORE: solid body')): d.text((28, y), t, font=f, fill=(40, 36, 36))
    d.rectangle((0, S[1] - 2, S[0], S[1] + 2), fill=(40, 36, 36)); im.save(out, **({'quality': 93} if out.endswith('jpg') else {})); return out


def job(R, i, out):
    F, G, x, Js, pr, cam, wav, C = R
    return G[i], x[i], Js[i], (pr(i) if callable(pr) else pr) or [], cam(i), C, out


if __name__ == '__main__':
    out = sys.argv[1]
    with tempfile.TemporaryDirectory() as T:
        if out.endswith('.jpg'):
            V = dict((s[0], s[1]) for s in SHOTS); want = [q.split(':') for q in sys.argv[2:]]
            R = {n: ready(n, V[n]) for n in dict.fromkeys(q[0] for q in want)}
            with get_context('fork').Pool(4) as po: r = po.map(one, [job(R[n], int(i), f'{T}/{k}.png') for k, (n, i) in enumerate(want)])
            I = [Image.open(q).convert('RGB') for q in r]; n = min(4, len(I)); o = Image.new('RGB', (720 * n, 900 * -(-len(I) // n)))
            for k, i in enumerate(I): o.paste(i.resize((720, 900), Image.LANCZOS), (k % n * 720, k // n * 900))
            o.save(out, quality=92); sys.exit()
        jobs, wavs, k = [], [], 0
        for mv, view, a, b in SHOTS:
            R = ready(mv, view); b = min(b, len(R[0])); n = len(range(a, b, 2))
            for i in range(a, b, 2): jobs.append(job(R, i, f'{T}/{k:05d}.png')); k += 1
            q = f'{T}/{len(wavs)}.wav'; src = ['-i', R[6]] if R[6] else ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono']
            subprocess.run(['ffmpeg', '-v', 'error', '-y', *src, '-af', f'atrim={a / 24}:{b / 24},asetpts=PTS-STARTPTS,apad=whole_dur={n / 12}', '-t', str(n / 12), '-ar', '44100', '-ac', '1', q], check=True); wavs.append(q)
        print('drawings', k, flush=True); said = 0
        with get_context('fork').Pool(4) as po:
            for n, _ in enumerate(po.imap(one, jobs, chunksize=2), 1):
                if n * 4 // k > said: said = n * 4 // k; print(f'PROGRESS {said * 25}%', flush=True)
        open(f'{T}/w.txt', 'w').write(''.join(f"file '{q}'\n" for q in wavs))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '12', '-i', f'{T}/%05d.png', '-f', 'concat', '-safe', '0', '-i', f'{T}/w.txt', '-c:a', 'aac', '-r', '24', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-shortest', out], check=True); print('done', out)
