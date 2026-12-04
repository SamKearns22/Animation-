"""popcheck: finds things that POP in a clip, so Sam never has to circle them (Sam, 4 Dec: "a more advanced tool to spot
pop-ins in a video").

What a pop is: a piece of the picture that appears, vanishes, jumps or changes layer between one frame and the next
without having moved there. Smooth motion is not a pop (the whole picture slides as the camera moves), so the tool
first measures how every little patch of picture moved (optical flow), slides the previous frame along that motion to
where the next frame should be, and looks at what is still wrong: a blob that is not explained by any movement.

    python3 source/popcheck.py FRAMES_DIR [--fps 30] [--sheet OUT.jpg] [--max 12]
    FRAMES_DIR holds f00000.png ...; prints each pop as: time, frame, where on the screen (top/middle/bottom, left/centre/right),
    its size; and with --sheet writes a picture of the worst ones (frame before | frame after | the blob marked).

What it ignores on purpose: the falling snow (tiny blobs), the lyric box and title (screen-fixed text, passed with
--skip-top/--skip-bottom as fractions), and the very edges of the picture where new scenery enters.
It reports blobs, not frames: a person swaying is not a pop, a candy cane that swaps layer with the door is.
"""
import sys, glob, os, math
import numpy as np
import cv2


def load(path, w=540):
    im = cv2.imread(path)
    h = int(im.shape[0] * w / im.shape[1])
    return cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)


def pop_blobs(prev, cur, min_area=70, thresh=38, border=14):
    """Blobs in `cur` that the motion from `prev` does not explain. Returns (mask, [(x, y, w, h, area)])."""
    g0 = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY); g1 = cv2.cvtColor(cur, cv2.COLOR_BGR2GRAY)
    # flow from the new frame back to the old one, so the old frame can be pulled forward onto the new
    fl = cv2.calcOpticalFlowFarneback(g1, g0, None, 0.5, 4, 25, 4, 7, 1.5, 0)
    H, W = g1.shape
    gx, gy = np.meshgrid(np.arange(W), np.arange(H))
    pred = cv2.remap(prev, (gx + fl[..., 0]).astype(np.float32), (gy + fl[..., 1]).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    diff = np.abs(pred.astype(np.int16) - cur.astype(np.int16)).max(axis=2).astype(np.uint8)
    # the fair comparison tolerates a one-pixel slip: the lowest difference within a 2-pixel neighbourhood
    k = np.ones((5, 5), np.uint8)
    lo = cv2.erode(diff, k)
    m = (lo > thresh).astype(np.uint8)
    m[:border] = 0; m[-border:] = 0; m[:, :border] = 0; m[:, -border:] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    out = [(int(x), int(y), int(w), int(h), int(a)) for x, y, w, h, a in st[1:] if a >= min_area]
    return m, out


def where(x, y, w, h, W, H):
    cx, cy = x + w / 2, y + h / 2
    v = 'top' if cy < H / 3 else 'middle' if cy < 2 * H / 3 else 'bottom'
    hz = 'left' if cx < W / 3 else 'centre' if cx < 2 * W / 3 else 'right'
    return f'{v} {hz}'


def run(frames_dir, fps=30, skip_top=0.0, skip_bottom=0.0, sheet=None, keep=12):
    files = sorted(glob.glob(os.path.join(frames_dir, 'f*.png')))
    if len(files) < 2: print('popcheck: need at least two frames'); return []
    prev = load(files[0]); H, W = prev.shape[:2]
    found = []
    for i in range(1, len(files)):
        cur = load(files[i])
        m, blobs = pop_blobs(prev, cur)
        for (x, y, w, h, a) in blobs:
            if y + h / 2 < skip_top * H or y + h / 2 > (1 - skip_bottom) * H: continue
            found.append((a, i, x, y, w, h))
        prev = cur
    # a pop that runs over several frames (a layer flipping every frame) is one finding: group by place and neighbouring frames
    found.sort(key=lambda r: r[1])
    groups = []
    for a, i, x, y, w, h in found:
        for g in groups:
            if abs(g['i1'] - i) <= 4 and abs(g['cx'] - (x + w / 2)) < 60 and abs(g['cy'] - (y + h / 2)) < 60:
                g['i1'] = i; g['n'] += 1; g['a'] = max(g['a'], a); g['box'] = (x, y, w, h) if a >= g['a'] else g['box']; break
        else:
            groups.append(dict(i0=i, i1=i, n=1, a=a, cx=x + w / 2, cy=y + h / 2, box=(x, y, w, h)))
    groups.sort(key=lambda g: -(g['a'] * (1 + math.log(g['n'] + 1))))
    print(f'popcheck: {len(files)} frames, {len(groups)} places where something pops')
    for g in groups[:keep]:
        t0, t1 = g['i0'] / fps, g['i1'] / fps
        print(f"  {t0:5.2f}-{t1:5.2f} s (frames {g['i0']}-{g['i1']}, {g['n']} frame(s)): {where(*g['box'], W, H)}, about {g['a']} px big")
    if sheet and groups:
        tiles = []
        for g in groups[:min(keep, 6)]:
            a_, b_ = load(files[g['i0'] - 1]), load(files[g['i0']])
            x, y, w, h = g['box']; mk = b_.copy(); cv2.rectangle(mk, (x - 4, y - 4), (x + w + 4, y + h + 4), (255, 0, 255), 2)
            cx = int(np.clip(x + w / 2, 110, W - 110)); cy = int(np.clip(y + h / 2, 110, H - 110))
            crop = lambda im: cv2.resize(im[cy - 110:cy + 110, cx - 110:cx + 110], (330, 330), interpolation=cv2.INTER_NEAREST)
            tiles.append(np.hstack([crop(a_), crop(mk)]))
        cv2.imwrite(sheet, np.vstack(tiles))
        print('  sheet:', sheet)
    return groups


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    opt = lambda k, d: (type(d) if d is not None else str)(a[a.index(k) + 1]) if k in a else d
    run(a[0], fps=opt('--fps', 30), skip_top=opt('--skip-top', 0.0), skip_bottom=opt('--skip-bottom', 0.0), sheet=opt('--sheet', None), keep=opt('--max', 12))
