# posesheet.py OUT.jpg who:pose:view[:cy:tall] ... : anyone in any named pose. pose: stand, sit, or an arms name (folded, hips, thinking, chin..), +sit to sit; held=mug etc: 'hold+mug', 'read+paper', 'sit+desk'. CW, CH, N as zoom.py
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_poses as PO
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
E_=os.environ.get
def frame(who,ps):
    p=ps.split('+'); f=PO.sit(who) if 'sit' in p else PO.stand(who)
    held=[q for q in p if q in FL.HELD]; arm=[q for q in p if q in PO.BOTH or q in PO.STATES]
    if arm: f['arms']=arm[0] if arm[0] in PO.BOTH else {**(f.get('arms') or {}),'R':arm[0]}
    if held: f['held']={'R':dict(kind=held[0])}
    return f
def one(a):
    q=(a.split(':')+['']*5)[:5]; who,ps,v=q[0],q[1],q[2] or 'front'
    f=PO.turn(frame(who,ps),v); g=FL.track(who,[f],view=v)[0]; cy=float(q[3] or .95); tall=float(q[4] or 2.05); W,HH=int(E_('CW',380)),int(E_('CH',640))
    s=FL.Sheet((W,HH),(g['J']['P'][0]+(.12*g['face'] if g['side'] and 'sit' in ps else 0),cy),HH/tall,bg=(222,214,200)); FL.shadow(s,g)
    if 'sit' in ps.split('+'): FL.chair(s,**FL.seat_of(g))
    return np.array(B.paper(Image.fromarray(FL.person(s,g).done())))
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,sys.argv[2:]))
    n=int(E_('N',min(6,len(r)))); r+=[np.full_like(r[0],200)]*(-len(r)%n)
    Image.fromarray(np.vstack([np.hstack(r[k:k+n]) for k in range(0,len(r),n)])).save(sys.argv[1],quality=92)
