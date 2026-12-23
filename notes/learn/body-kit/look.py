# look.py OUT whos yaws tall aty [headyaw] [pitch] : people from the chest up or whole, any side, enlarged
import sys; sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','source'))
import numpy as np, blocks_body as B, blocks_face as F, colorsys
import cv2; cv2.setNumThreads(1)
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def one(a):
    who,yaw,tall,aty,size,hy,pit,roll,fr=a
    s=dict(B.CAST[who]); s['skin']=F.load(s['face'])['col']['skin']; B.CAST[who]=s
    f=B.frame()
    if fr: f=fr(who,f) if callable(fr) else f
    if hy or pit or roll:
        H=B.Ry(hy)@B.Rx(pit)@B.Rz(roll); f['R'][B.B['head']]=H; f['R'][B.B['neck']]=B.Ry(hy*.5)@B.Rx(pit*.45)@B.Rz(roll*.5)
    J=B.joints(who,f); dy=min(J['ball'+q][1] for q in 'LR'); f['root']=J['P']-[0,dy,0]; J=B.joints(who,f)
    B.Loose(who).step(J,0)
    at=J['at'](.505)[1]+aty if tall<1.2 else aty
    cam=B.Cam.round((0,at,0),yaw,tall,size,up=.04)
    return np.array(B.small(B.draw(cam,[J],bg=(203,208,199)),2))
def sheet(out,whos,yaws,tall=.75,aty=.12,size=(420,520),heads=None,fr=None):
    heads=heads or [(0,0,0)]*len(yaws)
    jobs=[(w,y,tall,aty,size,*h,fr) for w in whos for y,h in zip(yaws,heads)]
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,jobs))
    n=len(yaws); im=np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]); Image.fromarray(im).save(out,quality=92); print(im.shape)
if __name__=='__main__':
    a=sys.argv; sheet(a[1],a[2].split(','),[int(v) for v in a[3].split(',')],*[float(v) for v in a[4:6]],size=tuple(int(v) for v in a[6].split('x')) if len(a)>6 else (420,520))
