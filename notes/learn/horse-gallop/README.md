# A horse galloping, side-on (practice, 22 Dec)

**Passed by Sam: 22 Dec (Y), the look for horses in our films.** Sam's Y (22 Dec): one short practice clip of a horse galloping side-on, to see what the new model
can do. Clips: `horse-gallop-practice.mp4` (11 s: full speed, slowed to about a fifth from 3.6 s to 8 s, full speed),
`horse-before-and-now.mp4` (the kit's horse, source/mounts.py, above; this one below). Code: `gallop.py`.

## The method
- **Reference first:** Muybridge's galloping stride (12 photographs, public domain, Wikimedia Commons
  "Muybridge horse gallop.jpg"); every one of the 12 moments drawn and laid beside its photograph (`gallop.py sheet`, REF=).
- Chest and pelvis are two blocks on a bending back: gathered in the air, stretched over the front legs.
- Planted hooves fixed to the ground, legs solved up from them; the hind stifle and hock fold together.
- Body and near legs share one ink line (no seam where a leg joins the coat).
- Mane and tail: weighted strands in the wind of the horse's own speed. Clods and dust leave at push-off, then fall.
- `gallop.py check`: no sliding hoof, stretched leg, jumping joint or hoof in the ground (480 moments a stride).

## Not done
- Gallop only, facing right, no rider or tack. The kit's horse (`source/mounts.py`) has every pace and a rider but the old
  drawing. The first film that needs a horse: give mounts.py
  this drawing and motion, then the paces and rider that film asks for (not before: saves usage).
- `mounts.py sheet` and `reel` crash today: their test rider (Zack) still has the retired stand-in head.
