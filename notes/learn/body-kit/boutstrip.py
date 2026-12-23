# boutstrip.py OUT.jpg NAME:A:B[:t0-t1[:n[:cols]]] ... : pictures of a fight (blocks_bouts) in reading order. CW, CH, TALL
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_bouts as BO, blocks_folk as FO
from PIL import Image, ImageDraw
from concurrent.futures import ProcessPoolExecutor
E_=os.environ.get
def who(n):
    if n[0]=='f' and n[1:].isdigit(): B.CAST[n]=FO.someone(int(n[1:]))        # f12: the 12th invented person
    if n[0]=='x': import fightclip; fightclip.folk()        # x101 ..: the clip's own people
    return n
def one(a):
    nm,p,i=a; d=BO.bout(nm,who(p[0]),who(p[1])) if a[:2] not in C else C[a[:2]]; C[a[:2]]=d; W,HH,tall=int(E_('CW',330)),int(E_('CH',300)),float(E_('TALL',2.05))
    x=np.mean([g[min(i,d['n']-1)]['J']['P'][0] for g in d['G']]); s=FL.Sheet((W,HH),(x,tall/2-.10),HH/tall,bg=(222,214,200)); BO.draw(s,d,i); im=Image.fromarray(s.done()); ImageDraw.Draw(im).text((6,4),f'{i/24:.2f}'+(' HIT' if i in d['blows'] else ''),fill=(60,54,50)); return np.array(im)
C={}
if __name__=='__main__':
    J=[];cols=6
    for a in sys.argv[2:]:
        q=(a.split(':')+['']*6)[:6]; d=BO.bout(q[0],who(q[1]),who(q[2])); C[(q[0],(q[1],q[2]))]=d; T=[float(x) for x in q[3].split('-')] if q[3] else [0,(d['n']-1)/24]; n=int(q[4] or 18); cols=int(q[5] or 6)
        J+=[(q[0],(q[1],q[2]),int(i)) for i in np.linspace(T[0]*24,min(d['n']-1,T[1]*24),n).round()]
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,J,chunksize=3))
    r+=[np.full_like(r[0],200)]*(-len(r)%cols); Image.fromarray(np.vstack([np.hstack(r[k:k+cols]) for k in range(0,len(r),cols)])).save(sys.argv[1],quality=88)
