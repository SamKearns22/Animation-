# seven.py OUT.jpg [solid|flat] [WHO,...] [front,right,back,left] : people standing, each view beside the next. seven.py meas : every person against the figure guide
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../../../source']
import cv2, numpy as np, blocks_body as B, blocks_flat as FL, flat as X
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
ALL=list(B.SEVEN)
def meas(n):
    m=FL.proportions(n); return f"{n:12s} height {m['height']:.2f} m = {m['heads']:.1f} heads; trunk {m['trunk']:.0%}, legs {m['legs']:.0%}, shoulders {m['shoulders']:.2f} heads  {m['faults'] or 'fine'}"
def one(a):
    who,v,solid=a
    if not solid: return X.stand((who,v,0))
    f=B.frame(); f['root']=f['root']-[0,X.ground(B.joints(who,f)),0]; f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R']); J=B.joints(who,f); B.Loose(who).step(J,0)
    return np.array(B.small(B.draw(B.Cam.round((0,.92,0),0,2.05,X.SZ,ss=2),[J],bg=(203,208,199)),2))
if __name__=='__main__':
    if sys.argv[1]=='meas':
        for n in ALL+list(B.BARE): print(meas(n))
        print('finished films (the figure guide): 5.9 heads; trunk 39%, legs 44%, shoulders 1.64 heads'); sys.exit()
    so=sys.argv[2:3]==['solid']; ws=sys.argv[3].split(',') if len(sys.argv)>3 else ALL; vs=sys.argv[4].split(',') if len(sys.argv)>4 else ['front','right','back']
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,[(w,v,so) for w in ws for v in vs]))
    n=len(vs)*max(1,min(len(ws),3 if len(vs)<4 else 2)); r=r+[np.full_like(r[0],203)]*(-len(r)%n)
    o=np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]); Image.fromarray(o).save(sys.argv[1],quality=92); print(o.shape)
