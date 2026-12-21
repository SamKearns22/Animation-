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


def beard(p, f, skin, colour, kind):
    """A solid (turnhead) head with a beard, as drawn by facehouse_b: its outline on the frame and sample points."""
    try:
        import turnhead as TH
        k = 1080.0 / p.img.size[0]
        P = lambda x, y: (round(p.cam.P(x, y)[0] * k, 2), round(p.cam.P(x, y)[1] * k, 2))
        sil = [(*P(x, y), round(float(v), 3), part) for x, y, v, part in TH.silhouette(f)]
        at = lambda u, v: P(*f.at(u, v))
        top, chin = at(0.0, 0.0), at(0.0, 1.0)
        REC.append(dict(kind=kind, who=WHO[0], skin=[int(c) for c in skin[:3]], beard=[int(c) for c in colour[:3]],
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
        if 'poly' in h:
            h['poly'] = [turn(*q) for q in h['poly']]
