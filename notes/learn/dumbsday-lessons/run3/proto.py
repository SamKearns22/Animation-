import sys,os; sys.path.insert(0,'/home/user/Animation-/source'); os.chdir('/home/user/Animation-')
import numpy as np, math, time
from PIL import Image, ImageDraw, ImageFilter
import dumbsday as d, touching as TC, cloth as CL
V,B=d.V,d.B
LAST=[None]
mode,t=sys.argv[1],float(sys.argv[2]); t0=time.time()
if mode=='new':
    st0=d.state
    def state(who,t,*a,**k):
        sp=st0(who,t,*a,**k)
        if who!='doom':
            sp['lid4']=min(sp.get('lid4',0.12),0.12); sp['squint']=min(sp.get('squint',0) or 0,0.12)
            kh=dict(sp.get('kit_house') or {}); kh['eye_scale']=max(1.35,float(kh.get('eye_scale',1) or 1)); sp['kit_house']=kh
        return sp
    d.state=state
    def shaded(orig, vperson):
        busy=[0]
        def f(img,cam,X,Y,s,sp,tt,yaw,j,*a,**k):
            if busy[0]: return orig(img,cam,X,Y,s,sp,tt,yaw,j,*a,**k)
            busy[0]=1
            try:
                pts=orig(img.copy(),cam,X,Y,s,sp,tt,yaw,j,*a,**k)
                lay=Image.new('RGBA',img.size,(0,0,0,0)); g=ImageDraw.Draw(lay); q=s*B.SS
                pl=TC.Placed(X,Y+928*s,s,yaw,bob=j.get('bob',0.0),pts=pts,name='x')
                F=[np.array(pl.screen(*pts['foot'+c][:2]))*B.SS for c in 'LR']
                m=(F[0]+F[1])/2; w=abs(F[0][0]-F[1][0])/2+95*q
                g.ellipse([m[0]-w,m[1]-34*q,m[0]+w,m[1]+58*q],fill=(18,14,10,85))
                lay=lay.filter(ImageFilter.GaussianBlur(9*q))
                g=ImageDraw.Draw(lay)
                for p in F: g.ellipse([p[0]-62*q,p[1]-16*q,p[0]+62*q,p[1]+30*q],fill=(18,14,10,150))
                img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3*q))); LAST[0]=img.copy()
                return orig(img,cam,X,Y,s,sp,tt,yaw,j,*a,**k)
            finally: busy[0]=0
        return f
    V.person=shaded(V.person,1); CL.person=shaded(CL.person,0)
    L0=d.lightning
    T0=d.nc_tail
    d.nc_tail=lambda img,before,*a:T0(img,LAST[0],*a)
    def lightning(img,at,s,tt):
        rgb=np.asarray(img).astype(np.float32); H,W=rgb.shape[:2]; hx,hy=at[0]*B.SS,at[1]*B.SS; q=s*B.SS
        lit=img.copy(); 
        import inspect
        yy,xx=np.mgrid[0:H,0:W]; r=np.hypot(xx-hx,yy-hy)/(330*q)
        lv=min(1.0,d_level(tt)+0.25); g=np.clip(1-r,0,1)**1.6*0.62*lv
        col=np.array([120,185,255],np.float32)
        out=rgb[...,:3]; out=255-(255-out)*(1-g[...,None]*col/255)
        rgb[...,:3]=out; img.paste(Image.fromarray(rgb.astype(np.uint8),'RGBA'))
        e0=ImageDraw.ImageDraw.ellipse
        ImageDraw.ImageDraw.ellipse=lambda *a,**k:None      # the flat grey disc left out: the soft light above replaces it
        try: L0(img,at,s,tt)
        finally: ImageDraw.ImageDraw.ellipse=e0
    names=[n for n in dir(d) if 'level' in n and n!='ring_level']; print(names)
    d_level=getattr(d,names[0]) if names else (lambda t:.6)
    d.lightning=lightning
im=d.overlay(d.picture(t),t) if False else d.picture(t)
import house_look
print([n for n in dir(house_look) if not n.startswith('_')][:40])
im.convert('RGB').save(f'/tmp/claude-0/look/p_{mode}_{t}.png'); print(im.size,round(time.time()-t0),'s')
