"""A still of a prison-gate view (chat 13b; shots 7-11):
    python3 notes/patriots5-sets/gate_still.py gate_front OUT.jpg [LOOK]   the two officers, their pupils at LOOK
                                                                         (-1 screen left .. 1 screen right)
    python3 notes/patriots5-sets/gate_still.py gate_road OUT.jpg [T]       the walking boat with its crew at T s
The officers stand at plan depth 6.4 (gate_front's lens at 4.6: 1.8 m off), the officer at plan x -0.45 (the one on the
left, who speaks), guard2 at 0.45. The boat's path is plan depth 1.5 (gate_road's lens at 6.8, turned round: 5.3 m)."""
import sys
sys.path.insert(0, 'source')
from PIL import Image
import people as PK, places as PL
import patriots5_cast as PC
CAST = PK.install(PK.load('patriots5'))
PC.install()
B, V = PC.PP.B, PC.PP.V
D = PL.load('patriots5')
VIEW, OUT = sys.argv[1], sys.argv[2]
ARG = float(sys.argv[3]) if len(sys.argv) > 3 else None
L = PL.LevelCam.of(D, VIEW)
pcs = {p.it['kind']: p for p in PL.pieces(D, VIEW)}
OFFICERS = (('officer', -0.45), ('guard2', 0.45))      # (who, plan x); gate_front's camera x = plan x
OFF_D = 1.8                                          # m from gate_front's lens
BOAT_D = 5.3                                         # m from gate_road's lens


def officer(who, x, look=0.0):
    sp = dict(CAST[who], full=True, pose='custom', look=look)
    s = L.ppm(OFF_D) * sp['height'] * 0.84 / 928.0
    X, foot_y = L.p(x, OFF_D, 0.0)
    j = V.standing(sp)
    return lambda im: V.person(im, B.Cam(1.0, 540, 960), X, foot_y - 928.0 * s, s, sp, 0.0, 0.0, j)


def frame(t=0.0, look=0.0, boat=None):
    img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    B.SS = 1
    cam = B.Cam(1.0, 540, 960)
    actors = []
    if VIEW == 'gate_front':
        actors = [(OFF_D, officer(w, x, look)) for w, x in OFFICERS]
    PL.paint_with(img, D, VIEW, cam, t, actors, layers=('back', 'mid', 'front'))
    if boat is not None:
        B.SS = 2
        big = img.resize((2160, 3840), Image.LANCZOS)
        boat.draw(big, cam, t)
        B.SS = 1
        img = big.resize((1080, 1920), Image.LANCZOS)
    pcs['night'].draw(img, cam, t)
    return img


if __name__ == '__main__':
    if VIEW == 'gate_road':
        import walking_boat as WB
        ppm = L.ppm(BOAT_D)
        gy = L.p(0.0, BOAT_D, 0.0)[1]
        bt = WB.Boat(PC.boat_men(), ppm * V.M_PER_UNIT, gy, 200.0)
        im = frame(ARG or 1.5, boat=bt)
    else:
        im = frame(look=ARG or 0.0)
    im.convert('RGB').save(OUT, quality=90)
    print(OUT)
