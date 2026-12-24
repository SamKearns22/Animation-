# The back of the head, the nape, the neck and haircuts from behind (R6 build chat 1, 17 Dec)

Learned first (Statement Two) before fixing the turned heads (notes/archive/r6-turned-heads.md, faults 2-5). 12 photos in
`refs/` (Openverse and Wikimedia Commons, licences in `refs/sources.txt`), traced on a grid and measured.

| photo | what | used for |
|---|---|---|
| 01 boy, short hair, T-shirt, straight behind | ears, nape, collar | neck from behind, nape curve |
| 02 woman, bob, four views (front, side, three-quarter, back) | bob from every side | bob's tuck, side |
| 03 woman, short crop, collar, behind | crop's taper | nape tuck |
| 04 bald man behind (dim) | bald skull | dome only |
| 05 balding man, collar, straight behind | horseshoe band, nape, collar | the bald band, neck length |
| 06, 07 men side on (mugshots), shirt collars | crown, chin, ear, nape, back and front collar | collar heights |
| 08 drawing, head three-quarter behind (lost profile) | jaw line, neck columns | three-quarter behind |
| 09, 12 bob from behind and three-quarter behind | bob's tuck to the nape | hair foot |
| 10 long hair behind, 11 grey wavy short hair behind | strands' direction | strands |

## Measured (C = crown to chin)
1. **The back collar sits at the chin's height**: crown to back collar 0.94 (06), 1.04 (07), about 0.99 from 05 and
   01 (via the ear); the front collar 1.13-1.16. So from behind the clothes cover the neck's foot up to the chin;
   drawn at the front's height (as before) the neck from behind was about twice the photos' length. The neck's
   OUTLINE is the same front and back (the trapezius slope does not move): only the cloth's line rises.
   Drawn: `views.BACK_COLLAR_Y` (-46 body units, the chin at -50), `views.back_rise`.
2. **The neck seen from behind**, from the hair's foot to the collar: 0.21 (05, shirt collar) to 0.33 (01, T-shirt)
   of the head above it; two columns about 0.7 of the head's width (Patriot 5's `views.BACK_NECK` already right).
3. **The hair's foot from behind is never level**: lowest at the middle of the nape, rising in a curve to behind
   the ears by 0.06-0.10 of the head (01, 03, 05); the hair tucks IN to the neck, its foot 0.55-0.65 of the head's
   widest (03, 09, 12). Short cuts come to a soft round point at the nape (03); a bob curves under (02, 09).
   Drawn: `turnhead.nape_row` (NAPE_CURVE).
4. **A balding man's band** (05; with references/huangderful/hair-back/01): its top level with the ear's top at the
   temples, a little higher behind, its foot at the nape; below it the neck, never a band of bare head. Drawn:
   `turnhead.BAND`.
5. **Strands** run from the crown's whorl down and out over the skull to the nape (03, 05, 09, 11), and back from the
   temples over the sides (06, 07); seen as locks, not lines from crown to nape. Drawn: `turnhead.strands_round`
   (on the hair's own surface, so they turn with the head; lighter on dark hair).
6. **Three-quarter behind** (08, 12): the far side shows the jaw's line from under the ear to the chin and a sliver of
   cheek below the temple's hairline; above the hairline the far edge is hair. Drawn: `turnhead.temple_row`.

Side on, the skull bulges behind the ear and turns in under it into the neck at about the ear lobe; short hair
tapers to the nape there (07). The heads' existing side outline already follows this (no change).
