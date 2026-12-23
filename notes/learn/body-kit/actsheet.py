# actsheet.py OUT.jpg who:act:seconds[:view[:cx,cy,tall]] ... : single pictures of the acts (blocks_acts), large. CW, CH, N as zoom.py
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_acts as AC
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
E_=os.environ.get; BG=(222,214,200); GR=(208,199,184)
def floor(s): s.im[int(round(s.pt((0,0))[1])):]=GR
def put(s,d,g,i):
    if d.get('behind'): d['behind'](s,g,i)
    FL.shadow(s,g); FL.person(s,g)
    if d.get('front'): d['front'](s,g,i)
def one(a):
    q=(a.split(':')+['']*5)[:5]; d=AC.act(q[1],q[0],q[3] or 'right'); i=min(len(d['F'])-1,int(float(q[2] or 0)*24)); g=AC.drawn(q[0],d['F'],d['view'])[i]
    W,HH=int(E_('CW',420)),int(E_('CH',420)); cx,cy,tall=[float(v) for v in q[4].split(',')] if q[4] else (g['J']['P'][0]*.5+g['J']['at'](.4)[0]*.5,.88,2.05)
    s=FL.Sheet((W,HH),(cx,cy),HH/tall,bg=BG); floor(s); put(s,d,g,i); return np.array(B.paper(Image.fromarray(s.done())))
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,sys.argv[2:]))
    n=int(E_('N',4)); r+=[np.full_like(r[0],200)]*(-len(r)%n); Image.fromarray(np.vstack([np.hstack(r[k:k+n]) for k in range(0,len(r),n)])).save(sys.argv[1],quality=92)
