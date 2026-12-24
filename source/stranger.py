#!/usr/bin/env python3
"""MAP  stranger: DOES THE PICTURE SAY WHAT THE PLAN SAYS? (Sam, 24 Dec: "15/51 is not a great result. I also don't want animatics slowed down. So we need to be intelligent with the design of that.")

Not a hunt for faults. A helper who has never heard of the film says what they SEE in each shot (who looks where, what each face feels, what is in each hand, what the lettering says, whether a face fits its
words); the plan already knows what was MEANT; only where the two differ is printed. Its bench, and what it cannot do: notes/stranger-test-job.md.

    python3 source/stranger.py pack FILM ANIMATIC.mp4      cards from the finished animatic's own pictures (nothing is drawn, seconds); prints the one line that starts the helper (Agent, kind `critic`)
    python3 source/stranger.py read FILM                   the differences, shot by shot. Look at each before believing it

When: the moment an animatic is done, in the background, while it is being looked at; so nobody waits for it. A later round sends only the shots whose drawings changed (their prints are kept in answers.json).
Films made from a plan (film_plan) only: without a plan there is nothing to compare with.

  moments(F, s) ........ three moments of a shot: nobody blinking, no face half way between two feelings
  card(F, s, T, V) ..... the three as they look on a phone; under each, closer, its people; their numbers from left to right
  meant(F, s, t) ....... each person's number, whom their eyes are on, their written feeling, what they hold
  differ(...) .......... meant beside seen
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
DATA = os.path.join(HERE, 'data', 'critique')
WIDE, TALL, NEAR = 400, 711, 420                      # dots: one moment as a phone shows it, and the height of the closer row

# What a stranger may call a feeling and still have read it (guides/acting-set.md's words). Anything else is a difference.
READS = dict(
    calm='calm blank neutral bored relaxed flat mild stern kind serious plain nothing tired unimpressed', smug='smug sly pleased proud cocky amused confident smirk satisfied mischievous',
    proud='proud smug pleased happy confident satisfied smiling content', bored='bored tired blank fed unimpressed sleepy flat weary annoyed resigned', sad='sad upset hurt disappointed down sorry gloomy crying unhappy worried hopeless',
    irritated='irritated annoyed angry cross stern fed frowning grumpy suspicious unimpressed impatient displeased', startled='startled shocked surprised alarmed scared frightened amazed', surprise='surprised shocked amazed startled alarmed wondering',
    pleading='pleading begging worried sad desperate hopeful sorry anxious', curious='curious interested puzzled wondering questioning doubtful confused surprised', apologetic='sorry apologetic guilty sheepish embarrassed worried sad awkward',
    sheepish='sheepish embarrassed awkward guilty sorry shy nervous worried', furious='furious angry raging mad cross shouting annoyed enraged', hopeful='hopeful chatty friendly happy pleased smiling cheerful eager excited',
    defeated='defeated sad tired weary resigned beaten hopeless disappointed down', sincere='sincere calm chatty friendly mild kind warm earnest serious gentle honest concerned', exasperated='exasperated annoyed irritated fed angry tired weary frustrated impatient')
ALSO = dict(mug='cup coffee tea', phone='mobile telephone', paper='sheet page letter document note', clipboard='board', mic='microphone', pint='beer glass drink', bag='handbag shopping sack', pen='pencil biro', book='notebook')
STEP = '''# What does a stranger see?
You are scrolling on a phone and have never heard of this film. You are not asked to judge it, only to say what you SEE, even when it seems silly. Somebody else compares it with what was meant, so never write what was "probably intended": a blank face is blank; a thing that could be two things is both.

Open these pictures one at a time, all of them: CARDS
Each is one shot of a cartoon: three moments in order as a phone shows them, and under each its people closer. The numbers under a moment are its people from left to right. What is said out loud in the shot is written at the foot. (Circle hands, flat colours and simple faces are the style: say nothing about them.)

For each card write, in result.md in this file's own folder, exactly this shape: one line for every person in every moment (P2 M3: person 2 in the third moment), then the four lines under them:
## card 01
P1 M1 | EYES us | FEELS blank | HAS nothing
P1 M2 | EYES 2 | FEELS angry | HAS mug (sure)
...
P2 M3 | EYES 1 | FEELS sad, tired | HAS nothing
FITS: yes   (or: no, 2 smiles while hearing something horrible. Judge the faces against what is being said)
HUNT: no    (or: yes, what the shot is about is small, hidden or cut off: say what)
WORDS: none (or the lettering a shot shows off, spelled as you read it in the TOP row, and easy / hard / can't)
TWICE: the one thing you had to look at twice, or nothing

EYES: a person's number, us, floor, up, away or shut: where the pupils really point. FEELS: one or two words, from the face alone, never from the words said. HAS: only things in a hand: what it is and (sure), (think so) or (no idea).
'''


def _home(film):
    d = os.path.join(DATA, film, 'stranger')
    os.makedirs(d, exist_ok=True)
    return d


def moments(F, s):
    a, b = s['t0'] + .12, s['t1'] - .1
    grid = [a + (b - a) * i / 24 for i in range(25)] if b > a else [(s['t0'] + s['t1']) / 2]

    def still(t):
        for w in s['people']:
            mk = F.mark(w, t)
            if mk is None or any(k['t0'] - .02 < t < k['t1'] + .1 and k['t1'] > k['t0'] for k in F.K[w]['face']):
                return False
            if F.frame(s, w, mk, t)[0]['face'].get('open', 1.) < .8:
                return False
        return True
    good = [t for t in grid if still(t)] or grid
    return [min(good, key=lambda t: abs(t - (a + (b - a) * q))) for q in (.15, .5, .88)]


def _heads(F, s, t):
    """[(name, x, top, bottom, on the picture)] in the picture's own dots (1080 wide), left to right."""
    import blocks_people as P
    st = F.state(t)
    z, cx, cy = st['cam']
    out = []
    for p in st['people']:
        H = P.PO.spots(P.laid(p['who'], p['f'], p['view']))
        (x, y0), (_, y1) = (((p['X'] + H[q][0] / p['m'] - cx) * z + 540, (p['Y'] - H[q][1] / p['m'] - cy) * z + 960) for q in ('crown', 'chin'))
        if -60 < x < 1140 and y1 > 40 and y0 < 1880:
            out.append((p['who'], x, y0, y1))
    return sorted(out, key=lambda q: q[1])


def card(F, s, T, V):
    """V(t): the animatic's own picture at t."""
    from PIL import Image, ImageDraw, ImageFont
    import body
    said = []
    for q in F.lines:
        if q['start'] < s['t1'] - .1 and q['end'] > s['t0'] + .1:
            H = [h[0] for h in _heads(F, s, min(max(q['start'] + .1, s['t0'] + .01), s['t1'] - .01))]
            said.append((f'{H.index(q["who"]) + 1}' if q['who'] in H else 'somebody not in the picture') + f' says: "{q["text"]}"')
    W = Image.new('RGB', (3 * (WIDE + 12), TALL + 34 + NEAR + 12 + 30 * max(1, len(said))), 'white')
    d, f = ImageDraw.Draw(W), ImageFont.truetype(body.SANS, 24)
    for i, q in enumerate(said or ['(nobody speaks in this shot)']):
        d.text((8, TALL + 34 + NEAR + 8 + 30 * i), q, font=f, fill=(0, 0, 0))
    for i, t in enumerate(T):
        im, x0 = V(t), i * (WIDE + 12)
        W.paste(im.resize((WIDE, TALL), Image.LANCZOS), (x0, 0))
        H = _heads(F, s, t)
        for n, (_, x, _, _) in enumerate(H, 1):
            d.text((x0 + max(4, min(WIDE - 18, x * WIDE / 1080)) - 7, TALL + 2), str(n), font=f, fill=(0, 0, 0))
        if H:
            tall = max(q[3] - q[2] for q in H)
            box = [min(q[1] for q in H) - 1.1 * tall, min(q[2] for q in H) - .25 * tall, max(q[1] for q in H) + 1.1 * tall, max(q[3] for q in H) + 1.9 * tall]
        else:
            box = [0, 480, 1080, 1440]
        k = im.width / 1080.
        q = im.crop(tuple(int(v * k) for v in (max(0, box[0]), max(0, box[1]), min(1080, box[2]), min(1920, box[3]))))
        r = min(WIDE / q.width, NEAR / q.height)
        W.paste(q.resize((max(1, int(q.width * r)), max(1, int(q.height * r))), Image.LANCZOS), (x0, TALL + 34))
    return W


def pack(film, video):
    import cv2
    from PIL import Image
    import film_plan as FP
    F = FP.Film(film)
    home = _home(film)
    was = json.load(open(os.path.join(home, 'answers.json'))) if os.path.exists(os.path.join(home, 'answers.json')) else {}
    c = cv2.VideoCapture(video)

    def V(t):
        c.set(cv2.CAP_PROP_POS_MSEC, 1000 * t)
        ok, im = c.read()
        if not ok:
            raise SystemExit(f'stranger: {video} has no picture at {t:.2f} s: is it this film, whole?')
        return Image.fromarray(im[:, :, ::-1])
    n = 1 + max([int(q[1:]) for q in os.listdir(home) if re.fullmatch(r'r\d+', q)], default=0)
    out = os.path.join(home, f'r{n}')
    J = []
    for s in F.D['shots']:
        T = moments(F, s)
        words = ' '.join(q['text'] for q in F.lines if q['start'] < s['t1'] and q['end'] > s['t0'])
        key = hashlib.sha1(repr([[F.key(t) for t in T], words]).encode()).hexdigest()
        if was.get(s['name'], {}).get('key') != key:
            J.append(dict(shot=s['name'], T=T, key=key))
    if not J:
        print('stranger: no shot has changed since the last answers: nothing to ask')
        return None
    os.makedirs(out)
    for i, j in enumerate(J, 1):
        j['card'] = f'card{i:02d}.jpg'
        card(F, next(s for s in F.D['shots'] if s['name'] == j['shot']), j['T'], V).save(os.path.join(out, j['card']), quality=90)
    json.dump(J, open(os.path.join(home, f'r{n}.json'), 'w'), indent=1)                     # beside the pack: the helper never sees the shots' names
    open(os.path.join(out, 'step.md'), 'w').write(STEP.replace('CARDS', ', '.join(j['card'] for j in J)))
    print(f'stranger: {len(J)} of {len(F.D["shots"])} shots to ask about. In the background, Agent tool, kind critic, this prompt and no other word:\nFollow {os.path.join(out, "step.md")} exactly.\nthen: python3 source/stranger.py read {film}')
    return out


def _eyes_on(F, w, t):
    a, b, u = F.now(F.K[w]['looks'], t)
    k = b if b and u > .5 else a
    if k is None or k['to'] == 'speaker':
        a, b, u = F.now(F.minds[w], t)
        k = b if b and u > .5 else a
    return k['to'] if k else 'us'


def meant(F, s, t):
    H = [q[0] for q in _heads(F, s, t)]
    out = {}
    for n, w in enumerate(H, 1):
        a, b, u = F.now(F.K[w]['face'], t)
        k = b if b and u > .5 else a
        h = (F.now(F.K[w]['holds'], t)[0] or {}).get('held') or {}
        to = _eyes_on(F, w, t)
        out[n] = dict(who=w, eyes=str(H.index(to) + 1) if to in H else to, to=to, feels=(k['what'].split()[0] if k else 'calm'), since=t - (k['t1'] if k else 0.), has=sorted(v['kind'] for v in h.values()))
    return out


def parse(text):
    out = {}
    for part in re.split(r'^## card ', text, flags=re.M)[1:]:
        n, q = int(re.match(r'\d+', part).group(0)), dict(people={})
        for ln in part.splitlines()[1:]:
            m = re.match(r'\s*-?\s*P(\d+)\s*M(\d+)\s*\|\s*EYES:?(.*?)\|\s*FEELS:?(.*?)\|\s*HAS:?(.*)$', ln)
            if m:
                q['people'][int(m.group(1)), int(m.group(2))] = [g.strip().lower() for g in m.groups()[2:]]
            m = re.match(r'\s*-?\s*(FITS|HUNT|WORDS|TWICE):\s*(.*)$', ln)
            if m:
                q[m.group(1)] = m.group(2).strip()
        out[n] = q
    return out


def differ(F, s, T, A):
    out, M = [], [meant(F, s, t) for t in T]
    for w in dict.fromkeys(v['who'] for m in M for v in m.values()):
        E, Q, G = [], [], []
        for i, m in enumerate(M):
            n = next((n for n, v in m.items() if v['who'] == w), None)
            if n is None:
                continue
            v = m[n]
            if (n, i + 1) not in A['people']:
                E.append((i, f'{w} was not seen'))
                continue
            eyes, feels, has = A['people'][n, i + 1]
            want = {'us': ('us',), 'down': ('floor', 'down'), 'up': ('up',)}.get(v['eyes'])
            if v['eyes'].isdigit() and v['eyes'] not in eyes:
                E.append((i, f'{w}\'s eyes are meant for {v["to"]}, and go to "{eyes}"'))
            elif want and not any(q in eyes for q in want):
                E.append((i, f'{w}\'s eyes are meant for {v["to"]}, and go to "{eyes}"'))
            if v['since'] >= 0 and not set(re.findall(r'[a-z]+', feels)) & set(READS.get(v['feels'], v['feels']).split()):
                Q.append((i, f'{w} is meant to be {v["feels"]}, and reads as "{feels}"'))
            for k in v['has']:
                if not any(q in has for q in (k, *ALSO.get(k, '').split())) or 'no idea' in has:
                    G.append((i, f'{w} holds a {k}, and it reads as "{has}"'))
                elif 'think so' in has:
                    G.append((i, f'{w}\'s {k} reads only just: "{has}"'))
        seen = sum(any(v['who'] == w for v in m.values()) for m in M)
        for K, need in ((E, max(2, (seen + 1) // 2) if seen > 1 else 1), (G, 1)):
            if len({i for i, _ in K}) >= need:
                out.append(K[0][1] + (f' ({len(K)} of 3 moments)' if len(K) > 1 else ''))
        by = {}
        for i, q in Q:
            by.setdefault(q.split(', and')[0], []).append((i, q))
        for q, K in by.items():                                                              # a feeling counts as missed when no moment that has it reads
            if len(K) == sum(1 for m in M for v in m.values() if v['who'] == w and q.endswith('to be ' + v['feels']) and v['since'] >= 0):
                out.append(K[0][1])
    for q, name in (('FITS', 'a face does not fit the words'), ('HUNT', 'the point of the shot had to be hunted for')):
        v = A.get(q, '')
        if v and v.lower().startswith('no' if q == 'FITS' else 'yes'):
            out.append(f'{name}: {v}')
    if re.search(r'\bhard\b|can.t', A.get('WORDS', '')):
        out.append(f'lettering: {A["WORDS"]}')
    if A.get('TWICE') and not re.match(r'(nothing|none)\b', A['TWICE'], re.I):
        out.append(f'looked at twice: {A["TWICE"]}')
    return out


def read(film):
    import film_plan as FP
    F, home = FP.Film(film), _home(film)
    n = max([int(q[1:-5]) for q in os.listdir(home) if re.fullmatch(r'r\d+\.json', q)], default=0)
    path = os.path.join(home, f'r{n}', 'result.md')
    if not n or not os.path.exists(path):
        raise SystemExit('stranger: no answer yet')
    J, A = json.load(open(os.path.join(home, f'r{n}.json'))), parse(open(path, encoding='utf-8').read())
    kept = os.path.join(home, 'answers.json')
    was, total = (json.load(open(kept)) if os.path.exists(kept) else {}), 0
    for i, j in enumerate(J, 1):
        s = next((s for s in F.D['shots'] if s['name'] == j['shot']), None)
        if s is None or i not in A or not A[i]['people'] and s['people']:
            print(f'shot {j["shot"]}: NOT ANSWERED (ask the same helper to finish)')
            continue
        D = differ(F, s, j['T'], A[i])
        total += len(D)
        for q in D:
            print(f'shot {j["shot"]} ({j["T"][0]:.1f} to {j["T"][-1]:.1f} s): {q}')
        was[j['shot']] = dict(key=j['key'])
    json.dump(was, open(kept, 'w'), indent=1)
    print(f'stranger: {total} differences in {len(J)} shots; look at each one before changing anything')


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == 'pack':
        pack(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 3 and sys.argv[1] == 'read':
        read(sys.argv[2])
    else:
        raise SystemExit(__doc__)
