# Weak acting: the drawing did not carry the acting list (Sam, 29 Nov, The Patriot 5, animatic 6)

Sam's words: "Shot 3: No visible acting from P. A lot of his character is conveyed with eye and head movements."
"Shot 5: weak acting on DT." "Shot 6: not clear what P is conveying with his acting." "Shot 8 (the boat line):
Weak acting on P. Look at the 'Jesus Christ lads' scene from Patriots 3 and see his comic exaggerated hand and eye
movements." "Overall, the acting notes you provided earlier in the build have not been convincingly implemented in
many scenes ... only get it right when I ask you to take a look at those same notes a second time."
Then: "the acting in the patriots 3 scene is a good example of the character but it is done in a more rudimentary
way than what we are capable of now" (its numbers are the least that reads as lively, never the aim).

Saved tracks (source/actcheck.py track(): each part's place per sixth of a second, the face's drawing):
| file | what | travel (head-heights/s) | beats/s | face changes/s | head |
|---|---|---|---|---|---|
| good-patriots3-s7.pkl | the Patriot, "Jesus Christ, lads" (Patriots 3) | 3.66 | 0.89 | 0.67 | 0.02 |
| weak-patriots5-a6-shot3.pkl | the Patriot, "Yeah, boss, it's us" (animatic 6) | 0.18 | 0.00 | 0.00 | 0.12 |
| weak-patriots5-a6-shot5.pkl | Danny, "That's amazing, boys" (animatic 6) | 0.14 | 0.00 | 0.77 | 0.01 |
Measured live (not saved): animatic 6 shot 6, the Patriot: travel 0.26, beats 0.22, face 0.00.

The check: actcheck.py FILM (each ACT_ROWS row against FLOOR); kittest acting_carries_list.

## Chat 25 (29 Nov): what the check can and cannot see
- Fixed: an arm cut by the frame's edge (shot 3's close-up) was measured at the edge, so his fists never moved for
  the check (actcheck.hand_end; kittest acting_hand_in_closeup).
- Cannot see yet: face changes. The good example's face events (0.15-0.20) are his HANDS passing over a bare face,
  not expressions; a real 45-degree head turn on Danny scores 0.035, the Patriot's eyes behind the mask 0.01-0.04,
  under the 0.06 floor. Making faces pass it means the saucer-eyed faces Sam rejected (note 36). Needed first: a
  face measure read from the face settings the code draws (eyes, brows, mouth, head turn), tested on Sam's notes.
- Sam's note 41 (shot 10, chat 24's clip): chasing the hand-travel floor with a pose every 0.2 s looked
  "spasmodic ... very AI generated". The floor is a least for a talking person, never a reason to twitch; in a
  window the size of a head, travel is capped by what the frame shows (shot 6 reached 1.07 with every gesture
  visible).

## Chat 27 (29 Nov): the face measure reads the drawing's settings (Sam: "I'll trust you with this face check")
- views_d.face_settings records each face as drawn (eyes wide, lid, look, brows, frown, smile, mouth, blink; the
  head's turn, nod, roll, tip); cover keeps it on the head's record; actcheck.face_step scores a change when the
  settings move FACE_UNIT between samples a third of a second apart (a 30-degree turn, a 0.02 brow lift, a 0.25 eye
  opening: each one change on its own, smaller moves add up). Speech mouth shapes never count.
- Too strong: eyes wider than 0.5 where Sam did not ask (FACE_ASKED: note 25's pop), and wide eyes followed by a
  half-shut lid within 1.5 s (note 44's "drunkenly"). Saved faces Sam judged: face-settings-examples.json
  (kittest face_measure_reads_settings: notes 36 and 44 caught, their fixes pass, note 24's look about counts).
- Found by it without rendering: shot 10's 'Oh' (patriots5_cast P10) opens to wide 1.0 then 0.8: saucer eyes by
  Sam's notes 36 and 44. Not changed: asked Sam (chat 27).
- Not yet known: whether the face floors (talk 0.5/s, react 0.25/s, set for the pixel measure) suit the new units;
  the whole-film actcheck (about 25 min) tells, on Sam's yes.
