# doomcrop.py : Doom drawn in 960 framings, most of them cutting him off or missing him: none may crash (he did in a close shot, 23 Dec)
import sys; sys.path.insert(0,''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../../../source')
import blocks_body as B, blocks_flat as FL, blocks_dd_d as D, numpy as np
from concurrent.futures import ProcessPoolExecutor
def t(a):
    v,k,x,y,z=a; f=D.pose(k) if k!='sat' else D.seated(); f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R']); g=FL.track('dd_doom',[f])[0]
    try: FL.person(FL.Sheet((160,220),(x,y),220/z,ss=2),g); return None
    except Exception as e: return a,repr(e)
if __name__=='__main__':
    A=[(v,k,x,y,z) for v in FL.VIEWS for k in ('rest','up','grand','wave_in','jab','sat') for x in (-1.2,-.4,0,.4) for y in (.2,1.,2.,2.6,4) for z in (.5,2.)]
    with ProcessPoolExecutor(4) as ex: r=[q for q in ex.map(t,A,chunksize=20) if q]
    print(len(A),'framings,',len(r),'crashes',r[:4])
