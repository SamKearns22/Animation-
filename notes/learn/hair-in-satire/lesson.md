# Hair and facial hair in satire: what cartoonists do (Huang chat 4, 3 Dec; Sam: "Hair and facial hair will be a recurring problem so it is worth learning how other satirical animators handle it.")

Why: cast v5's hair was fitted to the photos' OUTLINE and read as "a little old lady's haircut". A round cap fills
the same outline as his cut; chasing the outline pulled the shape back into a helmet each time (chat 4, tried twice).
The cartoon head is not the real head, so an exact outline match is not even the right goal.

What caricaturists and satirical animators do (web reading, 3 Dec; sources below):
1. **Big masses, not strands.** Hair is blocked in as a few simple shapes (a production groom starts with a few
   large clumps for the overall shape, detail only after). Lines inside are few and follow the mass.
2. **Push the signature traits, simplify the rest.** Pick the one to three things that make it that person's hair
   (a parting and swept wave; a comb-over; a trademark beard) and exaggerate them past real life ("10 times
   curlier"); everything else simple and quiet. Facial hair the same: a beard or moustache is one shape, its
   signature (length, point, colour, how it meets the hair) pushed.
3. **The silhouette must read at small size.** The outline is what changes as the head turns; check it filled in
   as one flat shape at phone size (a "clay" or shadow check).
4. **Flat light and dark areas, not many lines.** Cartoon hair is shaded in flat areas (a lowlight under the roll
   of a wave, a highlight on the top plane), so the form reads without texture.
5. **Sketch three quick versions pushing different amounts; pick the strongest** (here: Sam picks).

How it is built in the kit (hair3d, hairfit):
- The solid cut's thickness by which way the skull faces ('wedge': thick only on the top and front, the sides and
  back close), a real parting groove with the hair beyond it lower, the top pushed across ('over'), the top's
  height across the head ('across'), strand lines as level lines that start at the hairline or the parting
  ('comb': 'level'), flat dark areas from the smooth surface's facing ('tones').
- Pushed versions: hair3d._pushed (taller wave, more roll, wider parting, barer temple, closer sides).
- Checks: hairfit.cut_points (a person's cut's points against a front photo; kittest hair_reads_as_his_cut);
  the outline (hairfit.gaps) only as a guard for big misses (kittest hair_fits_photos).
- For the next person: name their hair's signature traits first (from the photos, in words Sam can check), give
  each a check that would catch a generic cut, then build; never fit the outline first.

Sources: Adobe, how to draw caricature (adobe.com/creativecloud/illustration/discover/how-to-draw-caricature);
Creative Bloq, the anatomy of caricature: 15 top tips; Pluralsight, five tips for believable caricatures; Blender
Studio, stylized character workflow (clumps, clay turnarounds); Disney Animation hair grooming (a few large clumps
first); Wikipedia, Political cartoon (caricature exaggerates distinctive features but must stay recognisable);
South Park (simple geometric shapes, flat colours, a cutout look).

Adopted (Sam, 3 Dec, Huang chat 5, picking version 2: "This has produced much better results and should be adopted
for hair going forward"). Added in chat 5: after the cut reads as his, look for bare skin where his photos have hair
from EVERY side, the front included (hairfit.bare_patches): over, in front of and behind the ears, the far temple when
turned, and the drawn head's outline peeking past thin side hair. Every edit to the sides re-runs the cut's points.

Facial hair (Sam asked, chat 5): the way of working carries over (big masses, signature traits pushed, three
versions, checks against the photos from every side). The solid shell does not yet: it is built on the skull's rings,
and a beard or moustache sits on the jaw, cheeks and lip, which the head draws differently (the front view is its own
flat face) and which move when he talks. To learn first: a solid shell on the lower face that turns with the head and
opens with the jaw, on a grey practice head, with the same bare-skin check.
