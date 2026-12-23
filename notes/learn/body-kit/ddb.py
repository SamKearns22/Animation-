# ddb.py OUT.jpg who:view|move:picture[:view:cy:tall] ... : zoom.py with Dumbsday's group B in the cast. ddb.py arms OUT.jpg WHO: flatarms' ten poses. ddb.py face OUT.jpg NAME yaw,yaw..: the bare traced head. ddb.py pose OUT.jpg WHO:POSE[:view] ..: V2's own poses (POSES)
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import blocks_dd_b, runpy
a=sys.argv[1:]
if a[0]=='arms': sys.argv=['flatarms.py']+a[1:]; runpy.run_path(H+'/flatarms.py',run_name='__main__')
elif a[0]=='face':
    import blocks_face as BF, numpy as np; from PIL import Image
    F=BF.Face(BF.load(a[2])); I=[Image.fromarray(F.render(float(y),scale=1.5,bg=(222,214,200))[...,:3]) for y in a[3].split(',')]
    o=Image.new('RGB',(sum(i.width for i in I),I[0].height)); x=0
    for i in I: o.paste(i,(x,0)); x+=i.width
    o.save(a[1],quality=92)
elif a[0]=='pose':
    import blocks_body as B, blocks_flat as FL, flat as X, numpy as np; from PIL import Image; from concurrent.futures import ProcessPoolExecutor
    POSES=dict(up=((.30,.86,.06),(-.30,.86,.06)), up_wide=((.52,.70,.04),(-.52,.70,.04)), waist=((.16,.16,.30),(-.16,.20,.30)), heart=(None,(.02,.34,.17)), visor=(None,(-.13,.72,.06)), palms=((.40,.22,.22),(-.40,.22,.22)))
    def one(q):
        who,ps,v=(q+':front').split(':')[:3]; f=B.frame(); f['root']=f['root']-[0,X.ground(B.joints(who,f)),0]; k=B.CAST[who]['size']; y0=f['root'][1]
        for sd,p in zip('LR',POSES[ps]):
            if p: B.put(f,who,sd,np.array([p[0]*k,y0+p[1]*k*1.12,p[2]*k]))
        f['root']=B.Ry(FL.VIEWS[v])@f['root']; f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R']); g=FL.track(who,[f])[0]
        z=float(os.environ.get('TALL',1.65)); s=FL.Sheet((620,760),(float(os.environ.get('CX',0)),(1.35 if z>1 else 1.42)*k),760/z,bg=(222,214,200)); FL.shadow(s,g); return np.array(B.paper(Image.fromarray(FL.person(s,g).done())))
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,a[2:]))
    n=5; r+=[np.full_like(r[0],200)]*(-len(r)%n); Image.fromarray(np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)])).save(a[1],quality=92)
else: sys.argv=['zoom.py']+a; runpy.run_path(H+'/zoom.py',run_name='__main__')
