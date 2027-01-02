import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import sitters as Q; from heads import *
from PIL import Image, ImageDraw, ImageFont
was=PO.sit
PO.sit=lambda *a,**q: dict(was(*a,**q),tip=FL.LAP,arms=dict(L='hang',R='hang'))
A=[('facing us',dict(h=.81)),('turned half in',dict(h=.81,turned=-.5)),('turned all the way in',dict(h=.81,turned=-1.)),('in a chair, facing us',dict(h=.46))]
ims=[(n,Q.whole('hegseth',k['h'],k.get('turned',0.),w=420,H_=760,px=470,y=.55 if k['h']>.5 else .42)) for n,k in A]
f=PO.turn(dict(was('hegseth',h=.81)),'right'); S=FL.Sheet((420,760),(.1,.55),470,bg=(214,208,196)); g=FL.track('hegseth',[f],view='right')[0]; FL.person(S,g); im=S.done(); ims.append(('side on',im if isinstance(im,Image.Image) else Image.fromarray(np.asarray(im)[...,:3])))
p=Image.open('/home/user/Animation-/references/sitting/legs-dangling-from-desk-edge.jpg').convert('RGB'); print(p.size); p.thumbnail((1060,760))
ft=ImageFont.truetype('/home/user/Animation-/source/fonts/DejaVuSans-Bold.ttf',20)
W_=420*5; S=Image.new('RGB',(W_,40+760+20+p.size[1]),(245,242,235)); d=ImageDraw.Draw(S)
for i,(n,a) in enumerate(ims): S.paste(a.resize((416,753)),(i*420,40)); d.text((i*420+8,8),n,font=ft,fill=(40,36,34))
S.paste(p,(0,820)); q=Image.open('/home/user/Animation-/notes/this-again-pics/oval-shot-8.jpg').crop((280,980,980,1700)).resize((739,760)); S.paste(q,(1080,820))
S.save('/home/user/Animation-/notes/lap-kit-pics/where-it-stands.jpg',quality=90)
