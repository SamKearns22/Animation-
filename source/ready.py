#!/usr/bin/env python3
"""ready: is every check filled in yet, at this stage of the build? (checks-from-the-start plan, step F; Sam, 17 Dec:
"all this is ready to go at key early stages of a Build". Advice only, rule 93: it never stops anything, and never
passes in silence: each check is READY or NOT READY with the reason.)

The stage is read from what the film has, not declared:
  cast ......... every person in the people file has a build word (Dumbsday lessons 5)
  screenplay ... the beat sheet (notes/FILM-beats.md): the things it names, what it says goes
  plan ......... a camera for each shot (cam_for(t), or the places views)
  board ........ the film draws (picture(t) / frame_image(t)): one frame a shot drawn with the recorders on:
                 everyone placed in the room (the solid room), everyone at a true distance (the clipping check),
                 the drawn things walked (object permanence), the Hook Text's faces and held things (if HOOK)
Each line says which check it feeds. Nothing here is listed by the film.

    python3 source/ready.py FILM         the card (about one frame per shot: under a minute)
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)


def _mid_times(film):
    return [(str(s[0]), s[1] + 0.5 * (s[2] - s[1])) for s in getattr(film, 'SHOTS', [])]


def no_build(name, text=None):
    """Dumbsday lessons 5 (Sam's Y, 20 Dec): the people in this film's people file whose body line gives no build word
    (`build athletic`, bodyshape.WORDS): each is drawn on the house shape without anyone choosing it (Dumbsday's ten
    heroes had height and sex only until Sam saw the coaster, 19 Dec). Crowds apart (their mix picks builds)."""
    import people
    if text is None:
        p = people.people_file(name.replace('_', '-'))
        if not os.path.exists(p):
            return []
        text = open(p, encoding='utf-8').read()
    return [w for w, d in people.parse(text).items() if 'crowd' not in d and not d.get('figure')]


def card(name):
    out = []

    def say(ok, check, why):
        out.append(f'{"READY    " if ok else "NOT READY"}  {check}: {why}')
    try:                                            # cast: read from the people file, before the film loads
        bare = no_build(name)
    except Exception as e:
        bare = [f'(the people file does not read: {type(e).__name__}: {e})']
    say(not bare, 'cast: a build for every person (the cast sheet build check)',
        'every person has a build word' if not bare else
        'no build word (drawn on the house shape unchosen; add e.g. `build athletic` to the body line): ' + ', '.join(bare))
    # screenplay
    beats = os.path.join(ROOT, 'notes', name.replace('_', '-') + '-beats.md')
    say(os.path.exists(beats), 'screenplay (object permanence: what goes on purpose)',
        'the beat sheet is read' if os.path.exists(beats) else 'no beat sheet yet (notes/FILM-beats.md)')
    try:
        film = importlib.import_module(name)
    except Exception as e:
        say(False, 'the film', f'source/{name}.py does not load yet ({type(e).__name__}: {e})')
        return out
    shots = _mid_times(film)
    say(bool(shots), 'shots', f'{len(shots)} shot(s)' if shots else 'no SHOTS yet')
    # plan: cameras
    if hasattr(film, 'cam_for'):
        bad = []
        for s, t in shots:
            try:
                c = film.cam_for(t)
                if not hasattr(c, 'pos'):
                    bad.append(s)
            except Exception:
                bad.append(s)
        say(not bad, 'plan: a camera for each shot (the camera check on every frame)',
            'each shot has its camera' if not bad else 'no camera for: ' + ', '.join(bad))
    else:
        say(False, 'plan: a camera for each shot (the camera check on every frame)',
            'cam_for(t) not given; a places-kit film is measured from its views instead')
    # board: draw one frame a shot with the recorders on
    import cover
    pic = cover.picture_fn(film)
    if pic is None or not shots:
        say(False, 'board: the drawing', 'the film draws no frame yet')
        return out
    import world
    blind, placed, sized = set(), set(), set()
    for s, t in shots:
        try:
            r, _, _ = world.measure(film, t)
            placed |= set(r.people)
            blind |= {f'{w} ({y})' for w, y in r.blind}
        except Exception as e:
            blind.add(f'shot {s} ({type(e).__name__}: {e})')
        rc = cover.begin('cover')
        rc.film = getattr(film, 'FILM', name).replace('_', '-')
        try:
            pic(t)
        except Exception:
            pass
        finally:
            cover.end()
        sized |= {d['who'] for d in rc.drawn if d.get('est')}
    say(not blind and bool(placed), 'board: the solid room (passing through, hidden parts, layering)',
        ('placed: ' + ', '.join(sorted(placed))) if not blind and placed else
        ('could not place: ' + '; '.join(sorted(blind))) if blind else 'nobody drawn')
    say(not sized, 'board: the clipping check (who is in front)',
        'everyone at a true distance' if not sized else
        'distance guessed from drawn size for: ' + ', '.join(sorted(sized)))
    if hasattr(film, 'people_at'):
        say(True, 'board: object permanence', 'the drawn things are walked (people_at); exits read from the beat sheet')
    elif hasattr(film, 'scene'):
        say(True, 'board: object permanence', "the pop-in test reads scene(t)")
    else:
        say(False, 'board: object permanence', 'the film draws with neither people_at(t) nor scene(t)')
    if hasattr(film, 'HOOK'):
        import cover                               # Dumbsday lessons 6 (21 Dec): the drawing is read whenever the
        if cover.picture_fn(film) is None and hasattr(film, 'KEEP_CLEAR'):   # film has a picture, as hookcheck does
            say(True, 'Hook Text', "the film's own KEEP_CLEAR (no picture to read)")
        else:
            import hookcheck
            import subtitles as SUB
            keep, said = hookcheck.drawn_keep_clear(film, film.HOOK[1].get('until', 3.6) * SUB.SPEED, film.HOOK)
            if getattr(film, 'KEEP_CLEAR', None):
                said += f", plus the film's own {len(film.KEEP_CLEAR)}-item KEEP_CLEAR"
            say(keep is not None, 'Hook Text', said)
    else:
        say(True, 'Hook Text', 'no Hook Text yet (it is Sam\'s; checked when he gives it)')
    return out


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    lines = card(sys.argv[1])
    print(f'ready ({sys.argv[1]}):')
    print('\n'.join('  ' + x for x in lines))
    n = sum(x.startswith('NOT READY') for x in lines)
    print(f'Checks: ready card: {n} not ready' if n else 'Checks: ready card: every check filled in')
