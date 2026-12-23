# ddsheetD.py OUT.jpg : group D's sheet: Doom standing (front, side, back), close up, and his moves
import sys, os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../../../source']
import numpy as np, blocks_body as B, blocks_flat as FL, blocks_dd_d as D
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
C=[('Front','rest','front'),('Side','rest','right'),('Back','rest','back'),('Close','close','front'),('Close, side','close','right'),('The poster pose','grand','front'),('Both arms up','up','front'),('Slapping his sides','slap','front'),
   ('Wave-off: up','wave_in','front'),('Wave-off: away','wave_out','front'),('Arms open','open','front'),('A hand to the chest','chest','front'),('Palms up','palms','front'),('A point','jab','front'),('On the rollercoaster','sat','front')]
def one(c):
    n,k,v=c; one_arm=k in('wave_in','wave_out','chest','jab')
    f=D.floating(0.) if k=='close' else D.seated(0.,lift=1.25) if k=='sat' else D.pose(k,0.,other='rest' if one_arm else None)
    f['R']=np.einsum('ij,njk->nik',B.Ry(FL.VIEWS[v]),f['R']); g=FL.track('dd_doom',[f])[0]
    s=FL.Sheet((560,680),(0,2.42 if k=='close' else 1.99),600/(.9 if k=='close' else 2.3),bg=(222,214,200)); return np.array(B.paper(Image.fromarray(FL.person(s,g).done())))[40:-40,40:-40]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(one,C))
    o=Image.new('RGB',(480*5,640*3),(250,248,244)); d=ImageDraw.Draw(o); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
    for i,q in enumerate(r): o.paste(Image.fromarray(q),(i%5*480,i//5*640+40)); d.text((i%5*480+14,i//5*640+8),C[i][0],font=ft,fill=(60,54,50))
    o.save(sys.argv[1],quality=90)
