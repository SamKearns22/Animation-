"""fixtrace: what fixcheck.py's detectors need to know about a drawing, recorded as it is drawn (Sam, 21 Dec: "design
a tool for checking your fixes before you send them to me. If the problem is still picked up on, it's not fixed").

Each frame the render draws, every bearded solid head records its own outline on the 1080 x 1920 frame (the outline
point by point with its face height v), the colours it was drawn in, and where its skin and beard can be sampled.
The render (film_engine._frame_once) saves it beside the cached frame as NNNN.fix.json; fixcheck.py reads it to
know exactly where to look in the video, before and after a fix (the head's place does not change with the beard).
Cheap: a few bearded heads a frame, a few milliseconds each."""
import math

REC = []
ON = [False]       # a kit test drawing with no film person still records
WHO = [None]        # set by cover.person while a film's person is drawn


def start():
    REC.clear()


def take():
    out = list(REC)
    REC.clear()
    return out


def beard(p, f, skin, colour, kind, grows=None, grid=None):
    """A solid (turnhead) head with a beard, as drawn by facehouse_b: its outline on the frame and sample points.
    grows, grid (short_beard on the solid head): the beard's upper edge round the head and the head's own surface; from
    them, which outline points the beard should cover ('covers') and the bare cheeks above it ('cheeks')."""
    try:
        import turnhead as TH
        k = 1080.0 / p.img.size[0]
        P = lambda x, y: (round(p.cam.P(x, y)[0] * k, 2), round(p.cam.P(x, y)[1] * k, 2))
        sil = [(*P(x, y), round(float(v), 3), part) for x, y, v, part in TH.silhouette(f)]
        at = lambda u, v: P(*f.at(u, v))
        top, chin = at(0.0, 0.0), at(0.0, 1.0)
        more = {}
        if grows is not None:
            import numpy as np
            ps, rows, G, faces = grid
            flat, edge, covers = G.reshape(-1, 2), grows(ps), []
            for x, y, v, part in TH.silhouette(f):         # each outline point: the nearest point of the head's surface
                i, j = divmod(int(np.argmin(((flat - (x, y)) ** 2).sum(1))), len(ps))
                covers.append(bool(rows[i] >= edge[j] + 0.085))
            bare = []
            for sg in (-1, 1):                              # each cheek: from beside the nose to in front of the ear
                js = [j for j in range(len(ps) - 1) if 26 <= sg * ps[j] <= 64]
                up, dn = [], []
                for j in js:
                    a, b = np.searchsorted(rows[:-1], (max(0.40, 0.53 - 0.004 * abs(ps[j])), edge[j] - 0.03))
                    if b > a and faces[a, j] and faces[b, j]:
                        up.append(P(*G[a, j]))
                        dn.append(P(*G[b, j]))
                if len(up) > 2:
                    bare.append(up + dn[::-1])
            more = dict(covers=covers, cheeks=bare)
        REC.append(dict(more, kind=kind, who=WHO[0], skin=[int(c) for c in skin[:3]], beard=[int(c) for c in colour[:3]],
                        sil=sil, fh=round(math.hypot(chin[0] - top[0], chin[1] - top[1]), 2),
                        skin_at=[at(u, v) for u in (-0.18, 0.0, 0.18) for v in (0.30, 0.40)],
                        beard_at=[at(u, v) for u in (-0.12, 0.0, 0.12) for v in (0.90, 0.95)],
                        pitch=round(math.degrees(getattr(f, 'pt', 0.0)), 1),
                        yaw=round(math.degrees(getattr(f, 'th', 0.0)), 1)))
    except Exception as e:                        # never stops a render; the check reports a head it could not see
        REC.append(dict(kind=kind, who=WHO[0], error=repr(e)[:200]))


def part(p, kind, pts):
    """A part that is skin by rights (an ear) where a detector would otherwise look: its outline on the frame."""
    if WHO[0] is None and not ON[0]:
        return
    try:
        k = 1080.0 / p.img.size[0]
        REC.append(dict(kind=kind, who=WHO[0], poly=[(round(p.cam.P(x, y)[0] * k, 1), round(p.cam.P(x, y)[1] * k, 1))
                                                     for x, y in pts]))
    except Exception:
        pass


def ground(img, feet, pool, q):
    """The shadow a standing person was given: the points his feet meet the ground, the pool (cx, cy, w, h) and one body
    unit in dots, on the 1080 frame (fixcheck's 'grounded' reads the ground's darkness there)."""
    if WHO[0] is None and not ON[0]:
        return
    k = 1080.0 / img.size[0]
    REC.append(dict(kind='ground', who=WHO[0], feet=[(round(a * k, 1), round(b * k, 1)) for a, b in feet],
                    pool=[round(v * k, 1) for v in pool], unit=round(q * k, 3)))


def body(img, pts):
    """Where a person was drawn: the box of their head, shoulders, hips, knees and feet on the frame (inshot.py: who a
    camera sees)."""
    if WHO[0] is None and not ON[0]:
        return
    k = 1080.0 / img.size[0]
    xs, ys = [q[0] * k for q in pts], [q[1] * k for q in pts]
    REC.append(dict(kind='body', who=WHO[0], box=[round(v, 1) for v in (min(xs), min(ys), max(xs), max(ys))]))


def eye(p, who_closed, opening, iris, lid_c):
    """One eye as drawn: its opening on the frame, whether it is shut (a blink, asleep), its colours (fixcheck's
    'eye_open')."""
    if WHO[0] is None and not ON[0]:
        return
    try:
        k = 1080.0 / p.img.size[0]
        cam = getattr(p, 'pen', p).cam
        pts = [cam.P(*q) for q in opening]
        REC.append(dict(kind='eye', who=WHO[0], closed=bool(who_closed), iris=[int(c) for c in iris[:3]],
                        lid=[int(c) for c in lid_c[:3]], poly=[(round(a * k, 2), round(b * k, 2)) for a, b in pts]))
    except Exception:
        pass


def visored(who):
    """A visor covers this person's eyes: their eye records say nothing about what is seen."""
    REC[:] = [h for h in REC if not (h.get('kind') == 'eye' and h.get('who') == who)]


def light(img, lines, reach, level, colour):
    """A glow (kit.glow): its middle, its reach and strength on the 1080 frame (fixcheck's 'soft_light')."""
    k = 1080.0 / img.size[0]
    REC.append(dict(kind='light', who=WHO[0], colour=[int(c) for c in colour[:3]], lines=[[[round(c * k, 1) for c in q] for q in ab] for ab in lines],
                    reach=round(reach * k, 1), level=round(float(level), 3)))


def rotate(n0, deg, centre, width):
    """The records since n0 were drawn on a layer then turned `deg` degrees about `centre` (PIL's Image.rotate, the
    layer's own pixels): their points turned the same way, so they stay on what the frame shows."""
    k = 1080.0 / width
    cx, cy = centre[0] * k, centre[1] * k
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    turn = lambda x, y: (round(cx + (x - cx) * c + (y - cy) * s, 2), round(cy - (x - cx) * s + (y - cy) * c, 2))
    for h in REC[n0:]:
        if 'sil' in h:
            h['sil'] = [(*turn(q[0], q[1]), q[2], q[3]) for q in h['sil']]
            h['skin_at'] = [turn(*q) for q in h['skin_at']]
            h['beard_at'] = [turn(*q) for q in h['beard_at']]
        if 'cheeks' in h:
            h['cheeks'] = [[turn(*q) for q in c] for c in h['cheeks']]
        if 'poly' in h:
            h['poly'] = [turn(*q) for q in h['poly']]
        if 'feet' in h:
            h['feet'] = [turn(*q) for q in h['feet']]
