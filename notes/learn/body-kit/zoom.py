# zoom.py OUT.jpg who:view|move:picture[:view:cy:tall] ... : anyone, any view or move, as close as you like (cy the middle, tall the height shown, metres). CW, CH, N: cell size, how many across
import sys; import os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import numpy as np, blocks_body as B, blocks_flat as FL, flat as X, blocks_reel as RL
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
import flatclip as C, flatsheet as SH
def one(a):
    q=(a.split(':')+['']*6); who,mv=q[0],q[1]
    if mv in FL.VIEWS:
        f=B.frame(); f['root']=f['root']-[0,X.ground(B.joints(who,f)),0]; f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[mv]),f['R']); F=[f]; i=0; vw=None; q=q[:2]+['','']+q[2:]
        G=FL.track(who,F)
    else:
        d,w,m,F,pr=RL.ready(mv,who) if mv!='turn' else (0,0,0,C.turn(who),0); i=int(q[2]); vw=q[3] or None; G=FL.track(who,F,view=vw)
    g=G[i]; cy=float(q[4] or .95)*1; tall=float(q[5] or 2.1); W,HH=int(__import__("os").environ.get("CW",600)),int(__import__("os").environ.get("CH",840))
    s=FL.Sheet((W,HH),(g['J']['P'][0]+(.2 if mv in('point','aside') else 0),cy),HH/tall,bg=(222,214,200)); FL.shadow(s,g)
    if mv=='sit': X.seat(s,who,F,vw)
    return np.array(B.paper(Image.fromarray(FL.person(s,g).done())))
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,sys.argv[2:]))
    n=int(__import__("os").environ.get("N",min(4 if len(r)!=6 else 3,len(r)))); r+= [np.full_like(r[0],200)]*(-len(r)%n)
    Image.fromarray(np.vstack([np.hstack(r[k:k+n]) for k in range(0,len(r),n)])).save(sys.argv[1],quality=92)
