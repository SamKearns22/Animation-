import os, sys
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",16)
for name in sorted(os.listdir("/tmp/hoc/dense")):
    fs=sorted(os.listdir(f"/tmp/hoc/dense/{name}")); W,H,c=384,216,5; r=(len(fs)+c-1)//c
    s=Image.new("RGB",(W*c,H*r),"white"); d=ImageDraw.Draw(s)
    for i,f in enumerate(fs):
        x,y=(i%c)*W,(i//c)*H; s.paste(Image.open(f"/tmp/hoc/dense/{name}/{f}").convert("RGB").resize((W-2,H-2)),(x,y))
        d.rectangle([x,y,x+78,y+20],fill="black"); d.text((x+3,y+2),f"{f[:2]}:{f[2:4]}:{f[4:6]}",font=F,fill="yellow")
    s.save(f"/tmp/hoc/dense_{name}.jpg",quality=80)
print("ok")
