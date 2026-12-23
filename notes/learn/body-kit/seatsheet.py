# seatsheet.py OUT.jpg who:kind:view[:arms[:cx:cy:tall]] ... : people at a chair, bench, desk or in a car. CW, CH, N as zoom.py
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_seats as SE
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
E_=os.environ.get
def one(a):
    q=(a.split(':')+['']*7)[:7]; who,kind,v,arms=q[:4]; big=kind=='car'
    sc=SE.at_seat(who,kind,v,arms=arms or None); cx=float(q[4] or (0 if big and v!='front' else .37 if big else .15 if v=='right' else 0)); cy=float(q[5] or .75); tall=float(q[6] or (1.7 if big else 1.6)); W,HH=int(E_('CW',420)),int(E_('CH',420))
    s=FL.Sheet((W,HH),(cx+sc['f']['root'][0],cy),HH/tall,bg=(222,214,200)); SE.draw(s,sc)
    return np.array(B.paper(Image.fromarray(s.done())))
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,sys.argv[2:]))
    n=int(E_('N',min(4,len(r)))); r+=[np.full_like(r[0],200)]*(-len(r)%n)
    Image.fromarray(np.vstack([np.hstack(r[k:k+n]) for k in range(0,len(r),n)])).save(sys.argv[1],quality=92)
