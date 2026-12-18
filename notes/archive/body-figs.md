# body.FIGS as it stood before R1 step 2 (18 Dec), word for word
The numbers now live in source/bodyshape.py (OLD); the comments are kept here.

```python
FIGS = {'man': ((110, 0.98), (190, 0.92), (300, 0.81), (420, 0.85)),
        'woman': ((100, 0.95), (170, 0.86), (275, 0.67), (360, 0.80), (430, 0.85)),
        # 'female' (Open Wounds chat 4, 23 Nov; Sam's note 5 "I'm not sure we have female bodies?"): the body every
        # person marked `woman` gets. Measured from sewing-pattern size charts (notes/learn/womans-build/learn.md):
        # hips as wide as the shoulders (charts about 1.0; 'woman' above had a man's 0.80), the waist higher (about
        # 225 below the neck) at 0.70, the bust 0.92; the jacket shaped over the hip and in a little to the hem.
        'female': ((100, 0.92), (150, 0.86), (225, 0.70), (300, 0.86), (370, 0.96), (430, 0.95)),
        # 'straight' (Open Wounds chat 6, 24 Nov; Sam's note 7 "Kemi Badenoch just does not have that body. Looks good
        # for May though!" and "I don't think Kemi Badenoch is 'slimmer' than Theresa May"): a woman's straighter,
        # fuller build, MEASURED from her own photos (notes/learn/kemi-build/measures.json, Sam's three photos):
        # widths over the outer shoulder (arm tops) put in body units (outer shoulder = 2 (sw + 20.5), depth below
        # the collar in the same units; the photos' depths land on the body's own: bust 199, waist 273, hip 482):
        # bust 0.87, the waist barely in (0.85, and low: at the elbow, 275), the hips the widest part (0.97, at the
        # hip joint), wider than the chest; a man's box is widest at the chest (1.04) and narrows to the hip (0.85);
        # 'female' pinches to 0.70 just under the bust (the hourglass Sam said is May's; Kemi's photo: 0.76 there).
        'straight': ((100, 0.92), (200, 0.87), (275, 0.85), (470, 0.97)),
        # 'stout' (Patriots 5, 27 Nov; Sam's note: "strange vertical lines in the belly area": the Patriot's belly was
        # Patriots 3's swell pieces drawn over a body they no longer fitted): a thick-set man's belly in the body's own
        # outline, widest over the belly (300), the jacket's hem wide; the side view's belly out in front (views_c).
        'stout': ((110, 0.99), (200, 1.0), (300, 1.06), (420, 1.0))}
FIG_HEM = {'female': 0.92, 'straight': 0.96, 'stout': 0.94}   # the hem's width over the shoulders (else HEM)
WOMEN_FIGS = ('female', 'straight', 'woman')   # the builds a woman is drawn on (castsheet's build check)


```

# views_c._built_outline's side points by build name, as they stood (now bodyshape.OLD 'side')

```python
    if view == 'side':
        d = 0.6 * sw
        if fig == 'woman':
            pts = [(-34, -8), (-d * 0.92, 22), (-d * 0.98, 130), (-d * 0.84, 270), (-d * 1.04, 380), (-d * 0.98, bottom),
                   (d * 0.92, bottom), (d * 0.86, 290), (d * 0.84, 250), (d * 1.2, 150), (d * 1.0, 90), (d * 0.86, 30),
                   (30, -6)]
        elif fig == 'female':                     # Open Wounds: the bust, the waist at 225, the seat out at 350
            pts = [(-34, -8), (-d * 0.92, 22), (-d * 0.98, 120), (-d * 0.82, 225), (-d * 1.1, 350), (-d * 1.08, bottom),
                   (d * 0.96, bottom), (d * 0.9, 330), (d * 0.8, 225), (d * 1.24, 140), (d * 1.04, 80), (d * 0.86, 30),
                   (30, -6)]
        elif fig == 'straight':                   # Open Wounds chat 6 (Kemi, measured front only: no side photo):
            # between 'female' and the house side, each dip scaled by the front's (waist 0.85 not 0.70): the bust,
            # a shallow waist at 275, the seat a little out at 400
            # Chat 7: the back's own curve deeper (in at the small of the back 0.92 -> 0.84, the seat out 1.03 -> 1.1;
            # the upper back slimmer, 0.94/1.0 -> 0.88/0.93: seated, a deep upper back read as a hunch, "bulky")
            # and the bust lower and fuller (1.2 at 145 -> 1.26 at 165): a woman's profile is curved even when her
            # front is straight (no side photo of her: a woman's general profile, never her front widths, which
            # stay as measured); the blind judge, turned and seated: "blocky, straight back and torso, no curves"
            pts = [(-34, -8), (-d * 0.88, 22), (-d * 0.93, 120), (-d * 0.84, 275), (-d * 1.1, 400), (-d * 1.04, bottom),
                   (d * 0.96, bottom), (d * 0.94, 340), (d * 0.9, 260), (d * 1.26, 165), (d * 1.04, 80), (d * 0.86, 30),
                   (30, -6)]
        elif fig == 'stout':                      # Patriots 5: the belly out in front, round under the chest
            pts = [(-34, -8), (-d * 0.96, 22), (-d * 1.06, 130), (-d * 0.94, 320), (-d * 0.94, bottom), (d * 1.12, bottom),
                   (d * 1.38, 400), (d * 1.42, 300), (d * 1.26, 190), (d * 1.16, 120), (d * 0.92, 30), (30, -6)]
        else:
            pts = [(-34, -8), (-d * 0.96, 22), (-d * 1.06, 130), (-d * 0.92, 320), (-d * 0.92, bottom), (d * 0.94, bottom),
                   (d * 0.94, 300), (d * 1.18, 150), (d * 0.92, 30), (30, -6)]
```
