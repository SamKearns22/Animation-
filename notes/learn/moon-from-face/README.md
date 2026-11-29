# Light from a face (Sam, 29 Nov, The Patriot 5 note 39)

Sam's words: "In the startlement scene. The light is coming directly from Patriot's face. So like that light needs to
be made more natural. He is not producing light, but the light needs to be coming from around him."

- bad-patriots5-shot1-face-glow.png: 2.6, 3.4, 4.0 s. A white pool centred on his eyes (old moon_on), spilling on the
  wall under the window at 2.6 s: the face reads as the lamp.
- good-patriots5-shot1-backlit.png: the same times, places_rooms.moon_behind: the moon behind him, the sky glowing
  round his outline, a cold rim on top, the face front only faintly lifted; nothing outside the opening.

The check: kittest light_from_behind_not_face (kittests_body.py): the light added round a backlit figure must be
stronger just outside his outline than inside his face, and nothing outside the window opening changes; the old pool
(kept in the test as the saved fault) fails it.
