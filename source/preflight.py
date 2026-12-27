#!/usr/bin/env python3
"""preflight: the quick look before an animatic. Only the checks that have caught a real fault (Sam, 24 Dec: "Strip
everything away that doesn't serve a direct, consistent, and useful purpose"); the 40 others are in git before 24 Dec.

  captions ....... too fast to read, too long, too many rows (subtitles.readable_faults)   caught: Open Wounds
  real sizes ..... a prop or set piece far from its real size (sizes.py, PROP_SIZES)       caught: Vetoed's props
  Hook Text ...... on a face, a held thing or a sign, or not planned (hookcheck.py)        caught: Vetoed
  head moves ..... a nod or lean too small to see or comically large (movesize.py)         caught: Open Wounds

The clipping check and the solid room run inside the render. A new check
goes in only on Sam's Y, and out again if ten films pass without a real catch. Advice only (rule 93).

    python3 source/preflight.py FILM
"""
import importlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _notes_file(name):
    for n in (name, name.replace('_', '-'), name.replace('-', '_')):   # either spelling of the film's name
        if os.path.exists(os.path.join(ROOT, 'notes', f'{n}.md')):
            return os.path.join(ROOT, 'notes', f'{n}.md')
    return os.path.join(ROOT, 'notes', f'{name}.md')


def notes_path(film, name):
    """The film's notes; a finished film's are in notes/archive/."""
    path = getattr(film, 'NOTES', None) or _notes_file(getattr(film, 'NAME', name))
    old = os.path.join(os.path.dirname(path), 'archive', os.path.basename(path))
    return old if not os.path.exists(path) and os.path.exists(old) else path


def faults(film, name):
    """[(check, its lines, or None with why it did not run)]."""
    import hookcheck
    import movesize
    import sizes
    import subtitles
    end = getattr(film, 'BLACK_AT', getattr(film, 'DUR', 0))
    moves = os.path.join(ROOT, 'story', name.replace('_', '-') + '-moves.txt')
    todo = [('captions', lambda: subtitles.readable_faults(film.caption_at, end, getattr(film, 'FPS', 12), getattr(film, 'PACE', None) or subtitles.SPEED),
             '' if hasattr(film, 'caption_at') and end else 'no caption_at(t), or no DUR'),
            ('real sizes', lambda: sizes.faults(film), '' if getattr(film, 'PROP_SIZES', None) else 'no PROP_SIZES'),
            ('Hook Text', lambda: hookcheck.faults(film), '' if hasattr(film, 'HOOK') else 'no Hook Text yet (Sam gives it)'),
            ('head moves', lambda: movesize.faults(name.replace('_', '-')),
             '' if hasattr(film, 'DRAWN') and os.path.exists(moves) else 'nothing to check: the plan sizes every nod to the shot by itself (film_plan.nod_size)' if hasattr(film, 'FROM_PLAN')
             else 'no moves file, or no DRAWN')]
    out = []
    for check, run, why in todo:
        try:
            out.append((check, None, why) if why else (check, list(run()), ''))
        except Exception as e:                     # one that breaks is said, and the others still run
            out.append((check, None, f'{type(e).__name__}: {e}'))
    return out


def main():
    name = sys.argv[1]
    film = importlib.import_module(name.replace('-', '_'))
    bad = 0
    for check, lines, why in faults(film, name):
        print(f'{check}: ' + (f'did not run ({why})' if lines is None else 'clean' if not lines else f'{len(lines)} line(s)'))
        for x in lines or []:
            bad += 1
            print('  ' + x)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
