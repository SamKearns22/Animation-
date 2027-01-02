# This Again… part E: the Dubai street and everybody in it (shot 6, 12 s)

Done 2 Jan 2027. Code: `source/places_dubai.py` (street, ramp, debris, the whole picture) and `source/blocks_dubai.py` (people, clothes, blows). Pictures and clip: `notes/this-again-pics/dubai-*`.

## For the film
- **The whole shot is one call:** `places_dubai.paint(img, t)`, t = seconds of the shot, 0 to 12; or in the places file the word `dubai: ... start SECONDS` (block `# place: dubai`), or `places_dubai.START[0] = 35.5`. About 2 s a drawing at 1080 wide, 8 s at 2160, after about 10 s once for the fight (his fall is kept in `source/blocks_dubai_fall.json`).
- **Every event's second is in `places_dubai.T`:** crush 4.5, the policemen come into the picture at 7.4 and 8.0, punch 8.25, body blow 9.0, kick 9.75 (he falls, down by about 10.5), kicks on the ground 10.875 and 11.625. All on beats of .375 s from the shot's first drawing. Move them by a beat or two and the people follow; keep .75 between punch, body and kick. When each runner reaches the ramp: `blocks_dubai.RUN`.
- **What is seen:** 0 to 4.5, 19 people run in from the left and go down the ramp behind its wall, two more after the crash; the expat is there from the start, filming the sky. 3.6 to 4.5, a man in an ochre shirt runs the other way round the front of the ramp, alone, seen whole. 4.5, the tail of a missile lands on him: from that drawing he is not drawn at all; dust to about 6.5. 4.5 to 8.2, the expat ducks, comes up, films it, mouth open. From 7.4, two policemen run in from the right, past the piece, neither looks at it: one hits him in the face and the belly, the other runs behind him and kicks him down; the phone flies and skids to a stop, cracked.
- **Staging chosen:** the crushed man comes from the right because from the left he was hidden behind the expat until the last moment. He is hit beside the ramp, not behind the expat, so the phone stands clear of the dark metal.
- **Sign:** SHELTER over ملجأ, joined, read from the right; checked letter by letter at large size.
- **Uniform:** Dubai police photos (sand shirt and trousers, dark green beret, red cord, dark red shoes); the badge is a plain gold disc, the patch plain green.
- **What it cannot do:** the hats, headcloths and beret are drawn from the side only. The camera is still; no close-up of the expat's face.
- Tested through a film plan (`view: dubai`, `people: nobody`), stills at 36.5 and 43.85: right.
- No sound in it (Sam, 2 Jan: piano alone).
