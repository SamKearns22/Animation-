# fightclip.py OUT.mp4 | OUT.jpg [pictures a shot] [shot,shot] : stage 6, third part, for Sam: fights, dances, crowds, numbered from 39, 12 drawings a second; prints PROGRESS. Pictures of a shot are kept in /tmp/bk/clip
import sys, os, subprocess; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, multiprocessing, blocks_flat as FL, blocks_body as B, blocks_folk as FO, blocks_bouts as BO, blocks_dance as DA, blocks_crowd as CR
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
ft=ImageFont.truetype(H+'/../../../source/fonts/DejaVuSans-Bold.ttf',30); BAR=60; BG=(222,214,200); GR=(208,199,184); Z=(1080,780)
P=lambda n,sex,build,wear,**k: B.CAST.__setitem__(n,FO.someone(int(n[1:]),sex,build=build,wear=wear,**k)) or n
def folk():
    P('x101','m','stocky','jumper'); P('x103','m','athletic','tee'); P('x104','m','jacked','tee'); P('x105','m','average','tee'); P('x106','w','full','dress'); P('x107','m','older','suit'); P('x108','w','slim','skirt'); P('x109','m','heavy','jumper'); P('x110','w','athletic','tee')
    P('x111','w','hourglass','dress'); P('x112','m','slim','suit'); P('x113','w','pear','skirt'); P('x114','m','stocky','tee'); P('x115','w','straight','jumper'); P('x116','m','older','jumper')
S=[('A fist fight','bout',('brawl','x101','x103')),('A shove, and one back: school robes','bout',('shoving','harry','ron')),('A block and a kick: a cape','bout',('kicks','thor','x104')),
   ('Dancing: side to side, disco, dad dancing','dance',(('step','x105'),('disco','x106'),('dad','x107'))),('Dancing: hips, a twirl, jumping','dance',(('hips','x109'),('twirl','x108'),('pogo','x110'))),
   ('A slow dance','pair',('x112','x111')),('A conga','conga',('x115','x114','x113','x116','x110')),
   ('A crowd cheering','crowd',lambda:CR.crowd(28,dict(cheer=.68,clap=.2,phone=.12),4,size=Z,tall=2.75,foot=.95,rows=4)),('A crowd seen from behind','crowd',lambda:CR.crowd(24,dict(watch=.8,phone=.2),6,view='back',size=Z,foot=1.12,tall=2.5)),
   ('An angry crowd','crowd',lambda:CR.crowd(26,dict(jeer=.6,chant=.4),8,size=Z,tall=2.7,foot=.95)),('A street','crowd',lambda:CR.street(11,3,size=Z,tall=2.8,foot=.94,seconds=5)),('Rows of benches','crowd',lambda:CR.seats(21,None,9,size=Z,tall=2.9,rows=4,step=.42,foot=.99))]
def floor(s,y=0.): s.im[int(round(s.pt((0,y))[1])):]=GR
C={}
def scene(n):
    if n in C: return C[n]
    folk(); _,k,a=S[n]
    if k=='bout':
        d=BO.bout(*a); T=np.array([[min(q[0] for q in (g[i]['J']['P'],g[i]['heelL'],g[i]['heelR'])) for i in range(d['n'])] for g in d['G']]); U=np.array([[max(q[0] for q in (g[i]['J']['P'],g[i]['heelL'],g[i]['heelR'])) for i in range(d['n'])] for g in d['G']]); x=(T.min()+U.max())/2; wide=max(3.05,U.max()-T.min()+.9); f=lambda s,i:BO.draw(s,d,i); C[n]=(d['n'],x,wide,f)
    elif k=='dance':
        G=[DA.track(m,w,beats=8,bpm=120,x=(j-1)*1.22) for j,(m,w) in enumerate(a)]
        def f(s,i):
            for g in G: FL.shadow(s,g[i%len(g)]); FL.person(s,dict(g[i%len(g)]))
        C[n]=(len(G[0]),0,3.65,f)
    elif k=='pair': d=DA.pair(*a,seconds=4.3); C[n]=(d['n'],0,2.75,lambda s,i:DA.couple(s,d,i))
    elif k=='conga':
        d=DA.conga(a,seconds=5); m=[np.mean([g[i]['J']['P'][0] for g in d['G']]) for i in range(d['n'])]; C[n]=(d['n'],np.mean(m)+.15,5.2,lambda s,i:DA.line(s,d,i))
    return C[n]
def pic(a):
    n,i=a; N,x,wide,f=scene(n); k=Z[0]/wide; tl=Z[1]/k; s=FL.Sheet(Z,(x,tl/2-max(.12,(tl-2.15)*.30)),k,bg=BG); floor(s); f(s,min(i,N-1)); return finish(n,s.done())
def finish(n,im):
    o=np.full((BAR+Z[1],1080,3),250,np.uint8); o[BAR:]=np.array(B.paper(Image.fromarray(im))); o=Image.fromarray(o); ImageDraw.Draw(o).text((18,12),f'{n+39}  {S[n][0]}',font=ft,fill=(60,54,50)); return np.array(o)
def fin(a): return finish(*a)
def shot(n,want,ex):
    if S[n][1]=='crowd':
        c=S[n][2](); c['floor']=(0,GR) if S[n][0]=='Rows of benches' else (int(Z[1]*.50),GR); sec=5 if S[n][0]=='A street' else 4
        r=CR.pictures(c,sec,at=None if not want else list(np.linspace(0,sec-.1,want)),bg=BG); return list(ex.map(fin,[(n,q) for q in r],chunksize=4))
    N=ex.submit(length,n).result(); I=list(range(0,N,2))+([N-1]*6 if S[n][1]=='bout' else []); I=I if not want else [I[j] for j in np.linspace(0,len(I)-1,want).round().astype(int)]
    return list(ex.map(pic,[(n,i) for i in I],chunksize=3))
def length(n): return scene(n)[0]
if __name__=='__main__':
    out=sys.argv[1]; still=out.endswith('.jpg'); want=int(sys.argv[2]) if len(sys.argv)>2 else (5 if still else 0); pick=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(S)); D='/tmp/bk/clip'; os.makedirs(D,exist_ok=True)
    ctx=multiprocessing.get_context('forkserver'); rows=[]
    with ProcessPoolExecutor(4,mp_context=ctx) as ex:
        for c,n in enumerate(pick):
            r=shot(n,want,ex)
            if still: rows.append(np.hstack([np.array(Image.fromarray(x).resize((380,296),Image.LANCZOS)) for x in r]))
            else:
                q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'1080x{BAR+Z[1]}','-r','12','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',f'{D}/{n:02d}.mp4'],stdin=subprocess.PIPE); [q.stdin.write(x.tobytes()) for x in r]; q.stdin.close(); q.wait()
            print('PROGRESS %d%% shot %d'%(100*(c+1)//len(pick),n+39),flush=True)
    if still: Image.fromarray(np.vstack(rows)).save(out,quality=90)
    else:
        open(D+'/l.txt','w').write(''.join(f"file '{D}/{n:02d}.mp4'\n" for n in range(len(S)) if os.path.exists(f'{D}/{n:02d}.mp4'))); subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',D+'/l.txt','-c','copy','-movflags','+faststart',out],check=True)
