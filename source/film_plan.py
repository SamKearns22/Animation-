#!/usr/bin/env python3
"""MAP  film_plan: A FILM FROM ITS WORDS (cost cutting step I; Sam's Y 23 Dec, "I'd start now" 24 Dec). The one road for a new film: its people file, its places file and its shot plan are
read here, joined, and given to film_engine; nothing is joined by hand. The film's own code is `import film_plan; film_plan.film(globals(), 'NAME')` and nothing else.

    python3 source/film_plan.py new NAME                  source/NAME.py and its three text files, copied from the template
    python3 source/film_plan.py faults NAME               seconds: every word, place, reach, walk and size in the plan that cannot be drawn as written, by line number; and how big each face will be, beside films Sam liked
    python3 source/film_plan.py times NAME                every shot, line and key with its time in film seconds, once the takes are in
    python3 source/NAME.py cast | stills | check | final  as every film (main())

THE PLAN, story/NAME-plan.txt ('#' starts a comment; a key's parts are split by ' | ')
    look: smooth | rough                              never in a new film: it has the house look by itself (rustic.py, houseline.py). Only the films in rustic.KEPT keep the look they were passed with
    pace: 1.1                                         how many times faster than it is drawn the finished film plays (finish.py; voices keep their pitch). Left out: our standard, 1.2 (subtitles.SPEED; Sam, 27 Dec). Any other speed only for a film Sam has HEARD at it with his own voice: 1.43, picked on a silent copy, "loses the character"
    hook: WORDS | y 880, tilt -7                      Sam's Hook Text
    line 1 A: What A says. | at 0.3, takes 2.1        (`line 1 A to B:` when it is not said to whoever spoke before) a line: at a TIME, or `after .4` (seconds after the line before; .35 if left out). takes: only until Sam's recording
                                                      (source/audio/NAME-1.m4a, or `audio X`) is there. `off`: laid over the picture: nobody seen says it (he may be in the shot, his mouth shut). `pauses .4`: the silence round his words is cut off and any longer pause between them closed to .4 s. `voice .55`: his first word is HEARD at .55 s; the recording's own silence before it is cut off (`at` places the recording, silence and all)
    song: auld-lang-syne | from 28.34, fade 2.5       one piece of music all through, from there in the track, faded out at the end (source/audio/NAME.m4a, its words' times in NAME.words.json, its beats in NAME.beats.json: songs.py)
    line 1 A+B+C: The words. | at 0, takes 7.8, sung  a line of the song, sung by all of them together: their mouths go by the track's own words; a held note is a held vowel. The track itself is laid once, whole (`song:`), so nothing is cut in it
    sound: glass smash | at TIME, gain .8             an effect from the store by name or number (`sounds.py find`), or a FILE; its real start on the TIME
    music: FILE | from TIME, to TIME, gain .8, skip 3  a piece of music (source/audio) under a stretch of the film: its very first instant on the first TIME (`sound:` lines a file up by its
                                                      first LOUD moment, which starts a quiet opening many seconds early), stopped dead on the second. `skip`: seconds of its front left out (whole bars, when a shot gets shorter)
    effects: under the voices                         a bang still hits at full force, then drops well under whoever is speaking (audiokit.give_way): in the template, so every new film has it
    ## shot NAME: to TIME                             a shot; it starts where the one before ends. The last is `to end +.8` (end: the end of the last line)
    join: later                                       time has passed since the shot before (else everybody carries straight on over the cut: playing.py)
    view: V                                           a camera of story/NAME-places.txt (the set, in metres)
    voice: over                                       a line runs on over this shot like a voice over a picture: whoever is seen keeps his mouth shut and does not act it (a cutaway in the middle of his own line)
    people: A, B                                      who is in it. Where they stand carries on from the shot before
    camera: whole A B | chest B from TIME over .6     view (as the places file has it), or whole / knees / waist / chest / face of these people; `follow` keeps with them; `on the keyboard, the near can high .7`: close on things (or people), the picture .7 m tall; `view 1.1 times at 521 1010`: the view, that much nearer, its middle there
    A: at -0.45 3.2, faces B                          a mark: metres across and away on the PLACE'S OWN PLAN, as in the places file (with the camera at 0 0 that is also across and away from the camera) (, up .18: on a stage). faces us, away, left, right (`faces left, turned in`: side on but turned a little towards us, standing), or a person
    A looks: at B | us from TIME                      also down, reading (the head bowed over a page), up, left, right, up left, up right, crossed (his eyes go in to his nose), or a thing's name. Leave it out: a speaker looks at whom he speaks to, the others at the speaker; `speaker`: back to that
    A face: furious | smug big from TIME                actingset's feelings, slight / clear / big; `calm`; `shut`: eyes closed; or one of this person's own looks (looks=dict(...) in references/faces/NAME/trace.py: Charles has warm, grave, sour, betrayed, unimpressed, shout)
    A arms: folded | R chin L support by TIME         blocks_poses' places by name; hang, folded, hips, thinking, lap, clasped, behind ...
    A hand R: on the table by TIME fast | rest by T   a hand put ON a thing of the set (`on the table .16`: that far out from his middle; .24 left out, and sat at a desk facing us 0, so that his forearm lies along it and is no stump; `.16 .12`: and that far on to it from his side), on a person (`on B`: the near shoulder), `in B's L`: hand in hand, or `to X Y` (metres from between the feet)
                                                      `on the rail .42`: aboard a boat, the hand on her rail, .42 m ahead of him, and it stays on it as she pitches
    A leans: 7 | 19 from TIME                         the body forward from the hips, degrees (30 at most, minus is back), the feet where they are: over a desk, his weight on his hands; sat, his back goes forward (from the side)
                                                      (`arms:` while a hand lies on a thing: it goes from there to the gesture, and `hang` takes it back there)
    A points: R at the notice from TIME               the finger on a thing beside him, the arm at its real length, laid over the thing; `nothing from TIME`: down again
    A shuffles: some from TIME by TIME                restless: his weight goes from foot to foot at his own uneven pace (no two people in step), feet planted; `big`, `slight`
    A sways: some from TIME by TIME                   side to side with the song (`song:`), two beats each way, everybody the same way at the same time; feet planted; `big`, `slight`; `other way`: he starts to the other side
    A shrugs: at TIME | slight at TIME                the shoulders up, held a moment and dropped (.8 s), the head over to one side with them; stood or sat; a hand on a desk stays where it is
    A laughs: from TIME by TIME                       his shoulders shake and his head goes back, in bursts with a breath between, everybody at their own pace; give him the face as well (`face: joyful big`). `slight`: a chuckle
    A sighs: at TIME                                  a breath in, the shoulders up; out, and they stay dropped
    A lit: .5 from TIME by TIME                       in a place gone dark (`changes: ... dark`), a light of the scene falls on him: 0 as dark as everybody, 1 as by day
    A nods: at TIME (sized to the shot by itself)     A turns: 12 from TIME (the head, degrees, 25 at most; + is to the right of the picture); `left` | `right`: right round, drawn side on; `in` (his body side on): his face turned in to a three-quarter view, so that it can be read while he watches
    A shakes: at TIME | slight at TIME | big at TIME  no: the head goes side to side and settles (1.6 s; sized by itself; slight: a small 'no idea'; big: for a face under about 200 dots tall, whose plain shake a phone hardly shows). It reads from the front, and side on with `turns: in`; from the side and behind the film says so
    A holds: R mug from TIME | nothing from TIME      blocks_flat's held things (`both paper`: one page in both hands). In the middle of a shot it is fetched from the nearest table and put back on one, or handed over (B holds it from then)
                                                      `R card tidebell` | `R slab goldhorn shown` (shown: turned to us) | `L binder` | `both binder open` (`open shown`: its pages to us): cards.py
    A walks: from -2 3.2 to -0.45 3.2, from TIME      also runs. `by TIME`: he arrives then. The pace comes from the way and the time; feet stay planted
    A plays: aeroplane | dive from "action"           flies a toy (toys.py; standing, facing us): one arm up, a toy missile in coaxing swoops; `toys big | hit from TIME`: a missile chasing a drone, on his toes; `press | serious from "luckily" | play from TIME`: the official while he speaks, a boy between sentences (toys.py); `toys sat` or `toys held` (sat down); `nothing from TIME`. Eyes, head and the hands that hold toys are the move's own
    A sits: 0.46 on a chair | stands from TIME        the seat's height; `on a chair`: the kit's chair is drawn under them (a bench or throne of the set needs none). Also `in an armchair`, `on a sofa, left end`, `an office chair`, `a bar stool`,
                                                      `a throne`, `on the floor, cross-legged` (`legs out`), `on B's lap`; after a comma: slumped, leaning back, legs crossed, ankle on knee, ankles crossed, knees together, knees apart (seated.py)
    A lap: book | nothing from TIME                   what is on his lap (shut book, paper, papers, clipboard, phone, mug, cat); put there from his hand, and picked up into it before he gets up
    A types: from TIME by TIME                        (`hard from TIME`: big stabs without a stop, for a close look at the hands) two fingers jabbing a keyboard his hands are already `on the keyboard`: a jab or two a word, in step with what he says then, and still in his pauses
    crowd: looks at B | opposition jeers from TIME    a place with a crowd of its own (house of commons): left out, they look at whoever speaks. `government`, `opposition` or nobody named: everybody; `jeers .45`: that share of them joins in,
                                                      arms and papers up; `some rise`: a few get to their feet; `calm from TIME`. Whoever is in `people:` has left their seat in the crowd
    A topples: left from TIME                         sat on a chair, facing us: he goes over sideways, chair and all, by weight (blocks_topple); left or right of the picture. He stays down till the cut
    A does: stumble from TIME                         any blocks_acts act, or `dance disco`; it starts where he stands, and where it ends is where he is
    A does: trip, gets up from TIME                   a fall (blocks_falls: slip, rug_pull, face_plant, fall_back, trip, shoved, shoved_on, faint, off_chair, down_steps), then any of: bounce, gets up, loses glasses, drops mug, quiet. Its thud is laid by itself
    A does: haul                                      (from the cut) hauls on a rope that runs out of the picture ahead of him: heels dug in, heaves, dragged a step (blocks_haul); `haul, gives way`: it comes loose and he goes back over his heels.
                                                      Tied to an animal, car or boat we see: the film's extra() calls blocks_haul.haul with where the knot is
    A rides: the trolley                              laid on it (a trolley of places_medical), side on or from its foot, and goes where it goes: no mark, no sits; face, looks and lines as anybody
    A rides: the lifeboat                             aboard a boat of places_sea: his ordinary mark (and sits), as if it lay where the set file has it; he goes up, down and along with it
    camera turns: 0 to 180, from TIME by TIME                 (of the shot) the lens turns on the spot, degrees to the right of the way the view faces: a whip pan, with its streaks
    camera travels: village on farage from 0 by 3 | close on farage from 3.2 by 4.6      (of the shot) the camera itself moves through the place, from the shot's `view:` to the next one named, softly out and in: what is near
                                                      goes by, as it would. `on SOMEBODY`: whoever it is going towards; they slide straight from where the one view has them to where the next does. The views are of one place, facing one way
    rolls: the trolley from 0 6 to 0 3, from TIME by TIME      (of the shot, not of a person) a thing of the set moves over the floor, at one pace; `slowing`: it rolls to a stop
    changes: the doors swing 0 0 to 88 84, from TIME by TIME   (of the shot) a number of a thing of the set goes from one to another (doors that swing; `evenly`: at one pace, not eased). Whoever is further off than `swing doors` is seen through them
  Nothing goes through anything, vanishes or pops up: physical.py puts the plan right by itself and says so (`DONE FOR YOU`), or says it cannot (`CANNOT`), whenever the film's stills, check or video are made
  TIME: seconds of the film; "word" (or "two words") as it is said; line 2 (its start), line 2 end; start, cut (this shot's); end; each may have +0.2 or -0.2.  from: it begins then. by: it is done then.

HOW  Film(name) .. the text read (parse) and timed (when) | state(t) .. everything that is on the drawing at t: camera, people, each one's frame | paint(state) .. the picture, through places.paint_with, so sets,
  people and things go far to near by their metres; the ONE place people are drawn (blocks_people.draw), so what the clipping tools build there reaches every film | key(t) .. a fingerprint of what is on that drawing
  (film_engine keeps a drawing until ITS fingerprint changes: a changed line of the plan redraws only the drawings it changes) | faults() .. what cannot be drawn as written | film(g, name) .. a film module's names
  THE FILM'S LIST .. every thing drawn (held, sat on, of the set, laid in by extra) gets its row in notes/FILM.md "Plan extras", with its real size, by itself (proprows): `DONE FOR YOU`, or `CANNOT TELL` what it is
  EXTRA .. a film may add extra(t) -> [(metres from the camera, draw(img), anything that tells one drawing from the next)] for what the plan has no words for yet (a fight, a crowd, a car)
"""
import hashlib
import json
import math
import os
import re
import sys
from functools import lru_cache

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import body as B                 # noqa: E402  the page: canvas, camera
import blocks_people as P        # noqa: E402  the flat people
import blocks_poses as PO        # noqa: E402
import places as PL              # noqa: E402  the sets, in metres
import physical as PH            # noqa: E402  nothing through anything, nothing gone or there all at once
import playing as PY              # noqa: E402  who looks at whom, the joins, the acting
import seated as SI               # noqa: E402  the ways of sitting, the seats, what is on a lap

FPS = 12
TITLE = ()                       # no title card: the house rule since 15 Oct (Dumbsday lessons 3, Sam's Y 20 Dec)
FRAMES = dict(whole=1.24, knees=.88, waist=.68, chest=.54, face=.42)     # how much of a standing person's height the picture's height shows
CROWN = .17                      # the top of the head this far down the picture (under TikTok's own bar)
STUMP = .8                     # a forearm laid on a desk shows at least this share of its length to the lens, or it reads as a stump (Sam, 2 Jan: Trump's showed 11 of 28 cm)
WALK = dict(walks=('walk', .65, 1.45), runs=('run', .7, 1.35))           # the recording, and how much slower or faster than life it may go
SWINGS = ((0., 0.), (3 / 12, 1.), (7 / 12, -.9), (11 / 12, .65), (15 / 12, -.4), (19 / 12, 0.))      # a head shake: seconds, how far; eased from one to the next, so it starts, turns and stops softly
SHAKE = 2.2
LEAD = .25                       # s: a walk's first foot comes up off the floor before the walk's own time (blended while already going, that foot slid half a metre: 24 Dec)
NUM = r'-?\d*\.?\d+'
SIDES = dict(us='front', away='back', left='left', right='right')
CHAN = ('looks', 'face', 'arms', 'hand R', 'hand L', 'nods', 'shakes', 'turns', 'holds', 'walks', 'runs', 'sits', 'lap', 'does', 'topples', 'types', 'leans', 'lit', 'points', 'shuffles', 'sways', 'sighs', 'shrugs', 'laughs', 'plays')


class Bad(ValueError):
    pass


def smooth(u):
    u = float(np.clip(u, 0, 1))
    return u * u * (3 - 2 * u)


# ------------------------------------------------------------------------------------------------ the words of the plan
def split(s, by):
    """Split at `by` outside quotes."""
    q = re.sub(r'"[^"]*"', lambda m: '\0' * len(m.group()), s)
    out, i = [], 0
    for m in re.finditer(by, q):
        out.append(s[i:m.start()])
        i = m.end()
    return [x.strip() for x in out + [s[i:]]]


def keys(s):
    """'folded | hips from "reply" over .4' -> [dict(what, frm, by, over, pace)]"""
    out = []
    for part in split(s, r'\|'):
        k = dict(what=part, frm=None, by=None, over=None, pace=None)
        for w in ('fast', 'slow'):
            if re.search(rf'\s{w}$', k['what']):
                k['what'], k['pace'] = k['what'][:-5].strip(), w
        a = split(k['what'], r'\sover\s')
        if len(a) == 2:
            k['what'], k['over'] = a[0], float(a[1])
        for w, n in (('by', 'by'), ('from', 'frm')):
            a = split(' ' + k['what'], rf'\s{w}\s')
            if len(a) > 1 and not (w == 'from' and re.match(rf'{NUM}\s+{NUM}', a[-1])):
                k['what'], k[n] = f' {w} '.join(a[:-1]).strip(), a[-1]
        out.append(k)
    return out


def parse(text):
    """The plan as written: dict(hook, lines [dict], sounds, shots [dict(name, to, view, people, camera, marks, acts)]). Every part keeps its line number."""
    D = dict(look=None, pace=None, hook=None, song=None, lines=[], sounds=[], music=[], shots=[])
    shot = None
    for n, raw in enumerate(text.splitlines(), 1):
        s = re.sub(r'(^|\s)#(?!#).*$', '', raw).strip() if not raw.startswith('##') else raw.strip()
        if not s:
            continue
        bad = lambda why: Bad(f'line {n}: {why}: {s}')               # noqa: E731
        m = re.match(r'##\s*shot\s+(.+?)(?:\s*\([^)]*\))?\s*:\s*to\s+(.+)$', s)
        if m:
            shot = dict(name=m.group(1).strip(), to=m.group(2).strip(), n=n, view=None, people=None, camera=None, join=None, crowd=None, marks={}, acts=[], rides={}, rolls=[], changes=[])
            D['shots'].append(shot)
            continue
        if ':' not in s:
            raise bad('not a line of the plan (a name, a colon, what)')
        head, val = (x.strip() for x in s.split(':', 1))
        m = re.match(r'line\s+(\d+)\s+(\S+)(?:\s+to\s+(\S+))?$', head)
        if m:
            words, *opt = split(val, r'\s\|\s')
            who, *also = m.group(2).split('+')
            ln = dict(no=int(m.group(1)), who=who, also=also, to=m.group(3), text=words, at=None, after=.35, takes=None, audio=None, voice=None, off=False, sung=False, n=n)
            for o in split(opt[0], ',') if opt else ():
                k, _, v = o.partition(' ')
                if k in ('off', 'sung'):
                    ln[k] = True
                elif k in ('at', 'after', 'takes', 'audio', 'pauses', 'voice') and v:
                    ln[k] = v if k in ('at', 'audio') else float(v)
                else:
                    raise bad(f'"{o}" is not at, after, takes, audio, pauses, voice, sung or off')
            if ln['sung'] and (D['song'] is None or not ln['takes']):
                raise bad('a sung line needs the song above it (`song: NAME | from 28.34`) and how long it lasts (`takes 5.6`)')
            if also and not ln['sung']:
                raise bad('several people on one line: only for a line of a song (`sung`)')
            if any(q['no'] == ln['no'] for q in D['lines']):
                raise bad(f'line {ln["no"]} is there twice')
            D['lines'].append(ln)
        elif head == 'song':
            words, *opt = split(val, r'\s\|\s')
            o = dict(x.split(' ', 1) for x in split(opt[0], ',')) if opt else {}
            if set(o) - {'from', 'fade'}:
                raise bad('`song: NAME | from 28.34, fade 2.5`')
            D['song'] = dict(name=words, frm=float(o.get('from', 0)), fade=float(o.get('fade', 0)), n=n)
        elif head == 'effects':
            if val.strip() != 'under the voices':
                raise bad(f'"effects: {val}" is not `effects: under the voices`')
            D['under'] = True
        elif head == 'look':
            if val not in ('smooth', 'rough'):
                raise bad('no look line: every new film has the house look (rustic.py)')
            D['look'] = val
        elif head == 'pace':
            if not re.fullmatch(NUM, val) or not 1 <= float(val) <= 2:
                raise bad('`pace: 1.1` (1 to 2 times faster than drawn), or no pace line (our standard: subtitles.SPEED)')
            D['pace'] = float(val)
        elif head == 'hook':
            words, *opt = split(val, r'\s\|\s')
            D['hook'] = (words, {k: float(v) for k, v in (o.split() for o in (opt[0].split(',') if opt else ()))})
        elif head == 'sound':
            words, *opt = split(val, r'\s\|\s')
            o = dict(x.split(' ', 1) for x in split(opt[0], ',')) if opt else {}
            if 'at' not in o:
                raise bad('a sound needs its time (| at TIME)')
            D['sounds'].append(dict(file=words, at=o['at'], gain=float(o.get('gain', 1.)), n=n))
        elif head == 'music':
            words, *opt = split(val, r'\s\|\s')
            o = dict(x.split(' ', 1) for x in split(opt[0], ',')) if opt else {}
            if not {'from', 'to'} <= set(o) or set(o) - {'from', 'to', 'gain', 'skip'}:
                raise bad('`music: FILE | from TIME, to TIME, gain .8`')
            D['music'].append(dict(file=words, frm=o['from'], to=o['to'], gain=float(o.get('gain', 1.)), skip=float(o.get('skip', 0)), n=n))
        elif shot is None:
            raise bad('before the first shot only look, pace, hook, line, sound and music')
        elif head == 'view':
            shot['view'] = val
        elif head == 'join':
            if val != 'later':
                raise bad('`join: later` (time has passed), or no join line')
            shot['join'] = val
        elif head == 'voice':
            if val != 'over':
                raise bad('`voice: over` (the line is only heard in this shot), or no voice line')
            shot['voice'] = val
        elif head == 'people':
            shot['people'] = [x.strip() for x in val.split(',') if x.strip()]
        elif head in ('camera', 'crowd'):
            shot[head] = (n, val)
        elif head == 'changes':
            m = re.match(rf'(.+?)\s+([a-z]+)\s+({NUM}(?:\s+{NUM})*)\s+to\s+({NUM}(?:\s+{NUM})*)\s*(?:,\s*(.*))?$', val)
            if not m or len(m.group(3).split()) != len(m.group(4).split()):
                raise bad('`changes: THING WORD NUMBERS to NUMBERS, from TIME by TIME`')
            shot['changes'].append(dict(thing=m.group(1), word=m.group(2), a=[float(q) for q in m.group(3).split()], b=[float(q) for q in m.group(4).split()], rest=m.group(5) or '', n=n))
        elif head == 'camera turns':
            m = re.match(rf'({NUM})\s+to\s+({NUM})\s*(?:,\s*(.*))?$', val)
            if not m:
                raise bad('`camera turns: DEGREES to DEGREES, from TIME by TIME` (added to the way the view faces)')
            shot['turns'] = dict(a=float(m.group(1)), b=float(m.group(2)), rest=m.group(3) or '', n=n)
        elif head == 'camera travels':
            shot['travels'] = dict(val=val, n=n)
        elif head == 'rolls':
            m = re.match(rf'(.+?)\s+from\s+({NUM})\s+({NUM})\s+to\s+({NUM})\s+({NUM})\s*(?:,\s*(.*))?$', val)
            if not m:
                raise bad('`rolls: THING from X D to X D, from TIME by TIME`')
            shot['rolls'].append(dict(thing=m.group(1), a=(float(m.group(2)), float(m.group(3))), b=(float(m.group(4)), float(m.group(5))), rest=m.group(6) or '', n=n))
        else:
            who, _, ch = head.partition(' ')
            if not ch:
                m = re.match(rf'at\s+({NUM})\s+({NUM})', val)
                if not m:
                    raise bad('a mark is `at ACROSS AWAY` in metres')
                mk = dict(x=float(m.group(1)), d=float(m.group(2)), up=0., faces=None, n=n)
                for o in filter(None, (q.strip() for q in val[m.end():].split(','))):
                    k, _, v = o.partition(' ')
                    if k == 'faces' and v:
                        mk['faces'] = v
                    elif k == 'up' and v:
                        mk['up'] = float(v)
                    elif o == 'turned in':
                        mk['turned'] = True
                    else:
                        raise bad(f'"{o}" is not faces, turned in or up')
                if mk['faces']:
                    mk.setdefault('turned', False)                    # a new way of facing is square again unless it says so
                if mk.get('turned') and mk['faces'] in ('us', 'away'):
                    raise bad('`turned in` goes with faces left, faces right or faces somebody: side on, turned a little towards us')
                shot['marks'][who] = mk
            elif ch == 'rides':
                shot['rides'][who] = (n, val)
            elif ch in CHAN:
                shot['acts'].append(dict(who=who, ch=ch, val=val, n=n))
            else:
                raise bad(f'"{ch}" is not one of: {", ".join(CHAN)}')
    if not D['shots']:
        raise Bad('the plan has no shot (## shot NAME: to TIME)')
    return D


def closed(v, most, path):
    """(A take with the silence before its first word and after its last cut off, and every pause inside it longer than `most` seconds closed to that; its words' times in it). Never a word lost: only the
    middle of a silence goes."""
    import audiokit as MA
    import words as W
    n, S, k = MA.SR, MA.pauses(v, .12), int(.012 * MA.SR)
    keep = [[max(0., S[0][0] - .05), S[0][1]]]
    for (a, b), (c, d) in zip(S, S[1:]):
        if c - b > most:
            keep[-1][1] = b + most * .6
            keep.append([c - most * .4, d])
        keep[-1][1] = d
    keep[-1][1] = min(len(v) / n, keep[-1][1] + .14)
    out, was, now = [], [], [0.]
    for a, b in keep:
        q = v[int(a * n):int(b * n)].copy()
        q[:k] *= np.linspace(0, 1, k)
        q[-k:] *= np.linspace(1, 0, k)
        out.append(q)
        was += [a, b - 1e-4]
        now += [now[-1] + len(q) / n - 1e-4, now[-1] + len(q) / n]
    at = lambda t: float(np.interp(t, was, now[:len(was)]))                                    # noqa: E731
    words, off = [[] for _ in S], lambda q, s: max(0., s[0] - q, q - s[1])                      # noqa: E731
    heard = []
    for x, y, w in W.times(path):                                                              # ('so', '-called') is one word
        if w.startswith('-') and heard:
            heard[-1] = (heard[-1][0], y, heard[-1][2] + w)
        elif heard and y - x < .03 and heard[-1][1] - heard[-1][0] > .2:                      # heard with no time of its own ("of England,"): it was said in the time of the word before, shared by their letters
            p, q, u = heard[-1]
            k = p + (q - p) * len(plain(u)) / max(1, len(plain(u)) + len(plain(w)))
            heard[-1:] = [(p, k, u), (k, q, w)]
        else:
            heard.append((x, y, w))
    for w in heard:                                                                    # a heard word's time is up to .4 s out beside a silence: each stretch of talk has its own words, spread from its start to its end
        words[min(range(len(S)), key=lambda i: off((w[0] + w[1]) / 2, S[i]))].append(w)
    said = []
    for (a, b), ws in zip(S, words):
        if ws:
            ws = [(max(p, a), max(q, a + .04), w) for p, q, w in ws]                    # the listener starts a line's first word in the silence before it ("Good" 1.07 s early: Christmas Preach, 27 Dec), which squeezed every word after it late
            c, d = ws[0][0], ws[-1][1]
            said += [(at(a + (p - c) / (d - c) * (b - a)), at(a + (q - c) / (d - c) * (b - a)), w) for p, q, w in ws]
    if said and not words[-1] and S[-1][1] - S[-1][0] >= .08:                          # a last syllable after a small gap ("Christ-mas") belongs to the last word: his mouth says it too
        said[-1] = (said[-1][0], at(S[-1][1]), said[-1][2])
    return np.concatenate(out), said


def plain(w):
    return re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'"))


# ------------------------------------------------------------------------------------------------ walks, acts, faces
@lru_cache(64)
def _walk(who, kind, way, secs):
    """(frames 24 a second with the ground taken out of them, how far along each is 0 to `way`), started and ended with the feet together. secs None: his own pace."""
    import blocks_acts as AC
    import blocks_moves as M
    rec = WALK[kind][0]
    apart = lambda f: (lambda J: abs(J['anL'][2] - J['anR'][2]))(B_.joints(who, f))                     # noqa: E731
    pace = 1.
    for _ in range(3):
        m = AC._recorded(who, rec, slow=pace)
        m = AC.looped(m.plain() if rec == 'walk' else m, (secs or way / .9 * pace) + 1.6 * pace, lo=.8 * pace if rec == 'walk' else .45, hi=1.5 * pace)
        F = M.fit(who, m)
        z = np.array([f['root'][2] for f in F])
        gap = np.array([apart(f) for f in F])
        shut = [i for i in range(2, len(F) - 2) if gap[i] <= gap[i - 2:i + 3].min() and gap[i] < .35 * gap.max()] or [0]
        a = shut[0]
        b = min((i for i in shut if i > a), key=lambda i: abs(z[i] - z[a] - way), default=len(F) - 1)
        took = (b - a) / 24.
        if secs is None or abs(took / secs - 1) < .02:
            break
        pace *= secs / took
    for _ in range(3):                                                                       # his stride made longer or shorter until the steps come to the way; the feet are nailed again each time (spread over
        r = way / max(z[b] - z[a], .01)                                                      # the ground afterwards, a standing foot slid up to 16 cm: 24 Dec)
        if abs(r - 1) < .004:
            break
        m.root = np.array(m.root, float)
        m.root[:, 2] = m.root[0, 2] + (m.root[:, 2] - m.root[0, 2]) * r
        F = M.fit(who, m)
        z = np.array([f['root'][2] for f in F])
    go = (z[a:b + 1] - z[a]) * (way / max(z[b] - z[a], .01))
    out = []
    for f in F[a:b + 1]:
        f = dict(f, R=np.array(f['R']), root=np.array(f['root'], float) * [1, 1, 0])
        out.append(f)
    n = int(round(secs * 24.)) + 1 if secs else len(out)
    if n != len(out) and .7 < n / len(out) < 1.45:                                           # whole strides only come near the time asked for: the last bit is his pace (two people beside one trolley fell half a second apart, 25 Dec)
        q = np.linspace(0, len(out) - 1, n)
        out, go = [out[int(round(v))] for v in q], np.interp(q, np.arange(len(go)), go)
    return out, go, pace


import houseline                  # noqa: E402  the one line
import rustic                     # noqa: E402  the paper look
import blocks_body as B_         # noqa: E402  (after the page's own B)


def between(a, b, u):
    """Frame a on its way to frame b, bone by bone."""
    import blocks_moves as M
    if u <= 0:
        return a
    if u >= 1:
        return b
    R = np.einsum('bij,bjk->bik', a['R'], M.expR(M.logR(np.einsum('bji,bjk->bik', a['R'], b['R'])) * u))
    return dict(b, R=R, root=np.asarray(a['root'], float) * (1 - u) + np.asarray(b['root'], float) * u)


@lru_cache(64)
def _act(who, name, view):
    import blocks_acts as AC
    if name.startswith('dance '):
        import blocks_dance as DA
        return dict(F=DA.dance(name[6:], who), view='front')
    return AC.act(name, who, 'left' if view == 'left' else 'right')




def feel(words, own=None):
    """'smug big' -> the traced head's own values (actingset's passed feelings; the turning into them is Dumbsday's, looked at there on eleven people).
    own: this person's own looks by name (P['looks'] in their trace), read before the shared feelings. `voice`: how far the words open his jaw in it: a third through shut teeth, a third more in a shout."""
    import actingset as AS
    w = words.split()
    if own and words.strip() in own:                                                           # a look of his own with more than one word (`toy big`)
        return dict({q: v for q, v in own[words.strip()].items() if q != 'look'}, voice=1.)
    if own and w and w[0] in own and len(w) < 3:
        big = dict(slight=.55, clear=1., big=1.2).get(w[1] if len(w) == 2 else 'clear')
        if big is None:
            raise Bad(f'"{w[1]}" is not slight, clear or big')
        ex = {q: 1 + (v - 1) * big if q == 'lids' else v * big for q, v in own[w[0]].items() if q != 'look'}      # his eyes go where the plan sends them
        return dict(ex, voice=.33 if ex.get('clench') else 1.3 if ex.get('jaw', 0) >= 1 else 1.)
    if not w or w[0] in ('calm', 'neutral'):
        return {}
    if w[0] == 'shut':                                                                       # eyes closed, the face at rest
        return dict(blink=1.)
    if w[0] not in AS.FEELINGS or len(w) > 2:
        raise Bad(f'no feeling "{words}" (calm, shut, {", ".join([*(own or {}), *AS.FEELINGS])}; slight, clear or big)')
    try:
        sp = AS.feeling(w[0], (w[1] if w[1] in AS.STRENGTH else float(w[1])) if len(w) == 2 else 'clear')
    except ValueError:
        raise Bad(f'"{w[1]}" is not slight, clear or big')
    two = lambda v: v if isinstance(v, (tuple, list)) else (v, v)                      # noqa: E731
    mid = lambda k: float(np.mean(two(sp.get(k, 0))))                                   # noqa: E731
    c = mid('corners') + .35 * abs(mid('smirk'))
    f, b = mid('frown'), two(sp.get('brow_up', 0))
    ex = dict(smile=float(np.clip(c * (.95 if c > 0 else .6), -.9, 1.3)), lids=float(np.clip(1 - .62 * mid('lid4') + .8 * mid('wide'), .82, 1.4)), squint=min(.25, mid('squint')), jaw=.8 * mid('jaw'),
              frown=min(1.1, f * 8) if f > 0 else 0., worry=min(1.7, -f * 11) if f < 0 else 0., browR=float(b[0]) * 11, browL=float(b[1]) * 11, gaze=float(np.clip(.55 * mid('gaze_dy'), -1, 1)))
    if sp.get('sing_smile') and c > .5:
        ex.update(jaw=ex['jaw'] + .30, wide=.75, lip_up=.35)
    return ex


# ------------------------------------------------------------------------------------------------ the film
class Film:
    FPS = FPS
    rendering = False                # a whole video is being made (main): a crowd is drawn a shot at a time

    def __init__(self, name, plan=None, people=None, places=None):
        """plan, people, places: the texts themselves (tests); None: the film's files in story/."""
        import mouths
        import words as HW
        self.name = name
        read = lambda kind: open(os.path.join(ROOT, 'story', f'{name}-{kind}.txt'), encoding='utf-8').read()          # noqa: E731
        self.text = read('plan') if plan is None else plan
        self.D = parse(self.text)
        self.folk = P.PF.parse(read('people') if people is None else people)
        try:
            self.cast = P.cast(name, people)
        except ValueError as e:                                                             # the people file's own words
            hint = f' (a woman: {", ".join(P.SH.WOMEN)}; a man: {", ".join(P.SH.MEN)})' if 'no such shape' in str(e) else ''
            raise Bad(f'the people file, {e}{hint}') from None
        self.sets = PL.parse(places) if places is not None else PL.load(name)
        self.pieces = lru_cache(None)(lambda v: PL.pieces(self.sets, v))
        for w in {w for s in self.D['shots'] for w in [*(s['people'] or ()), *s['marks']]} | {w for q in self.D['lines'] for w in (q['who'], *q['also'])}:
            who = next((p.kind['member'] for v in self.sets['views'] for p in self.pieces(v) if 'member' in p.kind), None) if w not in self.cast else None
            if who and who(w):                                                               # one of the place's own crowd, by their name in it (mp214)
                self.cast[w] = P.B.CAST[w]
        self.moved, self.blocked, self.kept = {}, {}, {}                                     # physical: marks put on clear floor, marks that could not be, and what it works out once
        self._time_lines()
        self._time_shots()
        self.lines = [dict(who=q['who'], also=q['also'], sung=q['sung'], to=q['to'], text=q['text'], start=q['start'], end=q['end'], audio=q['audio'], no=q['no'], off=q['off'], _voice=q['_voice'], _stretches=q['_stretches'],
                           _dur=q['end'] - q['start'], _pace=self.D['pace'], **({'words': q['heard'], '_said': q['_said']} if q.get('_said') else {'guess': q['heard']} if q['_voice'] is None else {})) for q in self.D['lines']]
        self.track = {w: [(a + q['start'], b + q['start'], sh) for q in self.lines if w in (q['who'], *q['also']) for a, b, sh in (HW.track(q['_said']) if q.get('_said') else mouths.track(q['text'], q['_stretches']))] for w in self.cast}
        self._tracks()

    # -------------------------------------------------------- times
    def _time_lines(self):
        import audiokit as MA
        self.sr, t = MA.SR, 0.
        self.song = None
        if self.D['song']:
            import songs
            self.song = songs.Song(**{k: v for k, v in self.D['song'].items() if k != 'n'})
        for i, q in enumerate(self.D['lines']):
            both = [f'{self.name}-{q["no"]}', f'{self.name}-{q["no"]}'.replace('_', '-')]            # christmas_preach-1 or christmas-preach-1
            q['audio'] = q['audio'] or next((x for x in both if os.path.exists(os.path.join(HERE, 'audio', x + '.m4a'))), both[0])
            q['_voice'] = MA.line(q['audio']) if os.path.exists(os.path.join(HERE, 'audio', q['audio'] + '.m4a')) else None
            q['start'] = self.when(q['at'], q['n']) if q['at'] is not None else t + (q['after'] if i else .3)
            if q['sung']:
                d = q['takes']
                q['_voice'], q['_said'], q['_stretches'] = self.song.cut(q['start'], q['start'] + d), self.song.said(q['start'], q['start'] + d), [(0., d)]
                if [plain(x) for x in q['text'].split()] != [plain(x) for *_, x in q['_said']]:
                    raise Bad(f"line {q['n']}: the song has \"{' '.join(x for *_, x in q['_said'])}\" there, not \"{q['text']}\"")
            elif q['_voice'] is not None:
                if q.get('pauses'):
                    q['_voice'], q['_said'] = closed(q['_voice'], q['pauses'], os.path.join(HERE, 'audio', q['audio'] + '.m4a'))
                if q['voice'] is not None:                                                   # by his first word, not by the silence the recording begins with (Sam, 28 Dec: First Strike began a second late)
                    cut = max(0., MA.pauses(q['_voice'], .12)[0][0] - .05)
                    q['_voice'] = q['_voice'][int(cut * self.sr):].copy()
                    k = int(.012 * self.sr)
                    q['_voice'][:k] *= np.linspace(0, 1, k)
                    q['_said'] = q.get('_said') and [(a - cut, b - cut, w) for a, b, w in q['_said']]
                    q['start'] = q['voice'] - (MA.pauses(q['_voice'], .12)[0][0])
                    if q['start'] < 0:
                        raise Bad(f"line {q['n']}: voice {q['voice']:g} is too early: his first word needs {q['voice'] - q['start']:.2f} s before it")
                d = len(q['_voice']) / self.sr
                q['_stretches'] = MA.pauses(q['_voice'], .12)
            else:
                d = q['takes'] or max(.7, len(q['text']) * .062)
                q['_stretches'] = [(0., d)]
            q['end'] = t = q['start'] + d
            q['heard'] = P.words(dict(q, _heard=None))
            f = os.path.join(HERE, 'audio', q['audio'] + '.words.json')
            if q['_voice'] is not None and not q['sung'] and not q.get('_said') and os.path.exists(f) and len(q['heard']) == len(q['text'].split()):
                # the words as heard in his take time the mouths and the subtitles too (This Again, 2 Jan: they went by counted syllables, and "Anything you want" came up a second early);
                # the listener is late on the first word after a pause, so that word starts where the voice does
                H = [list(h) for h in q['heard']]
                for i, h in enumerate(H):
                    for a, _ in q['_stretches']:
                        a += q['start']
                        if a < h[0] <= a + .35 and (not i or H[i - 1][1] <= a + .12):
                            h[0] = a
                q['heard'] = [tuple(h) for h in H]
                q['_said'] = [(x - q['start'], y - q['start'], w) for x, y, w in H]
            q['words'] = [(a, b, plain(w)) for a, b, w in q['heard']]
            q['timed'] = True

    def when(self, s, n, shot=None):
        """A TIME of the plan, in film seconds."""
        s = s.strip()
        m = re.match(r'^(.*?)\s*([+-]\s*\d*\.?\d+)?$', s)
        a, off = m.group(1).strip(), float((m.group(2) or '0').replace(' ', ''))
        L = [q for q in self.D['lines'] if q.get('timed')]
        if a == '' and m.group(2):
            return off
        if re.fullmatch(NUM, a):
            return float(a) + off
        if a in ('start', 'cut') and shot is not None:
            return shot['t0' if a == 'start' else 't1'] + off
        if a == 'end':
            return (max(q['end'] for q in L) if L else 0.) + off
        m = re.fullmatch(r'line\s+(\d+)(\s+end)?', a)
        if m:
            q = next((q for q in L if q['no'] == int(m.group(1))), None)
            if q is None:
                raise Bad(f'line {n}: there is no line {m.group(1)} (yet) for "{s}"')
            return q['end' if m.group(2) else 'start'] + off
        m = re.fullmatch(r'"([^"]+)"(?:\s*#(\d+))?', a)
        if m:
            want = [plain(w) for w in m.group(1).split()]
            hits = [q['words'][i][0] for q in L for i in range(len(q['words']) - len(want) + 1) if [w for *_, w in q['words'][i:i + len(want)]] == want]
            near = [h for h in hits if shot is None or shot['t0'] - 1e-6 <= h < shot.get('t1', 1e9)] or hits
            k = int(m.group(2) or 1) - 1
            if k >= len(near):
                raise Bad(f'line {n}: nobody says "{m.group(1)}"' + (f' {k + 1} times' if k else ''))
            return near[k] + off
        raise Bad(f'line {n}: "{s}" is not a time (seconds, "a word", line 2, line 2 end, start, cut, end; +0.2 or -0.2 after it)')

    def _time_shots(self):
        t = 0.
        names = [s['name'] for s in self.D['shots']]
        for s in self.D['shots']:
            s['t0'] = t
            s['t1'] = t = round(self.when(s['to'], s['n'], dict(t0=t)) * FPS) / FPS
            if s['t1'] <= s['t0'] + .5 / FPS:
                raise Bad(f'line {s["n"]}: shot {s["name"]} would end at {t:.2f} s, before it starts ({s["t0"]:.2f} s)')
            if s['view'] is None:
                s['view'] = next((q['view'] for q in reversed(self.D['shots'][:self.D['shots'].index(s)]) if q['view']), None)
            if s['view'] not in self.sets['views']:
                raise Bad(f'line {s["n"]}: shot {s["name"]}: no view "{s["view"]}" in the places file ({", ".join(self.sets["views"])})')
            for it in self.sets['views'][s['view']]['items']:                                     # a scene with a clock of its own (`start`: This Again's raids) is told when its shot begins: a moved cut moves it
                if 'start' in it['raw'] and not any(q['view'] == s['view'] for q in self.D['shots'][:self.D['shots'].index(s)]):
                    it['raw']['start'] = f'{s["t0"]:.4f}'
                    self.pieces.cache_clear()
            if s['people'] is None:
                raise Bad(f'line {s["n"]}: shot {s["name"]} does not say who is in it (people: A, B; or people: nobody)')
            s['people'] = [w for w in s['people'] if w != 'nobody']
            for w in [*s['people'], *s['marks'], *(a['who'] for a in s['acts'])]:
                if w not in self.cast:
                    raise Bad(f'line {s["n"]}: shot {s["name"]}: nobody called "{w}" in the people file ({", ".join(self.cast)})')
        self.dur = t
        if len(set(names)) < len(names):
            raise Bad(f'two shots have one name: {sorted({n for n in names if names.count(n) > 1})}')

    # -------------------------------------------------------- everybody's keys through the whole film
    def _tracks(self):
        self.K = {w: {c: [] for c in CHAN} for w in self.cast}
        self.marks = {w: [] for w in self.cast}                                            # (t, x, d, up, faces, line)
        self.moves = {w: [] for w in self.cast}
        here = {}
        self.beds, self.less = {}, {}
        for s in self.D['shots']:
            for r in s['rolls'] + s['changes'] + ([s['turns']] if s.get('turns') else []):
                if 'thing' in r and not any(i['name'] == r['thing'] for i in self.sets['views'][s['view']]['items']):
                    raise Bad(f'line {r["n"]}: nothing called "{r["thing"]}" in view {s["view"]}')
                q = keys('x ' + r['rest'].replace('slowing', '').replace('evenly', '').strip(' ,'))[0] if r['rest'] else dict(frm=None, by=None)
                r.update(t0=self.when(q['frm'], r['n'], s) if q['frm'] else s['t0'], t1=self.when(q['by'], r['n'], s) if q['by'] else s['t1'], slowing='slowing' in r['rest'], evenly='evenly' in r['rest'])
            for w, (n, name) in s['rides'].items():
                if w not in self.cast or self.bed(s, name, s['t0']) is None:
                    raise Bad(f'line {n}: {w} rides {name}: nobody, or nothing, of that name in this shot')
        for s in self.D['shots']:
            if s.get('travels'):
                self._legs(s)
        for s in self.D['shots']:
            s['sitting'] = {a['who'] for a in s['acts'] if a['ch'] == 'sits'}
            for w, mk in s['marks'].items():
                if w not in s['sitting'] and w not in s['rides']:
                    mk = dict(mk, **dict(zip(('x', 'd'), PH.stand(self, s['view'], mk['x'], mk['d'], mk['up'] or 0., mk['n'], w))))
                here[w] = dict(here.get(w, {}), **{k: v for k, v in mk.items() if v is not None}, t=s['t0'])
                self.marks[w].append(dict(dict(faces='us'), **here[w]))
            for a in s['acts']:
                for k in keys(a['val']):
                    fr = k['frm'] and self.when(k['frm'], a['n'], s)
                    by = k['by'] and self.when(k['by'], a['n'], s)
                    over = k['over'] or dict(fast=.16, slow=.7).get(k['pace'], .35)
                    first = fr is None and by is None
                    q = dict(k, n=a['n'], shot=s['name'], t0=s['t0'] if first else fr if fr is not None else by - over, t1=s['t0'] if first else by if by is not None else fr + over, given=(fr, by))
                    self._read(a['who'], a['ch'], q, s)
        for w in self.cast:
            for c in CHAN:
                self.K[w][c].sort(key=lambda k: (k['t1'], k['t0']))
            self.moves[w].sort(key=lambda k: k['t0'])
        PH.settle(self)
        for q in self.lines:
            if q['to'] and q['to'] != 'us' and q['to'] not in self.cast:
                raise Bad(f'line {q["no"]} is said to "{q["to"]}": nobody in the people file ({", ".join(self.cast)})')
        PY.over_the_cut(self)
        self.minds = {w: PY.minds(self, w) for w in self.cast}
        self.actor = {}
        for i, w in enumerate(self.cast):
            self.actor[w] = {}
            for k in (None, *(k for k in self.K[w]['sits'] if k['h'])):
                h, how = k and k['h'], SI.way(k)
                if how in self.actor[w]:
                    continue
                self.actor[w][how] = P.Actor(w, self._says(w), seed=7 + 4 * i, seat=h, rate=self.sr, dur=self.dur)
                if how != h:
                    self.actor[w][how].f0 = self.sat0(w, k)

    def _says(self, w):
        """What w says, a line at a time; what w sings is one line from the first word to the last, so the end of one line of a song never shuts the mouth on the next."""
        L = [q for q in self.lines if w in (q['who'], *q['also']) and not q['off']]
        S = [q for q in L if q['sung']]
        if S:
            a, b = S[0]['start'], S[-1]['end']
            L = [q for q in L if not q['sung']] + [dict(S[0], who=w, start=a, end=b, text=' '.join(q['text'] for q in S), _heard=None, _said=[(x + q['start'] - a, y + q['start'] - a, v) for q in S for x, y, v in q['_said']], _voice=self.song.cut(a, b))]
        return L

    def sits_as(self, w, h, t):
        """The `sits:` he is in (or getting into, or out of) at t, of that height; None: stood."""
        return None if h is None else next(k for k in (*self.now(self.K[w]['sits'], t)[:2], *self.K[w]['sits']) if k and k['h'] == h)

    def sat0(self, w, k):
        """The frame of w sat that way, before he does anything (seated.frame0)."""
        mk = next((s['marks'][w] for s in self.D['shots'] if (s['marks'].get(w) or {}).get('turned')), {})                  # legs crossed: the leg on top points the way he faces
        return SI.frame0(w, k, dict(left=-1, right=1).get(mk.get('faces'), 0))

    def acts(self, w, h, t):
        """Who acts him at t: the one who says his lines, or in a `voice: over` shot one who has none, so his mouth is shut."""
        k = self.sits_as(w, h, t)
        if self.shot(t).get('voice') != 'over':
            return self.actor[w][SI.way(k)]
        key = ('quiet', w, SI.way(k))
        if key not in self.kept:
            self.kept[key] = P.Actor(w, [], seed=7 + 4 * list(self.cast).index(w), seat=h, rate=self.sr, dur=self.dur)
            if SI.way(k) != h:
                self.kept[key].f0 = self.sat0(w, k)
        return self.kept[key]

    def _read(self, w, ch, k, s):
        n, what = k['n'], k['what']
        try:
            if ch == 'face':
                k['ex'] = feel(what, self.own_looks(w))
            elif ch == 'looks':
                k['to'] = re.sub(r'^at\s+', '', what)
            elif ch == 'arms':
                m = re.findall(r'\b([LR])\s+(\w+)', what)
                k['arms'] = {sd: [(v, 1.)] for sd, v in m} if m else PO.named(what) if what in PO.BOTH else {sd: [(what, 1.)] for sd in 'LR'}
                for v in k['arms'].values():
                    if v[0][0] not in PO.STATES:
                        raise Bad(f'no place for a hand called "{v[0][0]}" ({", ".join(PO.STATES)}; both: {", ".join(PO.BOTH)})')
            elif ch == 'topples':
                if what not in ('left', 'right') or k['given'][0] is None:
                    raise Bad('`topples: left from TIME` or `topples: right from TIME` (the picture\'s own left and right)')
                k.update(way=-1 if what == 'left' else 1, t1=s['t1'])
            elif ch == 'types':
                k.update(t1=k['given'][1] if k['given'][1] is not None else s['t1'])
                if what not in ('', 'hard'):
                    raise Bad('`types: from TIME` or `types: hard from TIME`')
                k['lift'] = .115 if what == 'hard' else .062
                k['jabs'] = self.hammer(k['t0'], k['t1']) if what == 'hard' else self.jabs(w, k['t0'], k['t1'])
            elif ch in ('hand R', 'hand L'):
                m = re.match(rf'(?:to\s+)?({NUM})\s+({NUM})(?:\s+({NUM}))?$', what)
                on = re.match(rf'on\s+(?:the\s+)?(.+?)(?:\s+({NUM}))?(?:\s+({NUM}))?$', what)
                on = on and ('on', on.group(1), *(float(q) for q in on.groups()[1:] if q is not None))
                m2 = re.match(r"in\s+(\S+)'s\s+([LR])$", what)
                if m2 and m2.group(1) not in self.cast:
                    raise Bad(f'nobody called "{m2.group(1)}"')
                k['at'] = ('hand', m2.group(1), m2.group(2)) if m2 else None if what == 'rest' else ('to', float(m.group(1)), float(m.group(2)), float(m.group(3) or .12)) if m else on if what.startswith('on ') else 0
                if k['at'] and k['at'][:2] == ('on', 'rail') and w in s['rides'] and 'rail' in self.bed(s, s['rides'][w][1], s['t0']).kind:
                    k['at'] = ('rail', k['at'][2] if len(k['at']) > 2 else .40)                 # his own boat's rail, that far ahead of him: it goes up and down with her, and so does the hand
                if k['at'] == 0:
                    raise Bad('a hand goes `on THING`, `on PERSON`, `in PERSON\'s L`, `to X Y` or to `rest`')
                if k['at'] and k['at'][0] == 'on' and k['at'][1] not in self.cast and not self.thing(s['view'], k['at'][1]):
                    raise Bad(f'no thing "{k["at"][1]}" in view {s["view"]} ({", ".join(p.it["name"] for p in self.pieces(s["view"]) if p.d0 is not None)})')
            elif ch == 'points':
                m = re.match(r'([LR])\s+at\s+(?:the\s+)?(.+)$', what)
                if not m and what != 'nothing':
                    raise Bad('`points: R at the notice` or `points: nothing`')
                k['at'] = m and (m.group(1), m.group(2))
                if m and not self.thing(s['view'], m.group(2)):
                    raise Bad(f'no thing "{m.group(2)}" in view {s["view"]}')
            elif ch == 'plays':
                import toys
                if what not in (*toys.MOVES, *toys.MOVES.values(), *toys.PRESS, *toys.CUES, 'nothing'):
                    raise Bad(f'`plays: {" | ".join(f"{a}, then {b} from TIME" for a, b in toys.MOVES.items())}` or `nothing from TIME`')
                k.update(t1=s['t1'])
            elif ch == 'shuffles':
                if what not in ('', 'some', 'big', 'slight'):
                    raise Bad('`shuffles: some`, `big` or `slight`, all through the shot or from TIME by TIME')
                k.update(by={'': .042, 'some': .042, 'big': .064, 'slight': .026}[what], t0=k['given'][0] if k['given'][0] is not None else s['t0'], t1=k['given'][1] if k['given'][1] is not None else s['t1'])
            elif ch == 'sways':
                m = re.fullmatch(r'(some|big|slight)?\s*(other way)?', what)
                if not m or self.song is None:
                    raise Bad('`sways: some`, `big` or `slight` (and `other way`), all through the shot or from TIME by TIME; it needs the song (`song: NAME`)')
                k.update(by={None: .05, 'some': .05, 'big': .08, 'slight': .03}[m.group(1)] * (-1 if m.group(2) else 1), t0=k['given'][0] if k['given'][0] is not None else s['t0'], t1=k['given'][1] if k['given'][1] is not None else s['t1'])
            elif ch == 'laughs':
                if what not in ('', 'some', 'slight') or k['given'] == (None, None):
                    raise Bad('`laughs: from TIME by TIME`, or `laughs: slight from TIME by TIME`')
                k.update(by=.5 if what == 'slight' else 1., t0=k['given'][0] if k['given'][0] is not None else s['t0'], t1=k['given'][1] if k['given'][1] is not None else s['t1'])
            elif ch == 'sighs':
                t = self.when(re.sub(r'^at\s+', '', what), n, s)
                k.update(t0=t, t1=max(s['t1'], t + 2.))
            elif ch == 'shrugs':
                m = re.match(r'(slight\s+)?at\s+(.+)$', what)
                if not m:
                    raise Bad('`shrugs: at TIME` or `shrugs: slight at TIME`')
                t = self.when(m.group(2), n, s)
                k.update(t0=t, t1=t + .9, by=.6 if m.group(1) else 1.)
            elif ch == 'lit':
                k['by'] = float(what)
                if not 0 <= k['by'] <= 1:
                    raise Bad('`lit: .5 from TIME`: 0 (as dark as everybody) to 1 (as by day)')
            elif ch == 'leans':
                k['deg'] = float(what)
                if not -15 <= k['deg'] <= 30:
                    raise Bad('a body leans 30 degrees forward at most, 15 back')
            elif ch == 'turns':
                k['round'] = dict(left=-80., right=80.).get(what)
                k['in'] = what == 'in'
                k['deg'] = 0. if k['round'] or k['in'] else float(what)
                if abs(k['deg']) > 25:
                    raise Bad('a head turns 25 degrees at most in this drawing (further: `turns: left` or `right`, the head side on; or the whole body: faces left or right)')
            elif ch == 'nods':
                t = self.when(re.sub(r'^at\s+', '', what), n, s)
                k.update(t0=t - .12, t1=t + .45)
            elif ch == 'shakes':
                m = re.match(r'((?:slight|big)\s+)?at\s+(.+)$', what)
                if not m:
                    raise Bad('`shakes: at TIME`, `shakes: slight at TIME` or `shakes: big at TIME`')
                t = round(self.when(m.group(2), n, s) * FPS) / FPS                                # on a drawing, so that each swing's far end is drawn
                k.update(t0=t, t1=t + SWINGS[-1][0], by=dict(slight=.55, big=1.7).get((m.group(1) or '').strip(), 1.))
            elif ch == 'holds':
                m = re.match(r'([LR]|both)\s+(\w+)((?:\s+\w+)*)$', what)
                if not m and what != 'nothing':
                    raise Bad('`holds: R mug`, `holds: both paper` or `holds: nothing`')
                if m and m.group(2) not in P.FL.HELD:
                    raise Bad(f'nobody has drawn a {m.group(2)} to hold ({", ".join(sorted(P.FL.HELD))}): it needs a photo, its real size (sizes.SIZES) and a drawing first')
                more = {}
                if m and m.group(3):                                                             # which one, and how it is held: `R slab tidebell shown`, `both binder open`
                    import cards
                    bad = [w for w in m.group(3).split() if w not in cards.WORDS.get(m.group(2), ())]
                    if bad:
                        raise Bad(f'a {m.group(2)} has no "{bad[0]}" ({", ".join(cards.WORDS.get(m.group(2), ())) or "no more words"})')
                    more = dict(words=tuple(m.group(3).split()))
                k['held'] = {} if not m else {sd: dict(kind=m.group(2), two=1, **more) for sd in 'LR'} if m.group(1) == 'both' else {m.group(1): dict(kind=m.group(2), **more)}
            elif ch == 'sits':
                try:
                    k.update(SI.read(what))
                except SI.Cannot as e:
                    raise Bad(str(e))
                if k['lap_of'] and (k['lap_of'] not in self.cast or k['lap_of'] == w):
                    raise Bad(f'nobody called "{k["lap_of"]}" to sit on ({", ".join(self.cast)})')
                if k['given'] != (None, None):
                    k['t0'] = k['given'][0] if k['given'][0] is not None else k['given'][1] - 1.1
                    k['t1'] = k['t0'] + (k['over'] or 1.1)
            elif ch == 'lap':
                try:
                    k['thing'] = SI.lap(what)
                except SI.Cannot as e:
                    raise Bad(str(e))
            elif ch in WALK:
                m = re.match(rf'from\s+({NUM})\s+({NUM})\s+to\s+({NUM})\s+({NUM})\s*,?$', what)
                if not m or k['given'] == (None, None):
                    raise Bad(f'`{ch}: from X D to X D, from TIME` (and `, by TIME` if he must arrive then)')
                a, b = np.array([float(v) for v in m.groups()[:2]]), np.array([float(v) for v in m.groups()[2:]])
                if w not in s['sitting']:
                    a, b = (np.array(PH.stand(self, s['view'], *map(float, q), (s['marks'].get(w) or {}).get('up', 0.), n, w)) for q in (a, b))
                way = float(np.hypot(*(b - a)))
                fr, by = k['given']
                secs = None if fr is None or by is None else by - fr
                if way < (.55 if ch == 'walks' else 1.5) or secs is not None and secs < .3:
                    raise Bad(f'{way:.2f} m' + (f' in {secs:.2f} s' if secs is not None else '') + f' is no {ch[:-1]}: {.55 if ch == "walks" else 1.5} m and .3 s at least (for less, give him a new mark after a cut)')
                F, go, pace = _walk(w, ch, round(way, 3), None if secs is None else round(secs, 3))
                k.update(kind=ch, a=a, b=b, way=way, F=F, go=go, pace=pace, t0=fr if fr is not None else by - (len(F) - 1) / 24., still=.3)
                k['t1'] = k['t0'] + (len(F) - 1) / 24.
                self.moves[w].append(k)
            elif ch == 'does':
                import blocks_acts as AC
                import blocks_dance as DA
                if what not in AC.ACTS and not (what.startswith('dance ') and what[6:] in DA.DANCES):
                    raise Bad(f'nobody has drawn "{what}" ({", ".join(AC.ACTS)}; a fall: {", ".join(__import__("blocks_falls").FALLS)}; dance {", ".join(DA.DANCES)})')
                k.update(kind='does', t0=k['given'][0] if k['given'][0] is not None else s['t0'])
                k['t1'] = k['given'][1] if k['given'][1] is not None else s['t1']
                self.moves[w].append(k)
        except (Bad, KeyError) as e:
            raise Bad(f'line {n}: {w} {ch}: {str(e) if isinstance(e, Bad) else f"no such word {e}"}')
        self.K[w][ch].append(k)

    def jabs(self, w, a, b):
        """[(time, side)]: when a finger comes down on a key: one or two a word he says, on its start and its middle, the hands taking turns; none in a pause."""
        out = []
        for q in self.D['lines']:
            if q['who'] != w:
                continue
            for x, y, word in q['words']:
                n = 1 if len(word) < 4 or y - x < .22 else 2 if y - x < .5 else 3
                out += [x + (y - x) * j / n for j in range(n)]
        out = sorted(t for t in out if a <= t < b)
        out = [t for i, t in enumerate(out) if not i or t - out[i - 1] > .1]
        return [(t, 'RL'[i % 2]) for i, t in enumerate(out)]

    def hammer(self, a, b):
        """`types: hard`: the same, for a close look at his hands: one stab after another, two drawings each, whether he speaks or not (word by word it read as hands lying there; 25 Dec)."""
        return [(a + (4 * i + 2 + n) / FPS, sd) for i in range(int((b - a) * FPS / 4.) + 1) for n, sd in enumerate('LR')]      # (one a drawing behind the other: turn and turn about, seen from the side, one hand's place was always filled by the other)

    def lifted(self, w, sd, t):
        """How far that hand is off the keys at t, metres: up just before its jab, down on it."""
        up = 0.
        for k in self.K[w]['types']:
            if k['t0'] - .2 <= t < k['t1'] + .2:
                for q, side in k['jabs']:
                    if side == sd and -.17 < t - q < -1e-6:
                        up = max(up, k['lift'])
        return up

    # -------------------------------------------------------- what is where at t
    def shot(self, t):
        s = next((s for s in self.D['shots'] if t < s['t1'] - 1e-9), self.D['shots'][-1])
        return self._facing(s, t) if s.get('turns') else self._gone(s, t) if s.get('legs') else s

    def _legs(self, s):
        """`camera travels:` read: every leg with its two views, its times and whom it goes towards."""
        n, was, s['legs'] = s['travels']['n'], s['view'], []
        for k in keys(s['travels']['val']):
            m = re.match(r'(.+?)\s+on\s+(\S+)$', k['what'])
            to, who = m.groups() if m else (k['what'], None)
            V = self.sets['views']
            if to not in V or V[to]['place'] != V[was]['place'] or V[to]['camera'].get('facing', 0.) != V[was]['camera'].get('facing', 0.) or V[to]['camera'].get('tilt') or V[was]['camera'].get('tilt'):
                raise Bad(f'line {n}: the camera travels to "{to}": a view of the same place, facing the same way, not tilted')
            if who is None or who not in self.cast or not k['frm'] or not k['by']:
                raise Bad(f'line {n}: `camera travels: VIEW on SOMEBODY from TIME by TIME`')
            leg = dict(a=was, b=to, who=who, t0=self.when(k['frm'], n, s), t1=self.when(k['by'], n, s))
            if leg['t1'] <= leg['t0'] or s['legs'] and leg['t0'] < s['legs'][-1]['t1'] - 1e-6:
                raise Bad(f'line {n}: the camera cannot start for "{to}" at {leg["t0"]:.2f} s: one leg after the other')
            s['legs'].append(leg)
            was = to

    def _gone(self, s, t):
        """The shot as it is at t, its camera on its way from one view to the next (Auld Lang Syne's village, 31 Dec): its place in the room, so things near it go by. Nearer by the same share every drawing."""
        kept = s.setdefault('at_', {})
        q = round(t * 48)
        if q in kept:
            return kept[q]
        s.setdefault('wobble', {})                                                            # (one number a shot, however the camera moves)
        leg = next((g for g in reversed(s['legs']) if t >= g['t0'] - 1e-9), None)
        if leg is None or t >= leg['t1'] - 1e-9:
            kept[q] = dict(s, view=leg['b'] if leg else s['view'])
            return kept[q]
        u, V, m = smooth((t - leg['t0']) / (leg['t1'] - leg['t0'])), self.sets['views'], next(m for m in reversed(self.marks[leg['who']]) if m['t'] <= t + 1e-6)
        A, Z = (V[leg[v]]['camera'] for v in 'ab')
        z = (m.get('up') or 0.) + P.tall(leg['who']) - .2
        at = lambda c: c.get('at', (0., 0.))                                                 # noqa: E731
        a_ = math.radians(A.get('facing', 0.))
        fwd = lambda c: (m['x'] - at(c)[0]) * math.sin(a_) + (m['d'] - at(c)[1]) * math.cos(a_)      # noqa: E731
        side = lambda c, x=None: (m['x'] - at(c)[0]) * math.cos(a_) - (m['d'] - at(c)[1]) * math.sin(a_)      # noqa: E731
        page = lambda c: (c.get('centre', 540.) + c['lens'] * side(c) / fwd(c), c['horizon'] + c['lens'] * (c['up'] - z) / fwd(c))      # noqa: E731
        d0, d1 = fwd(A), fwd(Z)
        d = d0 * (d1 / d0) ** u
        k = (d0 - d) / (d0 - d1) if abs(d0 - d1) > .05 else u
        mix = lambda p, q, k: p + (q - p) * k                                                 # noqa: E731
        c = dict(A, at=tuple(mix(p, q, k) for p, q in zip(at(A), at(Z))), up=mix(A['up'], Z['up'], k), lens=A['lens'] * (Z['lens'] / A['lens']) ** u)
        X, Y = (mix(p, q, u) for p, q in zip(page(A), page(Z)))
        c['centre'], c['horizon'] = X - c['lens'] * side(c) / fwd(c), Y - c['lens'] * (c['up'] - z) / fwd(c)
        name = f'{leg["a"]}>{leg["b"]}@{u:.4f}'
        V.setdefault(name, dict(V[leg['b']], camera=c))
        kept[q] = dict(s, view=name)
        return kept[q]

    def _facing(self, s, t):
        """A shot whose camera turns on the spot (a whip pan: one camera in one set, so both ends are the same place; Keyboard Karen, 29 Dec): the shot as it is at t, its view facing where the lens points."""
        r = s['turns']
        at = lambda t: r['a'] + (r['b'] - r['a']) * smooth(float(np.clip((t - r['t0']) / max(1e-6, r['t1'] - r['t0']), 0, 1)))      # noqa: E731
        a, spin = round(at(t), 2), round(abs(at(t) - at(t - 1. / FPS)), 1)
        kept = s.setdefault('at_', {})
        if (a, spin) not in kept:
            v = self.sets['views'][s['view']]
            name = f'{s["view"]}@{a:g}' if a else s['view']
            self.sets['views'].setdefault(name, dict(v, camera=dict(v['camera'], facing=v['camera'].get('facing', 0.) + a)))
            kept[a, spin] = dict(s, view=name, spin=spin)
        return kept[a, spin]

    def smear(self, img, s):
        """The streaks of a fast turn: half of what went past the lens between two drawings, along the picture."""
        if s.get('spin', 0) < 3:
            return img
        import cv2
        n = int(min(460, .5 * self.level(s['view'])[1]['lens'] * math.radians(s['spin'])) * img.size[0] / 1080) | 1
        from PIL import Image
        return Image.fromarray(cv2.blur(np.asarray(img.convert('RGB')), (n, 1), borderType=cv2.BORDER_REPLICATE)).convert(img.mode)

    def thing(self, view, name):
        name = re.sub(r'^the\s+', '', name)
        return next((p for p in self.pieces(view) if p.d0 is not None and re.sub(r'^the\s+', '', p.it['name']) == name), None)

    def place(self, s):
        return self.sets['views'][s['view']]['place']

    def level(self, view):
        c = self.sets['views'][view]['camera']
        return PL.LevelCam(c['up'], c['horizon'], c['lens'], c.get('centre', 540.), c.get('tilt', 0.)), c

    def hang(self, w, t):
        """The place up his body (metres) a tilted camera puts exactly: the seat under somebody sat, the chest of anybody else."""
        a, b, u = self.now(self.K[w]['sits'], t)
        h0, h1 = ((k or {}).get('h') or PL.CHEST for k in (a, b or a))
        return h0 + (h1 - h0) * (u if b else 0.)

    def seen(self, view, x, d):
        """A place on the plan as the camera's own (across, away)."""
        _, c = self.level(view)
        (ax, ad), a = c.get('at', (0., 0.)), math.radians(c.get('facing', 0.))
        rx, rd = x - ax, d - ad
        return rx * math.cos(a) - rd * math.sin(a), rx * math.sin(a) + rd * math.cos(a)

    # -------------------------------------------------------- a thing that rolls, and whoever lies on it (The Patriots 2 again, 24 Dec)
    def rolled(self, s, name, t):
        """Where a rolling thing of shot s is at t (x, depth on the plan), or None if it does not roll in this shot."""
        R = sorted((r for r in s['rolls'] if r['thing'] == name), key=lambda r: r['t0'])
        if not R:
            return None
        r = next((r for r in reversed(R) if r['t0'] <= t), R[0])
        u = float(np.clip((t - r['t0']) / max(1e-6, r['t1'] - r['t0']), 0, 1))
        u = 1 - (1 - u) ** 1.8 if r['slowing'] else u
        return r['a'][0] + (r['b'][0] - r['a'][0]) * u, r['a'][1] + (r['b'][1] - r['a'][1]) * u

    def changed(self, s, t):
        """[(thing, word, its numbers at t)] of this shot; before its first change a thing is as that change begins, and after the last it stays."""
        out = {}
        for r in sorted(s['changes'], key=lambda r: r['t0']):
            k = (r['thing'], r['word'])
            if t >= r['t0'] or k not in out:
                u = (t - r['t0']) / max(1e-6, r['t1'] - r['t0'])
                u = float(np.clip(u, 0, 1)) if r['evenly'] else smooth(u)
                out[k] = ' '.join(f'{a + (b - a) * u:.3f}' for a, b in zip(r['a'], r['b']))
        return [(*k, v) for k, v in out.items()]

    def bed(self, s, name, t):
        """The set's piece `name` where it is at t, as a places.Piece."""
        it = next((i for i in self.sets['views'][s['view']]['items'] if i['name'] == name), None)
        if it is None:
            return None
        at = None if t is None else self.rolled(s, name, t)                                    # t None: where the set file has it, before anything moves it
        key = (s['view'], name, at and tuple(round(q, 5) for q in at))
        if key not in self.beds:
            if len(self.beds) > 60:
                self.beds.clear()
            v = self.sets['views'][s['view']]
            z = it['raw']['at'].split()[1]
            self.beds[key] = PL.Piece(v, it if at is None else dict(it, raw=dict(it['raw'], at=f'{at[0]:.5f} {z}', depth=f'{at[1]:.5f}')), v['place']['colours'])
        return self.beds[key]

    def aboard(self, s, w):
        """Whether what w rides has a deck to stand on (a boat of places_sea): he keeps his own mark, and goes where the deck goes."""
        return w in s['rides'] and 'deck' in self.bed(s, s['rides'][w][1], s['t0']).kind

    def riding(self, s, w, t):
        """(his mark on it, the way he is seen, the piece) for somebody the shot has on a trolley, or None."""
        if w not in s['rides'] or self.aboard(s, w):
            return None
        import places_medical as MED
        p = self.bed(s, s['rides'][w][1], t)
        c, sn = math.cos(p.ang), math.sin(p.ang)                                              # its own frame: v towards the head
        x, d = p.mid[0] + MED.HIP * sn, p.mid[1] + MED.HIP * c
        a, b = self.seen(s['view'], x, d), self.seen(s['view'], x - sn, d - c)
        fx, fd = b[0] - a[0], b[1] - a[1]                                                     # which way his feet point, as the camera has it
        view = ('right' if fx > 0 else 'left') if abs(fx) > .7 else 'front'
        return dict(t=s['t0'], x=x, d=d, up=p.mid[2] + MED.TOP, faces=view if view != 'front' else 'us', n=s['rides'][w][0], move=None), view, p

    def mark(self, w, t):
        """Where w is at t: dict(x, d, up, faces, walk=(the walk, picture of it) or None)."""
        s = self.shot(t)
        if self.riding(s, w, t):
            return self.riding(s, w, t)[0]
        on_ = self.now(self.K[w]['sits'], t)[0]
        if on_ and on_['lap_of']:                                                             # on somebody's lap: where that one is
            mk = self.mark(on_['lap_of'], t)
            return mk and dict(mk, move=None, n=on_['n'])
        mk = next((m for m in reversed(self.marks[w]) if m['t'] <= t + 1e-6), None)
        if mk is None:
            return None
        out = dict(mk, move=None)
        for k in self.moves[w]:
            if k['kind'] in WALK and k['t0'] - LEAD <= t < k['t0'] and out['move'] is None and math.hypot(out['x'] - k['a'][0], out['d'] - k['a'][1]) < .06:
                out['move'] = k                                                              # the first foot leaves the floor before he goes anywhere
            if k['t0'] > t + 1e-6 or k['t0'] < mk['t'] - 1e-6:
                continue
            if k['kind'] in WALK:
                i = min((t - k['t0']) * 24., len(k['F']) - 1)
                p = PH.along(k, np.interp(i, np.arange(len(k['go'])), k['go']) / max(k['way'], 1e-6))
                out.update(x=float(p[0]), d=float(p[1]), move=k if t < k['t1'] + k['still'] else None)
            elif t < k['t1'] - 1e-6:
                out['move'] = k
                if k.get('lead') is not None:
                    out.update(x=out['x'] + float(k['lead'][0]), d=out['d'] + float(k['lead'][1]))
            elif k.get('gone') is not None:                                                  # a stumble or a run ends somewhere else, and that is where he is
                out.update(x=out['x'] + float(k['gone'][0]), d=out['d'] + float(k['gone'][1]))
        if self.aboard(s, w):                                                                # his mark is his place on the boat as the set file has it lying; wherever it is now, he is there with it
            p, q = self.bed(s, s['rides'][w][1], t), self.bed(s, s['rides'][w][1], None)
            out['x'], out['d'] = out['x'] + p.mid[0] - q.mid[0], out['d'] + p.mid[1] - q.mid[1]
            out['up'] = out['up'] + p.kind['deck'](p, out['x'], out['d'], t)
        return out

    def view_of(self, w, mk, s, t):
        """Which drawing of him the camera sees: front, right, left or back. `turned in` is the front one, slid the way he faces (blocks_flat._inward; frame's f['turned'])."""
        v = self.way_of(w, mk, s, t)
        return 'front' if self.turned_in(w, mk, v, t) else v

    def turned_in(self, w, mk, v, t):
        """+1: turned a little towards us and facing the right of the picture, -1: the left, 0: square on."""
        k = mk['move']
        if not mk.get('turned') or v not in ('left', 'right') or k is not None and k['kind'] in WALK and k['t0'] - LEAD <= t < k['t1'] + .12:
            return 0
        return 1 if v == 'right' else -1

    def lap_shows(self, w, t):
        """Sat facing us, he is seen from a little higher, so that his lap shows; not with a hand on a desk in front of him, where it is out of sight."""
        return not any((q or {}).get('at') and q['at'][0] == 'on' and q['at'][1] not in self.cast for sd in 'LR' for q in self.now(self.K[w]['hand ' + sd], t)[:2])

    def ahead(self, s, w, t):
        """(metres, how high we see him from when he sits). Somebody on his feet who gets up from a seat in this shot, or is about to sit down on one: how far in front of his mark he stands, metres (his feet are where they are when he sits: the seat is on the mark). He comes off it as he
        walks away, and onto it in the last steps of walking up."""
        K = self.K[w]
        seats = [k for k in K['sits'] if s['t0'] - 1e-6 <= k['t0'] < s['t1']]
        gone = next((i for i in range(len(K['sits']) - 1, 0, -1) if K['sits'][i] in seats and K['sits'][i]['t1'] <= t + 1e-4), None)
        walks = [k for q in WALK for k in K[q] if k.get('t0') is not None]
        if gone is not None and K['sits'][gone]['h'] is None and K['sits'][gone - 1]['h'] is not None:
            out = [k for k in walks if K['sits'][gone]['t1'] - .1 <= k['t0'] < t]
            on = 1 - smooth(2 * (t - out[0]['t0']) / (out[0]['t1'] - out[0]['t0']) - 1) if out else 1.      # walking off, he is clear of the chair before he comes back to its line
            at, h = K['sits'][gone]['t0'], K['sits'][gone - 1]['h']
        else:
            down = next((k for k in seats if k['t0'] >= t - 1e-4 and k['h'] is not None), None)
            if down is None:
                return 0., P.FL.TIP
            up = [k for k in walks if s['t0'] - 1e-6 <= k['t0'] and k['t1'] <= down['t0'] + .2]
            on = smooth(2 * (t - up[-1]['t0']) / (up[-1]['t1'] - up[-1]['t0'])) if up else 1.
            at, h = down['t1'], down['h']
        way = self.view_of(w, self.mark(w, at + 1e-4), s, at + 1e-4)
        if way not in ('front', 'back'):                                                      # sat side on, he gets up where he stands (PO.rise, room); between the arms of a chair he would stand in its seat: there he comes forward
            k = self.sits_as(w, h, at + 1e-4)
            return (max(PO.step_up(w, h), SI.out(k)) * on, way) if SI.out(k) else (0., P.FL.TIP)
        return PO.step_up(w, h) * on, P.FL.TIP if way == 'back' else P.FL.LAP if self.lap_shows(w, at) else P.FL.TIP

    @staticmethod
    def along(way, view, m):
        """m metres towards `way` (the left or right of the picture), for a frame that is seen as `view` but not turned yet."""
        x = m if way == 'right' else -m
        return np.array(dict(front=[x, 0, 0], back=[-x, 0, 0], right=[0, 0, x], left=[0, 0, -x])[view], float)

    def way_of(self, w, mk, s, t):
        """The way he faces in the picture: front, right, left or back."""
        k, f = mk['move'], mk['faces']
        if k is not None and k['kind'] in WALK and t < k['t1'] + .12:
            h = PH.heading(k, float(np.clip(np.interp((t - k['t0']) * 24., np.arange(len(k['go'])), k['go']) / max(k['way'], 1e-6), 0, 1)))
            v = np.subtract(self.seen(s['view'], *(k['a'] + h)), self.seen(s['view'], *k['a']))
        elif f in SIDES:
            return SIDES[f]
        else:
            o = self.mark(f, t)
            if o is None:
                return 'front'
            v = np.subtract(self.seen(s['view'], o['x'], o['d']), self.seen(s['view'], mk['x'], mk['d']))
        return ('right' if v[0] > 0 else 'left') if abs(v[0]) > .45 * abs(v[1]) else 'back' if v[1] > 0 else 'front'

    @staticmethod
    def now(K, t):
        """(the key before, the key coming in, how far it has come 0 to 1) of eased keys."""
        a, b, u = None, None, 0.
        for k in K:
            if t >= k['t1'] - 1e-4:                                  # (a cut written 8.4167 is the drawing at 8.41666: its first drawing missed what begins with the shot, one drawing of a head in profile, 1 Jan)
                a, b, u = k, None, 0.
            elif t > k['t0']:
                b, u = k, smooth((t - k['t0']) / (k['t1'] - k['t0']))
                break
        return a, b, u

    def spot(self, s, w, mk, sd, to, t, view):
        """Where a hand goes, metres from between his feet as the picture has them (across to the right, up, towards us), so that it lands ON the thing on the screen, however far off that is."""
        cam, c_ = self.level(s['view'])
        x, d = self.seen(s['view'], mk['x'], mk['d'])
        if to[0] == 'to':
            return np.array(to[1:], float)
        if to[0] == 'hand':                                                                  # hand in hand: where the other's hand is drawn, wherever he and his boat are
            o = self.mark(to[1], t)
            f = self.frame(s, to[1], o, t, plain_=True)
            q = P.laid(to[1], f[0], f[1])['hand' + to[2]]
            ox, od = self.seen(s['view'], o['x'], o['d'])
            if min(d, od) < .25:                                                             # one of them is beside the lens or behind it (`camera travels:`): not drawn, and no picture to join them in
                return self.named_at(w, mk, sd, 'hang', t, view)
            X, Y = cam.p(ox, od, o['up'])
            X0, Y0 = cam.p(x, d, mk['up'])
            return np.array([(X + q[0] * cam.ppm(od) - X0) / cam.ppm(d), (Y0 - Y + q[1] * cam.ppm(od)) / cam.ppm(d), .20])
        if to[0] == 'held':                                                                  # where the hand is when it holds something up, or lies in the lap
            return self.named_at(w, mk, sd, 'hang' if to[1] in PH.HANGS else 'lap' if to[1] == 'lap' else 'hold', t, view)
        if to[0] == 'pocket':
            o = (1. if sd == 'L' else -1.) * (1 if view == 'front' else -1 if view == 'back' else 0)
            h = self.named_at(w, mk, sd, 'hang', t, view)
            return np.array([h[0] - .05 * o, h[1] + .10, .10])
        import flatsolid
        r, over = B_.hand_r(self.cast[w]) * self.cast[w]['size'], .08
        out = (1. if sd == 'L' else -1.) * (1 if view == 'front' else -1 if view == 'back' else 0)
        if to[1] in self.cast:
            o = self.mark(to[1], t)
            f = self.frame(s, to[1], o, t, plain_=True)
            G = P.laid(to[1], f[0], f[1])
            ox, od = self.seen(s['view'], o['x'], o['d'])
            q, qd = min(((G['sh' + j], od - flatsolid.zs(G, j)[0]) for j in 'LR'), key=lambda j: math.hypot(ox + j[0][0] - x, j[1] - d))      # the shoulder on his side, also in depth: aimed at the
            tx, ty, td, over = ox + q[0], o['up'] + q[1] + .05 * P.tall(to[1]) / 1.75 + .7 * r, qd, 0.                                                                       # middle of them, his forearm went 11 cm into their back
        elif to[0] == 'rail':                                                                # the near rail of the boat he is aboard, as she pitches now (a hand at a fixed height left it at every wave: The Patriots 2, animatic 3)
            p = self.bed(s, s['rides'][w][1], t)
            px = mk['x'] + dict(right=1., left=-1.).get(view, out) * to[1]
            ry, pd = p.kind['rail'](p, px, t)
            if abs(self.level(s['view'])[1].get('facing', 0.)) < 1.:                            # that far ahead of him as the picture has it, however much further off the rail is than he
                px = float(np.interp(cam.p(x, d, 0.)[0] + (px - mk['x']) * cam.ppm(d), *zip(*((cam.p(self.seen(s['view'], q, pd)[0], pd, 0.)[0], q) for q in (px - 9., px + 9.)))))
                ry, pd = p.kind['rail'](p, px, t)
            tx, td = self.seen(s['view'], px, pd)
            ty = ry + .35 * r
        elif to[0] == 'at':                                                                  # a place on the plan (physical.py): the hand comes to it, whichever camera sees it
            tx, td = self.seen(s['view'], to[1], to[2])
            ty = to[3] + PH.FOOT.get(to[4], .035)
            over = 0.
        else:
            p = self.thing(s['view'], to[1])
            box = [self.seen(s['view'], a, b) for a in (p.x0, p.x1) for b in (p.d0, p.d1)]            # its corners as THIS camera has them (a camera facing along the desk put the hands beside the keyboard: 24 Dec)
            ends = [min(q[0] for q in box), max(q[0] for q in box)]
            if abs(math.sin(math.radians(self.level(s['view'])[1].get('facing', 0.)))) < .05:           # a camera square to the plan: its front edge, as it always was
                ends = sorted((self.seen(s['view'], p.x0, p.d0)[0], self.seen(s['view'], p.x1, p.d0)[0]))
            ahead = dict(right=.38, left=-.38).get(view, 0.) * (1. if len(to) < 3 else .8)
            tx = float(np.clip(x + out * (to[2] if len(to) > 2 else (.06 if any(q and q['at'] and q['at'][0] == 'on' for q in self.now(self.K[w]['hand ' + 'LR'[sd == 'L']], t)[:2]) else 0.) if view == 'front' and self.rests_arm(w, to, t) else min(.24, .3 * (ends[1] - ends[0])) if c_.get('facing', 0.) and view == 'front' else .24) + ahead, ends[0] + r, max(ends[0] + r, ends[1] - r)))
            ty, ds = p.z1 + .75 * r + (self.lifted(w, sd, t) if p.it['kind'] == 'keyboard' else 0.), (min(q[1] for q in box), max(q[1] for q in box))
            into = min(.075, (ds[1] - ds[0]) / 2) if c_.get('facing', 0.) and view == 'front' else min(r, (ds[1] - ds[0]) / 2) if cam.tilt else 0.       # from the front, on the thing and not at its edge (his hands stopped behind the keyboard)
            into = min(float(to[3]), ds[1] - ds[0]) if len(to) > 3 else into                   # the plan says how far on to it (`on the lectern .36 .16`)
            td = float(np.clip(self.seen(s['view'], mk['x'], mk['d'])[1], ds[0] + into, ds[1] - into)) if len(to) <= 3 else ds[1] - into
        X, Y = cam.p(tx, td, ty)
        X0, Y0 = cam.foot(x, d, mk['up'], self.hang(w, t))
        k = cam.ppm(d, mk['up'])
        if view == 'front' and to[0] == 'on' and to[1] not in self.cast and len(to) <= 3 and (self.now(self.K[w]['sits'], t)[0] or {}).get('h') is None:
            tall, dirn = P.tall(w), 1 if sd == 'L' else -1                                   # standing at a desk or a lectern he puts his hand as far on to it as his arm goes nearly straight, as people do; on the edge by his stomach the elbow had nowhere to go but out ("that pose you are addicted to again but no human ever uses": Sam, 28 Dec)
            for td in np.linspace(td, min(td, max(ds[0] + r, ds[0] + .02)), 14):
                X, Y = cam.p(tx, td, ty)
                if math.hypot((X - X0) / k - dirn * .122 * tall, (Y0 - Y) / k - .762 * tall) >= .325 * tall:
                    break
        z = float(np.clip(d - td, -.05, .30)) + over if to[0] != 'rail' else .12              # the rail is drawn in front of him; his arm goes no further out than for a place beside him
        if view == 'front' and to[0] == 'on' and to[1] not in self.cast:                     # a desk between him and the lens shows lower down the picture than it is: the arm keeps its real length, elbow bent, never pulled straight (24 Dec)
            tall, h = P.tall(w), (self.now(self.K[w]['sits'], t)[0] or {}).get('h')
            sh = .82 * tall - (0. if h is None else .50 * tall - h - .03)
            z = math.sqrt(max(.02 ** 2, z * z + (sh - ty + mk['up']) ** 2 - (sh - (Y0 - Y) / k) ** 2))
        return np.array([(X - X0) / k, (Y0 - Y) / k, z])

    def rests_arm(self, w, to, t):
        """Is this a hand laid on a desk or table by somebody sat at it (not on keys or a wheel, where hands go where they work)?"""
        if to[0] != 'on' or to[1] in self.cast or (self.now(self.K[w]['sits'], t)[0] or {}).get('h') is None:
            return False
        p = self.thing(self.shot(t)['view'], to[1])
        return p is not None and p.it['kind'] not in ('keyboard', 'wheel')

    def named_at(self, w, mk, sd, name, t, view):
        """Where a hand is, as spot(), in one of blocks_poses' named places."""
        a, b, _ = self.now(self.K[w]['sits'], t)
        h = (b or a or {}).get('h')
        key = ('named', w, h and SI.way(self.sits_as(w, h, t)), sd, name, view)
        if key not in self.kept:
            f = dict(PO.stand(w) if h is None else self.sat0(w, self.sits_as(w, h, t)) if h in (q['h'] for q in self.K[w]['sits']) else PO.sit(w, h=h), arms={q: [(name, 1.)] for q in 'LR'})
            if name == 'hang':
                f.pop('arms')
            G = P.laid(w, PO.turn(f, view) if view != 'front' else f, view)
            self.kept[key] = np.array([*G['hand' + sd], .22 if name != 'hang' else .02])
        return self.kept[key].copy()

    def looking(self, s, w, mk, to, t, view):
        """(eyes across, eyes up, the head's own turn) for a look: everything as the picture has it."""
        plain_ = dict(us=(0, 0, 0), crossed=(0, 0, 0), down=(0, -.6, 0), reading=(0, -.7, 0), up=(0, .6, 0), left=(-.8, 0, -10), right=(.8, 0, 10), **{'up left': (-.8, .6, -10), 'up right': (.8, .6, 10)})
        if to in plain_:
            return plain_[to]
        if to in self.cast:
            o = self.mark(to, t)
            if o is None:
                return 0, 0, 0
            ox, od = self.seen(s['view'], o['x'], o['d'])
            sat = {q: (self.now(self.K[q]['sits'], t)[0] or {}).get('h') for q in (w, to)}
            high = {q: P.tall(q) if h is None else self._crown(q, h) for q, h in sat.items()}      # somebody sat is as high as he sits: Trump in his chair looks UP at a man sat on his desk (they were both measured stood)
            dy = (o['up'] + high[to]) - (mk['up'] + high[w])
        else:
            p = self.thing(s['view'], to)
            if p is None:
                raise Bad(f'{w} looks at "{to}": nobody and nothing of that name in view {s["view"]}')
            ox, od = self.seen(s['view'], (p.x0 + p.x1) / 2, p.d0)
            dy = (p.z0 + p.z1) / 2 - (mk['up'] + P.tall(w) - .12)
        x, d = self.seen(s['view'], mk['x'], mk['d'])
        dx = ox - x
        flat_ = math.hypot(dx, od - d) or 1.
        across = float(np.clip(1.25 * dx / flat_, -1, 1))
        return (across if view == 'front' else 0.), float(np.clip(1.4 * dy / flat_, -.7, .7)), (14. * across if view == 'front' else 0.)

    def frame(self, s, w, mk, t, plain_=False):
        """(the frame of him, the drawing it is seen as, what is drawn behind him) at t. plain_: only how he stands (for somebody else's hand)."""
        way, K, k = self.way_of(w, mk, s, t), self.K[w], mk['move']
        inn = self.turned_in(w, mk, way, t); view = 'front' if inn else way
        a, b, u = self.now(K['sits'], t)
        h = a['h'] if a else None
        rise = None
        if b is not None and h != b['h']:                                                    # sitting down or getting up, his feet where they are
            rise = (h if b['h'] is None else b['h'], u if b['h'] is None else 1 - u)
            h = rise[0]
        act = self.leant(w, h, t) if h is None else self.acts(w, h, t)                         # (sat, the kit's own seated lean, below)
        rest_ = 'hang' if h is None or rise else 'lap'
        arms, reach, gesture, beside = self.arms(w, t, rest_), {}, {}, {}
        if 'armrest' in str(arms) and not SI.armed(self.sits_as(w, h, t)):                     # `arms: armrests` carried on into a place where there are none
            arms = {sd: [(rest_ if n == 'armrest' else n, v) for n, v in q] for sd, q in arms.items()}
        if h is None and any(q is a and p['h'] is not None and p['t0'] >= s['t0'] - 1e-6 for p, q in zip(K['sits'], K['sits'][1:])):      # got up in this shot: `arms: lap` has no lap to lie on any more (his hands went back to where it had been)
            arms = {sd: [('hang' if n == 'lap' else n, v) for n, v in q] for sd, q in arms.items()}
        for sd in 'LR':
            c = K['hand ' + sd]
            a, b, u = self.now(c, t)
            if (a is None or a['at'] is None) and b is None:
                continue
            A = self.spot(s, w, mk, sd, a['at'], t, view) if a and a['at'] else None
            Z = self.spot(s, w, mk, sd, b['at'], t, view) if b and b['at'] else None
            if h is not None and not rise and b is not None:                                  # sat, a hand comes from the lap and goes back there
                at = lambda q: self.named_at(w, mk, sd, max(self.arms(w, q, 'lap').get(sd, [('lap', 1.)]), key=lambda v: v[1])[0], t, view)      # noqa: B023,E731  or from and to wherever `arms:` has it by then
                A, Z = at(b['t0'] - 1e-3) if A is None else A, at(b['t1'] + 1e-3) if Z is None else Z
            v, far = (A, 1.) if b is None else (Z, u) if A is None else (A, 1 - u) if Z is None else (A + (Z - A) * u, 1.)
            if v is None:
                continue
            other = arms.pop(sd, None)
            if other and any(n not in ('hang', rest_) and x > .002 for n, x in other):         # a gesture while the hand is on a thing: from the thing to the gesture and back to it, elbow and hand each going straight (House of Commons:
                gesture[sd], far = [('hang' if n == rest_ else n, x) for n, x in other], 1.    # it left the desk at once and hopped into the gesture). 'hang' is then where the reach has him
            on_ = [q for q in (a, b) if q and q['at']]
            if view == 'front' and h is None and not rise and not inn and sd not in gesture and all(q['at'][0] == 'on' and q['at'][1] not in self.cast for q in on_) and .24 < v[0] * (1 if sd == 'L' else -1) < .62 and .5 < v[1] / P.tall(w) * 1.0 + .05 < .62:
                beside[sd], gesture[sd] = tuple(v[:2]), [('hang', 1 - far), ('rest_on', far)] if far < 1 else [('rest_on', 1.)]      # beside him at hip height: his elbow stays by his side (Sam, 25 Dec, the King's hand on the chair: the elbow was thrust out)
                continue
            reach[sd] = (np.array(v, float), far)
        eyes, nod, turn = self.eyes(s, w, mk, t, view)
        toy = self.toying(s, w, t, h) if view == 'front' and not plain_ else None
        if toy:                                                                              # a toy flown (toys.py): the hands that hold one, the eyes and the head are the move's own
            size = P.tall(w) / 1.83
            for sd, v in toy['hands'].items():
                arms.pop(sd, None), gesture.pop(sd, None), beside.pop(sd, None)
                reach[sd] = (np.array(v, float) * size + [0, h or 0., 0], 1.)                # (sat: the move's heights are over his seat)
            for sd in {*reach} - {*toy['hands']}:                                            # his other hand, resting on something near him: no further out than the drawing can put it (it hung 8 cm above the lectern)
                reach[sd][0][2] = min(reach[sd][0][2], .28)
            lean_ = toy['lean']
            if toy['eyes'] is not None:                                                      # None: the plan says where he looks
                eyes, nod, turn = toy['eyes'], toy['nod'], toy['turn']
            elif abs(eyes[0]) > .2:                                                          # he has left his toys for somebody: his whole face goes to them, and down to them if they sit lower (level, he looked over Trump's head)
                low = eyes[1] < -.1
                toy, eyes, nod = dict(toy, head=math.copysign(.85, eyes[0])), (float(np.clip(1.2 * eyes[0], -.9, .9)), eyes[1] - .45 * low), nod + toy['nod'] * low
        go = {sd: v.copy() for sd, (v, _) in reach.items()}
        p, q, u = self.now(K['leans'], t)
        lean = 0. if h is None else (p['deg'] if p else 0.) * (1 - u) + (q['deg'] if q else 0.) * u
        fore, seen_ = self.ahead(s, w, t) if h is None else (0., 0.)
        on_desk = [] if h is None or view != 'front' or toy else [sd for sd in go if any(q and q['at'] and self.rests_arm(w, q['at'], t) for q in self.now(K['hand ' + sd], t)[:2])]      # his forearm lies along the desk (blocks_people.lie_along)
        best = (9., None)
        for tries in range(8 if reach else 1):                                               # the hand's own middle comes to the place, not the wrist: put, look where it came out, put again; the closest try is kept (the last one was, however far it had swung past: a hand near his middle hung in the air with the arm folded, 28 Dec)
            act.elbows = {sd: .45 for sd in toy['hands']} if toy else dict(getattr(self, 'elbows', {}).get(w, {}))                                              # playing, his elbows hang as anyone's do; straight out they looked like wings
            act.along = {sd: B_.Ry(-P.FL.VIEWS[view] - inn * P.FL.INWARD) for sd in on_desk if sd in go}
            f = act.at(t, arms=arms or None, reach={sd: (*(B_.Ry(-P.FL.VIEWS[view] - inn * P.FL.INWARD) @ go[sd]), far) for sd, (_, far) in reach.items()}, look=eyes[0], turn=turn, nod=nod, lean=lean_ if toy else lean)
            if inn:
                f['turned'] = inn
            if fore and seen_ in ('left', 'right'):                                          # got up from an armchair side on: as far ahead of his mark along the picture
                f.update(root=np.asarray(f['root'], float) + self.along(seen_, view, fore))
            elif fore and view in ('front', 'back'):
                f.update(root=np.asarray(f['root'], float) + [0, 0, fore], ahead=np.array([0., 0., fore]), sat_tip=seen_, fore=fore if view == 'front' else -fore)
            if h is not None and view == 'front' and self.lap_shows(w, t):
                f['tip'] = P.FL.LAP                                                          # sat facing us, his lap shows (not behind a desk, where it is out of sight)
            if h is not None and not rise:
                lap_ = SI.on(self, w, t)
                if lap_:
                    f['on_lap'] = lap_
            if reach:
                f['placed'] = tuple(sd for sd, (_, far) in sorted(reach.items()) if far > .5)
            put = [sd for sd, (_, far) in reach.items() if far > .99]
            if not put:
                break
            G = P.laid(w, PO.turn(f, view) if view != 'front' else f, view)
            miss = {sd: reach[sd][0][:2] - G['hand' + sd] for sd in put}
            off = max(float(np.hypot(*q)) for q in miss.values())
            if off < best[0]:
                best = (off, f)
            if off < .004 or tries == 7:
                f = best[1]
                break
            for sd in put:
                go[sd][:2] += np.clip(miss[sd], -.15, .15) * (1. if tries < 2 else .5)
        if h is None and not plain_:
            for q in K['shuffles']:
                if q['t0'] <= t < q['t1']:
                    P.shift_weight(f, w, P.restless(t - s['t0'], self.cast_no(w)) * q['by'])
            for q in K['sways']:
                if q['t0'] <= t < q['t1']:
                    P.shift_weight(f, w, self.song.sway(t) * q['by'] * min(1., (t - q['t0']) / .5 if q['t0'] > s['t0'] + .02 else 1., (q['t1'] - t) / .5 if q['t1'] < s['t1'] - .02 else 1.))
            for q in K['sighs']:
                if q['t0'] <= t < q['t1']:
                    P.sigh(f, t - q['t0'])
            for q in K['laughs']:
                if q['t0'] <= t < q['t1']:
                    P.laugh(f, t - q['t0'], q['t1'] - t, list(self.cast).index(w), q['by'], dots=self.level(s['view'])[0].ppm(self.seen(s['view'], mk['x'], mk['d'])[1]) * self.camera(s, t)[0], body=w)
        for q in K['shrugs']:
            if q['t0'] <= t < q['t1'] and not plain_:
                P.shrug(f, w, t - q['t0'], q['by'], [sd for sd, (_, far) in reach.items() if far > .5])
        if beside:
            f['rest_on'] = beside
        f['shake'] = self.shake(s, w, mk, t)
        a, b, u = self.now(K['points'], t)
        if (a and a['at'] or b and b['at']) and not plain_:
            sd, name = (b or a)['at'] or a['at']
            u = (1. if a and a['at'] else 0.) * (1 - u) + ((1. if b['at'] else 0.) * u if b else 0.)
            f['point_to'] = {sd: self.tip(s, mk, name, t)}
            gesture[sd] = [('hang', 1. - u), ('point', u)] if u < 1 else [('point', 1.)]
        if gesture:
            f.update(arms={**f.get('arms', {}), **gesture}, glide='ahead')
        a, b, u = self.now(K['lit'], t)
        if a or b:                                                                           # a light of the scene's own on him (a fire, a magic star) while the place is dark
            v = a['by'] if a else 0.
            f['lit'] = round(v + ((b['by'] - v) * u if b else 0.), 3)
        a, b, u = self.now(K['turns'], t)
        side_on = ((b if b and u >= .5 else a) or {}).get('round')
        if side_on and view == 'front':                                                      # the head drawn side on over a body that faces us: a straight swap, as every turn
            f['R'] = np.array(f['R'])
            f['R'][B_.B['head']] = B_.Ry(side_on) @ f['R'][B_.B['head']]
        if ((b if b and u >= .5 else a) or {}).get('in') and view in ('left', 'right'):       # side on, his face turned in towards us (three-quarter), still looking the way he faces: a straight swap too
            f['R'] = np.array(f['R'])
            f['R'][B_.B['head']] = B_.Ry(-90. if view == 'right' else 90.) @ f['R'][B_.B['head']]
            f['head_in'] = 1
        ex, talk = f['ex'], act.lips(t)[1]
        mood = act.acted(self.feeling(w, t), t)
        ex['jaw'] = ex.get('jaw', 0.) * mood.pop('voice', 1.)
        mood = {**mood, 'jaw': mood['jaw'] * self.still_saying(w, t)} if mood.get('jaw', 0.) > 0 else mood
        teeth = mood.get('clench', 0.) > .5                                                  # said through shut teeth: the lips stay drawn back from them
        for q, v in mood.items():                                              # the feeling's own mouth gives way to the words and comes back after them
            if q == 'gaze':
                continue
            ex[q] = ex.get(q, 0.) + v * (1 - (.3 if teeth else 1.) * talk) if q in ('jaw', 'wide', 'lip_up') else v * (1 - .22 * talk) if q == 'smile' else v
        blink = f['face'].get('open', 1.)
        f['ex'] = {q: v for q, v in ex.items() if q == 'lids' or abs(v) > .004}
        if blink < .5 and max(mood.get('browL', 0.), mood.get('browR', 0.)) < 1.:                # a raised brow is held at them: no blink breaks it (Keyboard Karen's last shot)
            f['ex']['blink'] = 1.
        p, q, u = self.now(K['looks'], t)                                                    # a feeling's own glance up or down is only for eyes nobody has sent anywhere: 'pleading' looked at the sky while the plan said at them (25 Dec)
        sent = (p is not None and p['to'] != 'speaker') * (1. if q is None else 1 - u) + (q is not None and q['to'] != 'speaker') * u
        down = self.feeling(w, t).get('gaze', 0.) * (1 - sent) - eyes[1]                                  # the drawing's own eyes go DOWN with a bigger number; ours went in the wrong way up until 24 Dec (`looks: down` looked up)
        f['ex']['look'] = (float(eyes[0]), float(np.clip(down, -1, 1)))
        p, q, u = self.now(K['looks'], t)
        cross = (p is not None and p['to'] == 'crossed') * (1 - u) + (q is not None and q['to'] == 'crossed') * u
        if cross:
            f['ex']['cross'] = float(cross)
        a, b, u = self.now(K['holds'], t)
        if a and a['held']:
            f['held'] = {sd: dict(v) for sd, v in a['held'].items()}
        if toy and toy.get('head') is not None and inn:                                       # his head goes round after the toy by degrees
            f['head_part'], f['head_own'] = max(.06, abs(toy['head'])), math.copysign(1., toy['head'])      # (either way, whichever way his body is turned)
        if toy:
            f['held'] = {**f.get('held', {}), **toy['toys']}
            f['root'] = np.asarray(f['root'], float) + [0, toy['bounce'], 0]
            f['shrug'] = {sd: toy['shrug'] for sd in 'LR'}
        behind = None
        if rise is not None:
            out_ = SI.out(self.sits_as(w, h, t))
            still = self.acts(w, None, t).at(t) if rise[1] > .3 else None                         # he ends in his own way of standing (his weight on one leg), not the kit's plain one
            g = PO.rise(w, *rise, room=.23 if view not in ('front', 'back') and not out_ else None, out=out_ if view not in ('front', 'back') else 0., sat=f, up=still, tip=f.get('tip', P.FL.TIP))            # side on his feet come back under him first, so he ends where he stands (else he snaps back 35 cm: Patriots 2 again)
            f = {q: v for q, v in f.items() if q not in ('four', 'legs') or q in g}
            f = dict(f, root=g['root'], tip=g['tip'], sat_tip=g['sat_tip'], ahead=g['ahead'], R=np.where(np.isin(np.arange(len(g['R'])), [B_.B[q] for q in ('neck', 'head')])[:, None, None], f['R'], g['R']), glide=True,
                     arms=dict(g['arms'], **{sd: arms[sd] for sd in f.get('held', {}) if sd in arms}))
        if k is not None and not plain_:
            if k['kind'] in WALK:
                i = (t - k['t0']) * 24.
                g = k['F'][min(max(int(round(i)), 0), len(k['F']) - 1)]
                rest = act.at(t, look=eyes[0], turn=0., nod=nod)
                out = smooth((t - k['t1']) / k['still'])
                g = between(rest, g, smooth(1 + (t - k['t0']) / LEAD)) if i < 0 else between(g, rest, out)
                was = B_.joints(w, f) if reach else None
                if seen_ in ('left', 'right'):
                    f = dict(f, R=np.array(g['R']), root=np.asarray(g['root'], float) + self.along(seen_, view, fore))
                else:
                    f = dict(f, R=np.array(g['R']), root=np.asarray(g['root'], float) + ([0, 0, fore] if view in ('front', 'back') else [0, -seen_ * fore, 0]), **({} if view in ('front', 'back') else dict(down=seen_ * fore, fore=fore)))      # (side on, along the line in front of the chair, lower in the picture)
                f['R'][B_.B['head']] = rest['R'][B_.B['head']] if view != 'front' else g['R'][B_.B['head']]
                for sd, (_, far) in reach.items():                                            # a hand on a rail that goes along with him stays on it as he walks (it swung free: nobody pushed the trolley, 25 Dec)
                    B_.reach(f, w, 'arm' + sd, was['wr' + sd], w=far)
                if not any(sd in f.get('held', {}) for sd in 'LR') and all(arms.get(sd, [('hang', 1.)]) == [('hang', 1.)] for sd in 'LR'):
                    f.pop('arms', None)
            else:
                d = _act(w, k['what'], way)
                i = min(int(round((t - k['t0']) * 24)), len(d['F']) - 1)
                if d['view'] == 'front':
                    i = int(round((t - k['t0']) * 24)) % len(d['F'])
                view = d['view']
                g = d['F'][i]
                if k.get('ease'):                                                            # into it and out of it over a few drawings, never in one
                    still = PO.turn(act.at(t), view) if view != 'front' else act.at(t)
                    a, z = np.asarray(d['F'][0]['root'], float), np.asarray(g['root'], float)
                    cut = self.shot(k['t0'] + 1e-6)
                    if k['t0'] > cut['t0'] + .1 and t < k['t0'] + .25:
                        g = dict(g, **{q: v for q, v in between(dict(still, root=np.asarray(still['root'], float) * [0, 1, 0] + a * [1, 0, 1]), g, smooth((t - k['t0'] + 1. / FPS) / .25)).items() if q in ('R', 'root')})
                    elif k['t1'] < cut['t1'] - .05 and t > k['t1'] - .25 and d['view'] == view:
                        g = dict(g, **{q: v for q, v in between(g, dict(still, root=np.asarray(still['root'], float) * [0, 1, 0] + z * [1, 0, 1]), smooth(1 - (k['t1'] - t) / .25)).items() if q in ('R', 'root')})
                f = dict(g, ex=f['ex'], shake=f['shake'])
                if g.get('shut'):                                                            # fainted (blocks_falls)
                    f['ex'] = dict(f['ex'], blink=1.)
                return f, view, ('act', k['what'], view, i)
        ride = self.riding(s, w, t)
        if ride:
            if view == 'front':                                                               # from the foot he is sat up against the raised back; the blanket has his legs
                g = PO.sit(w, h=.46, lean=-10., head=6.)
                f = dict(f, R=np.where(np.isin(np.arange(len(g['R'])), [B_.B[q] for q in ('neck', 'head')])[:, None, None], f['R'], g['R']), root=np.asarray(g['root'], float) - [0, .56, 0])
                f.pop('arms', None)
                return f, view, None
            g = _act(w, 'lie_trolley', view)['F'][0]
            return dict(g, ex=f['ex'], shake=f['shake']), view, None
        c = PH.chair_at(self, s, w, mk, t)
        k = next((q for q in K['topples'] if s['t0'] - 1e-6 <= q['t0'] <= t + 1e-6 and t < s['t1']), None)
        if k is not None and not plain_:
            if view != 'front' or h is None:
                raise Bad(f'line {k["n"]}: {w} topples: only somebody sat on a chair and facing us (nobody has drawn the rest)')
            import blocks_topple as TP
            f = TP.tip(f, k['way'], t - k['t0'])
        if c and not plain_:                                                                 # it stands where it stands: he sits down on it and gets up from it
            q, _ = PH.seat_drawn(self, s, c, t)
            behind = ('sofa', q, PH.nearest_on(self, s, c, t)) if c.get('kind') == 'sofa' else ('chair', q)      # a sofa is a piece of its own (things()), whoever sits on it
        return (PO.turn(f, view) if view != 'front' else f), view, behind

    def toying(self, s, w, t, h=None):
        """What `plays:` has him do at t (toys.flight), or None."""
        import toys
        K = [k for k in self.K[w]['plays'] if s['t0'] - 1e-6 <= k['t0'] < s['t1']]
        go = next((k for k in reversed(K) if k['t0'] <= t + 1e-6 and k['what'] in (*toys.MOVES, *toys.PRESS, 'nothing')), None)
        if go is None or go['what'] == 'nothing' or (go['what'] in toys.SAT) != (h is not None):      # a move for somebody stood is not played sat, nor the other way round
            return None
        if go['what'] in toys.PRESS:
            return toys.flight(go['what'], t - go['t0'], [(k['what'], k['t0'] - go['t0']) for k in K if k['t0'] >= go['t0'] and k['what'] in toys.CUES])
        on = next((k['t0'] for k in K if k['t0'] >= go['t0'] and k['what'] == toys.MOVES[go['what']]), None)
        return toys.flight(go['what'], t - go['t0'], None if on is None else on - go['t0'])

    def leant(self, w, h, t):
        """The actor, leaning as far as the plan has him at t: his hands reach from there."""
        a, b, u = self.now(self.K[w]['leans'], t)
        deg = round(4 * ((a or {}).get('deg', 0.) * (1 - u) + (b or {}).get('deg', 0.) * u)) / 4
        if not deg:
            return self.acts(w, h, t)
        import copy
        key = ('leant', w, SI.way(self.sits_as(w, h, t)), deg, self.shot(t).get('voice'))
        if key not in self.kept:
            act = self.kept[key] = copy.copy(self.acts(w, h, t))
            act.f0 = dict(act.f0, R=np.array(act.f0['R']))
            for m, part in (('abdomen', .45), ('chest', 1.), ('neck', .6), ('head', .2)):    # bent at the hips, the head carried back up to look ahead
                if m in B_.B:
                    act.f0['R'][B_.B[m]] = B_.Rx(deg * part) @ act.f0['R'][B_.B[m]]
        return self.kept[key]

    def arms(self, w, t, rest='hang'):
        """The named places of both hands at t, on their way or there. A hand asked to reach for a thing has let go of its place by the time it sets off; one that holds something holds it up. rest: a hand with
        nothing to do (in the lap, for somebody sat)."""
        K, was = [], {}
        for k in self.K[w]['holds']:
            for sd in {*was, *k['held']}:
                if k.get('lapped'):                                                          # on to his lap, or up off it: the hand goes down to it, and comes up with it (seated.py)
                    K += [dict(sides={sd: [('hang', 1.)]}, t0=k['t1'] - SI.DOWN, t1=k['t1'])] + ([dict(sides={sd: [('hold', 1.)]}, t0=k['t1'], t1=k['t1'] + SI.DOWN)] if sd in k['held'] else [])
                    continue
                if sd in k['held']:
                    to = 'hang' if k['held'][sd]['kind'] in PH.HANGS else 'hold'
                    at = k['t1'] + (PH.BACK if k.get('fetched') else 0.)
                else:
                    to, at = 'hang', k['t1'] - (PH.FETCH if k.get('fetched') else 0.)
                K.append(dict(sides={sd: [(to, 1.)]}, t0=at, t1=at))
            was = k['held']
        K += [dict(k, sides=k['arms']) for k in self.K[w]['arms']]
        for k in self.K[w]['topples']:                                                       # going over, the arm on the high side is flung out to that side, unless the plan has it somewhere: left at rest it hung stiff
            K.append(dict(sides={'L' if k['way'] < 0 else 'R': [('shrug', 1.)]}, t0=k['t0'] - .1, t1=k['t0'] + .3))      # across his chest like a loose piece, through the desk (The Patriots 2, animatic 3)
        for sd in 'LR':
            for k in self.K[w]['hand ' + sd]:
                if k['at'] is not None and k['at'][0] != 'held' and not k.get('straight'):
                    K.append(dict(sides={sd: [('hang', 1.)]}, t0=k['t0'] - .3, t1=k['t0']))
        out = {}
        for sd in 'LR':
            cur = [('hang', 1.)]
            for k in sorted((k for k in K if sd in k['sides']), key=lambda k: k['t1']):
                u = 1. if t >= k['t1'] - 1e-9 else smooth((t - k['t0']) / max(k['t1'] - k['t0'], 1e-6))
                if u > 0:
                    cur = k['sides'][sd] if u >= 1 else [(n, v * (1 - u)) for n, v in cur] + [(n, v * u) for n, v in k['sides'][sd]]
            out[sd] = cur
        if rest != 'hang':
            out = {sd: [(rest if n == 'hang' else n, v) for n, v in q] for sd, q in out.items()}
        return {} if all(v == [(rest, 1.)] for v in out.values()) else out

    def own_looks(self, w):
        """The looks drawn for this one person (looks=dict(...) in their trace), by name; {} for anybody without."""
        s = self.cast.get(w)
        return (B_.face_of(s).P.get('looks') or {}) if s and s.get('face') else {}

    def feeling(self, w, t):
        a, b, u = self.now(self.K[w]['face'], t)
        A, Z = (a or {}).get('ex', {}), (b or {}).get('ex', {})
        rest = lambda q: 1. if q in ('lids', 'voice') else 0.                                            # noqa: E731
        return {q: A.get(q, rest(q)) * (1 - u) + Z.get(q, rest(q)) * u for q in {*A, *Z}} if b else dict(A)

    def still_saying(self, w, t):
        """1 while a face that is open by itself (a shout, a gasp) may hold the mouth open, 0 once the words it was put on for are over: a shout shuts within .12 s of the last word, and in a pause of .18 s or more (two drawings: "Well, (gape) f**k you").
        (Christmas Preach, 27 Dec: the King's mouth sprang wide and silent after "you.") A gasp that starts after the words, or on somebody who has said nothing in this shot, stays open."""
        s = self.shot(t)
        said = [(a, b) for a, b, sh in self.track.get(w, ()) if sh != 'rest' and s['t0'] - .3 < b <= t + 1e-6]
        a, b, _ = self.now(self.K[w]['face'], t)
        if not said or (b or a or {}).get('t0', -9.) > max(q for _, q in said) - .05:
            return 1.
        end = max(q for _, q in said)
        on = min((p for p, q, sh in self.track[w] if sh != 'rest' and p > end - 1e-6 and p < s['t1']), default=1e9)
        return 1. if on - end < .18 else 1. - smooth(min(1., (t - end) / .12)) if t < on else 1.

    def leave_with_the_shot(self, fix):
        """A subtitle whose words are over leaves at the cut, and the next comes up with the new shot, if its own words start there ("for my royal collection," hung over the cut back to the hall,
        twice: 26 and 27 Dec)."""
        import subtitles as SUB
        for ln in self.lines:
            hw = ln.get('words') or ln.get('guess')
            if ln.get('_cut') or not hw:
                continue
            ln['_cut'], q, k = True, [list(p) for p in SUB.pieces(ln, fix)], 0
            if sum(len(c.split()) for c, _ in q) != len(hw):
                continue
            for i, (c, at) in enumerate(q):
                if i:
                    for cut in (s['t0'] - ln['start'] for s in self.D['shots']):
                        if hw[k - 1][1] - ln['start'] <= cut + .12 and hw[k][0] - ln['start'] - .3 <= cut < at:
                            q[i][1] = cut
                k += len(c.split())
            ln['_pieces'] = [tuple(p) for p in q]

    def nod_size(self, s, mk, t):
        """Degrees of a nod that moves a face about 14 dots down the picture, whatever the framing: 4 in a chest shot, 11 with the knees in (measured). One size for all was too small to see in a wide shot and comic in a close one (Open Wounds
        notes 23.1 and 26: 7 dots read as no nod, 22 as a head-bob)."""
        face = .26 * self.level(s['view'])[0].ppm(max(.4, self.seen(s['view'], mk['x'], mk['d'])[1]), mk['up']) * self.camera(s, t)[0]
        return float(np.clip(3.9 * 480. / max(face, 1.), 2.2, 13.))

    def cast_no(self, w):
        return list(self.cast).index(w)

    def tip(self, s, mk, name, t):
        """Where on the picture a finger points at a thing: its near edge, a little over the middle; metres from between his feet."""
        cam = self.level(s['view'])[0]
        p = self.thing(s['view'], name)
        q = [cam.p(*self.seen(s['view'], a, b), c) for a in (p.x0, p.x1) for b in (p.d0, p.d1) for c in (p.z0, p.z1)]
        x, d = self.seen(s['view'], mk['x'], mk['d'])
        X0, Y0 = cam.foot(x, d, mk['up'])
        xs, ys, k = [v[0] for v in q], [v[1] for v in q], cam.ppm(d, mk['up'])
        side = 1 if (min(xs) + max(xs)) / 2 > X0 else -1
        X = (min(xs) if side > 0 else max(xs)) + side * .16 * (max(xs) - min(xs))
        return (X - X0) / k, (Y0 - (min(ys) + .42 * (max(ys) - min(ys)))) / k

    def shake(self, s, w, mk, t):
        """How far the face has slid sideways in a head shake (blocks_face.Draw's `shake`), + to the right of the picture; sized to the framing as a nod is, SHAKE times as far."""
        for k in self.K[w]['shakes']:
            if k['t0'] < t < k['t1']:
                for (a, x), (b, y) in zip(SWINGS, SWINGS[1:]):
                    if t - k['t0'] <= b + 1e-6:
                        return float(np.clip(SHAKE * self.nod_size(s, mk, t), 7., 12.)) * k['by'] * (x + (y - x) * smooth((t - k['t0'] - a) / (b - a)))
        return 0.

    def eyes(self, s, w, mk, t, view):
        a, b, u = self.now(self.K[w]['looks'], t)
        way = self.way_of(w, mk, s, t); inn = self.turned_in(w, mk, way, t)
        rest = mk['faces'] if mk['faces'] in self.cast else way if inn and way != 'front' else 'us'            # (turned in, with nobody to look at, he looks the way he faces)

        def own():                                                                          # nothing written: whom he speaks to, or whoever speaks (playing.minds)
            p, q, r = self.now(self.minds[w], t)
            v = np.array(self.looking(s, w, mk, p['to'] if p else rest, t, view), float)
            return v if q is None else v + (np.array(self.looking(s, w, mk, q['to'], t, view), float) - v) * r
        one = lambda k: self.looking(s, w, mk, k['to'], t, view) if k and k['to'] != 'speaker' else own()                                                         # noqa: E731
        v = np.array(one(a), float)
        if b:
            v = v + (np.array(one(b), float) - v) * u
        if inn:                                                                             # the face has gone part of that way already: the eyes go the rest, or come back to us
            v[0] = np.clip(v[0] - .5 * inn, -1, 1)
        turn = float(v[2])
        nod = -6. * float(v[1]) + 13. * (((a or {}).get('to') == 'reading') * (1 - u) + ((b or {}).get('to') == 'reading') * u)
        c, d, u = self.now(self.K[w]['turns'], t)
        if c or d:
            x = c['deg'] if c else turn
            turn = x if d is None else x + (d['deg'] - x) * u
        for k in self.K[w]['nods']:
            if k['t0'] < t < k['t1']:
                nod += self.nod_size(s, mk, t) * math.sin(math.pi * (t - k['t0']) / (k['t1'] - k['t0'])) ** 2
        return (float(v[0]), float(v[1])), nod, float(np.clip(turn, -25, 25))

    # -------------------------------------------------------- the camera
    def _framed(self, what, s, t):
        """(zoom, cx, cy) of one framing, and what is wrong with it."""
        w = what.split()
        follow = 'follow' in w
        w = [q for q in w if q != 'follow']
        if not w or w == ['view']:
            return (1., 540., 960.), None
        m = re.match(rf'view\s+({NUM})\s+times(?:\s+at\s+({NUM})\s+({NUM}))?$', what)
        if m:                                                                                # the view itself, nearer: `view 1.1 times at 521 1010` (the middle of the picture, in the view's own dots)
            return (float(m.group(1)), float(m.group(2) or 540), float(m.group(3) or 960)), None
        m = re.match(rf'on\s+(.+?)\s+high\s+({NUM})$', what)
        if m:                                                                                # close on things and people, by the metres the picture is tall
            box = []
            for n in (q.strip() for q in m.group(1).split(',')):
                if n in self.cast:
                    mk = self.mark(n, s['t0'])
                    x, d = self.seen(s['view'], mk['x'], mk['d'])
                    seat = self.now(self.K[n]['sits'], s['t0'])[0]
                    c = self.level(s['view'])[0]
                    if n in s['rides'] and not self.aboard(s, n):                            # lying or propped up on a trolley: his head is where he is drawn, not where he would stand
                        f, view, _ = self.frame(s, n, mk, s['t0'])
                        hx, hy = PO.spots(P.laid(n, f, view))['crown'][:2]
                        box.append((*c.p(x + float(hx), d, mk['up'] + float(hy) - .1), c.ppm(d)))
                        continue
                    box.append((*c.p(x, d, mk['up'] + (self._crown(n, seat['h']) if seat and seat['h'] else P.tall(n)) - .3), c.ppm(d)))
                    continue
                p = self.thing(s['view'], n)
                if p is None:
                    raise Bad(f'line {s["camera"][0]}: camera: nothing called "{n}" in view {s["view"]}')
                x, d = self.seen(s['view'], (p.x0 + p.x1) / 2, (p.d0 + p.d1) / 2)
                c = self.level(s['view'])[0]
                box.append((*c.p(x, d, (p.z0 + p.z1) / 2), c.ppm(d)))
            X, Y, k = (float(np.mean([b[i] for b in box])) for i in range(3))
            z = max(1., 1920. / (float(m.group(2)) * k))
            return (z, float(np.clip(X, 540 / z, 1080 - 540 / z)), float(np.clip(Y, 960 / z, 1920 - 960 / z))), None
        who = w[1:] or s['people']
        if w[0] not in FRAMES or [q for q in who if q not in self.cast]:
            raise Bad(f'line {s["camera"][0]}: camera: view, or {", ".join(FRAMES)} and who: "{what}"')
        cam, _ = self.level(s['view'])
        t = t if follow else s['t0']
        box = []
        for q in who:
            mk = self.mark(q, t)
            if mk is None:
                raise Bad(f'line {s["camera"][0]}: {q} has no mark in shot {s["name"]}')
            x, d = self.seen(s['view'], mk['x'], mk['d'])
            X, Y = cam.foot(x, d, mk['up'], self.hang(q, t))
            a, b, _ = self.now(self.K[q]['sits'], t)
            sat, k = a and a['h'], cam.ppm(d, mk['up'])
            up = (P.tall(q) if not sat else self._crown(q, sat)) * k
            box.append((X, Y - up, P.tall(q) * k, k))
        top = min(b[1] for b in box)
        high = max(b[2] for b in box) * FRAMES[w[0]]
        wide = max(b[0] for b in box) - min(b[0] for b in box) + (.84 if len(box) > 1 or w[0] in ('whole', 'knees', 'waist') else .66 if w[0] == 'chest' else .34) * max(b[3] for b in box)
        z = min(1920. / high, 1080. / wide)
        low = None if z >= .999 else f'shot {s["name"]}: "{what}" needs {1 / z:.2f} times more than view {s["view"]} shows: write a wider view (a shorter lens)'
        z = max(1., z)
        mid = (max(b[0] for b in box) + min(b[0] for b in box)) / 2
        return (z, float(np.clip(mid, 540 / z, 1080 - 540 / z)), float(np.clip(top + (.5 - CROWN) * 1920 / z, 960 / z, 1920 - 960 / z))), low

    @lru_cache(64)
    def _crown(self, w, seat, on=None):
        k = next((q for q in self.K[w]['sits'] if q['h'] == seat), None)
        return float(PO.spots(P.laid(w, PO.sit(w, h=seat) if k is None or k['lap_of'] else self.sat0(w, k)))['crown'][1])

    def camera(self, s, t):
        if not s['camera']:
            return (1., 540., 960.)
        K = []
        for k in keys(s['camera'][1]):
            fr = k['frm'] and self.when(k['frm'], s['camera'][0], s)
            by = k['by'] and self.when(k['by'], s['camera'][0], s)
            over = k['over'] or .8
            t0 = fr if fr is not None else by - over if by is not None else s['t0']
            K.append(dict(k, t0=t0, t1=t0 if fr is None and by is None else by if by is not None else fr + over))
        a, b, u = self.now(K, t)
        A = np.array(self._framed((a or K[0])['what'], s, t)[0])
        if b:
            Z = np.array(self._framed(b['what'], s, t)[0])
            z = A[0] * (Z[0] / A[0]) ** u                                                    # a push grows by the same share every drawing
            q = (z - A[0]) / (Z[0] - A[0]) if abs(Z[0] - A[0]) > 1e-6 else u
            A = np.array([z, *(A[1:] + (Z[1:] - A[1:]) * q)])
        return tuple(float(v) for v in A)

    # -------------------------------------------------------- the place's own crowd
    def crowd(self, s, t):
        """What the crowd of a place is told at t (None: the place has none): whom they look at, who of them is in the shot himself, who joins in."""
        if not any('told' in p.kind for p in self.pieces(s['view'])):
            return None
        if 'crowd_' not in s:
            n, val = s['crowd'] or (s['n'], '')
            at = lambda w, t: (lambda m: m and (round(m['x'], 3), round(m['d'], 3)))(self.mark(w, t))               # noqa: E731
            say = sorted((q for q in self.lines if q['to'] != 'nobody'), key=lambda q: q['start'])
            first = [q for q in say if q['start'] <= s['t0'] + .3][-1:] or [q for q in say if q['start'] < s['t1']][:1] or say[:1]
            look = [(s['t0'], q['who']) for q in first] + [(q['start'], q['who']) for q in say if s['t0'] + .3 < q['start'] < s['t1']]
            acts, mine = [], []
            for k in keys(val) if val else ():
                t0 = self.when(k['frm'], n, s) if k['frm'] else s['t0']
                m = re.match(r'looks at (\S+)$', k['what'])
                a = re.match(rf'(?:(\w+)\s+)?(jeers|rise)(?:\s+({NUM}))?$', k['what'])
                if m and m.group(1) in self.cast:
                    mine.append((t0, m.group(1)))
                elif a:
                    side = a.group(1) if a.group(1) not in ('everybody', 'some') else None
                    acts.append(dict(what=a.group(2), side=side, share=float(a.group(3) or dict(jeers=.5, rise=.09)[a.group(2)]), t0=t0))
                elif k['what'] == 'calm':
                    for q in acts:
                        q.setdefault('t1', t0)
                else:
                    raise Bad(f'line {n}: crowd: `looks at SOMEBODY`, `government jeers`, `opposition jeers .45`, `some rise` or `calm`: "{k["what"]}"')
            look = sorted([q for q in look if not mine or q[0] < mine[0][0]] + mine, key=lambda q: q[0])
            s['crowd_'] = dict(look=[(a, at(w, max(a, s['t0'])) or (0., 1.)) for a, w in look] or [(s['t0'], (0., 1.))], acts=acts, no=next(i for i, q in enumerate(self.D['shots']) if q['name'] == s['name']))
        whole = [i / FPS for i in range(*(round(s[q] * FPS) for q in ('t0', 't1')))] if self.rendering else None        # a render asks for the whole shot at once
        return dict(s['crowd_'], span=whole, gone=[*s['people'], *((round(m['x'], 3), round(m['d'], 3)) for w in s['people'] for m in [self.mark(w, t)] if m)])

    # -------------------------------------------------------- one drawing
    def state(self, t):
        s = self.shot(t)
        cam, _ = self.level(s['view'])
        out = []
        for w in s['people']:
            mk = self.mark(w, t)
            if mk is None:
                continue
            f, view, behind = self.frame(s, w, mk, t)
            x, d = self.seen(s['view'], mk['x'], mk['d'])
            if d < .25:
                continue
            X, Y = cam.foot(x, d, mk['up'], self.hang(w, t))
            out.append(dict(who=w, f=f, view=view, set=s['view'], X=X, Y=Y, m=1. / cam.ppm(d, mk['up']), d=d, behind=behind, touch=self.touching(w, t), on=self.leaning(s, w, mk, t)))
        for p in list(out):                                                                   # whoever sits on a lap is drawn with the one whose lap it is (blocks_laps)
            k = self.now(self.K[p['who']]['sits'], t)[0]
            o = k and k['lap_of'] and next((q for q in out if q['who'] == k['lap_of']), None)
            if o:
                o['f'] = dict(o['f'], on_lap=dict(kind='person', who=p['who'], f=p['f']))
                out.remove(p)
        beds = [(name, *self.bed(s, name, t).mid, tuple(w for w, q in s['rides'].items() if q[1] == name)) for name in sorted({r['thing'] for r in s['rolls']} | {q[1] for q in s['rides'].values()})]
        return dict(shot=s['name'], view=s['view'], cam=self.camera(s, t), people=out, things=self.things(s, t, out), beds=beds, changed=self.changed(s, t))

    def touching(self, w, t):
        """Whom w has a hand on, or who has one on him."""
        out = set()
        for v in self.cast:
            for sd in 'LR':
                a, b, _ = self.now(self.K[v]['hand ' + sd], t)
                for k in (a, b):
                    o = k and k['at'] and (k['at'][1] if k['at'][0] == 'on' and k['at'][1] in self.cast else k.get('with'))
                    if o and w in (v, o):
                        out.add(o if v == w else v)
        return sorted(out)

    def leaning(self, s, w, mk, t):
        """[(side, thing's name)]: a hand on a thing he stands behind; that arm is drawn once more after the thing, or the desk would cover the hand that lies on it."""
        out = []
        for sd in 'LR':
            a, b, _ = self.now(self.K[w]['hand ' + sd], t)
            k = b if b and b['at'] else a
            if k and k['at'] and k['at'][0] in ('on', 'at') and not k.get('with'):
                p = self.thing(s['view'], k['at'][1]) if k['at'][0] == 'on' else next((q for q in self.pieces(s['view']) if q.it['name'] == k.get('thing')), None)
                if p is not None and self.seen(s['view'], mk['x'], mk['d'])[1] > min(self.seen(s['view'], x, d)[1] for x in (p.x0, p.x1) for d in (p.d0, p.d1)) + .05:
                    out.append((sd, p.it['name']))
        a, b, _ = self.now(self.K[w]['points'], t)
        out += [k['at'] for k in (b if b and b['at'] else a,) if k and k['at']]                                    # the pointing arm lies over what it points at
        return out

    def things(self, s, t, people):
        """Chairs nobody is on, and what stands where it was put down or has not been taken up yet (physical.py)."""
        cam, _ = self.level(s['view'])
        out, taken, sat_on = [], *([self.mark(p['who'], t) for p in people if p['behind'] and p['behind'][0] == kind] for kind in ('chair', 'sofa'))
        for c in self.seats_at:
            if c['place'] is not self.place(s) or not c['run'][0] - 1e-4 <= t < c['run'][1] - 1e-4 or any(math.hypot(c['x'] - m['x'], c['d'] - m['d']) < .06 for m in taken):
                continue
            x, d = self.seen(s['view'], c['x'], c['d'])
            if d > .4:
                X, Y = cam.foot(x, d, c['up'], .45)
                seat, way = PH.seat_drawn(self, s, c, t)
                more, off = {}, .12
                if c.get('kind'):
                    on = [q for q in (c, *c.get('also', ())) if any(math.hypot(q['x'] - m['x'], q['d'] - m['d']) < .06 for m in sat_on)]
                    more = dict(empty=not on, part='far' if on and (way in ('left', 'right') or seat.get('yaw')) and way != 'back' else 'all')      # the arm between them and us is drawn with the one it is beside
                    off = -.55 if way == 'back' and c['kind'] != 'bar stool' else .12                                            # from behind, its back is between them and us
                x_, d_ = PH._plan(self, s['view'], x, d + off) if c.get('kind') else (c['x'], c['d'])
                out.append(dict(kind='chair', X=X, Y=Y, m=1. / cam.ppm(d, c['up']), d=d + off, seat=seat, mark=dict(x=x_, d=d_, up=c['up']), **more))
        for w in s['people']:                                                                # what an act is done with (the wall, the ladder, the plank tripped over, the box carried): there the whole shot, not
            for k in self.moves[w]:                                                          # only while the act lasts, and on a page of its own (on his, it was cut off at the edge of his own drawing)
                if k['kind'] != 'does' or self.shot(k['t0'] + 1e-6)['name'] != s['name']:
                    continue
                mk = self.mark(w, k['t0'] + 1e-6)
                a = _act(w, k['what'], self.way_of(w, mk, s, k['t0'] + 1e-6)) if mk else {}
                x, d = self.seen(s['view'], mk['x'], mk['d']) if mk else (0., 0.)
                if d < .4 or not (a.get('behind') or a.get('front')):
                    continue
                X, Y = cam.foot(x, d, mk['up'])
                i = 0 if t < k['t0'] else min(int(round((min(t, k['t1']) - k['t0']) * 24)), len(a['F']) - 1)
                for side, off in (('behind', .06), ('front', -.30)):
                    if a.get(side):
                        out.append(dict(kind='act', who=w, what=k['what'], side=side, i=i, view=a['view'], X=X, Y=Y, m=1. / cam.ppm(d, mk['up']), d=d + off, mark=dict(x=mk['x'], d=mk['d'] + off, up=mk['up'])))
        for c in PH.on_table(self, s, t):
            x, d = self.seen(s['view'], c['x'], c['d'])
            if d < .3:
                continue
            q = dict(kind=c['kind'], who=c['who'], sd=c['sd'], view=self.view_of(c['who'], c['mark'], s, t), d=d, m=1. / cam.ppm(d, c['z'] - PL.CHEST), z=c['z'], mark=dict(x=c['x'], d=c['d'], up=c['z']))
            q['X'], q['Y'] = cam.p(x, d, c['z'] + PH.FOOT.get(c['kind'], 0.))
            if c['kind'] in PH.FLAT:
                a, b = (v / 2 for v in PH.FLAT[c['kind']])
                q['quad'] = [cam.p(x + i * a, d + j * b, c['z'] + .012) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            out.append(q)
        return out

    PEOPLE_DARK = .62                                                                          # of the set's own dark: people keep some of their colour, or nobody could see them act

    def shade(self, view, lit=0.):
        """A place that goes dark (places_estate's `dark`) takes its people with it."""
        k = max((float(i['raw'].get('dark') or 0) for i in self.sets['views'][view]['items']), default=0.)
        if k <= 0:
            return None
        import places_estate as PE
        return lambda a: np.asarray(PE.nightfall(Image.fromarray(a), k * self.PEOPLE_DARK * (1. - lit)).convert('RGB'))

    def draw_one(self, img, cam, p, shadow=True, only=None):
        """The one place a person is drawn. only: just these parts of him ('armL'), over what is there."""
        import blocks_look
        first = None
        if p['f'].get('tipped'):
            import blocks_topple as TP
            return rustic.whole(img, lambda im: TP.draw(im, cam, p))
        seat = p['behind'][1] if p['behind'] and p['behind'][0] in ('chair', 'sofa') else {}
        if seat and p['behind'][0] == 'chair':
            first = (lambda S, G: P.FL.seat_behind(S, G, seat)) if p['view'] == 'back' and seat.get('yaw') == 180. else (lambda S, G: P.FL.seat_under(S, G, seat)) if seat.get('kind') else lambda S, G: P.FL.chair(S, **seat)      # noqa: E731
        elif seat and p['behind'][2] and p['view'] != 'back' and (p['view'] != 'front' or seat.get('yaw')):
            first = lambda S, G: P.FL.seat_near(S, G, seat)                                    # noqa: E731
        among = any('told' in q.kind for q in self.pieces(p['set']))                          # in a place with a crowd of its own nobody has a shadow, or only the shot's own people would
        G = P.draw(img, cam, p['who'], p['f'], p['X'], p['Y'], p['m'], view=p['view'], first=None if only else first, shadow=shadow and not only and not among, only=only, depth=p['d'] - p['f']['fore'] if p['f'].get('fore') else None, shade=self.shade(p['set'], p['f'].get('lit', 0.)), room=PH.seat_room(seat) if seat.get('kind') else None, twice=bool(p['on'] or p.get('twice')))
        if only:
            return G
        dot = lambda q: cam.P(p['X'] + q[0] / p['m'], p['Y'] - q[1] / p['m'])                 # noqa: E731
        blocks_look.flat(p['who'], G, dot, cam.S(1.) / p['m'], img.size, P.tall(p['who']))
        return G

    def on_screen(self, p, cam):
        z, cx, _ = cam
        return abs(p['X'] - cx) * z <= 540 + .62 / p['m'] * z

    def paint(self, st, t, extra=()):
        import cover
        cam = B.Cam(*st['cam'])
        img = B.canvas()

        def one(p):
            def go(im):
                with cover.person(im, p['who'], p['d'], touch=p['touch']):
                    self.draw_one(im, cam, p)
            return go

        def arm(p, sds, b):
            under = (b.it['name'], *(q.it['name'] for q in self.pieces(st['view']) if q is not b and q.d0 is not None and abs(q.z1 - b.z0) < .03 and q.x0 <= (b.x0 + b.x1) / 2 <= q.x1 and q.d0 <= (b.d0 + b.d1) / 2 <= q.d1))

            def go(im):
                n = cover.mark()
                with cover.person(im, p['who'], p['d'], touch=p['touch']):
                    self.draw_one(im, cam, p, only=tuple('arm' + sd for sd in sds))
                for q in (cover.REC[0].items[n:] if cover.REC[0] is not None else ()):          # lying on it, and on what it stands on: a hand on a keyboard on a desk is no fault
                    q['on'] = under
            return go
        s = self.shot(t)
        turned = 'facing' in self.sets['views'][st['view']]['camera'] and not extra              # everybody has a box on the plan, as the set's own pieces have (places.turned_order)
        actors, sets = [], self.sets
        if st.get('beds'):                                                                     # a trolley and whoever is on it are painted as one: the frame, him, then the blanket and the near rail
            names = tuple(b[0] for b in st['beds'])
            key = (st['view'], names)
            if key not in self.less:
                v = self.sets['views'][st['view']]
                self.less[key] = dict(self.sets, views=dict(self.sets['views'], **{st['view']: dict(v, items=[i for i in v['items'] if i['name'] not in names])}))
            sets = self.less[key]
            for name, *_, on in st['beds']:
                b = self.bed(s, name, t)
                q = sorted((p for p in st['people'] if p['who'] in on), key=lambda p: -p['d'])

                def go(im, b=b, q=q):
                    import places_medical as MED
                    b.fresh()
                    b.args['carry'] = (lambda im: [one(o)(im) if 'deck' in b.kind else MED.lay_on(im, cam, b, o, one(o)) for o in q]) if q else None
                    r = next((r for r in s['rolls'] if r['thing'] == b.it['name']), None)
                    b.args['_spin'] = -math.dist(r['a'], b.mid[:2]) / .1 if r else 0.
                    ds = [b.cam_d(x, d) for x in (b.x0, b.x1) for d in (b.d0, b.d1)]
                    with cover.thing(im, b.it['name'], max(.05, min(ds)), max(ds), laid=True):                                                       # (the checks know it as they know every other piece: without it, a boat's own paint was taken for the sea's, "drawn over" everybody's legs; 25 Dec)
                        b.draw(im, cam, t)
                    w = sys.modules.get('world')
                    if w is not None and w.REC[0] is not None:                                      # who sits or lies in a thing is not going through it
                        w.REC[0].aboard = dict(getattr(w.REC[0], 'aboard', {}), **{o['who']: b.it['name'] for o in q})
                actors.append((b.cam_d(*b.mid[:2]), go, *([(b.x0, b.x1, b.z0, b.z1, b.d0, b.d1)] if turned else [])))
        self._as_written()
        for name, word, v in st.get('changed', ()):
            raw = next(i for i in self.sets['views'][st['view']]['items'] if i['name'] == name)['raw']
            self._lent.append((raw, word, raw.get(word)))
            raw[word] = v
        carried = {w for b in st.get('beds', ()) for w in b[-1]}
        for p in sorted((p for p in st['people'] if self.on_screen(p, st['cam']) and p['who'] not in carried), key=lambda p: -p['d']):
            q = dict(p, mark=self.mark(p['who'], t), G=P.laid(p['who'], p['f'], p['view']))
            if p['f'].get('fore'):                                                            # in front of the chair he has got up from or is walking up to: nearer us than its line
                q['mark'] = dict(q['mark'], d=q['mark']['d'] - p['f']['fore'])
            if p['f'].get('tipped'):                                                          # going over with his chair: where he sat, whatever his arms do on the way (the desk stays in front of him)
                m = q['mark']
                actors.append((p['d'], one(p), *([(m['x'] - .15, m['x'] + .15, m['up'] + .1, m['up'] + 1.2, m['d'] - .2, m['d'] + .2)] if turned else [])))
                continue
            actors.append((p['d'], one(p), *([PH.box(self, s, q)] if turned else [])))
            for name in dict.fromkeys(name for _, name in p['on']):                         # both hands on one thing are laid over it together
                b, sds = self.thing(st['view'], name), ''.join(sd for sd, n in p['on'] if n == name)
                H = [PH._plan(self, st['view'], self.seen(st['view'], q['mark']['x'], q['mark']['d'])[0] + float(q['G']['hand' + sd][0]), p['d']) for sd in sds]
                hx, hd = ([float(np.clip(v, *e)) for v in w] for w, e in zip(zip(*H), ((b.x0, b.x1), (b.d0, b.d1))))
                actors.append((min(self.seen(st['view'], x, b.d0)[1] for x in hx) - .02, arm(p, sds, b), *([(min(hx) - .06, max(hx) + .06, b.z1 + .01, b.z1 + .3, min(hd) - .06, max(hd) + .06)] if turned else [])))
        for c in st['things']:
            fn = (lambda im, c=c: PH.draw_chair(im, cam, c)) if c['kind'] == 'chair' else (lambda im, c=c: rustic.whole(im, lambda im: PH.draw_act(im, cam, c, _act(c['who'], c['what'], c['view'])))) if c['kind'] == 'act' else (lambda im, c=c: PH.draw_lying(im, cam, c))
            m = c['mark']
            # (an empty chair goes before the people: whoever passes close in front of it is laid over it, and the distances still put anybody behind it behind)
            actors.insert(0 if c['kind'] == 'chair' and c['d'] > 0 and c.get('part', 'all') != 'back' else len(actors), (c['d'], fn, *([PH.box(self, s, c) if c['kind'] in ('chair', 'act') else (m['x'] - .05, m['x'] + .05, m['up'] + .01, m['up'] + .2, m['d'] - .05, m['d'] + .05)] if turned else [])))
        if rustic.ON[0]:
            rustic.page(img)
            import setparts
            letters, setparts.LETTERS[0] = setparts.LETTERS[0], []
            rustic.REF.clear()
            rustic.REF.update(self.wobble(s, st))
            extra = [(d, lambda im, fn=fn: rustic.whole(im, fn), *q) for d, fn, *q in extra]
        actors += [(d, fn) for d, fn, *_ in extra]
        crowd = self.crowd(s, t)
        door = next((q for q in self.pieces(st['view']) if q.it['kind'] == 'swing doors' and abs(q.cam_at[0] - q.mid[0]) < 3), None)
        past = [a for a in actors if door is not None and a[0] > door.cam_d(*door.mid[:2]) + .02]                 # whoever is beyond the doors is seen through them, and only there
        actors = [a for a in actors if not any(a is q for q in past)]
        with cover.nearest(img):                                                             # whatever is nearer the lens shows, dot by dot (clipping job, 24 Dec)
            PL.paint_with(img, sets, st['view'], cam, t, actors, layers=('back', 'mid', 'front'), beyond=[a[1] for a in sorted(past, key=lambda a: -a[0])] or None, feed=crowd and dict(crowd=crowd))
        if rustic.ON[0]:
            found, setparts.LETTERS[0] = setparts.LETTERS[0], letters
            if letters is not None:
                letters += found
            if cover.REC[0] is None:                                                         # (the checks look at people and pieces, not at the set's line)
                img = rustic.line(img, st['cam'], self.still_zoom(s), rustic.small((self.name, st['view']), found, img.size[0], st['cam']))
        return self.smear(img, s)

    def still_zoom(self, s):
        """The zoom this shot's rough line is made for: the middle of all it goes through."""
        if 'zoom0' not in s:
            z = [self.camera(s, t)[0] for t in np.linspace(s['t0'], s['t1'] - .01, 9)]
            s['zoom0'] = math.sqrt(min(z) * max(z))
        return s['zoom0']

    def wobble(self, s, st):
        """How big (dots to a metre) each person's rough line is made for, one number a shot: read anew at every size it crawled over somebody who walks to us or is zoomed in on."""
        R = s.setdefault('wobble', {})
        sees = lambda t: self.shot(t)['view'] if s.get('legs') else s['view']                     # noqa: E731
        for p in st['people']:
            w = p['who']
            if w not in R:
                m = []
                for t in np.linspace(s['t0'], s['t1'] - .01, 5):
                    mk = self.mark(w, t)
                    if mk is not None and w not in s['rides']:
                        d = self.seen(sees(t), mk['x'], mk['d'])[1]
                        if d > .25:
                            m.append(self.level(sees(t))[0].ppm(d, mk['up']))
                R[w] = (math.sqrt(min(m) * max(m)) if m else 1. / p['m']) * self.still_zoom(s)
        return R

    @staticmethod
    def _print(*what):
        h = hashlib.sha1()

        def put(v):
            if isinstance(v, np.ndarray):
                h.update(np.round(v.astype(float), 6).tobytes())
            elif isinstance(v, dict):
                for k in sorted(v, key=str):
                    h.update(str(k).encode())
                    put(v[k])
            elif isinstance(v, (list, tuple)):
                for q in v:
                    put(q)
            else:
                h.update(repr(round(v, 6) if isinstance(v, (float, np.floating)) else v).encode())
        put(what)
        return h.hexdigest()

    def key(self, t, extra=()):
        """A fingerprint of everything that is on the drawing at t."""
        st = self.state(t)
        return self._print(*([['rough', self.still_zoom(self.shot(t)), self.wobble(self.shot(t), st)]] if rustic.ON[0] else []), *([['house', houseline.LW, houseline.DT]] if rustic.fine() else []), st['view'], st['cam'], [[p[k] for k in ('who', 'f', 'view', 'X', 'Y', 'm', 'd', 'behind', 'touch', 'on')] for p in st['people']], st['things'], st['beds'], st['changed'], [list(e[2:]) for e in extra],
                           self._set_print(st['view']), [self._who_print(p['who']) for p in st['people']],
                           *[p.kind['told'](p.view, self.crowd(self.shot(t), t), t) for p in self.pieces(st['view']) if 'told' in p.kind],
                           *[['set moves', round(t, 3)]] * any(p.kind.get('moves') for p in self.pieces(st['view'])))       # a piece that moves by itself, @kind(..., moves=True): a drawing with nobody stirring was used twice and the parade hitched (31 Dec)

    _lent = []

    def _as_written(self):
        """Every number a shot's `changes` moved goes back to what the set file says, before the next drawing. It used to stay: a helper that had just drawn a burning shot drew the next frame of an earlier one
        with the city already bombed, so fire flashed behind Karen's "What about Sudan?" (Sam, 30 Dec: "Fire flicker during the Sudan line?"). The set's fingerprint is taken from the written numbers too."""
        while self._lent:
            raw, word, was = self._lent.pop()
            raw.pop(word, None) if was is None else raw.__setitem__(word, was)

    @lru_cache(None)
    def _set_print(self, view):
        self._as_written()
        v = self.sets['views'][view]
        return hashlib.sha1(json.dumps([v['camera'], v['people'], v['place']['colours'], [[i['kind'], i['raw']] for i in v['items']]], sort_keys=True, default=str).encode()).hexdigest()

    @lru_cache(None)
    def _who_print(self, w):
        s = self.cast[w]
        h = hashlib.sha1(repr(sorted((k, repr(v)) for k, v in s.items())).encode())
        d = os.path.join(ROOT, 'references', 'faces', str(s.get('face')))
        for f in ('trace.py', 'points.npy'):
            if os.path.exists(os.path.join(d, f)):
                h.update(open(os.path.join(d, f), 'rb').read())
        return h.hexdigest()

    # -------------------------------------------------------- what cannot be drawn as written
    def faults(self):
        out = list(P.missing(self.name))
        for s in self.D['shots']:
            for w in s['people']:
                if self.mark(w, s['t0']) is None:
                    out.append(f'line {s["n"]}: shot {s["name"]}: {w} is in it and has no mark ({w}: at ACROSS AWAY)')
                if self.aboard(s, w) and self.mark(w, s['t0']):                                # a mark off the deck would have him stand on the water
                    b, m = self.bed(s, s['rides'][w][1], s['t0']), self.mark(w, s['t0'])
                    u, v, L, W = m['x'] - b.mid[0], m['d'] - b.mid[1], *b.kind['room']
                    if abs(u) > L or abs(v) > W:
                        out.append(f'line {s["n"]}: shot {s["name"]}: {w} is off the deck of {s["rides"][w][1]}: keep the mark within {b.mid[0] - L:.1f} to {b.mid[0] + L:.1f} across, {b.mid[1] - W:.1f} to {b.mid[1] + W:.1f} away')
            for ln in self.lines:
                on = [q for q in self.D['shots'] if q['t0'] < ln['end'] - .3 and q['t1'] > ln['start'] + .3]
                if s in on and not ln['off'] and all(ln['who'] not in q['people'] for q in on) and s is on[0]:
                    out.append(f'line {ln["no"]}: {ln["who"]} speaks and is in none of the shots it is heard over (write `off` if that is meant)')
            if s['camera']:
                for k in keys(s['camera'][1]):
                    low = self._framed(k['what'], s, s['t0'])[1]
                    if low:
                        out.append(f'line {s["camera"][0]}: {low}')
            for w in s['people']:
                for k in self.K[w]['shakes']:
                    if s['t0'] <= k['t0'] < s['t1'] and self.mark(w, k['t0']):
                        v, in_ = next(((q['view'], (q.get('f') or {}).get('head_in')) for q in self.state(k['t0'] + .25)['people'] if q['who'] == w), ('front', 0))
                        if v != 'front' and not in_:                                        # (`turns: in`: his face is towards us, and it shows)
                            out.append(f'line {k["n"]}: shot {s["name"]}: {w} shakes their head ' + ('with their back to us: it hardly shows' if v == 'back' else 'side on: nothing would move') + ' (it reads from the front: `faces us`)')
            for a, w in enumerate(s['people']):
                for v in s['people'][a + 1:]:
                    m, o = self.mark(w, s['t0']), self.mark(v, s['t0'])
                    if m and o and abs(m['x'] - o['x']) < .30 and abs(m['d'] - o['d']) < .25 and not any((self.now(self.K[q]['sits'], s['t0'])[0] or {}).get('lap_of') for q in (w, v)):
                        out.append(f'line {s["n"]}: shot {s["name"]}: {w} and {v} stand in one place ({abs(m["x"] - o["x"]):.2f} m across, {abs(m["d"] - o["d"]):.2f} m deep between them)')
                m, a_ = self.mark(w, s['t0']), self.now(self.K[w]['sits'], s['t0'])[0]
                for p in self.pieces(s['view']) if m and not (a_ and a_['h']) else ():
                    if p.d0 is not None and p.it['kind'] not in ('room', 'dressed room', 'ambulance') and p.it['name'] != s['rides'].get(w, (0, ''))[1] and p.d1 > p.d0 and p.z1 - max(p.z0, m['up']) > .15 and p.z0 < m['up'] + 1. and p.x0 < m['x'] < p.x1 and p.d0 < m['d'] < p.d1 \
                            and p.x1 - p.x0 < 6:
                        out.append(f'line {s["n"]}: shot {s["name"]}: {w} stands inside {p.it["name"]}')
        if self.lines and self.dur < max(q['end'] for q in self.lines) - .02:
            out.append(f'the film ends at {self.dur:.2f} s, before the last word ({max(q["end"] for q in self.lines):.2f} s)')
        for w, M in self.moves.items():
            for k in M:
                if k['kind'] not in WALK:
                    continue
                lo, hi = WALK[k['kind']][1:]
                if None not in k['given']:                                                   # (without both times he goes at his own pace)
                    asked = k['given'][1] - k['given'][0]
                    fine = (len(_walk(w, k['kind'], round(k['way'], 3), None)[0]) - 1) / 24.
                    if asked <= 0 or not lo <= fine / asked <= hi:
                        out.append(f'line {k["n"]}: {w} {k["kind"]} {k["way"]:.1f} m in {asked:.1f} s, {fine / max(asked, .05):.1f} times life: give {fine / hi:.1f} to {fine / lo:.1f} s'
                                   + (', or let them run' if k['kind'] == 'walks' and fine > hi * asked else ''))
                before = self.mark(w, k['t0'] - .5 / FPS)
                s = self.shot(k['t0'])
                if before is not None and k['t0'] > s['t0'] + 1.5 / FPS and w in s['people']:
                    far = math.hypot(before['x'] - k['a'][0], before['d'] - k['a'][1])
                    if far > .06:
                        out.append(f'line {k["n"]}: {w} would jump {far:.1f} m: he stands at {before["x"]:.2f} {before["d"]:.2f} when the move from {k["a"][0]:.2f} {k["a"][1]:.2f} begins')
        out += self.cannot + PH.size_faults(self) + PH.meets(self) + PH.own_arms(self) + self.vanishing() + ([] if any('has no mark' in q for q in out) else [*self.reaches(), *PY.joins(self), *PY.acting(self), *PY.heard(self), *PY.dead(self)]) + PY.alike(self)
        return list(dict.fromkeys(out))

    def uniform(self, w):
        return re.search(r'\b(uniform|twins?)\b', str(self.folk.get(w, {}).get('name')), re.I) is not None

    def vanishing(self):
        """Nobody is gone in the middle of a shot, or there all at once, while they are still in the picture (Patriot Christmas note 24)."""
        out, was = [], None
        for i in range(int(round(self.dur * FPS))):
            t = i / FPS + 1e-6
            s = self.shot(t)
            cam = self.level(s['view'])[0]
            z, cx, _ = self.camera(s, t)
            now = {}
            for w in s['people']:
                mk = self.mark(w, t)
                x, d = self.seen(s['view'], mk['x'], mk['d']) if mk else (0., -1.)
                if d > .25:
                    now[w] = abs(cam.p(x, d, 0.)[0] - cx) * z - .25 * cam.ppm(d) * z < 540
            if was and was[0] == s['name']:
                for w in {*was[1], *now}:
                    if (w in now) != (w in was[1]) and (was[1].get(w) or now.get(w)):
                        out.append(f'shot {s["name"]}, {t:.2f} s: {w} {"is there all at once" if w in now else "is gone"} in the middle of the picture')
            was = (s['name'], now)
        return out

    def reaches(self):
        """Every hand put on a thing gets there (within 3 cm, as drawn), at the moment it is meant to."""
        out = []
        for w in self.cast:
            for sd in 'LR':
                for k in self.K[w]['hand ' + sd]:
                    s = self.shot(k['t1'] + 1e-6)
                    if not k['at'] or w not in s['people']:
                        continue
                    if k['at'][0] == 'hand':                                                 # hand in hand is held for as long as the plan says, not only taken: two boats heaved apart and the hands came loose for two seconds (The Patriots 2, animatic 3)
                        end = min([q['t0'] for q in self.K[w]['hand ' + sd] if q['t0'] > k['t1']] + [s['t1'] - .02])
                        ts = np.arange(k['t1'] + 1e-4, max(end, k['t1'] + .01), .25)
                    else:
                        ts = [k['t1'] + 1e-4]
                    off, t = 0., ts[0]
                    for t_ in ts:
                        mk = self.mark(w, t_)
                        f, view, _ = self.frame(s, w, mk, t_)
                        G = P.laid(w, f, view)
                        miss = float(np.hypot(*(G['hand' + sd] - self.spot(s, w, mk, sd, k['at'], t_, view)[:2])))
                        if miss > off:
                            off, t = miss, t_
                    if off > .03:
                        out.append(f'line {k["n"]}: {w}\'s {dict(L="left", R="right")[sd]} hand cannot get {k["what"]}: {off * 100:.0f} cm short at {t:.2f} s (stand nearer, or use the other hand)')
                    if view == 'front' and self.rests_arm(w, k['at'], t):
                        a, b = (G['J'][j + sd] for j in ('el', 'wr'))
                        short = float(np.hypot(*(G['wr' + sd] - G['el' + sd])) / max(1e-6, np.linalg.norm(a - b)))
                        if short < STUMP:
                            out.append(f'line {k["n"]}: {w}\'s {dict(L="left", R="right")[sd]} arm would look like a stump: it points at us and {short:.0%} of his forearm shows. Nearer his middle it lies along the edge: `{re.sub(r"( -?[0-9]*[.]?[0-9]+)+$", "", k["what"])}` with 0, or no number, after it')
        return out

    def face_tall(self, w, t):
        """How tall w's face is in the picture at t, dots (None: not in it)."""
        st = self.state(t)
        for p in st['people']:
            if p['who'] == w:
                q = PO.spots(P.laid(w, p['f'], p['view']))
                return float((q['crown'][1] - q['chin'][1]) / p['m'] * st['cam'][0])

    def sizes(self):
        """How big each face will be on a phone, beside films Sam liked, before anything is drawn ("too far away": Vetoed 3 times). Lines to look at, not faults: a wide shot may be meant."""
        import facesize
        by, out = {}, {}                                              # out: who a shot names and never shows (a street film's man stood off the picture, and this line only said NOT MEASURED: 24 Dec)
        for s in self.D['shots']:
            for u in (.05, .5, .95):
                t = s['t0'] + u * (s['t1'] - s['t0'])
                st, f = self.state(t), {}
                for p in st['people']:
                    out.setdefault(s['name'], {}).setdefault(p['who'], []).append(self.on_screen(p, st['cam']))
                    q = PO.spots(P.laid(p['who'], p['f'], p['view']))
                    z, cx, cy = st['cam']
                    x, y0, y1 = (p['X'] + q['crown'][0] / p['m'] - cx) * z + 540, (p['Y'] - q['crown'][1] / p['m'] - cy) * z + 960, (p['Y'] - q['chin'][1] / p['m'] - cy) * z + 960
                    if 0 < x < 1080 and y0 > 0 and y1 < 1920:
                        f[p['who']] = round(y1 - y0)
                by.setdefault(s['name'], []).append(f)
        gone = [f'shot {n}: {w} is NOT IN THE PICTURE: the mark is outside what the camera shows (a mark is metres on the place\'s own plan)' for n, d in out.items() for w, on in d.items() if not any(on)]
        return gone + [q[0] for q in facesize.closest(self.name, by)] + [f'shot {n}: {facesize.verdict(self.name, f)[0]}' for n, f in by.items()]

    def times(self):
        out = [f'line {q["no"]} {q["who"]}: {q["start"]:.2f}-{q["end"]:.2f} s{"" if q["_voice"] is not None else " (no take yet)"}  {q["text"]}' for q in self.lines]
        for s in self.D['shots']:
            out.append(f'shot {s["name"]}: {s["t0"]:.2f}-{s["t1"]:.2f} s, view {s["view"]}, {", ".join(s["people"]) or "nobody"}')
            for w in self.cast:
                for c in CHAN:
                    out += [f'    {w} {c}: {k["what"]}  {k["t0"]:.2f}-{k["t1"]:.2f}' for k in self.K[w][c] if k['shot'] == s['name']]
        return out


def _sound(q):
    """A plan's `sound:` as a file: one from the store by its name or number (sounds.py), or a file of the film's own."""
    import sounds
    f = sounds.path(q['file']) or next((p for p in (os.path.join(HERE, 'audio', q['file']), os.path.join(ROOT, q['file'])) if os.path.exists(p)), None)
    if f is None:
        raise Bad(f'line {q["n"]}: no sound "{q["file"]}" in the store or source/audio. In the store: {sounds.near(q["file"])}')
    return f


# ------------------------------------------------------------------------------------------------ a film module's names
def film(g, name):
    """Everything film_engine, the checks and the tools ask a film module for, put in g (its globals()). What the film sets for itself after this call is its own."""
    import figure
    import film_engine as E
    import filmkit
    import audiokit as MA
    import mouths
    import subtitles as SUB
    B.SMOOTH[0] = True           # lines and shading that never pop in and out (Sam, 23 Dec: "this happens a lot in the films"); set by a film, not by reading this file
    F = Film(name)
    look = rustic.look_of(name)
    if F.D['look'] and F.D['look'] != look:
        print(f'DONE FOR YOU: `look: {F.D["look"]}` is only for films Sam passed in it before 28 Dec (rustic.KEPT): this one has the house look')
    F.D['look'] = look
    rustic.wear(look)
    one = lru_cache(4)(lambda t: F.state(t))
    more = lambda t: list(g['extra'](t)) if g.get('extra') else []                                # noqa: E731

    def picture(t):
        """The drawing at t WITHOUT captions (they go on last, so a wording note never draws a picture again)."""
        return F.paint(one(t), t, more(t)) if t < F.dur else B.canvas((0, 0, 0))

    def frame_key(t):
        return F.key(t, more(t)) if t < F.dur else 'black'

    def cam_for(t):
        return B.Cam(*F.camera(F.shot(t), t))

    def caption_at(t):
        import swearcheck
        F.leave_with_the_shot(g['PIECE_FIX'])
        c0 = F.shot(t)['t0'] if t < F.dur else 0.
        if any(ln['end'] <= c0 + .02 and t < ln['end'] + .5 for ln in F.lines) and not any(ln['start'] - .05 <= t < ln['end'] for ln in F.lines):
            return None                                                                     # his line ended before this shot began: its subtitle went with the shot it was said in
        return swearcheck.starred(SUB.caption_at(F.lines, t, g['PIECE_FIX']))

    def overlay(img, t):
        c = caption_at(t) if g['SUBS_IN_PICTURE'] and t < F.dur else None
        if c:
            SUB.draw(img, c)
        return img

    def seen_at(t):
        st = one(t)
        return [p for p in st['people'] if F.on_screen(p, st['cam'])]

    def mouths_seen(t):
        z = one(t)['cam'][0]
        import blocks_speech as BS
        drawn = dict(M='MBP', a='E', A='AI', W='WQ', F='FV')

        def say(w):                                                                           # the very mouth that is drawn, in the older checks' names
            n = BS.CUT[int(F.actor[w][None].lips(t)[0].get('say', 1)) - 1]
            return 'set' if n == 'rest' else 'v:' + drawn.get(n, n)
        yaw = dict(front=0., right=90., left=-90., back=180.)
        return [(p['who'], say(p['who']).replace('v:rest', 'set'), yaw[p['view']], .26 / p['m'] * z) for p in seen_at(t) if p['view'] != 'back']

    def draw_order(t):
        return ['background'] + [p['who'] for p in sorted(seen_at(t), key=lambda p: -p['d'])] if t < F.dur else []

    def look_things(t):
        z, cx, cy = one(t)['cam']
        out = []
        for p in F.pieces(one(t)['view']):
            b = p.screen_box()
            if b is None or p.kind.get('band') or b[0] <= 0 and b[2] >= 1080:
                continue
            q = [(b[0] - cx) * z + 540, (b[1] - cy) * z + 960, (b[2] - cx) * z + 540, (b[3] - cy) * z + 960]
            if q[2] > 0 and q[0] < 1080 and q[3] > 0 and q[1] < 1920:
                out.append((p.it['name'], q))
        return out

    def soundtrack(stems=False):
        import blocks_falls as FA
        import swearcheck
        n = int((F.dur + .3) * F.sr)
        music = np.zeros(n)                                                                       # kept apart: the levelling that evens out voices would flatten a piece that builds (This Again)
        voice, rest = np.zeros(n), np.zeros(n)                                                    # no room tone: it comes up as a hiss (Sam, 19 Oct)
        for ln in F.lines:
            if ln['_voice'] is not None and not ln['sung']:
                i = int(ln['start'] * F.sr)
                seg = swearcheck.bleeped(ln['_voice'], F.sr, ln.get('_said') or ())[:max(0, n - i)]       # rule 26: every swear he says, by itself
                voice[i:i + len(seg)] += seg
        if F.song:                                                                                # the song, whole, once: what everybody sings to
            voice += F.song.whole(F.dur, n)
        for q in F.D['sounds']:
            f = _sound(q)
            filmkit.place(rest, MA.load(f), at=F.when(q['at'], q['n']), sr=F.sr, gain=q['gain'])
        for q in F.D['music']:
            a, b = (int(F.when(q[k], q['n']) * F.sr) for k in ('frm', 'to'))
            y = MA.load(_sound(q))[int(q['skip'] * F.sr):][:max(0, min(b, n) - a)] * q['gain']
            if q['skip']:
                y[:int(.01 * F.sr)] *= np.linspace(0, 1, len(y[:int(.01 * F.sr)]))                # begun in the middle of the piece: no click
            if (b - a) / F.sr > len(y) / F.sr + .05 and b <= n:
                print(f"  MUSIC SHORT: {q['file']} runs out {(b - a - len(y)) / F.sr:.1f} s before its end in the plan (line {q['n']})")
            y[-int(.03 * F.sr):] *= np.linspace(1, 0, len(y[-int(.03 * F.sr):]))                  # dead on the cut, without a click
            music[a:a + len(y)] += y
        for w in F.cast:                                                                          # the thud of a fall, on the drawing he lands on (blocks_falls; `quiet` after the fall leaves it out)
            for k in F.moves[w]:
                if k['kind'] == 'does' and F.shot(k['t0'] + 1e-6) is not None:
                    for at, g in _act(w, k['what'], 'right').get('hits', ()):
                        if k['t0'] + at < min(k['t1'], F.dur):
                            filmkit.place(rest, FA.thud(g, F.sr), at=k['t0'] + at, sr=F.sr, gain=.9)
        if F.D.get('under'):
            rest = MA.give_way(voice, rest, F.sr)
        mix, end = voice + rest, int(F.dur * F.sr)
        if np.abs(voice).max() > 1e-6:                                                            # -16 LUFS, never squashed by more than 3 dB (it crackles on a phone)
            mix, k = MA.master(mix, end)
            voice, rest = voice * k, rest * k
        if F.D['music']:
            mix, rest = MA.smooth_limit(mix + music, -1.0), rest + music
        mix[end:] = 0
        return (mix, voice, rest) if stems else mix

    def checks():
        """Seconds: the plan, the mouths, the sound; prints the subtitles to proofread. Raises on faults."""
        faults = F.faults()
        E.print_subtitles(caption_at, F.dur, FPS)
        windows = [(ln['start'] + a, ln['start'] + b) for ln in F.lines for a, b in ln['_stretches']]
        faults += E.check_mouths(sorted(x for w in F.track for x in F.track[w]), windows)
        mix, voice, rest = soundtrack(stems=True)
        if any(ln['_voice'] is not None for ln in F.lines):
            faults += filmkit.voice_balance(voice, rest, F.sr, windows)
            raw = np.zeros(len(mix))
            for ln in F.lines:
                if ln['_voice'] is not None:
                    i = int(ln['start'] * F.sr)
                    raw[i:i + len(ln['_voice'])] += ln['_voice'][:len(raw) - i]
            faults += MA.limit_check(raw, int(F.dur * F.sr))
        for q in filmkit.sound_questions({'voice': voice, 'background': rest, 'mix': mix}, F.sr, cuts=[s['t0'] for s in F.D['shots'][1:]], end=F.dur):
            print('QUESTION FOR SAM:', q)
        if faults:
            raise ValueError('check: ' + '; '.join(faults))

    def scene(t):
        """audit.py: everybody as solids where the plan has them."""
        import audit
        import flatsolid
        st = one(t)
        cam = F.level(st['view'])[0]
        out = []
        for p in seen_at(t):
            mk = F.mark(p['who'], t)
            x, up = F.seen(st['view'], mk['x'], mk['d'])[0] if cam.tilt else (p['X'] - cam.c) * p['m'], mk['up']
            sol = flatsolid.solids(p['who'], P.laid(p['who'], p['f'], p['view']), lambda px, py, pz, x=x, up=up, d=p['d']: (x + px, up + py, d - pz))      # as drawn, every part
            out.append(audit.Thing(p['who'], sol))
        return out

    def project(cam, Q):
        lev = F.level(one(_T[0])['view'])[0]
        z = np.maximum(Q[:, 2], .05)
        X, Y = lev.p(Q[:, 0], z, Q[:, 1])
        return (X - cam.cx) * cam.z + 540, (Y - cam.cy) * cam.z + 960, Q[:, 2]
    _T = [0.]

    def scene_(t):
        _T[0] = t
        return scene(t)

    def told(t):
        """What the plan puts on the drawing at t (quickrender: after a change of code only the drawings that come out different are drawn)."""
        return [frame_key(t)]

    def audits():
        """The eyelines. (Each body's outline alone over the whole film was taken out of the render, 24 Dec: no catch on record. Somebody gone, or jumping, is said by faults().)"""
        filmkit.EYES.clear()
        return filmkit.check_eyelines()

    def cast_sheet(out):
        P.sheet(name, out)

    def LINE_SUBJECTS():
        """Each of the cast alone, large, for the line-work check (linecheck.py)."""
        def sub(w):
            return lambda im: P.draw(im, B.Cam(1.0, 540, 960), w, F.actor[w][None].at(0.), 540, 1700, P.tall(w) / 1500)
        return [(w, sub(w)) for w in F.cast]

    def frame_image(t):
        return overlay(picture(t), t)

    shots = [(s['name'], s['t0'], s['t1']) for s in F.D['shots']]
    kinds = {k for k, on in (('people', F.cast), ('voices', F.lines), ('effects', F.D['sounds'])) if on}
    XS = {w: F.level(s['view'])[0].p(*F.seen(s['view'], m['x'], m['d']), 0.)[0] for s in reversed(F.D['shots']) for w in s['people'] for m in [F.mark(w, s['t0'])] if m}
    g.update(FILM=name, FROM_PLAN=F, NAME=name, FPS=FPS, SR=F.sr, HAS=kinds | {'rooms', 'props'}, TITLE=TITLE, CAST=F.cast, LINES=F.lines, SHOTS=shots, SHOT_CAST={s['name']: list(s['people']) for s in F.D['shots']},
             DUR=F.dur, BLACK_AT=F.dur, FAMOUS=[], CUT_RESTS_OK=[], HOOK=F.D['hook'], PACE=F.D['pace'], SUBS_IN_PICTURE=True, PIECE_FIX={}, PROP_SIZES=[q for q in PH.sized(F) if isinstance(q[1], str)], OUTFIT={}, HEIGHTS={}, ALLOWED=[], CONTACTS=[], MOMENTUM=[],
             PUSHES=[], ALLOWED_CONTACTS=[], ALLOWED_POPS=[], SET_EXCLUDE=[], TOUCHES=[], FREE_MOVES=[], RESTS=[], SOUND_SOURCES={}, EFFECTS=[], JOKE_PROPS=[], ORDER_SWAPS=[], TRACK=F.track, XS=XS,
             picture=picture, frame_key=frame_key, told=told, code_from=('film_plan',), cam_for=cam_for, caption_at=caption_at, overlay=overlay, frame_image=frame_image, mouths_seen=mouths_seen, draw_order=draw_order,
             look_things=look_things, soundtrack=soundtrack, checks=checks, scene=scene_, project=project, audits=audits, cast_sheet=cast_sheet, LINE_SUBJECTS=LINE_SUBJECTS,
             shot_of=lambda t: F.shot(t)['name'], main=lambda: main(g))
    return F


def tell(F):
    """What the plan's own tools put right by themselves, and what they could not: said each time anything of the film is drawn, not only when somebody asks."""
    return PH.words(F) + ['CANNOT: ' + q for q in F.faults()]


def listed(g):
    """Everything the film draws has its row in the film's list, with its real size: put in by itself (proprows), and said."""
    import proprows
    return proprows.settle(g['FROM_PLAN'], g)


def beside_ours(g, out, times=()):
    """The film's first pictures (its people on a plain wall at the podium's size when it is the cast sheet; else its own pictures) beside our finished films (First Strike first), in the finished look:
    OUT-beside-our-films.jpg. Every time, by itself: whoever draws sees a drift before Sam does (linetest.py; Sam, 28 Dec). A film of rustic.KEPT has a look of its own and is not set beside them."""
    if not rustic.fine():
        return
    import house_look
    import linetest
    import practice
    F, B.SS, pics = g['FROM_PLAN'], 1, []

    def one(w):
        def draw(img, t):
            P.draw(img, B.Cam(1.0, 540, 960), w, F.actor[w][None].at(0.), 540, 560 + P.tall(w) * 720, 1 / 720)
        return practice.picture(draw, 0.)
    if times:
        pics = [house_look.apply(g['picture'](float(x)).convert('RGB')) for x in times]
    else:
        pics = [one(w) for w in F.cast if None in F.actor[w]][:3]
    if pics:
        linetest.tell(pics, os.path.splitext(out)[0] + '-beside-our-films.jpg', [f'{x:.1f} s' for x in map(float, times)] or None)


def main(g, a=None):
    """cast OUT | stills DIR T [T ...] | check | final OUT.mp4 [--small] [--redo SHOT,SHOT] [--span T0 T1] [--nostamp] [--nosubs: a stretch without the words, to splice before finish.py]"""
    import audiokit as MA
    import film_engine as E
    a = sys.argv[1:] if a is None else a
    name, mod = g['NAME'], os.path.splitext(os.path.basename(g.get('__file__', g['NAME'] + '.py')))[0]
    if a[0] == 'cast':
        B.SS = 1
        g['cast_sheet'](a[1])
        beside_ours(g, a[1])
    elif a[0] == 'stills':
        B.SS = 1
        print('\n'.join(tell(g['FROM_PLAN']) + listed(g)))
        os.makedirs(a[1], exist_ok=True)
        for x in a[2:]:
            g['frame_image'](float(x)).convert('RGB').save(os.path.join(a[1], f't{x}.jpg'), quality=88)
        beside_ours(g, os.path.join(a[1], 'stills.jpg'), a[2:5])
    elif a[0] == 'check':
        B.SS = 1
        print('\n'.join(PH.words(g['FROM_PLAN']) + listed(g)))
        g['checks']()
        f = g['audits']()
        import audit
        f += [x[len('AUDIT: '):] for x in audit.check(sys.modules[g['__name__']])]
        print('\n'.join(['AUDIT: ' + x for x in f]) or 'audit: clean')
    elif a[0] == 'final':
        small = '--small' in a
        print('\n'.join(tell(g['FROM_PLAN']) + listed(g)))
        g['SUBS_IN_PICTURE'] = '--span' in a and '--nosubs' not in a                       # rule 70: a whole render goes on to finish.py
        g['FROM_PLAN'].rendering = '--span' not in a
        E.render(name, a[1], size=(540, 960) if small else (1080, 1920), ss=1 if small else 2, fps=g['FPS'], dur=g['DUR'], picture=g['picture'], overlay=g['overlay'], shot_of=g['shot_of'], sound=g['soundtrack'],
                 write_wav=MA.write_wav, set_ss=lambda v: setattr(B, 'SS', v), crf=26 if small else 20, reuse='--reuse' in a, redo=tuple(a[a.index('--redo') + 1].split(',')) if '--redo' in a else (),
                 span=(float(a[a.index('--span') + 1]), float(a[a.index('--span') + 2])) if '--span' in a else None, stamp=False if '--nostamp' in a else None, of=sys.modules[g['__name__']])
        if small:
            beside_ours(g, a[1], [float(a[a.index('--span') + 1]) + .1] if '--span' in a else [(s['t0'] + s['t1']) / 2 for s in g['FROM_PLAN'].D['shots'][:3]])
        if small and '--span' not in a:                             # the animatic is done: what a stranger sees in it, beside what the plan meant (stranger.py); nothing waits for it
            import stranger
            stranger.pack(name, a[1])
        if small and '--span' in a:                                 # a clip: Sam's notes on these seconds, before and now (beside.py)
            import beside
            beside.tell(name, a[1], at=(float(a[a.index('--span') + 1]), min(g['DUR'], float(a[a.index('--span') + 2]))))
        if not g['SUBS_IN_PICTURE']:
            print(f'no subtitles in this render: finish it with  python3 source/finish.py {a[1]} OUT.mp4 --film {mod}')
        else:                                                       # (This Again, 2 Jan: two subtitles on top of each other for a moment, as finish.py laid its own over a stretch that had them)
            print('this clip HAS its subtitles: a stretch to be joined and finished is drawn with --nosubs, or finish.py lays a second set on top')
    else:
        raise SystemExit(main.__doc__)


def new(name):
    """A new film's four files, copied from the template."""
    mod = os.path.join(HERE, name.replace('-', '_') + '.py')
    made = []
    for kind in ('people', 'places', 'plan'):
        to = os.path.join(ROOT, 'story', f'{name}-{kind}.txt')
        if not os.path.exists(to):
            open(to, 'w', encoding='utf-8').write(open(os.path.join(ROOT, 'story', f'satire-template-{kind}.txt'), encoding='utf-8').read())
            made.append(to)
    if not os.path.exists(mod):
        src = open(os.path.join(HERE, 'satire_template.py'), encoding='utf-8').read()
        open(mod, 'w', encoding='utf-8').write(src.replace("'satire-template'", repr(name)))
        made.append(mod)
    return [os.path.relpath(p, ROOT) for p in made]


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ('new', 'faults', 'times'):
        raise SystemExit(__doc__)
    try:
        if a[0] == 'new':
            print('\n'.join(new(a[1])))
        elif a[0] == 'times':
            print('\n'.join(Film(a[1]).times()))
        else:
            F = Film(a[1])
            print('\n'.join(tell(F)) or 'nothing wrong in the plan')
            own = os.path.join(HERE, F.name.replace('-', '_') + '.py')
            if os.path.exists(own):                                                                  # its things in the film's list; the film's own file is only read when it draws something itself
                more = re.search(r'^def extra\(', open(own, encoding='utf-8').read(), re.M)
                print('\n'.join(listed(vars(__import__(own.rsplit(os.sep, 1)[1][:-3])) if more else dict(FROM_PLAN=F))))
            print('\n'.join('WORDS (look, not a fault): ' + q for q in PH.readable(F)))
            print('\n'.join('FACES (look, not a fault): ' + q for q in F.sizes()))
    except Bad as e:
        raise SystemExit(f'cannot be read: {e}')
