"""house_look: the house look (rule S7; Sam, 12 Nov): every drawing looks cut from paper and laid on paper.

MAP (rule 61):
  LOOK 25          the ONE setting: paper strength, light-edge strength, shadow strength and offset
  paper 45         the paper picture (fixed grain + soft blotches), made once per size, the same every frame
  shapes 75        the drawing split into its flat-colour shapes; each shape's height (smaller shapes lie on bigger)
  edges 125        per shape: a soft shadow down and right onto what lies beneath, and a thin light top edge
  apply 165        all of it, in order; film_engine.render calls it ONCE per drawing, before captions go on

Applied to the drawing only: captions, the Hook Text and the sign-off go on afterwards, clean. Shapes are found from the
picture's flat colours, not from its black outlines: an outline belongs to the shape it surrounds, and thin things
(outlines, wires, poles, ropes) cast no shadow.
"""
import numpy as np
from PIL import Image
import rustic
from scipy import ndimage as nd

# The one setting (brief: "a single setting so it can be changed"). Sizes are at 1080 wide and scale with the picture.
LOOK = dict(
    paper=0.70,          # soft light at 70% (as tested and chosen, 12 Nov)
    paper_depth=0.45,    # the paper's texture at 45%: the test's recipe alone came out 2.2x stronger than the test Sam
                         # chose (measured on the sky in his two screenshots, 12 Nov: grain 2.8x, blotches 1.9x)
    light=0.22,          # the light top edge: this much of the way to white
    light_px=2.0,        # its thickness
    shadow=0.26,         # the darkest a shadow gets (fraction darker)
    shadow_dx=4.0,       # down and right
    shadow_dy=6.0,
    shadow_soft=3.0,     # blur of the shadow's edge
    patch=(.06, .16),    # a patch closed in by pen lines is part of what lies round it: with this much of its edge on the same colour its shadow starts to fade, with this much it has none
    patch_big=(.30, .45), # unless it is big beside it: from this share of its size its shadow comes back, at this share it is whole (an arm across a coat)
    lines_join=False,    # thin pieces (pencil lines, slivers) belong to the piece they lie on; on in the rough paper look (rustic.LOOK)
    step=.07,            # a step this big between two dots beside each other is another colour (less between dark ones)
    same=.05,            # how far two colours may be apart and still be the same paper, as a share of how bright they are (the same in the dark as by day)
    sliver_px=2.6,       # half the thickness of what is looked through: pen lines and the slivers between two of them
    ink_px=3.0,          # half the thickness of the thickest pen line (dark and thin: an outline, not a black shape)
    thin_px=4.0,         # a shape no thicker than twice this casts no shadow: wires, poles, ropes
    thin_fade=4.,        # from there its shadow comes in over this much more thickness
    min_area=60,         # smaller patches (texture, sparks, specks) join the shape round them
    ramp=(0.5, 2.0),     # a shape lies fully on another only when that one is e^2 = 7 times bigger, not at all under
                         # e^0.5 = 1.6 times, fading between: near-equal shapes (a checked shirt's squares and bars)
                         # never flip which is on top from one drawing to the next (they flickered, 12 Nov)
)

_PAPER = {}
CAST = [None, 1.]         # how strong a shadow each place's shape casts, 0 to 1, from the last shapes()


# ------------------------------------------------------------------------------------------------------------ paper
def paper(w, h):
    """The paper picture, w x h, grey around 0.5: fine grain averaged with soft blotches. Seeded, so every frame and
    every render get the same sheet (paper doesn't crawl)."""
    key = (w, h) if LOOK['paper_depth'] == .45 else (w, h, LOOK['paper_depth'])
    if key in _PAPER:
        return _PAPER[key]
    # made by exactly the steps of the test Sam chose (12 Nov). A first build copied the recipe by hand and came out
    # with twice the blotches and half the grain: "far more smudged" (Sam, 12 Nov). Never re-derive it.
    import subprocess
    import imageio_ffmpeg

    def make(size, chain):
        raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-loglevel', 'error', '-f', 'lavfi', '-i',
                              f'color=gray:s={size},format=gray,{chain}', '-frames:v', '1', '-f', 'rawvideo',
                              '-pix_fmt', 'gray', '-'], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.uint8).reshape(h, w).astype(np.float32) / 255
    grain = make(f'{w}x{h}', 'noise=alls=90,gblur=sigma=0.9,eq=contrast=2.2')
    blot = make(f'{max(8, w // 8)}x{max(8, h // 8)}', f'noise=alls=90,gblur=sigma=4,eq=contrast=4,scale={w}:{h}')
    p = (grain + blot) / 2
    p = p.mean() + LOOK['paper_depth'] * (p - p.mean())
    _PAPER[key] = p
    return p


def lay_on_paper(a, strength, sheet=None):
    """Soft light: where the paper is darker than mid-grey the drawing darkens a touch, lighter lightens it."""
    b = (paper(a.shape[1], a.shape[0]) if sheet is None else sheet)[..., None]
    soft = (1 - 2 * b) * a * a + 2 * b * a
    return a + strength * (soft - a)


# ----------------------------------------------------------------------------------------------------------- shapes
def _disk(r):
    r = max(1, int(round(r)))
    y, x = np.ogrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r


def _one_paper(a, lab, area, inner, k, thick):
    """A pen line drawn ON a piece of paper does not cut it: a patch closed in by lines (an eye bag, a nose, the skin inside a glasses lens) with the same colour beyond the line is the same piece as what lies
    round it. Taken for a piece of its own it cast a shadow, but only on the drawings where its lines happened to meet, so shadows blinked on and off on a face that hardly moved (Christmas Preach, the King in
    the queue; Sam, 25 Dec: "the shadow twitching", "can we fix them permanently so it doesn't come back in our kits?"). Nothing here turns on a line being closed: (1) what a patch touches is looked for across
    the lines and slivers between, not at them; (2) between "the same piece" and "its own" the shadow fades, it never switches; (3) no skin colour is asked for, so every skin and every light is treated alike.
    An arm across a coat of its own colour is bigger than that and keeps its shadow. Returns (labels, areas, how much of its shadow each piece keeps). Proof: source/shadowtest.py."""
    n = len(area)
    keep = np.ones(n, np.float32)
    # its colour is the one flat colour most of its middle has: beside a line the dots are half ink, and the average of hair and a beard of nearly its colour, joined on some drawings, was neither
    f = np.flatnonzero((inner >= .5 * thick[lab]).ravel())
    v = a.reshape(-1, 3)[f]
    g = (v * 31.999).astype(np.int64)
    ks, at, c = np.unique(((lab.ravel()[f].astype(np.int64) << 15) | (g[:, 0] << 10) | (g[:, 1] << 5) | g[:, 2]), return_inverse=True, return_counts=True)
    o = np.argsort(c, kind='stable')
    top = np.zeros(n, np.int64)
    top[ks[o] >> 15] = o                                              # (the last written is the commonest)
    flat = np.stack([np.bincount(at.ravel(), v[:, q], len(ks)) for q in range(3)], 1) / c[:, None]
    col, ls = flat[top], ks >> 15
    much = np.flatnonzero((c > .1 * np.bincount(ls, c, n)[ls]) & (np.arange(len(ks)) != top[ls]))      # and any other flat colour that a tenth of it has: hair and a beard joined through one soft dot are still hair and a beard
    slim = thick < LOOK['sliver_px'] * k                              # the lines' own dots and the slivers between two lines: looked through
    if slim.all():
        return lab, area, keep
    near = lab
    if slim[lab].any():
        ix = nd.distance_transform_edt(slim[lab], return_distances=False, return_indices=True)
        near = lab[ix[0], ix[1]]
    lab = near if LOOK['lines_join'] else lab                         # a line or a sliver drawn on a piece is part of it: pencil lines in white hair cut its edge into slivers that cast a shadow on one drawing and not on the next
    A, Bb = [], []
    for p, q in ((near[:, :-1], near[:, 1:]), (near[:-1], near[1:])):
        m = p != q
        A += [p[m], q[m]]; Bb += [q[m], p[m]]
    key, cnt = np.unique(np.concatenate(A).astype(np.int64) * n + np.concatenate(Bb), return_counts=True)
    if not len(key):
        return lab, np.bincount(lab.ravel(), minlength=n), keep
    i, j = key // n, key % n
    big = area[j] > area[i]
    same = big & (np.abs(col[i] - col[j]).max(1) < LOOK['same'] * np.maximum(col[i].max(1), .35))
    if len(much):
        more = {}
        for m in much:
            more.setdefault(int(ls[m]), []).append(flat[m])
        for x in np.flatnonzero(big & ~same & np.isin(j, list(more))):
            same[x] = min(np.abs(col[i[x]] - q).max() for q in more[int(j[x])]) < LOOK['same'] * max(col[i[x]].max(), .35)
    whole, alike = np.bincount(i[big], cnt[big], n), np.bincount(i[same], cnt[same], n)
    to = np.arange(n)
    ramp = lambda v, lo, hi: float(np.clip((v - lo) / (hi - lo), 0, 1))          # noqa: E731
    for q in np.flatnonzero(alike > 0):
        js, cs = j[same & (i == q)], cnt[same & (i == q)]
        t = js[np.argmax(area[js])]
        own = max(1 - ramp(alike[q] / max(whole[q], 1), *LOOK['patch']), ramp(area[q] / area[t], *LOOK['patch_big']))      # 0: the same piece; 1: its own
        keep[q] = own
        if own == 0:
            to[q] = t
    for _ in range(6):
        to = to[to]
    lab = to[lab]
    return lab, np.bincount(lab.ravel(), minlength=n), keep


def shapes(a):
    """(height map, ink mask, thin mask). Each flat-colour shape is one region; its height is -log(area), so a smaller
    shape lies on a bigger one (an eye on a face, a face on a body, a body on the sky). Black outlines (ink: dark and
    thin) take the height of the highest shape they touch, as an outline is part of the shape it goes round."""
    h, w = a.shape[:2]
    k = w / 1080
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    dark = lum < 0.2
    ink = dark & ~nd.binary_opening(dark, _disk(LOOK['ink_px'] * k))           # dark and thin: an outline, not a black coat
    e = np.zeros((h, w), bool)
    b = LOOK['step'] * np.clip(a.max(2) / .45, .3, 1)              # what counts as another colour: less of a step between dark colours, or in the dark hair and skin were one piece on some drawings and two on others
    d = np.abs(np.diff(a, axis=1)).max(2) > np.maximum(b[:, 1:], b[:, :-1])                   # a colour change between neighbours
    e[:, :-1] |= d
    e[:, 1:] |= d
    d = np.abs(np.diff(a, axis=0)).max(2) > np.maximum(b[1:], b[:-1])
    e[:-1] |= d
    e[1:] |= d
    lab, n = nd.label(~(e | ink))
    area = np.bincount(lab.ravel(), minlength=n + 1)
    small = area < LOOK['min_area'] * k * k
    small[0] = True
    # every unlabelled pixel (a colour change, a speck) joins its nearest shape
    idx = nd.distance_transform_edt(small[lab], return_distances=False, return_indices=True)
    lab = lab[idx[0], idx[1]]
    # thickness: how far a shape's middle is from its edge; thin shapes cast no shadow
    inner = nd.distance_transform_edt(~(e | ink))
    lab, area, keep = _one_paper(a, lab, area, inner, k, np.asarray(nd.maximum(inner, lab, index=np.arange(n + 1))))
    thick = np.asarray(nd.maximum(inner, lab, index=np.arange(n + 1)))
    height = -np.log(np.maximum(area, 1)).astype(np.float32)
    H = height[lab]
    thin = (thick < LOOK['thin_px'] * k)[lab]
    CAST[0] = np.clip((thick / k - LOOK['thin_px']) / LOOK['thin_fade'], 0, 1).astype(np.float32)[lab] * keep[lab]
    CAST[1] = keep[lab]                                               # and how much of a light edge
    r = int(round(3 * k)) * 2 + 1
    H = np.where(ink, nd.maximum_filter(np.where(ink, -1e9, H), size=r), H)
    thin = np.where(ink, nd.minimum_filter(np.where(ink, True, thin), size=r), thin)
    CAST[0] = np.where(ink, nd.maximum_filter(np.where(ink, 0., CAST[0]), size=r), CAST[0]).astype(np.float32)
    return H, ink, thin


# ------------------------------------------------------------------------------------------------------------ edges
def _shift(m, dx, dy, fill):
    """m moved right by dx and down by dy (whole pixels)."""
    out = np.full_like(m, fill)
    h, w = m.shape
    out[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] = m[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]
    return out


def _above(top, under):
    """How far a shape of height `top` lies on one of height `under`: 0 (not at all) to 1 (fully)."""
    lo, hi = LOOK['ramp']
    return np.clip((top - under - lo) / (hi - lo), 0, 1).astype(np.float32)


SHADE = [None]            # (shadow, light edge) already worked out for this drawing from the drawings round it (steadyshadow.py); None: from this drawing alone


def edges(a):
    """The drawing with each shape's soft shadow down-right onto the shapes beneath, and its light top edge."""
    s, lit = shade(a) if SHADE[0] is None else SHADE[0]
    a = a * (1 - LOOK['shadow'] * s[..., None])
    return a + (1 - a) * (LOOK['light'] * lit[..., None])


def shade(a):
    """(where the shadows lie, where the light top edges lie), 0 to 1 each, worked out from this one drawing. On its own it can change its mind from one drawing to the next: a film's go through steadyshadow.py."""
    h, w = a.shape[:2]
    k = w / 1080
    H, ink, thin = shapes(a)
    # the shadow: where a thick shape, moved down and right, lies on what is there
    Hc = np.where(thin, -1e9, H).astype(np.float32)
    dx, dy = int(round(LOOK['shadow_dx'] * k)), int(round(LOOK['shadow_dy'] * k))
    moved = _shift(Hc, dx, dy, -1e9)
    s = nd.gaussian_filter(_above(moved, H) * _shift(CAST[0], dx, dy, 0.), LOOK['shadow_soft'] * k)      # a shape only just thick enough casts a faint one: a brow on the limit blinked
    near = int(round(2 * LOOK['shadow_soft'] * k)) * 2 + 1
    s *= _above(nd.maximum_filter(moved, size=near), H) > 0           # never on the casting shape itself
    a = a * (1 - LOOK['shadow'] * s[..., None])
    # the light top edge: a shape's own pixels just below a lower shape (outlines are looked through: each outline
    # pixel takes the height of the first non-outline pixel above it)
    Hup = H.copy()
    for _ in range(int(round(4 * k)) + 1):
        Hup = np.where(ink, _shift(Hup, 0, 1, 1e9), Hup)
    lit = np.zeros((h, w), np.float32)
    for dd in range(1, max(1, int(round(LOOK['light_px'] * k))) + 1):
        lit = np.maximum(lit, _above(H, _shift(Hup, 0, dd, 1e9)))
    lit *= ~ink * CAST[1]
    # dark cloth on the same dark cloth (a pocket, a lapel, a hem): a pen line there cannot be told from the cloth, so whether it closed a shape changed
    # from picture to picture and the light edge twinkled (body kit, 23 Dec). The same colour just above the line: no light edge.
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    dark = lum < 0.2
    if (dark & (lit > 0)).any():
        same, low = np.zeros((h, w), bool), np.full((h, w), 9., np.float32)
        for dd in range(1, max(4, int(round(7 * k))) + 1):             # up through a darker line to the same cloth again
            low[dd:] = np.minimum(low[dd:], lum[:-dd])
            same[dd:] |= (np.abs(a[dd:] - a[:-dd]).max(2) < 0.035) & (low[dd:] < lum[dd:] - 0.012)
        lit[dark & nd.binary_dilation(same, iterations=int(round(2 * k)) + 1)] = 0      # and the soft pixels beside the line
    lit = nd.gaussian_filter(lit, 0.6 * k)
    return s, lit


# ------------------------------------------------------------------------------------------------------------ apply
def shade_of(img):
    """(the drawing's colours as the look sees them, 0 to 255; its shadows; its light edges): what apply() would lay on this picture, for steadyshadow.py."""
    if not rustic.ON[0]:
        a = np.asarray(img.convert('RGB'), np.float32) / 255
        return (a * 255 + .5).astype(np.uint8), *shade(a)
    k = img.size[0] // 1080
    if k > 1 and img.size[0] == 1080 * k and img.size[1] % k == 0:
        img = img.convert('RGB').resize((1080, img.size[1] // k), Image.LANCZOS)
    keep = dict(LOOK)
    LOOK.update(rustic.LOOK)
    try:
        a = np.clip(rustic.colour(np.asarray(img.convert('RGB'), np.float32) / 255), 0, 1).astype(np.float32)
        return (a * 255 + .5).astype(np.uint8), *shade(a)
    finally:
        LOOK.update(keep)


def apply(img, sheet=None):
    """The house look on one drawing (PIL image, no captions yet) -> PIL RGB image. sheet: the paper to lay it on (quickrender: the full sheet made smaller)."""
    if rustic.ON[0]:
        return _rough(img, sheet)
    a = np.asarray(img.convert('RGB'), np.float32) / 255
    a = lay_on_paper(edges(a), LOOK['paper'], sheet)
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))


def _rough(img, sheet=None):
    """The rough paper look's colours, shadows and grain (rustic.py; Sam, 26 Dec). A picture drawn bigger than 1080 wide is made that size first: the grain he passed is a finished picture's, and shrunk
    afterwards it was half as strong (and it is four times quicker). It is handed back at its own size, each dot a square."""
    size, k = img.size, img.size[0] // 1080
    if k > 1 and sheet is None and img.size[0] == 1080 * k and img.size[1] % k == 0:
        img = img.convert('RGB').resize((1080, size[1] // k), Image.LANCZOS)
    keep = dict(LOOK)
    LOOK.update(rustic.LOOK)
    try:
        a = np.clip(rustic.colour(np.asarray(img.convert('RGB'), np.float32) / 255), 0, 1).astype(np.float32)
        a = lay_on_paper(edges(a), LOOK['paper'], sheet)
    finally:
        LOOK.update(keep)
    out = Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
    return out if out.size == size else out.resize(size, Image.NEAREST)


def for_sam(img):
    """Rule S7 while building (Sam, 3 Dec, DWP'd chat 8: "make sure that the paper filter that we use on our movies is
    present when you're building, so I can see how it affects the visuals and the colors"): every still, crop, board
    or clip shown to Sam carries the house look. Laid on the WHOLE frame first (the paper's grain and blotches are
    sized to the frame), then cropped or scaled. The checks keep measuring the clean drawing (they read colours)."""
    return apply(img)
