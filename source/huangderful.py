"""HUANG-DERFUL, section 1: the swoop to the NVIDIA doors, the doors burst open as the singing starts, six invented
dancers, Jason Huang steps out and sings the parody first chorus, with a sing-along line and a bouncing ball.
Needs /tmp/w/out-voice.wav (the clean voice track, silent lead-in removed) and the set in nvidia_swoop.py.
Usage: huangderful.py OUTDIR [FPS] [SECONDS] [first_frame last_frame]"""
import sys, math, numpy as np, soundfile as sf
sys.path.insert(0, '/home/user/Animation-/source')
import nvidia_swoop as NS
from PIL import Image, ImageDraw, ImageFont
import people, people_parts as PP, moves, views as V, mouths, actingset as AS, acting as A
from satire_style import install_circle_hands
B_, V_ = PP.B, PP.V
install_circle_hands(B_); B_.SS = 1
CAST = people.install(dict(people.load('huangderful')))
CAM2 = B_.Cam(1.0, 540, 960)
BEAT = 60 / 68.0; MOST = 7.21                      # the downbeat of "most", seconds into the track
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
VOICE, SR = sf.read('/tmp/w/out-voice.wav'); OPEN = mouths.loudness_open(VOICE, SR, 100)
END = 12.3                 # the cut stops after Jensen's first line ("year" ends 11.75 s; Sam, 4 Dec)
# A tighter V behind Jensen so the closer camera holds all six (Sam, 4 Dec: "closer to Jensen and the dancers").
DANCERS = [('mei', -1.15, 4.6, 1), ('lin', -1.9, 4.0, 1), ('xia', -2.6, 3.4, 1),
           ('yan', 1.15, 4.6, -1), ('jing', 1.9, 4.0, -1), ('hua', 2.6, 3.4, -1)]
# Crowd variety (rule 94): each dancer a touch off the beat, a touch bigger or smaller, her own sway and smile, and
# two of them turn to watch Jensen as he arrives (Mei and Yan, nearest him).
PHASE = {'mei': 0.0, 'lin': .05, 'xia': -.04, 'yan': .03, 'jing': -.05, 'hua': .06}      # each dancer's own timing (beats)
AMP = {'mei': 1.0, 'lin': .9, 'xia': 1.12, 'yan': .95, 'jing': 1.08, 'hua': .88}
SWAY = {'mei': 5.0, 'lin': 4.2, 'xia': 5.8, 'yan': 4.6, 'jing': 5.4, 'hua': 4.0}           # degrees, side to side
SMILE = {'mei': 2.0, 'lin': 1.6, 'xia': 2.0, 'yan': 1.8, 'jing': 2.0, 'hua': 1.6}         # proud: 1 clear, 2 big
WATCH = {'mei': 1, 'yan': -1}                                                             # turn to watch Jensen

def reach(j, side, deg, r=300, pole='down', shape='palm'):
    """Hand at `deg` from straight down, outward (90 level, 180 straight up), `r` units from the shoulder."""
    sg = -1 if side == 'L' else 1; sh = j['sh' + side]; a = math.radians(deg)
    V.arm_to(j, side, (sh[0] + sg * r * math.sin(a), sh[1] + r * math.cos(a), sh[2] + 20), pole, shape)

def dancer_pose(sp, name, t, mirror, idx=0):
    """A six-move Christmas routine, one move a bar (four beats), each dancer a touch off the beat and a touch bigger or smaller."""
    tb = (t - MOST) / BEAT + PHASE[name]; a = AMP[name]
    j = V.standing(sp)
    bar = int(math.floor(tb / 4)) if tb >= 0 else -1; ph = tb - 4 * bar if bar >= 0 else tb % 4
    move = (bar % 6) if bar >= 0 else 0
    sw = math.sin(math.pi * tb) * mirror
    burst = max(0.0, min(1.0, (t - NS.DOOR_T) / .15)) * max(0.0, min(1.0, (7.4 - t) / .5))
    if move == 0:                                   # sway and wave: arms swing side to side
        aL, aR, r = 100 + 40 * sw * a, 100 - 40 * sw * a, 290
    elif move == 1:                                 # jingle bells: both fists shaken beside the head
        sh = math.sin(tb * 2 * math.pi * 2.0) * 9
        aL, aR, r = 142 + sh, 142 - sh, 250
    elif move == 2:                                 # the wave: a ripple of raised arms along the row
        w = math.sin(math.pi * (tb - 0.45 * idx * mirror))
        aL, aR, r = 100 + 70 * max(0, w) * a, 100 + 70 * max(0, -w) * a if False else 100 + 70 * max(0, w) * a, 290
    elif move == 3:                                 # Christmas tree: hands up together over the head
        k = .5 + .5 * math.sin(math.pi * tb); aL, aR, r = 150 + 20 * k, 150 + 20 * k, 300
    elif move == 4:                                 # pump: one arm up, the other down, every beat
        up = (int(math.floor(tb)) % 2 == 0) == (mirror > 0)
        aL, aR, r = (172, 55, 300) if up else (55, 172, 300)
    else:                                           # reindeer antlers: hands splayed beside the head, wiggling
        sh = math.sin(tb * 2 * math.pi * 3.0) * 7
        aL, aR, r = 135 + sh, 135 - sh, 250
    if t < NS.DOOR_T - .4: aL, aR, r = 100 + 40 * sw * a, 100 - 40 * sw * a, 290
    aL = aL * (1 - burst) + 172 * burst; aR = aR * (1 - burst) + 172 * burst
    reach(j, 'L', aL, r, 'out'); reach(j, 'R', aR, r, 'out')
    # step-touch: weight shifts, the free foot just lifts off the floor, the other stays planted
    lift = 22 * max(0.0, math.sin(math.pi * tb)) * a
    side = 'L' if int(math.floor(tb)) % 2 == 0 else 'R'
    f = j.get('foot' + side)
    if f: j['foot' + side] = (f[0] * (1 + .25 * sw * (-1 if side == 'L' else 1) * 0), f[1] - lift, f[2])
    j['bob'] = 0.0                                  # feet stay on the ground (the first cut lifted them)
    # the sway (Sam, 4 Dec: "a bit more of a sway ... swaying back and forth"): the whole body rocks from the feet
    # with the weight shift, one way on each beat; the head tips back a little against it so she stays upright
    j['_sway'] = SWAY[name] * a * math.sin(math.pi * tb) * mirror if t > NS.DOOR_T - 1.0 else SWAY[name] * .6 * math.sin(math.pi * tb)
    j['head_roll'] = -0.35 * j['_sway']
    return j

# ---------------------------------------------------------------- Jensen: the leading man of a musical
# Acting list (notes/huangderful.md, "Shots and the acting list"; guides/acting-set.md): face proud, big (the set's
# broadest smile, with smiling eyes) the whole time, and a smiling face sings smiling (mouths.py). Every arm move is
# timed the set's way: a small move the other way first, the main move eased on an arc, a hold, a settle with a little
# overshoot. Sam, 4 Dec: "even coming out with his arms wide he should not be static; he should be as though he is the
# leading man in a musical."
FACE_HUANG = AS.feeling('proud', 'big')
CHEST = AS.gesture('hand to chest')            # the set's gesture, laid on "Huang-derful" (it is his own name)
T0 = NS.DOOR_T - .05; STEP, SPS = 0.85, 3.0; Z0, Z1 = 0.6, 6.0
WALK = (Z1 - Z0) / (STEP * SPS)                # about 2.1 s: he arrives just before "time" (8.8 s)

def _wide(j, side, deg, r):
    """A hand spec at `deg` from straight down, out to the side (90 level, 180 straight up), palm open."""
    sg = -1 if side == 'L' else 1; sh = j['sh' + side]; a = math.radians(deg)
    return ((sh[0] + sg * r * math.sin(a), sh[1] + r * math.cos(a), sh[2] + 30), 'down', 'palm')

def _arm_track(side):
    """(t, deg, r) keys for one arm: the whole first line, beat by beat."""
    k = [(T0, 35, 300), (T0 + .17, 25, 290),                  # before: the arms tuck in as he steps through the doors
         (7.15, 118, 350), (7.32, 104, 350),                  # "most": flung wide open, a little past, then settle
         (7.70, 100, 345)]
    if side == 'L':
        k += [(8.55, 96, 345), (8.62, 88, 330),               # before: a small dip ...
              (8.86, 138, 355), (9.05, 130, 350),             # "time": the left arm sweeps up and out (presenting)
              (9.75, 122, 345)]
    else:
        k += [(9.53, 100, 345), (9.75, 110, 345)]             # (the right hand is on his chest until 9.5: CHEST)
    k += [(10.05, 70, 300), (10.45, 58, 290),                 # "of the": the arms gather in and down (the wind-up)
          (10.80, 160, 340), (10.92, 152, 335),               # "year": both arms up into a big V, past, settle
          (11.75, 150, 335), (12.10, 122, 340), (END, 120, 340)]   # the note ends: down to a wide finish, held
    return k

ARMS = {sd: _arm_track(sd) for sd in 'LR'}

def _deg_at(keys, t):
    if t <= keys[0][0]: return keys[0][1:]
    for (t0, d0, r0), (t1, d1, r1) in zip(keys, keys[1:]):
        if t < t1:
            u = AS.ease((t - t0) / (t1 - t0)); return d0 + (d1 - d0) * u, r0 + (r1 - r0) * u
    return keys[-1][1:]

def huang_state(t):
    """(x, z, pose joints, mouth, extras) for Jensen Huang; None before he steps out."""
    sp = CAST['huang']
    if t < T0: return None
    k = min(1.0, (t - T0) / WALK); z = Z0 + (Z1 - Z0) * k
    j = moves.gait(sp, t - T0, 'brisk', stride=STEP / V.M_PER_UNIT, steps_per_s=SPS) if k < 1.0 else V.standing(sp)
    settle = AS.ease(min(1.0, max(0.0, (t - T0 - WALK) / .35)))      # the last step plants into a showman's stance
    if 0 < settle < 1:
        j = moves.mix_poses(j, V.standing(sp), settle)
    tb = (t - MOST) / BEAT; held = 10.8 <= t < 11.75
    for sd in 'LR':
        deg, r = _deg_at(ARMS[sd], t)
        deg += 4 * math.sin(math.pi * tb) * (0 if held else 1) * (1 if sd == 'L' else -1)   # the arms ride the beat
        if held: deg += 2.5 * math.sin(t * 2 * math.pi * 6)                               # the held note shimmers
        spec = _wide(j, sd, deg, r)
        if sd == 'R':                          # "Huang-derful": the set's hand to chest, its own timing (2.2 s)
            gk = CHEST[4]['R']; g0 = 7.45
            keys = [(g0 + tk, spec if nm == 'rest' else A.place(nm, 'R', dict(sw=sp.get('shoulders', 150), hw=sp.get('hw', 70)), A.PLACES)) for tk, nm in gk]
            if g0 <= t <= g0 + gk[-1][0]:
                A.arm_keys(j, sp, 'R', t, keys); continue
        A.arm_keys(j, sp, sd, t, [(0.0, spec)])
    ex = {}
    if 7.45 <= t <= 7.45 + CHEST[1]:           # the gesture's small bow and head tilt
        for c, keys in CHEST[2].items(): j[c] = j.get(c, 0.0) + AS.keyed(keys, t - 7.45)
    # the body: chest up and proud (the feeling's body), deeper on the big note; a dip with the wind-up
    lean = -3.0 - 4.0 * AS.ease(min(1, max(0, (t - 10.6) / .3))) * (1 - AS.ease(min(1, max(0, (t - 11.75) / .4))))
    lean += 3.5 * math.sin(math.pi * min(1, max(0, (t - 10.0) / .55))) if 10.0 < t < 10.55 else 0.0
    if k >= 1.0: j['lean'] = lean
    j['bob'] = 0.0
    sway = 2.5 * math.sin(math.pi * tb) * settle * (0.3 if held else 1.0)     # the showman's easy rock on the beat
    j['_sway'] = sway
    turn = -16 * math.sin(math.pi * min(1, max(0, (t - 8.7) / 1.1))) if 8.7 < t < 9.8 else 6 * math.sin(t * 1.1)
    j['nod'] = j.get('nod', 0.0) + 3.0 * max(0.0, math.sin(math.pi * tb)) * (0 if held else 1) - (4.0 if held else 0.0)
    j['head_roll'] = j.get('head_roll', 0.0) + (4.0 if held else 0.0) - 0.4 * sway
    o = float(OPEN[min(len(OPEN) - 1, int(t * 100))]) if t * 100 < len(OPEN) else 0.0
    m = 'v:rest' if o < .08 else 'v:etc' if o < .2 else 'v:E' if o < .35 else 'v:O' if o < .6 else 'v:AI'
    blink = 1.0 if (t % 3.1) < .12 and not held else 0.0
    face = dict(FACE_HUANG, blink=blink, head_turn=turn)
    if held: face['brow_up'] = face.get('brow_up', 0.0) + 0.02                  # elated on the big note
    return 0.0, z, j, m, face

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

def person_item(name, wx, wz, j, mouth, C, B, t, hat=False, extra=None):
    sp = dict(CAST[name]); extra = dict(extra or {}); nod = extra.pop('head_nod', 0.0); turn = extra.pop('head_turn', 0.0); sp.update(extra)
    if mouth: sp['mouth'] = mouth
    px, py, pz = NS.proj(np.array([wx, 0.0, wz]), C, B)
    if pz < 1: return None
    sx, sy = NS.to_screen(px, py, pz)
    ppm = NS.F / pz; s = V.M_PER_UNIT * sp['height'] / 1.75 * ppm
    sway = j.pop('_sway', 0.0)
    def draw(img):
        shadow(img, sx, sy, 0.7 * ppm * .5)
        if abs(sway) > .05 and s >= 0.14:            # the sway: drawn on its own sheet, turned about the feet
            W2, H2 = int(1500 * s) + 40, int(1700 * s) + 40; fx, fy = W2 // 2, int(1550 * s)
            tile = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
            try:
                V_.person(tile, CAM2, fx, fy - 928 * s, s, sp, t, 0.0, j, head_yaw=turn)
            except Exception:
                V_.person(tile, CAM2, fx, fy - 928 * s, s, sp, t, 0.0, V.standing(sp))
            if hat: santa_hat(tile, fx, fy - 928 * s, s, 6 * math.sin(t * 9))
            tile = tile.rotate(sway, resample=Image.BICUBIC, center=(fx, fy))
            img.alpha_composite(tile, (int(sx - fx), int(sy - fy)))
            return
        if s < 0.14:                                    # far away: the kit draws at a size it can hold, then it is shrunk
            s2 = 0.3; tile = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
            V_.person(tile, CAM2, 540, 1000 - 928 * s2, s2, sp, t, 0.0, j)
            if hat: santa_hat(tile, 540, 1000 - 928 * s2, s2, 6 * math.sin(t * 9))
            tile = tile.crop((140, 480, 940, 1020))
            k = s / s2; w, hh = max(1, int(tile.width * k)), max(1, int(tile.height * k))
            small = tile.resize((w, hh), Image.LANCZOS)
            img.alpha_composite(small, (int(sx - w / 2), int(sy - hh * 520 / 540)))
            return
        try:
            V_.person(img, CAM2, sx, sy - 928 * s, s, sp, t, 0.0, j, head_yaw=turn)
        except Exception as e:
            V_.person(img, CAM2, sx, sy - 928 * s, s, sp, t, 0.0, V.standing(sp))
        if hat: santa_hat(img, sx, sy - 928 * s, s, 6 * math.sin(t * 9))
    return (pz, "custom", draw)

def hook(t, C, B):
    items = []
    for idx, (name, x, z, mir) in enumerate(DANCERS):
        watch = WATCH.get(name, 0) * 28 * AS.ease(min(1, max(0, (t - 7.3) / .5))) * (1 - AS.ease(min(1, max(0, (t - 9.4) / .6))))
        face = dict(AS.feeling('proud', SMILE[name]), blink=1.0 if ((t + idx * .7) % 3.4) < .12 else 0.0,
                    head_turn=8 * math.sin(t * 1.1 + idx) + watch)
        it = person_item(name, x, z, dancer_pose(CAST[name], name, t, mir, idx % 3), 'v:etc', C, B, t, extra=face)
        if it: items.append(it)
    h = huang_state(t)
    if h:
        x, z, j, m, ex = h
        it = person_item('huang', x, z, j, m, C, B, t, hat=True, extra=ex)
        if it: items.append(it)
    return items

# ---------------------------------------------------------------- sing-along
LINES = [
    [("It's", 6.65), ("the", 7.0), ("most", 7.2), ("Huang-derful", 7.95), ("time", 8.8), ("of", 9.9), ("the", 10.5), ("year", 10.7)],
    [("With", 13.6), ("congressional", 14.3), ("hearings,", 15.2), ("the", 16.4), ("employees", 16.5), ("cheering", 17.4), ("you", 18.0), ("will", 18.5), ("be", 18.8), ("revered!", 19.1)],
    [("It's", 20.7), ("the", 21.2), ("most", 21.4), ("Huang-derful", 22.0), ("time", 22.9), ("of", 23.6), ("the", 24.5), ("year", 24.8)]]
SHOW = [(6.5, END + 1), (12.8, 20.65), (20.6, 27.0)]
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
