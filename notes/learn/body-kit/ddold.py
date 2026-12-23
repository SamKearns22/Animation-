# ddold.py WHO,WHO|doom : V2's own drawing of each, front on, plain background, to /tmp/bk/old2/WHO.png (reads V2, changes nothing)
import sys, os; S=os.path.dirname(os.path.abspath(__file__))+'/../../../source/'; sys.path.insert(0,S); os.makedirs('/tmp/bk/old2',exist_ok=True)
from PIL import Image
if sys.argv[1]=='doom':
    import dumbsday_v2_doom as D
    D.B.SS=D.body.SS=1; im=Image.new('RGBA',(1080,1920),(226,222,214,255)); D.put(im,D.S.Cam((0.,1.95,10.6),(0.,1.95,14.),focal=1100.),0.,14.,None,0.); im.convert('RGB').save('/tmp/bk/old2/doom.png')
else:
    for w in sys.argv[1].split(','):
        t=open(S+'dumbsday_v2_costume_sheet.py').read().replace("tile = tile.crop((240, 40, 840, 1090)).convert('RGB')","tile = tile.crop((240, 0, 840, 1090)).convert('RGB'); tile.save('/tmp/bk/old2/'+{'samwilson':'samw'}.get(w,w)+'.png')")
        sys.argv=['x','/tmp/bk/old2/_%s.jpg'%w,w,'600','0']; exec(compile(t,'costume','exec'),{'__name__':'c'})
