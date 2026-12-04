"""HUANG-DERFUL, section 1: the swoop to the NVIDIA doors, the doors burst open as the singing starts, six invented
dancers, Jason Huang steps out and sings the parody first chorus, with a sing-along line and a bouncing ball.
Needs /tmp/w/out-voice.wav (the clean voice track, silent lead-in removed) and the set in nvidia_swoop.py.
Usage: huangderful.py OUTDIR [FPS] [SECONDS] [first_frame last_frame]"""
import sys, math, numpy as np, soundfile as sf
sys.path.insert(0, '/home/user/Animation-/source')
import nvidia_swoop as NS
from PIL import Image, ImageDraw, ImageFont
import people, people_parts as PP, moves, views as V, mouths
from satire_style import install_circle_hands
B_, V_ = PP.B, PP.V
install_circle_hands(B_); B_.SS = 1
CAST = people.install(dict(people.load('huangderful')))
CAM2 = B_.Cam(1.0, 540, 960)
BEAT = 60 / 68.0; MOST = 7.21                      # the downbeat of "most", seconds into the track
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
VOICE, SR = sf.read('/tmp/w/out-voice.wav'); OPEN = mouths.loudness_open(VOICE, SR, 100)
DANCERS = [('mei', -1.9, 4.3, 1), ('lin', -2.8, 4.9, 1), ('xia', -3.6, 4.3, 1),
           ('yan', 1.9, 4.3, -1), ('jing', 2.8, 4.9, -1), ('hua', 3.6, 4.3, -1)]
PHASE = {'mei': 0.0, 'lin': .05, 'xia': -.04, 'yan': .03, 'jing': -.05, 'hua': .06}      # each dancer's own timing (beats)
AMP = {'mei': 1.0, 'lin': .9, 'xia': 1.12, 'yan': .95, 'jing': 1.08, 'hua': .88}

def reach(j, side, deg, r=300, pole='down', shape='palm'):
    """Hand at `deg` from straight down, outward (90 level, 180 straight up), `r` units from the shoulder."""
    sg = -1 if side == 'L' else 1; sh = j['sh' + side]; a = math.radians(deg)
    V.arm_to(j, side, (sh[0] + sg * r * math.sin(a), sh[1] + r * math.cos(a), sh[2] + 20), pole, shape)

def dancer_pose(sp, name, t, mirror):
    tb = (t - MOST) / BEAT + PHASE[name]; a = AMP[name]
    j = V.standing(sp)
    sw = math.sin(math.pi * tb) * mirror                         # sways left, then right, one beat each way
    burst = max(0.0, min(1.0, (t - NS.DOOR_T) / .15)) * max(0.0, min(1.0, (7.5 - t) / .5))   # arms thrown up as the doors burst
    twinkle = 0.0
    if t > 7.0:
        ph = tb % 4                                              # every fourth beat: both hands up, wiggling (jazz hands)
        twinkle = max(0.0, min(1.0, 1 - abs(ph - 3.5) / .7)) if ph > 2.8 else 0.0
    aL = 100 + 38 * sw * a; aR = 100 - 38 * sw * a
    aL = aL * (1 - twinkle) + (165 + 8 * math.sin(tb * 18)) * twinkle; aR = aR * (1 - twinkle) + (165 - 8 * math.sin(tb * 18)) * twinkle
    aL = aL * (1 - burst) + 170 * burst; aR = aR * (1 - burst) + 170 * burst
    if t < NS.DOOR_T - .4: aL, aR = 100 + 38 * sw * a, 100 - 38 * sw * a
    reach(j, 'L', aL, 290, 'out'); reach(j, 'R', aR, 290, 'out')
    j['bob'] = 10 * abs(math.sin(math.pi * tb)) * a + 14 * burst
    j['lean'] = 0.0
    return j

def huang_state(t):
    """(x, z, pose joints, mouth) for Jason Huang; None before he steps out."""
    sp = CAST['huang']; T0 = NS.DOOR_T - .05
    if t < T0: return None
    STEP, SPS = 0.85, 3.0; v = STEP * SPS                              # a big, bouncy stride (metres per second)
    z0, z1 = 0.6, 5.6; dur = (z1 - z0) / v
    k = min(1.0, (t - T0) / dur); z = z0 + (z1 - z0) * k
    j = moves.gait(sp, t - T0, 'brisk', stride=STEP / V.M_PER_UNIT, steps_per_s=SPS) if k < 1.0 else V.standing(sp)
    up = max(0.0, min(1.0, (t - T0) / 0.6))                           # arms sweep wide as he comes out
    tb = (t - MOST) / BEAT
    for side in 'LR':
        reach(j, side, 70 + 40 * up + (6 * math.sin(math.pi * tb) * (1 if side == 'L' else -1) if k >= 1 else 0), 350, 'down', 'palm')
    if k >= 1.0: j['bob'] = 6 * abs(math.sin(math.pi * tb))
    o = float(OPEN[min(len(OPEN) - 1, int(t * 100))]) if t * 100 < len(OPEN) else 0.0
    m = 'v:rest' if o < .08 else 'v:E' if o < .3 else 'v:O' if o < .55 else 'v:AI'
    return 0.0, z, j, m

def santa_hat(img, x, neck_y, s, bounce=0.0):
    d = ImageDraw.Draw(img, "RGBA")
    cx, brim = x - 4 * s, neck_y - 232 * s          # brim sits on the forehead above the glasses
    w = 100 * s
    d.polygon([(cx - w, brim), (cx + w, brim), (cx + w * .7, brim - 70 * s), (cx + w * 1.2, brim - 150 * s + bounce), (cx + w * 1.45, brim - 120 * s + bounce), (cx + w * .2, brim - 118 * s), (cx - w * .75, brim - 40 * s)], fill=(205, 28, 40, 255), outline=(110, 10, 20, 255))
    d.rounded_rectangle((cx - w * 1.08, brim - 20 * s, cx + w * 1.08, brim + 20 * s), 14 * s, fill=(250, 250, 250, 255), outline=(190, 195, 205, 255))
    r = 20 * s; px, py = cx + w * 1.32, brim - 132 * s + bounce
    d.ellipse((px - r, py - r, px + r, py + r), fill=(250, 250, 250, 255), outline=(190, 195, 205, 255))

def shadow(img, x, y, w):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).ellipse((x - w, y - w * .22, x + w, y + w * .22), fill=(40, 60, 90, 70))
    img.alpha_composite(ov)

def person_item(name, wx, wz, j, mouth, C, B, t, hat=False):
    sp = dict(CAST[name]); 
    if mouth: sp['mouth'] = mouth
    px, py, pz = NS.proj(np.array([wx, 0.0, wz]), C, B)
    if pz < 1: return None
    sx, sy = NS.to_screen(px, py, pz)
    ppm = NS.F / pz; s = V.M_PER_UNIT * sp['height'] / 1.75 * ppm
    def draw(img):
        shadow(img, sx, sy, 0.7 * ppm * .5)
        if s < 0.14:                                    # far away: the kit draws at a size it can hold, then it is shrunk
            s2 = 0.3; tile = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
            V_.person(tile, CAM2, 540, 1000 - 928 * s2, s2, sp, t, 0.0, j)
            if hat: santa_hat(tile, 540, 1000 - 928 * s2, s2, 6 * math.sin(t * 9))
            tile = tile.crop((140, 1000 - int(1000 * s2 / 0.3 * 0 + 520), 940, 1020))
            k = s / s2; w, hh = max(1, int(tile.width * k)), max(1, int(tile.height * k))
            small = tile.resize((w, hh), Image.LANCZOS)
            img.alpha_composite(small, (int(sx - w * 400 / 800), int(sy - hh * (1020 - 1000) / tile.height - hh * 1000 / tile.height + hh * 0)) if False else (int(sx - w / 2), int(sy - hh * 1000 / tile.height + hh * 0)))
            return
        try:
            V_.person(img, CAM2, sx, sy - 928 * s, s, sp, t, 0.0, j)
        except Exception as e:
            V_.person(img, CAM2, sx, sy - 928 * s, s, sp, t, 0.0, V.standing(sp))
        if hat: santa_hat(img, sx, sy - 928 * s, s, 6 * math.sin(t * 9))
    return (pz, "custom", draw)

def hook(t, C, B):
    items = []
    for name, x, z, mir in DANCERS:
        it = person_item(name, x, z, dancer_pose(CAST[name], name, t, mir), None, C, B, t)
        if it: items.append(it)
    h = huang_state(t)
    if h:
        x, z, j, m = h
        it = person_item('huang', x, z, j, m, C, B, t, hat=True)
        if it: items.append(it)
    return items

# ---------------------------------------------------------------- sing-along
LINES = [
    [("It's", 6.65), ("the", 7.0), ("most", 7.2), ("Huang-derful", 7.95), ("time", 8.8), ("of", 9.9), ("the", 10.5), ("year", 10.7)],
    [("With", 13.6), ("congressional", 14.3), ("hearings,", 15.2), ("the", 16.4), ("employees", 16.5), ("cheering", 17.4), ("you", 18.0), ("will", 18.5), ("be", 18.8), ("revered!", 19.1)],
    [("It's", 20.7), ("the", 21.2), ("most", 21.4), ("Huang-derful", 22.0), ("time", 22.9), ("of", 23.6), ("the", 24.5), ("year", 24.8)]]
SHOW = [(6.5, 12.6), (12.8, 20.65), (20.6, 27.0)]
LF = ImageFont.truetype(FONT, 62); TF = ImageFont.truetype(FONT, 168)

def lyric_layout(words, y):
    """Words in centred rows (about 940 px wide); each entry is (word, time, x0, x1, baseline y)."""
    rows, cur, w_cur = [], [], 0.0
    for w, ts in words:
        L = LF.getlength(w + " ")
        if cur and w_cur + L - LF.getlength(" ") > 1000: rows.append(cur); cur, w_cur = [], 0.0
        cur.append((w, ts, L)); w_cur += L
    rows.append(cur); out = []
    for r, row in enumerate(rows):
        tot = sum(L for _, _, L in row) - LF.getlength(" "); x = (NS.W - tot) / 2; yy = y + 84 * r
        for w, ts, L in row:
            out.append((w, ts, x, x + LF.getlength(w), yy)); x += L
    return out

def post(img, t):
    d = ImageDraw.Draw(img, "RGBA")
    # title
    if 1.0 < t < 5.0:
        a = int(255 * min(1, (t - 1.0) / .5, (5.0 - t) / .6)); y = 260 + 14 * math.sin(t * 2.2)
        txt = "HUANG-DERFUL"; f = ImageFont.truetype(FONT, 112)
        d.text((NS.W / 2, y), txt, font=f, anchor="mm", fill=(214, 30, 48, a), stroke_width=12, stroke_fill=(255, 255, 255, a))
        d.text((NS.W / 2, y + 128), "a Christmas musical", font=ImageFont.truetype(FONT, 54), anchor="mm", fill=(255, 238, 170, a), stroke_width=5, stroke_fill=(120, 20, 30, a))
    for (a0, a1), words in zip(SHOW, LINES):
        if not (a0 <= t < a1): continue
        lay = lyric_layout(words, 0); nrows = len({l[4] for l in lay}); y = min(1700, 1850 - 84 * (nrows - 1)); lay = lyric_layout(words, y)
        fade = min(1, (t - a0) / .25, (a1 - t) / .25)
        band = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(band).rounded_rectangle((30, y - 112, NS.W - 30, y + 36 + 84 * (nrows - 1)), 40, fill=(10, 20, 50, int(150 * fade)))
        img.paste(band, (0, 0), band); d = ImageDraw.Draw(img, "RGBA")
        for w, ts, x0, x1, yy in lay:
            sung = t >= ts
            d.text((x0, yy), w, font=LF, anchor="ls", fill=(255, 214, 64, int(255 * fade)) if sung else (255, 255, 255, int(255 * fade)), stroke_width=7, stroke_fill=(20, 20, 40, int(255 * fade)))
        # the bouncing ball: lands on each word as it is sung
        cx = [(x0 + x1) / 2 for _, _, x0, x1, _ in lay]; ty_ = [yy - 62 - 22 for *_, yy in lay]; ts = [w[1] for w in words]; ty = ty_[0]
        i = max([k for k in range(len(ts)) if ts[k] <= t], default=-1)
        if i == -1:
            bx = cx[0]; ty = ty_[0]; by = ty - 20 * abs(math.sin(t * 7)) - 90
        elif i == len(ts) - 1:
            u = (t - ts[i]) / .9; bx = cx[i]; ty = ty_[i]; by = ty - (1 - min(1, u)) * 40 * abs(math.sin(math.pi * u * 3))
        else:
            u = (t - ts[i]) / (ts[i + 1] - ts[i]); e = u * u * (3 - 2 * u)
            bx = cx[i] + (cx[i + 1] - cx[i]) * u; H = min(150, 70 + 120 * (ts[i + 1] - ts[i]))
            ty = ty_[i] + (ty_[i + 1] - ty_[i]) * e
            by = ty - H * math.sin(math.pi * u)
        sq = 1.0
        d.ellipse((bx - 26, ty + 40, bx + 26, ty + 52), fill=(0, 0, 0, 70))
        d.ellipse((bx - 24, by - 24, bx + 24, by + 24), fill=(235, 40, 52, 255), outline=(255, 255, 255, 255), width=5)
        d.ellipse((bx - 12, by - 15, bx - 2, by - 5), fill=(255, 255, 255, 200))
    return img

if __name__ == "__main__":
    out = sys.argv[1]; fps = int(sys.argv[2]) if len(sys.argv) > 2 else 30; secs = float(sys.argv[3]) if len(sys.argv) > 3 else 27.0
    NS.HOOK = hook; NS.POST = post
    frames = [(n, fps, out) for n in range(int(secs * fps))]
    if len(sys.argv) > 5: frames = [f for f in frames if int(sys.argv[4]) <= f[0] <= int(sys.argv[5])]
    from multiprocessing import Pool
    with Pool(4) as p: p.map(NS.render, frames, chunksize=2)
