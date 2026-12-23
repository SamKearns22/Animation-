# stage6.py sheet DIR : the three numbered sheets for Sam (sitting, skirts and dresses, standing and gestures)
# stage6.py clip OUT.mp4 | clip OUT.jpg [frames a shot] : the same things moving (12 drawings a second); prints PROGRESS
import sys, os, subprocess, functools; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, copy, math, blocks_flat as FL, blocks_body as B, blocks_poses as PO, blocks_seats as SE, blocks_reel as RL
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
ft=lambda z: ImageFont.truetype(H+'/../../../source/fonts/DejaVuSans-Bold.ttf',z); BG=(222,214,200)
P=lambda im: B.paper(Image.fromarray(im))
def pose(who,ps,v,sit=False):
    p=ps.split('+'); f=PO.stand(who); arm=[q for q in p if q in PO.BOTH or q in PO.STATES]; held=[q for q in p if q in FL.HELD]
    if arm: f['arms']=arm[0] if arm[0] in PO.BOTH else {'R':arm[0]}
    if held: f['held']={'R':dict(kind=held[0])}
    return FL.track(who,[PO.turn(f,v)],view=v)[0]
# a cell: (label, width, [(who, what, view, x)], middle x, middle y, tall). what: a seat's kind, 'walk:PICTURE' or a pose
def cell(a):
    lab,W,folk,cx,cy,tall,HH=a; s=FL.Sheet((W,HH),(cx,cy),HH/tall,bg=BG); first=True
    for who,what,v,x in folk:
        if what in ('chair','bench','desk','car'):
            sc=SE.at_seat(who,what,v); G=FL.track(who,[sc['f']],view=v)[0]; shift(G,x)
            if what=='bench' and not first: FL.person(s,G)
            else: SE.draw(s,dict(sc,**({'x':(cx if v=='front' else x+.035)} if what=='bench' else {})),G)
        else:
            if what.startswith('walk'):
                F=RL.ready('walk_side' if v=='right' else 'walk_front',who)[3]; G=FL.track(who,F,view=v)[int(what.split(':')[1])]
            else: G=pose(who,what,v)
            shift(G,x-G['J']['P'][0]); FL.shadow(s,G); FL.person(s,G)
        first=False
    im=P(s.done()); o=Image.new('RGB',(W,HH+50),(250,248,244)); o.paste(im,(0,50)); ImageDraw.Draw(o).text((16,10),lab,font=ft(26),fill=(60,54,50)); return np.array(o)
def shift(G,x):
    if abs(x)<1e-9: return
    for k,q in list(G.items()):
        if isinstance(q,np.ndarray) and q.shape==(2,) and not k.startswith('lap'): G[k]=q+[x,0]
    G['sp']=G['sp']+[x,0]; J=G['J']
    for k,q in list(J.items()):
        if isinstance(q,np.ndarray) and q.shape==(3,): J[k]=q+[x,0,0]
    J['sp']=J['sp']+[x,0,0]; J['F']=dict(J['F'],root=np.asarray(J['F']['root'],float)+[x,0,0])
    at=J['at']; J['at']=B._At(at.P+[x,0,0],at.c)
S1=[[('1  Chair, from the side',540,[('m_average','chair','right',0)],.12,.72,1.62),('2  Chair, facing us',540,[('d_heavy','chair','front',0)],0,.68,1.55)],
    [('3  Bench: a small child\'s feet hang',1080,[('m_older','bench','front',-.42),('girl_5','bench','front',.0),('d_pear','bench','front',.42)],0,.72,1.62)],
    [('4  Bench, side',540,[('w_full','bench','right',0)],.10,.68,1.55),('5  Desk, side',540,[('k_slim','desk','right',0)],.25,.68,1.55)],
    [('6  Desk, facing us',540,[('m_stocky','desk','front',0)],0,.72,1.55),('7  Car, facing us',540,[('d_slim','car','front',0)],.37,.80,2.15)],
    [('8  Car, from the side',1080,[('m_average','car','right',0)],.02,.80,2.12)]]
S2=[[('9  Dresses and skirts, front',1080,[('d_slim','stand','front',-1.62),('d_hourglass','stand','front',-.98),('d_pear','stand','front',-.32),('d_heavy','stand','front',.42),('k_straight','stand','front',1.12),('g_8','stand','front',1.68)],.02,.86,1.98)],
    [('10  Side',540,[('d_hourglass','stand','right',-.45),('k_heavy','stand','right',.10),('g_11','stand','right',.60)],.02,.86,1.98),('11  Back',540,[('d_slim','stand','back',-.45),('d_full','stand','back',.12),('g_5','stand','back',.62)],.02,.86,1.98)],
    [('12  Walking, side',1080,[('d_slim','walk:17','right',-1.15),('d_heavy','walk:27','right',-.05),('g_8','walk:17','right',1.0)],0,.86,1.98)],
    [('13  Walking to us',540,[('k_hourglass','walk:22','front',-.36),('d_pear','walk:33','front',.36)],0,.84,1.98),('14  Sat down',540,[('d_pear','chair','right',0)],.12,.68,1.55)],
    [('15  Sat facing us',540,[('d_slim','chair','front',-.0)],0,.70,1.58),('16  A girl of eight',540,[('g_8','chair','right',0)],.10,.56,1.35)]]
def tri(n,name,who,p): return (f'{n}  {name}',1080,[(who,p,'front',-.72),(who,p,'right',.0),(who,p,'back',.72)],0,1.18,1.36)
S3=[[tri(17,'Arms folded: front, side, back','m_heavy','folded')],[tri(18,'Hand to the chin','m_average','thinking')],
    [('19  Hands on hips',540,[('w_full','hips','front',0)],0,1.12,1.36),('20  Hand over the eyes',540,[('m_older','facepalm','front',0)],0,1.14,1.36)],
    [('21  On the phone',540,[('d_hourglass','ear+phone','front',-.32),('m_slim','ear+phone','right',.36)],0,1.18,1.40),('22  A mug',540,[('w_athletic','hold+mug','front',-.28),('m_stocky','hold+mug','right',.26)],0,1.10,1.40)],
    [('23  Reading a paper',540,[('w_pear','read+paper','front',-.28),('m_older','read+paper','right',.24)],0,1.08,1.40),('24  A microphone',540,[('girl_11','mic+mic','front',-.30),('m_average','mic+mic','right',.28)],0,1.10,1.50)],
    [('25  A briefcase, a clipboard',540,[('m_jacked','carry+bag','front',-.40),('d_full','hold+clipboard','front',.50)],0,.98,1.95),('26  A shrug, hands behind',540,[('boy_8','shrug','front',-.38),('m_stocky','behind','back',.36)],0,.90,1.95)]]
def sheet(d):
    J=[]; HH=540
    for S in (S1,S2,S3): J+=[c+(HH,) for r in S for c in r]
    with ProcessPoolExecutor(4) as ex: im=list(ex.map(cell,J))
    for name,S in (('sitting',S1),('skirts',S2),('gestures',S3)):
        rows=[]
        for r in S: rows.append(np.hstack([im.pop(0) for _ in r]))
        Image.fromarray(np.vstack(rows)).save(f'{d}/body-kit-{name}.jpg',quality=92)
# ------------------------------------------------ the clip
SZ=(1080,1080)
def alive(F,a=1.):
    for i,f in enumerate(F):
        t=i/24; R=f['R']=np.array(f['R'])
        for b,q,s in (('chest',.7,3.1),('head',1.6,3.7)): R[B.B[b]]=B.Rz(q*a*math.sin(2*math.pi*t/s))@R[B.B[b]]
        c=t%2.9-1.35; f['face']=dict(f['face'],open=float(1-max(0,1-abs(c)/.09))*.97+.03)
    return F
def still(f,n): return [dict(f,R=np.array(f['R']),face=dict(f['face'])) for _ in range(n)]
@functools.lru_cache(None)
def shot(k):
    n,what=CLIP[k][:2]; return what(n)
def walkers(ws,v,gap):
    def go(n):
        out=[]
        for w,x in ws:
            F=RL.ready('walk_side' if v=='right' else 'walk_front',w)[3]; out.append((w,FL.track(w,F[4:4+n],view=v),x))
        return out
    return go
def acts(who,v,keys,held=None):
    def go(n):
        F=alive(still(PO.stand(who),n)); PO.go(who,F,keys)
        for i,f in enumerate(F):
            if held: f['held']=held
        F=[PO.turn(f,v) for f in F]; return [(who,FL.track(who,F,view=v),0)]
    return go
def desk(who,v,keys):
    def go(n):
        sc=SE.at_seat(who,'desk',v); F=alive(still(sc['f'],n),.7); PO.go(who,F,keys); return [(sc,FL.track(who,F,view=v),0)]
    return go
def drive(who):
    def go(n):
        sc=SE.at_seat(who,'car','right'); F=alive(still(sc['f'],n),.6); return [(sc,FL.track(who,F,view='right'),0)]
    return go
def sitdown(who,v):
    def go(n):
        F=RL.ready('sit',who)[3]; y=np.array([f['root'][1] for f in F]); on=np.nonzero(y<y.min()+.035)[0][0]+16; F=F[max(0,on-n+14):on]; F=F+[F[-1]]*(n-len(F))
        G=FL.track(who,F,view=v); return [(who,G,0,FL.seat_of(G[-1]))]
    return go
CLIP=[(60,walkers([('d_slim',-.55),('d_heavy',.55)],'right',1.),'Dresses, walking'),(54,walkers([('g_8',-.35),('k_hourglass',.35)],'front',1.),'Walking to us'),(66,sitdown('d_pear','right'),'Sitting down in a dress'),
      (120,acts('m_heavy','front',[(0,{}),(1.0,'folded'),(2.4,'thinking'),(3.9,'hips')]),'Arms folded, hand to the chin, hands on hips'),(44,acts('w_full','front',[(0,'read')],{'R':dict(kind='paper')}),'Reading a paper'),(60,acts('boy_8','front',[(0,{}),(.9,'shrug'),(2.1,{})]),'A shrug'),
      (72,desk('m_older','right',[(0,'desk'),(1.2,{'R':'cheek','L':'desk'}),(2.6,'desk')]),'At a desk'),(72,acts('m_slim','right',[(0,{'R':'hold'}),(1.0,{'R':'mouth'}),(2.2,{'R':'hold'})],{'R':dict(kind='mug',col=(196,84,66))}),'Drinking from a mug'),(66,drive('d_slim'),'Driving')]
def frame(a):
    k,i=a; W=shot(k); lab=CLIP[k][2]; s=None
    if isinstance(W[0][0],dict):
        sc,G,_=W[0]; g=copy.deepcopy(G[i]); t=i/24
        if sc['kind']=='car':
            v=2.6; x=v*(t-CLIP[k][0]/48); s=FL.Sheet(SZ,(x*.55,1.0),1080/4.3,bg=BG); s.shape(s.poly([(-20,-1.6),(20,-1.6),(20,.06),(-20,.06)]),(150,148,146)); shift(g,x); SE.draw(s,dict(sc,roll=x/.31),g)
        else: s=FL.Sheet(SZ,(.22,.70),1080/1.65,bg=BG); FL.shadow(s,g); SE.draw(s,sc,g)
    elif len(W[0])==4:
        w,G,_,seat=W[0]; g=G[i]; s=FL.Sheet(SZ,(seat['x']+.10,.88),1080/2.0,bg=BG); FL.shadow(s,g); FL.chair(s,**seat); FL.person(s,g)
    else:
        two=len(W)>1; far=sorted(range(len(W)),key=lambda q:q)
        if two:
            n=CLIP[k][0]; X=[np.linspace(G[0]['J']['P'][0],G[-1]['J']['P'][0],len(G)) for _,G,_ in W]
            s=FL.Sheet(SZ,(0,.88),1080/2.15,bg=BG)
            for (w,G,x),c in zip(W,X): g=copy.deepcopy(G[min(i,len(G)-1)]); shift(g,x-c[min(i,len(G)-1)]); FL.shadow(s,g); FL.person(s,g)
        else: w,G,_=W[0]; g=G[i]; s=FL.Sheet(SZ,(.0 if not g['side'] else .12,1.05 if B.CAST[w]['size']>.8 else .74),1080/1.75,bg=BG); FL.shadow(s,g); FL.person(s,g)
    im=P(s.done()); ImageDraw.Draw(im).text((30,26),lab,font=ft(34),fill=(60,54,50)); return np.array(im)
def clip(out,m=5):
    if out.endswith('.jpg'): J=[(k,int(i)) for k in range(len(CLIP)) for i in np.linspace(2,CLIP[k][0]-2,m)]
    else: J=[(k,i) for k in range(len(CLIP)) for i in range(0,CLIP[k][0],2)]
    q=None if out.endswith('.jpg') else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1080','-r','12','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    r=[]; last=0
    with ProcessPoolExecutor(4) as ex:
        for j,f in enumerate(ex.map(frame,J,chunksize=6)):
            if q: q.stdin.write(f.tobytes()); p=int(100*(j+1)/len(J))//25*25
            else: r.append(cv2.resize(f,(360,360),interpolation=cv2.INTER_AREA)); p=0
            if p>last: last=p; print(f'PROGRESS {p}%',flush=True)
    if q: q.stdin.close(); q.wait()
    else: Image.fromarray(np.vstack([np.hstack(r[a:a+m]) for a in range(0,len(r),m)])).save(out,quality=92)
    print(out,len(J))
def redo(out,k):
    """One shot of a finished clip drawn again and put back in its place."""
    a=sum(CLIP[i][0]//2 for i in range(k)); n=CLIP[k][0]//2; tmp='/tmp/bk/redo'; os.makedirs(tmp,exist_ok=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out,tmp+'/%04d.png'],check=True)
    with ProcessPoolExecutor(4) as ex:
        for j,f in enumerate(ex.map(frame,[(k,2*i) for i in range(n)],chunksize=4)): Image.fromarray(f).save(f'{tmp}/{a+j+1:04d}.png')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-r','12','-i',tmp+'/%04d.png','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True); print(out,a,n)
if __name__=='__main__': redo(sys.argv[2],int(sys.argv[3])) if sys.argv[1]=='redo' else sheet(sys.argv[2]) if sys.argv[1]=='sheet' else clip(sys.argv[2],*map(int,sys.argv[3:]))
