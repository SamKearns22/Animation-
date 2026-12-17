"""R7 chat 6 (proposal seated-legs-3d, Learn 2): sheet v4's twelve tiles with the solid legs (solid_seat), same
camera, poses and crop as sheet_r7.py. python3 notes/learn/seated/solid/sheet_solid.py OUT [legs|whole]"""
import os, sys, time
sys.path.insert(0, 'source')
from PIL import Image, ImageDraw, ImageFont
import castsheet as CS
import sitting as S
import solid_seat as SO
cast, PP = CS._setup('brexit-is-done', None)
B, V = PP.B, PP.V
MODE = sys.argv[2] if len(sys.argv) > 2 else 'legs'
INNER = 6               # sheet checks: loose ink ends this many dots inside the solid layer count (chat 15)
VIEWS = ((0, 'upright', 'front'), (45, 'upright', 'three-quarter'), (90, 'upright', 'side'),
         (-45, 'cross, knee over knee', 'legs crossed'))


def tile(who, yaw, pose, full=False):
    sp = dict(cast[who]); sp['seat_r7'] = True; sp['seat_solid'] = MODE
    if MODE == 'body' and 'turned_curves' not in sp:
        sp['turned_curves'] = 0.0   # R7 chat 10: Sam's "way too curvaceous": both three-quarters hang straight like
        sp['turned_bust'] = 0.6     # her boxy jacket (his Y, 26 Nov), with "a very small amount of bust bump ... The
        #                             side view is a good representation" (Sam, 26 Nov)
    img = Image.new('RGBA', (1080, 1920), (232, 232, 226, 255))
    s = 0.5 * sp['height'] / 1.75
    V.person(img, B.Cam(2.0, 540, 470), 540, 840 - 928 * s, s, sp, 0.0, yaw, S.pose(sp, pose))
    chk = SO.checks()
    if yaw == 0 and S.POSES[pose][0](sp, S.seat_for(S.POSES[pose][1])).get('lap_open'):   # legs apart, front
        chk['apart faults'] = SO.apart_faults(img.convert('RGB'), sp)   # (R7 chat 11; kittests legs_apart_spread,
        #                                                                 jacket_triangle)
    if MODE == 'body' and 'workwear' in (sp.get('kit_extras') or ()):   # a short top (R7 chat 13; kittest
        chk['short top'] = SO.short_top_faults(img.convert('RGB'), sp)       # short_top_hem)
    if MODE == 'body':                          # R7 chat 15 (Sam's note 6: "Investigate why the check did not pick up
        rgb = img.convert('RGB')                # such a huge stray line": stray_ink ran on one side-view crop only):
        from scipy import ndimage               # every tile, every person: loose ink ends inside the solid layer
        inner = ndimage.binary_erosion(SO.LAST['shown'], iterations=INNER)   # (not its own outline's corners)
        ends = SO.stray_ink(rgb, sp, where=inner)
        if ends:
            chk['stray ink'] = ends
        knee = SO.knee_faults(rgb, sp)          # R7 chat 17: the knee one shape with the leg (no V, dent or notch)
        if knee:
            chk['knee'] = knee
        tone = SO.leg_tone_faults(rgb, sp)      # note 7: one leg colour in every pose (crossed too)
        if tone:
            chk['leg tone'] = tone
        line = SO.crossed_line_faults()         # R7 chat 18: no second line beside the crossed legs' line
        if line:
            chk['crossed line'] = line
    out = img.convert('RGB') if full else img.convert('RGB').crop((240, 1180, 840, 1740))
    flagged = [k for k in ('stray ink', 'knee', 'leg tone', 'crossed line', 'apart faults', 'short top') if chk.get(k)]
    if flagged and not full:                    # R7 chat 18 (Sam, 6 Dec: chat 17 passed a flagged knee by eye): a
        from PIL import ImageDraw               # flagged tile carries a red corner on the sheet itself, so a flag
        d = ImageDraw.Draw(out)                 # can never be waved through unseen
        d.polygon([(0, 0), (70, 0), (0, 70)], fill=(220, 0, 0))
    chk['flagged'] = flagged
    return out, chk


if __name__ == '__main__':
    t0 = time.time()
    f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
    tw, th = 600, 560
    page = Image.new('RGB', (160 + 4 * (tw + 20), 110 + 3 * (th + 20)), 'white'); d = ImageDraw.Draw(page)
    for c, (_, _, n) in enumerate(VIEWS):
        d.text((160 + c * (tw + 20) + tw // 2 - 90, 60), n, fill='black', font=f2)
    for r, who in enumerate(('May', 'Kemi', 'Blair')):
        y = 110 + r * (th + 20)
        d.text((20, y + th // 2 - 15), who, fill='black', font=f2)
        for c, (yaw, pose, n) in enumerate(VIEWS):
            t, chk = tile(who.lower(), yaw, pose)
            page.paste(t, (160 + c * (tw + 20), y))
            print(who, n, chk)
    page = page.resize((page.width * 2 // 3, page.height * 2 // 3), Image.LANCZOS)
    page.save(sys.argv[1], quality=85)
    print(sys.argv[1], os.path.getsize(sys.argv[1]) // 1024, 'KB', round(time.time() - t0), 's')
