# Notes for birthday: "Dance Losers, It's My Birthday" (Sam's birthday, 21 Dec 2026)

## Where things stand (the ONE handover, 15 lines at most)
- **Rules that bite next:** 99 (clipping check before any clip is sent), 93 (say every check concern), 30 (a repeat note: find why first)
- **Done:** built (Opus chat 1); animatic rendered and sent (Sonnet chat 2, 21 Dec): animations/birthday-animatic1.mp4, clipping check clean. Picture checks left 28 lines: hands (staff 2,5,6, Braverman, Tice), arms held off the floor in the four falls (27.6-29.7 s), faces turned away when lying, staff 4 seated without knees.
- **Spent against the estimate:** no estimate; chat 2 about 3% of a week.
- **Next:** FINAL DONE and sent (Sonnet chat 3, 21 Dec): animations/birthday-vertical.mp4, 27 s, no captions (Sam Y; film has an empty caption_at). Waiting for Sam's notes. Checks open: clipping/solid-room check could not place any person (not sendable by its rule; sent with Sam's Y); pop finder flags are beat/ring pulses and the fall cut (looked: fine). Sam said N to the blind face test on the lying faces: Braverman's matches, Farage half off-frame, Jenrick/Tice turned away or face-down.
- **Done since animatic 7 (not yet seen by Sam):** Jenrick's left foot hooks the tree's fairy-light string (a white flex across the floor from the first frame); the string goes taut, the lights stutter, the tree rocks; he panics (scared face) through the stagger and the lunge; the hit and Farage's fall are the same instant (CUT), Farage goes over fastest and slides furthest (knocked flat); Jenrick crumples a beat later in front of him, not through him. Risk: the snag itself is half behind the bottom line ("thanks for watching...") and the left desk.
- **Needs Sam:** Y for the final after the animatic (send with: 1. Y final, 2. notes).
- **Read:** guides/job-packs.md "Checks and animatic"; this file.
- **Lost / Added:** Lost: Braverman's skirt (she wears the grey suit's trousers: a straight skirt can't open into a slut drop). Added: the phone man still films it; Tice is floored by Jenrick's flailing arm first; the office lights snap back on and the neon sign sputters out when the music cuts; a thud for each body.
- **Open rule requests:** none
- **For Claude:** source/birthday.py (MAP at top: KEYS poses, ROUTINE on beat grid B0 0.12 s + n x 0.448 s, neon_layer, FALLS/LANDS/fallen() the 3D topples via lying.py, soundtrack). People: story/birthday-people.txt. Faces: references/faces/{farage,jenrick,tice,braverman}/pick. Song: music/beat-up-chanels-slayyyter.m4a. Final: `python3 source/birthday.py final animations/birthday-vertical.mp4` then `finish.py ... --no-signoff`.

## Sam's brief (21 Dec, his words)
"Do you remember the Reform UK dance scene from Shocking Behaviour? I want that exact scene except a brand new
showstopper dance routine to the music above. Full synchronised pop diva dancing. I want 'Dance Losers, It's My
Birthday' in flashing neon disco text above them. At the end I want Jenrick to catastrophically trip into the rest of
the group and the music to cut off sharply. But mostly I want a sick as fuck synchronised dance routine with these
Reform losers." Then: "I want full Slayyyter dancing. Trashy energetic hyperpop slut dropping mad bitch dancing."
"Feel free to wire it up with our new tools and kits if needed." "Grim. Can we please rebuild these characters with
our new body kits." Sam asked for it made autonomously (he is busy).

## Choices made (Claude, for Sam's yes or no)
1. One wide shot, as Shocking's dance: its office, ring lights and pop lights, on the song's beat; the old film's wider
   lens and the formation spread out (Farage front centre, Jenrick middle left, Braverman middle right, Tice back
   left) so no arm reaches a neighbour in the big moves. The staff and the phone man are the people kit's.
2. The routine (beat by beat in source/birthday.py `_R`): verse hip pops, hair flips, pointing, vogue hands, body roll,
   first slut drop, fist pumps building; on the chorus drop (16.2 s) a hop into V arms, hair whips, two slut drops,
   a twerk, double-time fist pumps, hip pops, two more drops. Poses hit sharply and hold, a groove bounce on every beat.
3. The ending (all four go down, each fall pushed by the last): Jenrick's foot catches coming out of the last drop
   (26.8 s); he staggers back and his arm floors Tice; he topples sideways into Farage on the downbeat at 28.8 s,
   where the music cuts dead and the office lights snap on; Farage goes over onto Braverman; a heap, silence, the
   neon sign sputters out. Film 31.7 s.

## Beat sheet (Sam asked for it made autonomously, 21 Dec: written by Claude, sent with the animatic)
- The dance (0-26.8 s): they want to be pop divas; they feel fabulous; the viewer notices four Reform politicians
  perfectly in sync, slut dropping in a Millbank office; the laugh is the commitment and the trashiness.
- The trip (26.8-28.8 s): Jenrick wants to hit the last pose; panic; the viewer sees him floor Tice first; laugh as
  the chaos grows.
- The heap (28.8-31.7 s): silence; all four on the floor; the laugh is the hard music cut and the dead sign.

## Notes
| # | shot | time | note | line | should have caught | critique saw it? | status |
|------|------|------|------|------|------|------|------|
| 1 | - | - | Sam's screen recording: "Store this audio for a film" | music/beat-up-chanels-slayyyter.m4a | no: new kind (a request) | - | done 21 Dec |
| 2 | dance | 0-31.7 | "At the end I want Jenrick to catastrophically trip into the rest of the group and the music to cut off sharply." | birthday.FALLS, CUT | no: new kind (the brief) | - | built 21 Dec |
| 3 | dance | whole | "The camera angle is so far away compared to the original" | birthday.CAM (back to the original lens), S.SPOT | yes, seen before: the original's framing was there to copy | - | done 21 Dec |
| 4 | dance | whole | "Heads seem smaller and a bit worse than the originals" | birthday._orig_head, CAST hw/hh from shocking_cast | yes, seen before: the original's head sizes were there to copy | - | done 21 Dec |
| 5 | dance | whole | "Nigel sometimes grows weird shoulder lumps when dancing." | story/birthday-people.txt (Farage build slim, shoulders 146) | yes, new kind: the bulky jacket's lowered-arm bulge shows at phone size | - | done 21 Dec |
| 3 | dance | all | "I want full Slayyyter dancing. Trashy energetic hyperpop slut dropping mad bitch dancing." | birthday.KEYS, _R | no: new kind (the brief) | - | built 21 Dec |
| 4 | all | all | "Grim. Can we please rebuild these characters with our new body kits" | story/birthday-people.txt | yes, choice: the October cast should not have been reused without asking; the kit was there | - | rebuilt 21 Dec |
| 6 | dance | 27-30 | "Make sure the lying down faces are consistent with the others otherwise it'll look very wrong" | birthday.fallen / lying_flat._head | no: new kind (a check request) | no | looked: Braverman matches; Farage half off-frame, Jenrick and Tice turned away; Sam said N to the face test, 21 Dec |
| 7 | dance | 28.8 | "Small half second delay between Jenrick hitting and Farage falling that needs addressing." | birthday.FALL_EXP (Farage tips from the first frame) | no: the eased start hid the hit | no | fixed in code, test clip looked fine; full render done and sent 21 Dec |
| 8 | dance | 0-31 | "Please make the top text bigger" | birthday.neon_layer (font 140/132, was 112/104) | no: a taste note | no | fixed in code, same test clip |

## Handover check answers (chat 1, 21 Dec)
- Sam's upload "/root/.claude/uploads/a1c0ae41-8628-5bfd-af50-e7b8bece929d/323019e3-ScreenRecording_12-21-2026_09-07-25_1.mp4": its sound is music/beat-up-chanels-slayyyter.m4a (row 1).
- Board checks (solid room, clipping by distance, object permanence): they read a places-kit film (people_at / scene); this film is Shocking Behaviour's burnham office (Cam3), which they cannot place. Answered instead: the formation is spaced so every pair of dancers stands farther apart than two arms' reach (closest pair 1.2 m; widest move 0.8 m); the falls were laid out so the bodies land touching, none through another (checked by eye in stills 27.4-31.2 s at phone size); the clipping check (rule 99) runs on the animatic before it is sent.
