# Bodies and movement

The people are flat drawings (`source/blocks_flat.py`; who and how: `source/blocks_people.py`). This page is what a body and a move must look like, for anyone drawing something the kit does not have yet.

## 1. Which tool
| wanted | file |
|---|---|
| standing about, sitting, gestures, things held | `source/blocks_poses.py`, `source/blocks_seats.py` |
| running, kneeling, lying side on, climbing, carrying | `source/blocks_acts.py` |
| fights; dancing; crowds | `source/blocks_bouts.py`; `source/blocks_dance.py`; `source/blocks_crowd.py` |
| lying seen from above or curled up (solid: Sam's yes first) | `source/lying.py` |
The old solid people (`views.py`, `moves.py`, `sitting.py`, `solid_seat.py`, `figure.py`) are for films already made with them, never a new one.

## 2. The body
- **Three drawings, front, side and back,** worked out from one build. Landmarks: a hanging elbow at the waist, wrist at the crotch, fingertips mid-thigh. Every person keeps their own lengths in every shot; clothes never change the skeleton.
- **Arms and body are one piece,** and the outline has three parts: a gentle slope from the collar (about 25 degrees), a clear round corner over the joint, then the arm falls. **The chest fits between the arms:** about 73% of the shoulders' width, so the arms hang outside it (measured on nine cartoon suits and a real one, 25 Dec: `references/shoulders/README.md`). A hanging arm leans out 3 to 6 degrees and comes back in; the cuffs are never wider than the shoulders; the sleeve's inner line starts a third of the way down, clear of the chest pocket. A jacket ends at the hand.
- **Standing is never a mirror image:** one arm a little looser, one foot turned out more and half a shoe ahead; the legs straight and the weight on both (Sam: weight on one leg is awkward). The kit does all of this by itself.
- **From behind** there is no jaw or chin crease, no far-side nose or beard, and hands held in front are hidden.
- Everyone shares the house look, keeps their clothes and design through a turn, and is a believable size beside the others.

## 3. Limbs
- **Say where the hand or foot goes; the elbow or knee is worked out.** Never longer than it is; foreshortening only shortens. If the hand can't reach, move the body or the prop.
- **An arm laid on a desk by somebody sat at it, facing us:** the elbow is on the desk too, beside him, and the forearm lies along the edge at its full length (Sam, 2 Jan: a forearm pointing at us "looks like a stump"). The tool does it, and the plan's fault list names one that shows under four fifths.
- A relaxed elbow never wings out sideways: that is for hands on hips and big gestures. A hand to the chin brings the elbow forward. A hand flung up past the shoulder goes out to the side on the way.
- **Bend, don't tilt:** a lean bends at waist and knees with the feet planted. Only somebody falling goes over like a plank.

## 4. Contact
- Soles on the floor, hips on the seat with thighs and a lap showing, hands on the thing. Nothing floats, sinks or slides. Everything on the ground has a flat contact shadow.
- **Weight:** resting is light; bracing leans the body into the push; supporting builds the body over the hands. A hand carrying weight doesn't slide, its wrist flat, its elbow bent as the body lowers.
- Desks, counters and trolleys at the user's real working height.
- **Seated:** the head never dips below its seated height on the way up or down. Standing up 1.1 s (feet back first, hips lift into the lean); sitting down 1.3 s (slows before the seat, settles); a plonk 0.55 s.

## 5. Hands and props
- Every hand is a plain circle; grips are implied. The one finger gesture is pointing, the same circle with one slim finger that runs straight on from the top edge of the hand in the arm's own line, and nothing else: no curled fingers, no thumb, no nail (Sam, 25 Dec: "I only want to see the pointing finger") (Sam, 25 Dec: "Our hands are circles but a point can produce one simple finger"; then of a fat finger on the middle of a bare ball: "too penis-like, not pointing straight, unnerving"; how cartoons do it: `references/hands/README.md`). `arms: R accuse` points straight at the camera, the one finger seen end on as a second, smaller circle that breaks the top edge of the hand (Sam: "Single finger as a circle pointing towards camera"; wholly inside the hand it is a ring on a ball), `arms: R point` at a thing beside or ahead; the kit draws the hand. (Sam, 25 Dec: "Y that will do for now".) Anything else: the whole arm or a prop.
- **Holding:** the upper arm hangs, the forearm comes forward. A thing shown to us across the palm (a phone screen, a badge) goes over the hand; a thing gripped with the fingers on our side (a glass, a handle, a fan of cards) has the hand over it. Never behind the head or back. One prop a hand, and the prop turns to suit the arm, never the wrist.
- A hat or helmet is fitted to the head as drawn. Badges and bands are part of the garment, under the arms.

## 6. Movement in numbers (12 drawings a second)
- **Walking:** contact, down, passing, up. A stroll 1.5 steps a second, a natural walk 2, brisk 3, a run 4, a sprint 6. Feet never slide. In a run both feet leave the ground, elbows at right angles, the opposite arm forward with each leg; running at us, knees low and fists in front of the chest.
- **Before, main, hold, settle:** a small opposite move first (about a sixth of a second), the move 0.3 s, held long enough to read, a small overshoot back. One part leads, the rest a drawing or two later. No two people, or two arms, in step.
- **A walk has a character:** an angry one puts the foot down fast; a sneak leans back as the foot reaches and forward as it takes the weight. **So does standing:** arms folded is closed, hands in pockets casual, hands behind the back formal, slumped weary, chest out with hands on hips sure of himself.
- **Turning:** swap view by view, a half turn in 4 to 6 drawings: eyes, head, body, small steps round.
- **A blow:** wind up, one or two drawings to land, a held impact, the follow-through. One clear blow beats flailing. The body goes the way it was pushed, on the drawing after the hit, sized to the blow.
- **A fall** comes in stages (knees, hips, shoulder, head) and never slows until it lands. A body on the floor is 1.8 m long: plan the space first.
- **Gestures** land on the stressed word. Politicians: the open palm, the chop, the point, the hand on the heart, the shrug.
- **Mouths** are flat cut-outs picked by how the word sounds, a drawing early, held, shut in the pauses; the jaw never moves. A letter being typed or thought is heard, not spoken: the mouth stays still.
- **What hangs** (a tie, hair, a lanyard) follows a beat behind, swings past and settles.
- **A car:** near leg first, the head ducks, a hand on the frame; driving, small steering moves and the body swaying with the turns. The wheel stands nearly upright, facing the driver.
- **Riding** (`source/mounts.py`, side on only, an old plain drawing): sits at the walk and canter, rises at the trot, up off the saddle at the gallop.
