# This Again… part E: the Dubai street and everybody in it (shot 6, 9 s)

Done 2 Jan 2027. Code: `source/places_dubai.py` (street, ramp, debris, the whole picture) and `source/blocks_dubai.py` (people, clothes, blows). Pictures and clip: `notes/this-again-pics/dubai-*`.

## For the film
- **The whole shot is one call:** `places_dubai.paint(img, t)`, t = seconds of the shot, 0 to 9; or in the places file the word `dubai: ... start SECONDS` (block `# place: dubai`), or `places_dubai.START[0]`. About 2 s a drawing at 1080 wide, 8 s at 2160, after about 10 s once for the fight (his fall is kept in `source/blocks_dubai_fall.json`).
- **Every event's second is in `places_dubai.T`:** crush 1.5, punch 5.25, body blow 6.0, kick in the back 6.75 (he is down by 7.3), boots at 7.875, 8.25 and 8.625. All on beats of .375 s from the shot's first drawing. When each runner reaches the ramp: `blocks_dubai.RUN`.
- **What is seen:** the picture opens full of people running in and down the ramp. .9, the man with the phone sees it coming: two steps back, his far arm thrown up, real shock. 1.5, the tail of a missile lands on a man who ran round from the right: from that drawing he is not drawn at all; dust to about 3.5. He films it, still shocked; 4.2 to 4.6 he has noticed the police and lowers the phone. Face, belly, the kick in the back, down; then straight into the boots.
- **Round two, 2 Jan (Sam's note on the animatic), what the jumps were:** the second policeman was put .95 m further on in one drawing to reach the fallen man, .55 m when he turned round, and .5 m back after his kick; his size snapped at the first punch (his distance was switched, not moved); runs were speeded up by picking drawings out, so strides were long and short by turns; each blow arrived in one drawing. Now: every place is walked to with real steps, distance only changes smoothly, runs are paced by `Move.slower`, a blow has a wind-up, three drawings in and a follow-through. Measured: nobody's hips move more than .38 m in a drawing, and that is a run.
- **His face** is turned in towards us all the way (`loll` with `head_in`, three-quarter; straight once his head is on its side). Black eye: a flat patch on the skin under the eye's own lines, `BLACK_EYE`, from the drawing after the punch.
- **Lost:** the sunglasses on his head (they cannot be drawn on a turned-in face); one kick's hop back.
- **Boots:** both police stand .15 m nearer to us than he does once he is down, and kick with the leg on our side: leg and boot lie over him and the toe stops at his belly or ribs, read off his own drawing.
- **Staging chosen:** the crushed man comes from the right because from the left he was hidden behind the expat until the last moment. He is hit beside the ramp, not behind the expat, so the phone stands clear of the dark metal.
- **Sign:** SHELTER over ملجأ, joined, read from the right; checked letter by letter at large size.
- **Uniform:** Dubai police photos (sand shirt and trousers, dark green beret, red cord, dark red shoes); the badge is a plain gold disc, the patch plain green.
- **What it cannot do:** the hats, headcloths and beret are drawn from the side only. The camera is still; no close-up of the expat's face.
- Tested through a film plan (`view: dubai`, `people: nobody`), stills at 36.5 and 43.85: right.
- No sound in it (Sam, 2 Jan: piano alone).
