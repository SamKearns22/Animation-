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
