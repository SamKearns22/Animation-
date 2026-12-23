# movestrip.py OUT.jpg who:move[:view[:a-b[:n]]] ... : a row of n pictures of a move, flat, one row each. move: a name of blocks_reel.MOVES or blocks_acts.ACTS; a-b: seconds. TALL, CW, CH as zoom.py
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_reel as RL
from PIL import Image, ImageDraw
from concurrent.futures import ProcessPoolExecutor
try: import blocks_acts as AC
except ModuleNotFoundError: AC=None
E_=os.environ.get
def row(a):
    q=(a.split(':')+['']*5)[:5]; who,mv,v=q[0],q[1],q[2] or 'right'; n=int(q[4] or 8); W,HH,tall=int(E_('CW',230)),int(E_('CH',260)),float(E_('TALL',2.1))
    if AC and mv in AC.ACTS: d=AC.act(mv,who,v); F=d['F']; before,after=d.get('behind'),d.get('front')
    else: F=RL.ready(mv,who)[3]; before=after=None
    T=[float(x) for x in q[3].split('-')] if q[3] else [0,(len(F)-1)/24]; I=np.linspace(T[0]*24,min(len(F)-1,T[1]*24),n).round().astype(int); G=FL.track(who,F,view=v); out=[]
    for i in I:
        g=G[i]; c=np.mean([g['J']['P'][:2],g['J']['at'](.4)[:2]],0); s=FL.Sheet((W,HH),(c[0],max(tall*.45,g['J']['P'][1]+.05)),HH/tall,bg=(222,214,200))
        if before: before(s,g,i)
        else: FL.shadow(s,g)
        FL.person(s,g)
        if after: after(s,g,i)
        im=B.paper(Image.fromarray(s.done())); ImageDraw.Draw(im).text((6,4),f'{i/24:.2f}',fill=(60,54,50)); out.append(np.array(im))
    return np.hstack(out)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(row,sys.argv[2:]))
    m=max(x.shape[1] for x in r); r=[np.pad(x,((0,3),(0,m-x.shape[1]),(0,0)),constant_values=250) for x in r]; Image.fromarray(np.vstack(r)).save(sys.argv[1],quality=90)
