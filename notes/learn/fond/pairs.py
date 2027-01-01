import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from heads import *
def near(A,B,a,b,ov=.34,drop=0,W=520,H=430,s=.62):
    """noses almost touching: placed by the heads, not by the shoulders"""
    import numpy as np
    S=Image.new('RGBA',(W,H),(238,236,230,255)); x=one(A,*a,s=s); y=one(B,*b,s=s)
    top=lambda im:np.asarray(im)[:int(im.height*.66),:,3]
    ex=np.where(top(x).any(0))[0].max(); ey=np.where(top(y).any(0))[0].min(); m=W//2
    S.alpha_composite(y.crop((max(0,-(m+6-ey)),0,y.width,y.height)),(max(0,m+6-ey),20+drop)); px=m-6-ex; S.alpha_composite(x.crop((max(0,-px),0,x.width,x.height)),(max(0,px),20)); return S.convert('RGB')
def go(rows,out,W=520,H=450,cols=4):
    S=Image.new('RGB',(cols*W,-(-len(rows)//cols)*H),(238,236,230)); D=ImageDraw.Draw(S)
    for i,(n,A,B,a,b,k) in enumerate(rows):
        S.paste(near(A,B,a,b,**k),(i%cols*W,i//cols*H+28)); D.text((i%cols*W+6,i//cols*H+4),n,fill='black',font_size=20)
    S.save(out,quality=90)
def sides(y,p,r,e): 
    o=dict(e); o['look']=(-e.get('look',(0,0))[0],e.get('look',(0,0))[1]); return (y,p,r,e),(-y,p,-r,o)
if __name__=='__main__':
    F=head('grey'); E1=dict(smile=.35,lids=.62,brow=.3,worry=.45,look=(.1,.35)); E2=dict(smile=.35,lids=.8,brow=.35,worry=.6,look=(.1,.2)); E3=dict(smile=.55,lids=.5,brow=.45,worry=.3,squint=.8,look=(0,.3))
    R=[]
    for n,(y,p,r),e in (('1 bow 14 tilt 16',(60,14,16),E1),('2 more open',(60,10,16),E2),('3 smiling eyes',(60,14,18),E3),('4 tilt 24',(52,16,24),E1)):
        a,b=sides(y,p,r,e); R.append((n,F,F,a,b,{}))
    T,G=head('trump'),head('epstein')
    for n,(y,p,r),e in (('5 T+E as 1',(60,14,16),E1),('6 T+E as 2',(60,10,16),E2),('7 T+E as 3',(60,14,18),E3),('8 T+E 48',(48,12,14),E2)):
        a,b=sides(y,p,r,e); R.append((n,T,G,a,b,{}))
    go(R,'/tmp/fond/p2.jpg'); print('ok')
