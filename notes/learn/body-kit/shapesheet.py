# shapesheet.py : the three labelled sheets for Sam (men, women, children), front, side and back: animations/body-shapes-*.jpg
import os, sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../../../source']
os.environ.update(CW='330',CH='640',TALL='1.98')
import numpy as np, shapes as S
from sevenclip import ft
from PIL import Image, ImageDraw
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:
        for k,nm in (('m','men'),('w','women'),('kids','children')):
            W=S.names(k); r=list(ex.map(S.cell,[(w,v,'-',False) for v in ('front','right','back') for w in W])); n=len(W); hd=64
            o=Image.new('RGB',(n*S.CW,hd+3*S.CH),(250,248,244)); d=ImageDraw.Draw(o)
            for i,w in enumerate(W):
                a,b=w.split('_'); d.text((i*S.CW+S.CW/2,hd/2),f'{i+1} '+(b.capitalize() if k!='kids' else f'{a.capitalize()}, {b}'),font=ft(30),fill=(50,46,44),anchor='mm')
            for j,q in enumerate(r): o.paste(Image.fromarray(q),((j%n)*S.CW,hd+(j//n)*S.CH))
            o.save(H+f'/../../../animations/body-shapes-{nm}.jpg',quality=92)
