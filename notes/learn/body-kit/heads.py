# heads.py DIR [men,women,kids,poses] : rows of people to look at head sizes (row 18); run it before and after a change, then `heads.py pair BEFORE_DIR AFTER_DIR OUT.jpg` lays the pose rows one over the other for Sam
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../../source',H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_flat as FL, blocks_body as B, blocks_poses as PO, posesheet as PS
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
def row(a):
    out,folk,step,cy,tall,W,HH=a; s=FL.Sheet((W,HH),(0,cy),HH/tall,bg=(222,214,200)); n=len(folk)
    for i,q in enumerate(folk):
        w,ps,v=(q.split(':')+['stand','front'])[:3] if q.count(':')<2 else q.split(':'); x=(i-(n-1)/2)*step
        G=FL.track(w,[PO.turn(PS.frame(w,ps),v)],view=v)[0]; import stage6; stage6.shift(G,x-G['J']['P'][0]); FL.shadow(s,G); FL.person(s,G)
    B.paper(Image.fromarray(s.done())).save(out,quality=93)
M=['slim','average','athletic','jacked','stocky','heavy','older']; F=['slim','hourglass','straight','athletic','jacked','pear','full','heavy']
R=dict(men=(['burnham']+['m_'+q for q in M],.86,.97,2.15,1800,620),women=(['badenoch']+['w_'+q for q in F],.74,.92,2.0,1800,560),kids=([f'{g}_{a}' for a in (5,8,11,15) for g in ('boy','girl')]+['m_average','w_straight'],.66,.95,2.05,1800,560),
 mside=(['m_'+q+':stand:right' for q in M],.86,.97,2.15,1700,620),wback=(['d_'+q+':stand:back' for q in F],.74,.92,2.0,1700,560),
 poses=(['m_jacked:carry+bag:front','d_full:hold+clipboard:front','w_full:hips:front','m_heavy:folded:front'],.98,.93,2.05,1620,820))
if __name__=='__main__':
    if sys.argv[1]=='pair':
        a,b=[Image.open(d+'/poses.jpg') for d in sys.argv[2:4]]; W,HH=a.size; o=Image.new('RGB',(W,2*HH+140),(250,248,244)); D=ImageDraw.Draw(o); f=ImageFont.truetype(H+'/../../../source/fonts/DejaVuSans-Bold.ttf',42)
        for i,(t,im) in enumerate((('Before',a),('After',b))): o.paste(im,(0,i*(HH+70)+70)); D.text((24,i*(HH+70)+12),t,font=f,fill=(60,54,50))
        o.save(sys.argv[4],quality=93); sys.exit()
    d=sys.argv[1]; os.makedirs(d,exist_ok=True); K=sys.argv[2].split(',') if len(sys.argv)>2 else list(R)
    with ProcessPoolExecutor(4) as ex: list(ex.map(row,[(f'{d}/{k}.jpg',*R[k]) for k in K]))
