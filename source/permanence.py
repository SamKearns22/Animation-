"""permanence: nothing the film has put in the room goes missing on its own (Sam, 17 Dec, Vetoed: the kerosene bottle
stood on the desk and vanished as the fire spread, because the list of things drawn was cut off 2 s after the fire).

A film that draws through people_at(t) (items whose last member is the draw function) is walked at 12 a second.
Every kind of drawn thing that is on screen and later gone before the film ends is a fault, unless the film's table
LEAVES names it ('goes on purpose': thrown away, burnt up, a shot's own set). A kind is the draw function's name.
Films with no people_at are not read here (they have scene(t); audit.py's pop-in test is theirs)."""


def _kinds(film, t):
    out = set()
    for it in film.people_at(t):
        f = it[-1] if isinstance(it, (tuple, list)) else it
        out.add(getattr(f, '__qualname__', type(f).__name__))
    return out


def faults(film, fps=12):
    if not hasattr(film, 'people_at'):
        return []
    end = getattr(film, 'BLACK_AT', getattr(film, 'DUR', 0))
    leaves = tuple(getattr(film, 'LEAVES', ()))
    prev, last_on, bad = set(), {}, {}
    n = int(end * fps)
    for i in range(n):
        t = i / fps
        now = _kinds(film, t)
        for k in prev - now:
            if not k.startswith(leaves):
                bad.setdefault(k, round(t, 2))
        prev = now
    return [f'OBJECT PERMANENCE: "{k}" is on screen and gone from {t} s, before the film ends; keep drawing it, or '
            f'name it in LEAVES if it goes on purpose' for k, t in bad.items() if k in prev or True]
