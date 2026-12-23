# doomview.py OUT.jpg [stand|close|POSE ...] : Doom floating, front, side, back (stand), his head and chest close up (close), or poses by name; VIEWS=front,right,back
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source']
import numpy as np, blocks_body as B, blocks_flat as FL, blocks_dd_d as D
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def one(a):
    kind,v=a; hd=0
    if '@' in v: v,hd=v.split('@'); hd=float(hd)
    W,HH,tall,cy=(620,860,2.5,1.95 if kind!="sat" else 1.0) if kind!='close' else (900,900,.95,2.42)
    f=D.pose(kind,1.) if kind not in('stand','close','sat') else D.floating(0.)
    if kind=='sat': f=D.seated(0.)
    f['R'][B.B['head']]=B.Ry(hd)@f['R'][B.B['head']]
    f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R']); g=FL.track('dd_doom',[f])[0]
    s=FL.Sheet((W+80,HH+80),(0,cy),HH/tall,bg=(222,214,200)); return np.array(B.paper(Image.fromarray(FL.person(s,g).done())))[40:-40,40:-40]
if __name__=='__main__':
    V=os.environ.get('VIEWS','front,right,back').split(',')
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,[(k,v) for k in (sys.argv[2:] or ['stand']) for v in V]))
    n=int(os.environ.get('N',len(V))); r+=[np.full_like(r[0],200)]*(-len(r)%n)
    Image.fromarray(np.vstack([np.hstack(r[k:k+n]) for k in range(0,len(r),n)])).save(sys.argv[1],quality=92)
