import os, sys; sys.path.insert(0,'source')
import numpy as np, commons_set as CS, math
from PIL import Image
a=np.asarray(Image.open('references/commons/empty/end-164700.jpg').convert("RGB").resize((1920, 1080), Image.LANCZOS)).astype(float); R,G,B=a[...,0],a[...,1],a[...,2]
red=(R>1.45*G)&(R>1.25*B)&(R>70)
pts={-1:[],1:[]}; base={-1:[],1:[]}
for y in range(440,840,4):
    for s,(x0,x1) in {-1:(690,900),1:(1010,1240)}.items():
        xs=np.nonzero(red[y,x0:x1])[0]+x0
        if len(xs)<6: continue
        g=np.split(xs,np.nonzero(np.diff(xs)>3)[0]+1); xs=(g[-1] if s<0 else g[0]) if 0 else max(g,key=len)
        if not 6<=len(xs)<=60: continue
        pts[s].append((xs.mean(),y))
        o=int(xs.min()-6 if s<0 else xs.max()+6); car=a[y,o-6*(s<0)-0:o+6].mean(0) if s<0 else a[y,o:o+6].mean(0)
        run=0
        for x in range(o,o+s*170,s):
            run=run+1 if np.abs(a[y,x]-car).max()>34 else 0
            if run>=6: base[s].append((x-s*5,y)); break
L={k:np.polyfit([p[1] for p in v],[p[0] for p in v],1) for k,v in pts.items()}      # x = m y + c
def fit(P):
    P=np.array(P); m=np.polyfit(P[:,1],P[:,0],1)
    for _ in range(6):
        e=np.abs(np.polyval(m,P[:,1])-P[:,0]); k=e<=np.quantile(e,.6)+1; m=np.polyfit(P[k,1],P[k,0],1)
    return m,int(k.sum())
bW,nW=fit([p for p in base[-1] if 470<p[1]<640]); bE,nE=fit([p for p in base[1]])
vy=(L[1][1]-L[-1][1])/(L[-1][0]-L[1][0]); vx=np.polyval(L[-1],vy); print('vanishing point %.0f %.0f'%(vx,vy),'base points',nW,nE)
for y in (450,520,600):
    r=[np.polyval(L[s],y) for s in (-1,1)]; b=np.polyval(bW,y); print(y,'red gap %.0f'%(r[1]-r[0]),'half to W red %.0f, to W bench foot %.0f, E foot %.0f'%(vx-r[0]+0,vx-b,np.polyval(bE,y)-vx))
slope=lambda p,q:abs((p[0]-q[0])/(p[1]-q[1])); K=1920/1809
tr=(abs(L[-1][0])+abs(L[1][0]))/2; tb=np.median([(vx-x)/(y-vy) for x,y in base[-1] if 470<y<640]); print('slopes red %.3f foot %.3f ratio %.3f'%(tr,tb,tb/tr))
cb=math.cos(math.radians(40.95))
rails={0:[(645,372),(100,960)],1:[(520,352),(0,820)],4:[(505,178),(0,240)]}       # picked on the picture, west side: tops of the benches' backs
def t(k): return np.mean([(vx-x*K)/(y*K-vy) for x,y in rails[k]]),[round((vx-x*K)/(y*K-vy),2) for x,y in rails[k]]
for half in (2.35,1.98):
    h=half*cb/tb; o=['benches %.2f m apart: red lines %.2f apart, camera %.2f m up'%(2*half,2*half*tr/tb,h)]
    for k in rails:
        X=half+.62+k*(6.95-half)/5; o.append('back of row %d: %.2f m high'%(k+1,h-X*cb/t(k)[0]))
    print('; '.join(o))
print({k:t(k)[1] for k in rails})
# Table foot and top against the boxes on empty-2 (588 wide): picked: top 968-1283, foot 990-1262, boxes 986-1052, 1203-1268 (of 745 wide)
print('photo: table top / box %.2f, foot / top %.3f'%(315/65.5,272/315))
