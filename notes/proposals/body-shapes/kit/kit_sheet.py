"""R1 step 2 sheet: the fifteen shapes drawn by the KIT ITSELF (source/bodyshape.py; nothing patched), a new film's
cast file naming each shape by its word only (`build heavy`). `python3 notes/proposals/body-shapes/kit/kit_sheet.py`"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/home/user/Animation-/source')
sys.path.insert(0, os.path.join(HERE, '..', 'trial'))
os.chdir('/home/user/Animation-')
import people, bodyshape as BS
import draw as D                       # the trial's page layout only (fig, page); no drawing patched

SUIT_M = 'suit 66 72 84, shirt white, tie 150 40 46'
SUIT_W = 'suit 112 50 86, shirt white, no tie, open collar'
VIEWS = [('Front', 0, False), ('Turned', 45, False), ('Side', 90, False), ('Away', 135, False),
         ('Back', 180, False), ('Seated', 45, True)]


def cast_text(names):
    t = []
    for n in names:
        d = BS.SHAPES[n]
        man = d['sex'] == 'man'
        hair = 'receding' if d.get('old') else ('crop' if man else 'bob')
        t.append(f"# {n}: {d['label']}\nskin: pink | hair: {hair}, 70 52 40\noutfit: {SUIT_M if man else SUIT_W}\n"
                 f"body: {1.80 if man else 1.68} m, {d['sex']}, build {n[2:]}\n")
    return '\n'.join(t)


def cast(names, film='r1-kit-sheet'):
    path = os.path.join(HERE, 'kit-people.txt')
    open(path, 'w').write(cast_text(names))
    people.people_file = lambda f: path
    people._phone_look = lambda f, ds: None
    import castsheet as CS
    return CS._setup(film, None)


def sheet(out=HERE, names=BS.ORDER, scale=0.28, per=3):
    c, PP = cast(list(names))
    D.SC = scale
    rows = [(f"{BS.SHAPES[n]['label']} {BS.SHAPES[n]['sex']}", [(lab, D.fig(c[n], PP, y, seated=s), False)
                                                                for lab, y, s in VIEWS]) for n in names]
    files = []
    for k in range(0, len(rows), per):
        f = f'{out}/k{k // per + 1}.jpg'
        D.page(f'Body shapes from the kit ({k // per + 1} of {(len(rows) + per - 1) // per})',
               'Each drawn from its one description, every view', rows[k:k + per], f)
        files.append(f)
    return files


if __name__ == '__main__':
    print(sheet())
