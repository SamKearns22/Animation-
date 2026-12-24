import sys;sys.path.insert(0,'/tmp/pp')
from film import *
old=open('story/engine-proof-places.txt').read()
new='''# place: office
colours: wall 206 214 206
## plan (the office)
ready: office
without: the desk; the desk chair; the plant; the bin
desk: at 0.72 0, depth 3.25, wide 1.3, deep 0.7, things keyboard papers phone pens tray, colour wood, seed 1 (the desk)
## view: office (the whole room, straight on)
camera: up 1.3, horizon 860, lens 2150, at 0 0, facing 0
people: Clive 3.6, Priya 3.6, Dale 3.6
'''
plan=open('story/engine-proof-plan.txt').read()
if __name__=='__main__':
    ims=stills(old,(3.6,))+stills(new,(3.6,))
    for n,i in zip('ab',ims): i.save(f'/tmp/pp/desk_{n}.png')
