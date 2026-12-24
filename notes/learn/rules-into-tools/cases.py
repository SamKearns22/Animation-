"""Sam's past notes, written as a new film's plan and drawn by the tools as they are now: python3 notes/learn/rules-into-tools/cases.py OUT_DIR [CASE ...]
Each case: what he said, the plan that asks for it, the moments to look at. Prints what the tool says about it (faults), then draws."""
import os
import sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'source'))
import body
import film_plan as FP
from PIL import Image

PLACES = open(os.path.join(ROOT, 'story', 'satire-template-places.txt'), encoding='utf-8').read()
HEAD = 'line 1 A: One two three four. | at 0.3, takes 4.5\n## shot s: to end +1\nview: office\npeople: A, B\ncamera: knees A B\n'
CASES = {
    # rule 4: nothing appears or vanishes in the middle of a shot
    'bottle': ('Vetoed 15: "THE BOTTLE JUST DISAPPEARS"', HEAD + 'A: at -0.1 3.75, faces us\nB: at 0.95 4.7, faces us\nA holds: L mug from 1.5 | nothing from 3.5\n', (1.4, 1.7, 3.4, 3.7)),
    'chair': ('Vetoed 5: the desk chair jumped', HEAD + 'A: at -0.1 3.75, faces us\nB: at 0.95 4.7, faces us\nA sits: 0.46 on a chair from 1.5 | stands from 3.5\n', (1.4, 1.7, 4.4, 4.9)),
    # rule 1: nothing passes through anything
    'past': ('The Patriot Christmas shoving; Open Wounds 23.4', HEAD.replace('knees A B', 'view') + 'A: at -1.0 3.75, faces B\nB: at 0.2 3.8, faces us\nA walks: from -1.0 3.75 to 1.1 3.75, from 1\n', (1.0, 1.8, 2.2, 2.6)),
    'desk': ('Vetoed 7: through the desk', HEAD.replace('knees A B', 'view') + 'A: at -0.1 4.1, faces us\nB: at 0.3 4.95, faces us\nA walks: from -0.1 4.1 to 1.6 4.1, from 1\n', (1.0, 1.8, 2.2, 2.6, 3.1, 3.8)),
    'aside': ('GTA, Patriots 5 n40: an arm into somebody', HEAD + 'A: at -0.1 3.75, faces us\nB: at 0.38 3.80, faces us\nA arms: L aside from 1\nB arms: hips\n', (.9, 1.5, 3.0)),
    # rule 9: a hand on what it holds or rests on, for the whole touch
    'leave': ('Brexit 19, Huang 61: the hand comes off what it rests on', HEAD + 'A: at 0.3 3.75, faces us\nB: at 0.95 4.7, faces us\nA hand L: on the desk by 1.5\nA walks: from 0.3 3.75 to -0.6 3.75, from 2.5\n', (1.6, 2.4, 2.9, 3.6)),
    'seated': ('Disgraced: hands beside the armrest', HEAD + 'A: at 0.3 3.75, faces us\nB: at 0.95 4.7, faces us\nA hand L: on the desk by 1.5\nA sits: 0.46 on a chair from 2.5\n', (1.6, 2.4, 3.0, 4.5)),
    'behind': ('a hand on a desk he stands behind', HEAD + 'A: at 0.6 4.62, faces us\nB: at -0.6 3.6, faces us\nA hand R: on the desk by 1.5\n', (.5, 1.5, 3.0)),
    'give': ('Patriot Christmas: Santa passes him a present', HEAD + 'A: at -0.35 3.75, faces B\nB: at 0.55 3.75, faces A\nA holds: R mug | nothing from 2\nB holds: L mug from 2\n', (1.5, 2.2, 2.42, 2.7, 3.2)),
    'wall': ('Birthday, Commons: somebody drawn behind the wall or the board', HEAD + 'A: at -0.1 4.1, faces us\nB: at 0.6 5.35, faces us\n', (1.0,)),
    'kneel': ('rule 4: down on his knees in one drawing', HEAD.replace('knees A B', 'view') + 'A: at -0.1 3.45, faces right\nB: at 0.7 3.3, faces us\nA does: kneel from 1.5 by 3\n', (1.4, 1.6, 2.2, 3.5, 5.0)),
    'stumble': ('rule 4: back where he began after a stumble', HEAD.replace('knees A B', 'view') + 'A: at 0.95 3.2, faces left\nB: at 0.0 4.0, faces us\nA does: stumble from 1 by 2.6\n', (.9, 1.05, 1.15, 1.3, 1.8, 2.5, 2.7, 3.2)),
    'words': ('Patriot Christmas 14, 22: "doesn\'t read clearly enough"', HEAD.replace('view: office', 'view: office').replace('knees A B', 'view') + 'A: at -0.1 3.45, faces us\nB: at 0.7 4.9, faces us\n', (1.0,)),
    'carry': ('an act done with something: nothing was in his arms', HEAD.replace('knees A B', 'view') + 'A: at -0.9 3.2, faces right\nB: at 0.6 4.9, faces us\nA does: pick_up from 1\n', (.9, 1.6, 2.4, 3.6, 5.0)),
    'look': ('Patriot Christmas 19, Disgraced 2: eyes the wrong way', HEAD.replace('knees A B', 'face A') + 'A: at -0.1 3.75, faces us\nB: at 0.95 4.7, faces us\nA looks: down | up from 3\n', (1.0, 4.0)),
    'nod': ('Open Wounds 23.1, 26: a nod nobody sees, or a head-bob', HEAD + 'A: at -0.1 3.75, faces us\nB: at 0.95 4.7, faces us\nA looks: us\nA nods: at 2\n', (1.8, 2.16)),
    'sizes': ('Vetoed 9, 10: props half as big again; the word nobody could read', HEAD.replace('people:', 'people:') + 'A: at -0.1 3.45, faces us\nB: at 0.7 4.9, faces us\nA holds: R mug\n', (1.0,)),
    # a thing nobody has drawn
    'axe': ('Vetoed 7, 10: the axe, the pistol', HEAD + 'A: at -0.1 3.75, faces us\nB: at 0.95 4.7, faces us\nA holds: R axe\n', (1.5,)),
}


def film(case):
    return FP.Film('satire-template', plan=CASES[case][1], places=PLACES.replace('colour wood, seed 1 (the desk)', 'colour wood, wide 2.6, seed 1 (the desk)') if case == 'sizes' else PLACES + ' \n' if case != 'words' else PLACES.replace('## view', 'wall picture: at -0.1 1.75, depth 5.4, wide 0.7, high 0.5, shows poster, words THINK (the sign)\n\n## view'))


if __name__ == '__main__':
    out, which = sys.argv[1], sys.argv[2:] or list(CASES)
    os.makedirs(out, exist_ok=True)
    body.SS = 1
    body.SMOOTH[0] = True
    for c in which:
        c, _, span = c.partition('@')                                      # bottle@1.4-2.4: every drawing between
        note, plan, T = CASES[c]
        if span:
            a, b = map(float, span.split('-'))
            T, c = [a + i / 12 for i in range(int(round((b - a) * 12)) + 1)], c + '-strip'
        print(f'== {c}: {note}')
        try:
            F = film(c.replace('-strip', ''))
            print('\n'.join('   ' + q for q in FP.PH.words(F)) if hasattr(FP, 'PH') else '')
            print('\n'.join('   told: ' + q for q in F.faults() if 'nothing while' not in q and 'no feeling' not in q and 'keeps one' not in q) or '   (silent)')
            print('\n'.join('   words: ' + q for q in FP.PH.readable(F)) if hasattr(FP, 'PH') else '')
            ims = [F.paint(F.state(t), t).convert('RGB').resize((540, 960)) for t in T]
            S = Image.new('RGB', (len(T) * 548, 960), 'white')
            for i, im in enumerate(ims):
                S.paste(im, (i * 548, 0))
            S.save(os.path.join(out, c + '.png'))
        except Exception as e:
            print(f'   {type(e).__name__}: {e}')
