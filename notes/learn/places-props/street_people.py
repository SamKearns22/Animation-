"""Three people in the ready streets, through a film's own steps (places and props job, chat 2): python3 notes/learn/places-props/street_people.py OUT.jpg"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film
os.environ.pop('PROPSHEET_OFF', None)
from multiprocessing import Pool
from PIL import Image
ready = open('story/ready-places.txt').read()
cam = lambda v: ready.split(f'## view: {v} (')[1].split('camera: ')[1].split('\n')[0]
places = ''.join(f'# place: {q}\n## plan (the {q})\nready: {q.replace("-", " ")}\n' + ''.join(f'## view: {v} (it)\ncamera: {cam(v)}\npeople: Clive 3.4\n' for v in (q, q + '-across')) for q in ('street', 'high-street'))
PLAN = '''line 1 Clive: Lovely street, this. | at 0.4, takes 1.4
line 2 Priya: It is a bus stop, Clive. | after 0.4, takes 1.6
line 3 Dale: I walked all the way in. | after 0.6, takes 1.7

## shot one: to line 2 -0.1
view: street
people: Clive, Priya, Dale
camera: view
Clive: at 3.3 3.4, faces us
Priya: at 4.25 3.55, faces us
Dale: at 3.7 9.5, faces us
Clive face: proud

## shot close: to line 3 -0.2
people: Priya
camera: chest Priya
Priya face: bored

## shot across: to end +0.6
view: high-street-across
people: Dale, Priya
camera: view
Priya: at 4.2 2.5, faces left
Dale: at 4.4 5.0, faces right
Dale walks: from 4.4 5.0 to 4.4 3.4, by 5.6
Dale holds: L mug
'''


def one(t):
    return film.stills(places, (t,), PLAN)[0]


if __name__ == '__main__':
    import film_plan as FP
    print(*FP.Film('engine-proof', places=places, plan=PLAN).faults(), sep='\n')
    T = (1.2, 3.2, 5.0)
    with Pool(3) as p:
        ims = p.map(one, T)
    S = Image.new('RGB', (len(T) * 1088, 1920), 'white')
    for n, i in enumerate(ims):
        S.paste(i, (n * 1088, 0))
        i.save(f'/tmp/pp/sp_{n}.png')
    S.save(sys.argv[1], quality=90)
