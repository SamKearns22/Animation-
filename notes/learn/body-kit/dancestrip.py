# dancestrip.py OUT.jpg who:dance[:t0-t1] | A+B:pair | A+B+C:conga ... : a row of N pictures each. who f12: the 12th invented person. CW, CH, TALL, N
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_dance as DA
from PIL import Image, ImageDraw
from concurrent.futures import ProcessPoolExecutor
from boutstrip import who
E_=os.environ.get
def row(a):
    q=(a.split(':')+['']*3)[:3]; W,HH,tall,n=int(E_('CW',200)),int(E_('CH',300)),float(E_('TALL',2.25)),int(E_('N',10)); P=[who(p) for p in q[0].split('+')]; out=[]
    if q[1]=='pair': d=DA.pair(*P); fn=DA.couple; L=d['n']
    elif q[1]=='conga': d=DA.conga(P); fn=DA.line; L=d['n']
    else: G=DA.track(q[1],P[0],beats=8); L=len(G); fn=None
    T=[float(x) for x in q[2].split('-')] if q[2] else [0,(L-1)/24]
    for i in np.linspace(T[0]*24,min(L-1,T[1]*24),n).round().astype(int):
        x=0 if fn is None or q[1]=='pair' else np.mean([g[i]['J']['P'][0] for g in d['G']]); s=FL.Sheet((W,HH),(x,tall/2-.08),HH/tall,bg=(222,214,200))
        if fn: fn(s,d,i)
        else: FL.shadow(s,G[i]); FL.person(s,G[i])
        im=Image.fromarray(s.done()); ImageDraw.Draw(im).text((6,4),f'{i/24:.2f} {G[i]["view"] if not fn else ""}',fill=(60,54,50)); out.append(np.array(im))
    return np.hstack(out)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(row,sys.argv[2:]))
    m=max(x.shape[1] for x in r); Image.fromarray(np.vstack([np.pad(x,((0,3),(0,m-x.shape[1]),(0,0)),constant_values=250) for x in r])).save(sys.argv[1],quality=90)
