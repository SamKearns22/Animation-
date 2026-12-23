# shapes.py OUT.jpg [m|w|kids|WHO,WHO..] [VIEWS front,right,back] [WEAR] [--outline] : the body shapes side by side, all to one scale, a row a view. WEAR: put them all in this garment (two_piece, robe, bomber, armour, plain_jumper ...)
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_flat as FL, blocks_shapes as SH, flat as X
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
CW,CH,TALL=int(os.environ.get('CW',300)),int(os.environ.get('CH',620)),float(os.environ.get('TALL',2.05))
DRESS=dict(two_piece=dict(shirt=(240,241,244),tie=(110,36,54)),robe=dict(robe=(30,28,33),top=(58,38,50)),bomber={k:v for k,v in B.CAST['patriot'].items() if k in('sleeve','top','legs')},armour={k:v for k,v in B.CAST['thor'].items() if k in('cape','metal','top','legs','shoe')})
def who_in(w,wear):
    if wear in ('bomber','armour'): assert not w.startswith(('boy','girl')), "The Patriot's jacket and Thor's armour are theirs: never on a child, not even as a test (Sam, 23 Dec)"
    if wear and wear!='-':
        s=dict(B.CAST[w],wear=wear,**({} if wear=='plain_tee' else dict(short=None,seam=FL.SEAM))); s={k:v for k,v in s.items() if v is not None}
        s.update(DRESS.get(wear,{}));
        if wear=='two_piece': s['legs']=s['top']=(44,52,78); 
        if wear=='two_piece' and s['sex']=='f': s.pop('tie',None)
        B.CAST[w+'+']=s; return w+'+'
    return w
def cell(a):
    w,v,wear,out=a; w=who_in(w,wear); f=B.frame(); f['root']=f['root']-[0,X.ground(B.joints(w,f)),0]; f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R']); g=FL.track(w,[f])[0]
    s=FL.Sheet((CW,CH),(g['J']['P'][0],TALL*.47),CH/TALL,bg=(222,214,200)); FL.shadow(s,g); FL.person(s,g); im=s.done()
    if out:
        b=FL.Sheet((CW,CH),(g['J']['P'][0],TALL*.47),CH/TALL,bg=(222,214,200)); FL.shadow(b,g); d=np.abs(im.astype(int)-b.done()).sum(2)>12; im=np.where(cv2.morphologyEx(d.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))[...,None]>0,40,235).astype(np.uint8); return np.repeat(im,3,2) if im.shape[2]==1 else im
    return np.array(B.paper(Image.fromarray(im)))
def names(q): return [n for n in SH.STAND_INS if n.startswith(('m_','w_') if q=='all' else 'm_' if q=='m' else 'w_' if q=='w' else ('boy','girl'))] if q in('m','w','kids','all') else q.split(',')
if __name__=='__main__':
    a=[q for q in sys.argv[2:] if q!='--outline']+['m','front,right,back','-'][len([q for q in sys.argv[2:] if q!='--outline']):]
    W_,V=names(a[0]),a[1].split(',')
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(cell,[(w,v,a[2],'--outline' in sys.argv) for v in V for w in W_]))
    n=len(W_); Image.fromarray(np.vstack([np.hstack(r[k:k+n]) for k in range(0,len(r),n)])).save(sys.argv[1],quality=92)
