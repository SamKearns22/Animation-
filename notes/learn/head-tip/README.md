Kind: kit (shared; Huang-derful note 32, Sam's Y, 5 Dec, question 10: "teach the shared tools a head that tips down and up")

# A head that tips down and up, learnt

**Why:** the kit's nod (views_c.Pitched) bent the flat face over an egg shape: fine for small nods, broken past a nod
of about 10-15 at three-quarter (animations/drafts/huang-derful-bow-learning.jpg), a head tipped back lifted off the
neck past -3, and in a bow the trunk's lean only tipped the head flat in the picture.

**References** (`refs/`, Wikimedia Commons through source/wikifetch.py, one request every 6 s): side-down-01 (profile,
head bowed ~35-40 deg, CC BY-SA 4.0), three-down-01 (three-quarter, bowed ~30, CC BY-SA 4.0), front-down-01 (engraving,
"Veneration", three-quarter bowed, CC BY 4.0), up-01 (three-quarter front, head back ~45, eyes shut, CC BY-SA 2.0),
up-02 (head tipped back for a swab, public domain), up-03 (head thrown back singing, public domain), side-up-01
(profile looking up, drawing, CC0), bow-01 (a real bow from behind and the side, CC BY-SA 4.0).

**Measured (by eye on the pictures, in face heights, brow-line to chin = 1):**
1. Tipped down about 30-35 degrees, the ear rises to about 0.2 above the eyes (upright it sits level with them); tipped
   back 40-50, it drops 0.3-0.45 below them. So the head turns about a point behind and below the ear, not its middle.
2. Down: the top of the head (the hair) takes about half the head's height seen from the front or three-quarter; the
   face shortens under it, the nose hangs over the mouth, the eyes become lowered lids.
3. Up: the underside of the jaw and nose shows; the forehead shortens; the throat shows from collar to chin.
4. In a bow the head stays near the line of the trunk and drops a little further (bow-01).

**What the kit does now (behind a switch: j['tip3d'] or sp['tip3d']; off, every head is pixel-identical: kittest
tip_switch_off_unchanged, 69 heads, fingerprints in locked-mainline.json):**
- The person's solid head (turnhead.TurnFace, the same rings the three-quarter and side heads are cut from) tips in 3D
  about TIP_PIVOT (0.85 down, 0.15 back: gives the ear 0.20 over the eyes at 33 down, 0.27 under at 40 back). The tip is
  the trunk's lean plus the nod (2.9 degrees a unit), so a bow tips the head with the body, never flat in the picture.
- The outline is the solid's own edge seen tipped (silhouette3); features that turn away are held on the edge or hidden
  (nose, mouth: TIP_HIDE); eyes and ears are carried and foreshortened (carried()); the front view is the house front
  face Sam approved, laid on the same solid head.
- Hair: the solid haircut (hair3d) through the same tip; its light stays above in the world.
- Glasses: drawn through the face frame, so they follow.
- The Santa hat: a solid (santa_hat.draw3d): a cone bending over his left side with the pompom, a fur band, hidden
  behind the head where it is behind it.
- The neck: one tube from the collar into the tipped head (views._tipped_neck), under the clothes.
- The check (views.tip_faults, kittest tipped_head_whole): refuses a tipped head with an eye off the skull, the neck's
  top outside the head, or the neck stretched past 1.5 times its length (the head lifted off the body).

**Practice sheet:** `practice.py OUT [hat]` (front, three-quarter, side; tips -40 to +60).

**Fingerprints refreshed (5 Dec, scene-2 chat 5, note 38):** the leather jacket's far collar wing no longer sticks up
beside the neck when Jensen is turned three-quarter (people_famous.leather_top; kittest far_collar_wing_turned). That
changed only Jensen's 12 three-quarter pictures here (front and side identical; the change is a patch about 16 x 34
pixels at the collar, checked old against new), so locked-mainline.json was written again.
