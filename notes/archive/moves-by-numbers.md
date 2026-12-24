# Moves by numbers: the robber's method, written up for the rulebook (8 Dec; Sam: "extrapolated into a standard process, into a tool that any film can use": BUILT, rule 102)

Sam, 8 Dec (Coplifting animatic 2 chat): "The robber result after switching to pure mathematics as a way of animating
has been extremely successful ... this method of animating movement needs to become a principle way of working,
especially for complex shots. How can I trust you to implement this successfully?" Then (this chat): "I am trying to
codify this way of working into our rulebook for animating complex motion however I am struggling to do so."

Read: Sam's logs for the robber chats 14-16, the arms chat and the movement-testing chat; notes/archive/coplifting.md
"Where things stand"; coplifting_grab.py (sweep, judge, plan_spots, level_pole), stepup.py, world.py.

## What made it work (seven things)
1. **The room is the truth.** The shop, the fridge, every product and every body part are solid shapes in metres,
   read from the drawing's own numbers (world.py), not a separate list kept by hand.
2. **The move is chosen by search, before drawing.** Every product was tried from 8 standing spots, each try judged by
   every test (in reach, nothing passes through anything, face towards it, the take can be seen): 31 of 70 passed,
   against 5 from his old single spot (coplifting_grab.sweep/judge). The spots and the order came from what passed
   (plan_spots). Nothing was drawn and then fixed.
3. **The body is solved, not posed.** The elbow is worked out from where the hand must go (level_pole); each foot is a
   fixed point on the floor and the body is fitted to it, so feet never slide (stepup.place, stepup.slides); the
   reach path (lift near the body, then in level) is a rule, not a hand-set curve.
4. **Limits come from measuring.** The door's opening (88 degrees) was worked out from where his swinging arm went;
   the head's tip is capped in the drawing kit and the eyes do the rest of the looking.
5. **A fault's cause is found, then fixed in the shared kit** (the far arm behind the head; the employee's arms),
   never by nudging one picture.
6. **One hard thing per fresh chat**, with the cause and the fix plan written in the handover first.
7. **A short clip of just those seconds**, looked at before sending.

## What went wrong (so the rule covers it)
- The numbers cover touching, reach and passing-through, not how a body LOOKS: the head sank into the chest at the
  low shelves and no test could see it. Chat 15 looked at the arms only. Lesson: after a move changes, look at every
  body part; anything the eye catches gets a measure (here: "the neck shows", still to build).
- Cost: grabs judged every 48th of a second (Sam: "seems crazy"), 50 minutes changing products, a 70-minute redraw
  that ignored saved frames. The search should be coarse first, fine only where a try is close to failing.
- Kit tests mid-film (Sam: "Do that at the end of the film").

## Why it is hard to write as a rule
Most of the method lives in the robber's own film code (search, judge, elbow, sidestep). The shared kit has only the
solid room (the checker) and the planted feet. A rule now would say "do what the robber chat did" with no tool to do
it: the "fix went into a picture, not a tool" trap (Right first time 2 and 6). So the rule needs a shared tool.

## Draft rule 102 (on Sam's Y)
| 102 | **Moves by numbers** (Sam, 8 Dec, Coplifting robber: "this method of animating movement needs to become a principle way of working, especially for complex shots"). Every new or complex move (reaching, taking, carrying, stepping, opening, touching things or people, moving through a set) is worked out in numbers in the film's solid room before any drawing: the place and props as solid shapes in metres; every target tried from every sensible standing spot, keeping only what passes reach, nothing-through, the face towards it and seen on camera; the arms and legs solved from where hands and feet must be, feet pinned to the floor; body limits held in the drawing kit. The drawing comes only from what passed. After any change to a move, every body part is looked at, and anything the eye catches gets a measure. | the move planner (to build, below); the plan check warns on a NEW move row with no numbers plan; `world.py` in every clip stamp |

## The tool job it needs (on Sam's Y; about 2% of a week, its own chat, Opus)
Move the robber's pieces into the shared kit as one move planner any film calls with: the person, the things to
reach, the spots they may stand on. It tries them (coarse first), keeps what passes, picks spots and order, plans the
steps with planted feet, solves the arms, and prints each try's verdict. Its own kit test: the robber's grabs come out
the same. The plan check gets one line: a NEW move with no planner run is named before building.

## Built (8 Dec, this chat)
- `source/moveplan.py`: the order of work (its MAP, steps 1-8) and the robber's planner with nothing of the robber in
  it: sweep, judge_with, seen_share, assign, timeline, arm_to (level_pole), scan (12ths, 48ths only round a fault),
  record / plan_faults; `demo` on a made-up shelf. coplifting_grab.py is NOT changed (its frames stay saved).
- `world.py` LAYER: where two people cross on screen, the nearer must be drawn in front (clean over all of Coplifting
  2-58 s at 1 a second; catches officer 1 put behind officer 2 in the room but drawn in front).
- The plan check: preflight.gate_warnings names a NEW move row with no recorded plan (films begun from 9 Dec).
- methods.py row 'moves' (a new film's "Methods for this film" lists it); rulebook row 102, rule history, catalogue,
  job packs (Plan, Build, Notes round).
- Kittests: moves_by_numbers_plans_like_the_robber, layer_check_sees_who_is_in_front, moveplan_scan_and_plan_check.
## Not yet (said to Sam)
- One body's own parts crossing (an arm over its own face): the people kit paints a person as one layer; LAYER needs
  each part's paint from views_d to see it.
- How a body looks (the neck showing): the Coplifting head job's "neck shows" measure.
- Props held or carried against other people (LAYER is people with people today); falling, piling, cloth.
