#!/usr/bin/env python3
"""Dumbsday: fit one hero's solid haircut to the film's own pictures (likeness chat 3, 18 Dec; Sam: "broader range of
references ... rather than trying to blunt force your way through"). hairfit's gaps (photo hair traced, cartoon hair
read at the same turn, both on the face grid) drive a small search over six numbers on a base cut: top_k (height
over the top), low_k (side thickness), front (extra lift over the forehead), side_dv / back_dv / line_dv (the edge
moved down at the sides, the back, the hairline). Found in chat 3: (1) the BEARD is hair-coloured, so the cartoon's
hair mask swallowed it: the beard is drawn green while measuring (KEEPBEARD=1 to keep it); (2) a reference crop
that cuts through the top of the hair reads the hair LOW: use pictures with headroom for the top (the trailer
close-ups character-steve-02/03 are cut at the top); (3) drawn 45 degrees reads as 11-15 on long hair.

    python3 source/dumbsday_hairfit.py WHO BASE_CUT '[["character-WHO-NN.jpg", drawn_yaw], ...]' ['{start numbers}']
        env RNDS=n (search rounds, 0: just measure), OVL=out.jpg (the overlay, red photo / blue cartoon)
"""
import sys,os,time,json,copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import hairfit as HF, hair3d as H3, dumbsday_heads as DH, people
who=sys.argv[1]; base=sys.argv[2]; photos=json.loads(sys.argv[3]); start=json.loads(sys.argv[4]) if len(sys.argv)>4 else {}
R='references/dumbsday/'
HF.PHOTOS['dd_'+who]=[(R+f,y) for f,y in photos]
P=dict(top_k=1.0,low_k=1.0,front=0.0,side_dv=0.0,back_dv=0.0,line_dv=0.0); P.update(start)
B=H3.CUTS[base]
def make(P):
    c=copy.deepcopy(B)
    c['top']=[(w,t*P['top_k']+(P['front']*max(0,w-0.2)/0.8)) for w,t in B['top']]
    c['low']=[(d,t*P['low_k']) for d,t in B['low']]
    e=[]
    for d,v in B['edge']:
        dv=P['line_dv'] if d<45 else P['side_dv'] if d<110 else P['back_dv']
        e.append((d,v+dv))
    c['edge']=e
    return c
def build(P):
    H3.CUTS['dd_'+who]=make(P)
    d=people.parse(open('story/dumbsday-people.txt').read())
    e=dict(d[who]); e['house_kw']=dict(e.get('house_kw',{}),src=DH.SRC,variant='A',cut='dd_'+who)
    e['outfit'],e['jacket']='jumper',(40,44,56)
    sp=people.person(e)
    b=sp['kit_house'].get('beard')
    if b and not os.environ.get('KEEPBEARD'): b['colour']=b['moustache']=[20,160,40]
    people.install({who:sp}); return sp
def ev(P):
    try:
        g=HF.gaps(build(P),'dd_'+who); return HF.score(g),g
    except SystemExit as x: return 9.0,{}
t=time.time(); best,g=ev(P); print('start',round(best,3),{k:(round(v['iou'],2),round(v['outline'],3),v['photo_turn'],v['drawn_turn']) for k,v in g.items()},flush=True)
steps=dict(top_k=0.35,low_k=0.35,front=0.05,side_dv=0.08,back_dv=0.1,line_dv=0.04)
for rnd in range(int(os.environ.get("RNDS","2"))):
    for k,s in steps.items():
        for sgn in (1,-1):
            Q=dict(P); Q[k]=P[k]+sgn*s
            if Q['top_k']<0.15 or Q['low_k']<0.15: continue
            sc,gg=ev(Q)
            if sc<best-1e-3: best,P,g=sc,Q,gg; print(' ',k,round(Q[k],3),round(sc,3),flush=True); break
    steps={k:v/2 for k,v in steps.items()}
print('BEST',round(best,3),json.dumps({k:round(v,3) for k,v in P.items()}),'secs',round(time.time()-t))
for k,v in g.items(): print('  ',k,'iou',round(v['iou'],2),'outline',round(v['outline'],3),'rays',v['out_rays'])
if os.environ.get('OVL'):
    sp=build(P); HF.overlay(os.environ['OVL'],sp,'dd_'+who)
