# The build prompt: "Dance Losers, It's My Birthday", made again from the same brief (Sam, 22 Dec)

Sam's ask: "Redo my birthday film. Take the same brief, look at the notes I gave, analyse the finish product. Then design a
prompt an execute it that promises a more perfect build of that project's brief." It is also a test of what the new model
can do, so the new film is made beside the old one, never over it.

## Your job
Build a new film, `birthday2`, from the brief below. Deliver one animatic of the whole film to Sam, in the chat, that he
would struggle to give a note on. Then stop: the final waits for his clear Y.

## The brief (his words; nothing here may be dropped)
- "I want that exact scene except a brand new showstopper dance routine to the music": Shocking Behaviour's Reform UK dance:
  its office, ring lights, one wide shot; Farage, Jenrick, Braverman, Tice.
- "Full synchronised pop diva dancing." "Full Slayyyter dancing. Trashy energetic hyperpop slut dropping mad bitch dancing."
- "'Dance Losers, It's My Birthday' in flashing neon disco text above them."
- "At the end I want Jenrick to catastrophically trip into the rest of the group and the music to cut off sharply."
- "But mostly I want a sick as fuck synchronised dance routine with these Reform losers."

## What his notes already settled (keep every one; do not ask again)
- Faces: Shocking Behaviour's own heads at their own sizes, never the face tool's. Bodies: today's kit. Farage slim, no blocky
  body, no shoulder lumps in any pose.
- Camera: the original dance shot's close lens. Dancers spread so each is seen properly, Tice fully on screen.
- Diverse moves near the start. No body squashing in the slut drop.
- Staff face the dancers: delighted, clapping, whooping. A Reform UK HQ sign. Christmas dressing.
- "thanks for watching my stupid jokes!" at the bottom for the whole film. The top text big.
- Starts at the pre-chorus (the old film's START). Same song, same clock (BEAT, B0, CUT in source/birthday.py); about 27 s.
- The trip: believable and evidenced; Jenrick panicked; he stumbles sideways dramatically and barrels THROUGH Farage, who is
  "knocked fucking flat" on the same drawing as the hit; no clipping; falls not robotic; lying faces match the standing ones.

## What is wrong with the finished film (looked at frame by frame, 22 Dec; the times are the finished film's)
1. **They are cardboard.** Every dancer is drawn square to the lens for the whole dance: a pose holds only hand places, a
   sideways lean and a height (`birthday.P`, `V.person(..., 0, j)`). No chest or hip ever turns, no weight changes foot, the
   feet hardly leave the spot. It reads as arms waving on a box. This is the biggest gap from "full Slayyyter".
2. **The hips are hidden.** The jacket is a stiff box to mid-thigh, so hip pops, twerk and body roll cannot be seen, and the
   slut drop (15 s) is a box sinking between two knees.
3. **Tice is lost.** He stands behind Jenrick, more than half covered, for nearly the whole film.
4. **The trip's cause cannot be seen.** The snagged light string is behind the front desk and under the bottom line.
5. **Nobody reacts.** From 23.4 s Farage and Braverman stare blankly and carry on while Jenrick reels beside them; Tice goes
   down out of sight behind the desk.
6. **There is no heap.** Farage drops away small at the back; Jenrick fills the bottom of the frame with his head cut off. No
   dancer's face can be read in the last 2.5 s, which is the punchline.
7. **The picture washes out.** About every 3.5 s a flash bleaches the whole frame, faces and title too.
8. **The title is weak.** Pale letters, little glow, a third of the frame of bare ceiling around them.
9. **Faces go dead** in the last quarter of the dance: blank stares where a diva would be selling it.
10. **The staff barely act:** arms up, blank faces, mostly hidden; at the end they do nothing.

## How to build it
**A. References first.** Find real stills or video frames of this kind of dancing (the artist's own live shows and videos;
commercial and heels choreography; a slut drop, body roll, hair whip and twerk frame by frame, front on). For the six signature
moves, get the key moments in order. Save them in references/birthday2 with where each came from.
**B. One dancer who can dance, before any film.** Build it as a kit piece any film can use, not inside the film file. Method
that worked on the horse today (notes/learn/horse-gallop: README.md, gallop.py): two solid blocks, chest and pelvis, on a
bending spine, each turning, tipping and shifting separately; planted feet fixed to the floor and legs solved up from them;
weight visibly on one foot or the other; the whole body and near limbs sharing one ink line; hair, tie and jacket hem following
late, by weight. The jacket is short enough and shaped to the hips so they read, opening over the thighs in a squat. Keep limb
lengths constant in every drawing: a deep squat folds, it never shrinks. Chest and hips turn up to about 35 degrees while the
head stays close to front, so the approved faces stay on model (rule 38). If the head must turn further, say why in the plan.
Prove it: Farage alone, the six signature moves, each key moment beside its real reference on one sheet, then moving.
Do not go on until a viewer could name each move from the picture alone.
**C. The routine.** Write it in counts of eight on the song's beats, building: pre-chorus groove and attitude, a held breath,
then the drop hits with the biggest move of the film. Include travelling steps, level changes, a turn, a ripple that runs down
the line, and at least two formation changes, one of which gives Tice the front. Everything else is in exact sync. Each move
has a wind-up, a hit on the beat, and a settle; hips lead, hands arrive last. No move is repeated more than twice running.
Each of them sells it in character: Farage loving himself, Jenrick trying too hard (it sets up the trip), Braverman the real
diva, Tice thrilled to be included. Faces sing, pout and smoulder to the very end.
**D. The ending, planned in numbers first** (moveplan, rule 102). The cause is planted from the first second and lies in clear
sight: on open floor, above the bottom line, not behind the desk. Then, each step causing the next: foot catches, string goes
taut, the tree lurches; Jenrick's panic; his wheeling sideways run; the others see him coming, a beat too late; Tice is
clipped; Jenrick goes through Farage, who leaves his feet on the contact drawing itself; Farage takes out Braverman. The music
dies on that drawing. They land as one pile, centre frame, clear of the bottom line, all four faces readable and the same as
when standing. Then silence: the office lights, the sign fizzling out, the staff frozen mid-clap, one small last beat to laugh
at (your choice; name it to Sam as an "Added" line).
**E. The look.** Flashes light the room and the edges of people; they never bleach faces or title. The title fills the top as a
real neon sign: solid bright tubes, dark behind, glow, flashing on the beat, easily read at phone size. The bottom line sits
where it covers no foot that matters.

## The promises, and how each is proved (put this table, filled in, in the notes; a "no" is said to Sam on the Checks line)
| promise | proof |
|---|---|
| It is dancing, not posing | in every bar both chest and hips turn and the weight changes foot; measured from the poses |
| No squashing | every limb and the torso keep their length within 2% in every drawing |
| Feet hold the floor | a planted foot moves less than 1 cm until it lifts |
| On the beat | every hit lands within one drawing of its beat |
| Everyone is seen | each of the four faces is clear for at least 85% of the dance; Tice included |
| You see why he trips | the string, the foot and the tree are all visible, uncovered, before and during the snag |
| The hit is the hit | contact, Farage's first movement and the music cut are the same drawing |
| Nothing passes through anything | the clipping check runs and places all four (the old film's could not: fix that, do not skip it) |
| Faces hold | standing and lying heads side by side on one sheet, same person |
| It beats the old one | old and new side by side at the same six moments; if any new one is not clearly better, it is not finished |

## Working rules for this job
- Reuse the office, lights, sign, song clock and heads by importing them. Do not edit source/birthday.py or animations/birthday-*.
- Look at phone size, then full size, as each piece is made. Twice through the whole animatic frame by frame before sending.
- Shots are locked: fix the drawing, never the camera. One wide shot.
- Sam's standing choice was to have this made autonomously: make the choices, list them in one short message with the animatic.
  Send the dancer's moving test on the way, as it is ready; do not wait for an answer to it.
- Budget: the old film cost 6.9% of a week. Aim for the animatic within 7%; never cut quality to meet it. Hand over between
  stages as the rulebook says (B is a good place), always with this file named.
- If something here cannot be done well, say so plainly to Sam with what it would need. Do not fake it.
- Write to Sam as CLAUDE.md says: short, everyday words, no file names.
