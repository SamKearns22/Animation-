"""Staged clipping with the new flat people. 0-1 s: wrong order (the further person painted over the nearer).
1-2 s: A's fist and forearm run deep into B's chest. 2-3 s: a table painted through A's middle (A stands in it).
3-4 s: clean control, far apart."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'source'))
import body as B, cover, blocks_people as P
from PIL import ImageDraw
FPS=12; DUR=4.0; BLACK_AT=4.0
SHOTS=[('order',0,1),('arm',1,2),('table',2,3),('clean',3,4)]
CASTN=P.cast('satire-template'); WHO=list(CASTN)[:2]
m=.0021
_A={}
def actor(w,seed):
    if w not in _A: _A[w]=P.Actor(w,seed=seed)
    return _A[w]
def picture(t):
    img=B.canvas(); ImageDraw.Draw(img).rectangle((0,0)+img.size,fill=(226,214,190))
    cam=B.Cam() if not hasattr(B,'cam0') else B.cam0()
    a,b=WHO; s=[x[0] for x in SHOTS if x[1]<=t<x[2]][0]
    fa,fb=actor(a,1),actor(b,2)
    def put(w,f,x,d):
        with cover.person(img,w,d): P.draw(img,cam,w,f,x,1500,m)
    if s=='order': put(b,fb.at(t),600,3.0); put(a,fa.at(t),480,4.2)
    elif s=='arm':
        put(b,fb.at(t),640,3.5); put(a,fa.at(t,reach={'L':(.36,1.25,.05,1.),'R':(.36,1.15,.05,1.)}),420,3.5)
    elif s=='table':
        put(a,fa.at(t),540,3.5)
        with cover.thing(img,'table',3.3,3.7): ImageDraw.Draw(img).rectangle([v*B.SS for v in (300,1130,800,1180)],fill=(120,80,50))
    else: put(a,fa.at(t),260,3.5); put(b,fb.at(t),840,3.5)
    return img
