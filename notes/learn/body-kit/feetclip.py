# feetclip.py OUT.mp4|OUT.jpg [WHO] : the ankle, before (as Sam saw it, 23 Dec) on the left and now on the right; front, side, back a row; stands, then walks
import sys, os, subprocess; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import feet as T, numpy as np, blocks_body as B
from sevenclip import ft
from PIL import Image, ImageDraw
from concurrent.futures import ProcessPoolExecutor
W,HH,TALL=540,540,.62; ROW=[('Front','front'),('Side','right'),('Back','back')]; STAND=18
def cell(a):
    who,vw,name,old,i=a
    if i<STAND: FL,G=T.got(who,vw,None,old); g=G[0]; x=(g['anL'][0]+g['anR'][0])/2
    else:
        FL,G=T.got(who,'walk_front',vw,old); g=G[i-STAND]; X=np.array([(q['anL'][0]+q['anR'][0])/2 for q in G]); X=np.convolve(np.pad(X,12,'edge'),np.ones(25)/25,'valid'); x=X[i-STAND]
    s=FL.Sheet((W,HH),(x+(.05*g['face'] if g['side'] else 0),TALL*.42),HH/TALL,bg=(222,214,200)); FL.shadow(s,g); FL._lining(s,g)
    FL._legs(s,g,('LR' if g['near']=='R' else 'RL') if g['side'] else ('LR' if g['J']['anL'][2]<g['J']['anR'][2] else 'RL'))
    im=B.paper(Image.fromarray(s.done())); ImageDraw.Draw(im).text((16,12),('Before' if old else 'Now')+'\n'+name.lower(),font=ft(24),fill=(60,54,50)); return np.array(im)
if __name__=='__main__':
    out=sys.argv[1]; who=(sys.argv[2:] or ['farage'])[0]; T.before(); n=len(T.got(who,'walk_front','front',False)[1])+STAND
    at=list(range(0,n,2)) if out.endswith('.mp4') else [0,STAND+22,STAND+30,STAND+48]
    J=[(who,v,nm,o,i) for i in at for nm,v in ROW for o in (True,False)]
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(cell,J,chunksize=6))
    fr=[np.vstack([np.hstack(r[a+q:a+q+2]) for q in (0,2,4)]) for a in range(0,len(r),6)]
    if out.endswith('.jpg'): Image.fromarray(np.hstack(fr)).save(out,quality=92)
    else:
        q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W*2}x{HH*3}','-r','12','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
        for f in fr*2: q.stdin.write(f.tobytes())
        q.stdin.close(); q.wait()
    print(out,len(fr))
