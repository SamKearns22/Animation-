# sheet7.py OUT.jpg : the stage 4 sheet. The seven whole in a pose, and each head from another side (the Patriot masked and bare).
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from poses import *
BG = (203, 208, 199)
def whole(a):
    who, yaw, wide = a; f, pr = pose(who); J = B.joints(who, f); B.Loose(who).step(J, 0)
    x = -.22 if who == 'thor' else 0; cam = B.Cam.round((x, .98, 0), yaw, 2.16, (540, 900), up=.06)
    return np.array(B.small(B.draw(cam, [J], bg=BG, props=pr), 2))
def head(a):
    who, yaw, masked = a
    if not masked: B.CAST[who] = dict(B.CAST[who], masked=False)
    f = B.frame(); J = B.joints(who, f); B.Loose(who).step(J, 0); y = J['at'](.505)[1] + .10 * J['k']
    cam = B.Cam.round((0, y, 0), yaw, .72 * J['k'] ** .5, (540, 540), up=.03); return np.array(B.small(B.draw(cam, [J], bg=BG), 2))
if __name__ == '__main__':
    W = B.SEVEN; bl = lambda h: np.full((h, 270, 3), BG, np.uint8)
    with ProcessPoolExecutor(4) as ex:
        a = ex.map(whole, [(w, 18, 0) for w in W]); b = ex.map(head, [(w, y, True) for w, y in zip(W, (55, 38, 78, 62, 40, 85, 88))] + [('patriot', 35, False)]); a, b = list(a), list(b)
    im = np.vstack([np.hstack(a[:4]), np.hstack([bl(900)] + a[4:] + [bl(900)]), np.hstack(b[:4]), np.hstack(b[4:])]); Image.fromarray(im).save(sys.argv[1], quality=93); print(im.shape)
