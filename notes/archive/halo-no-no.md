# Notes for Halo No-No (one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover: overwrite it at every stage switch; move the old one to notes/archive/halo-no-no-handovers.md)
- **Rules that bite at this stage:** 41 (every arm ends in a visible hand: Musk's gloves on the yoke), 43 (eyelines:
  Musk at the lens except the glance on "We sure will", now 31.95-32.95 s; Cortana at Musk), 46 (when Sam names
  frames, look at exactly those first), 44 (usage: Sam is at 100% of the week with about £4.93 of credit, 30 Oct: keep
  every step lean).
- **Done (30 Oct, notes, Opus):** all of Sam's notes on the stills and clips.
  - Shot 1's armada: level arrowheads (a V of 5, a V of 3 high, a V of 3 low, each pair a step behind and out to the
    sides, seen a little from above), arriving at their own times, plus 4 lone spinners spread out. Every car is drawn
    before its time too (nearer us, off the right edge), so none pops on (checked by a script for all 15).
  - Every Roadster on its four jets as in Roadster (0.55 length in shot 1 and the rear window, so the shapes read).
  - "Halo Ringworld" fades in at 0.5 s, "Russia - Ukraine War" at 1.0 s, both out together at 4 s.
  - A small green radio light above the speaker grille between the seats, lit from the radio voice's first word to his
    last.
  - The rear window: a V of five following us, noses to us, on their jets, each holding then drifting a little (Sam's
    choice to me: cars always there or an opaque window; I chose the cars, cheap to draw). The approved passer-by still
    crosses in front of them.
  - The wait after the caption is cut: the armada at 4.5 s, the theme from 0:23.5; then Sam (30 Oct): the track was exactly 4 s behind, so now from 0:27.5 (the cars arrive at 0:32 of the song, overriding the brief's 0:28).
  - All seven recordings filed in `source/audio/` (trimmed to the speech; cortana-1 is Le_Epic + Kawaii joined); the
    film retimed to them: 42.3 s, shots s1 0, s2 8.5, s3 16.4, s4 22.1, s5 31.5, s6 34.4. `voices.py --film
    halo_no_no`: takes match the script.
  - The white caption's second line now reads "Russia - Ukraine War" (Sam, 30 Oct; done and checked in the code, not yet
    re-rendered).
  - Music (Sam, 30 Oct): the track was exactly 4 s behind, so the theme now starts at 0:27.5 (`THEME_FROM`); the cars
    arrive at 0:32 of the song, overriding the brief's 0:28. Clip with sound: `source/data/halo-no-no/clip-music-4s.mp4`
    (0-14 s). Sam has not yet said whether it lines up.
  - Sent: sheet `review/halo-no-no-notes-30oct.jpg` (its armada frames are from before the V fix), clips
    `source/data/halo-no-no/clip-armada-v2.mp4` and `clip-armada-v3.mp4` (0-14 s: armada, radio light, rear window).
    Sam has not yet seen v3.
- **Sound approved (Sam, 31 Oct): "All sound approved"** (music timing, voices, radio). `clip-armada-v3.mp4` not
  commented on.
- **Pre-flight wired and run (31 Oct, Opus):** `python3 source/preflight.py halo_no_no OUT` (underscores). Added
  `scene(t)` + `project()` (Musk's body, head, both gloves on the yoke; Cortana in mid-air; plan metres), `audits()`
  (each body alone, eyelines; Cortana's eyeline logged at Musk), `LINE_SUBJECTS`, plan cameras per shot, `SHOT_MARKS`,
  the people `on=` their seats, roof glass as a non-solid thing, seats 1.1 m tall (under the 1.15 m roof), seats in
  `SET_EXCLUDE`. Fixed: music ducks 10 dB under space lines, 4 dB under cabin lines (voices were 3-5 dB over it);
  "Sir, finishing this fight." is one caption (was 0.5 s "Sir,"); Cortana's lower lids and resting mouth line 4
  (were too thin for the house weight). Clean: collisions, pop-ins, hands on the yoke, shot cast, eyelines,
  line work, captions, voice levels.
  **Named, not fixed (5):** shots s1 (8.5 s) and s4 (9.4 s) over 8 s, chosen (the armada's entry on the music; the
  discharge and Cortana's whole line unbroken). Voice-matching on lines 4 and 5: line 4's first phrase is a drawn-out
  1.6 s "Oh," that the counter reads as 6 syllables ("Musker Chief" is in the next phrase, which matches), so its
  mouth opening 3 times there follows the voice; line 5 is one phrase holding the whole line, the counter over-reads
  it (10 for 7). Sound approved by Sam, so left as is. Check sheet sent in the chat (not on GitHub).
- **Animatic 1 rendered and sent (31 Oct, Sam: "I can't tell if there are problems with the sound until I see the animatic": the earlier 'sound approved' was withdrawn).** `source/data/halo-no-no/animatic-1.mp4` (42.3 s, 2 MB, 1m47). Waiting for Sam's notes; no more renders until he replies.
- **Where it stood (30 Oct):** FINAL posted version = `animations/halo-no-no-vertical.mp4` (43.9 s, 5.5 MB; shot 6 cars drawn from behind and above, 45 degrees nose down, jets over the body when the belly faces us via `roadster.car`; subtitles "on Earth", "Le Epic Chungus" 0.5 s sooner, "please let me die" 0.5 s later; sign-off 1.25x via `finish.py --signoff-speed 1.25`; Hook Text `--y 330 --until 3.5`). Story post `animations/halo-no-no-story.png` (`source/halo_story.py`). Metrics: 214 views, 12.3 s avg watch (28%), 10% to the end, 14 likes, 6 shares; Account check: no restrictions (Sam, 30 Oct).
- **RETRY plan (Sam, 30 Oct, "go"):**
  (a) remove the "Russia - Ukraine War" caption line; "Halo Ringworld" in at 0 s, fades out by ~1.2 s;
  (b) start from the second the first Roadster enters (old 4.5 s; film ~37.8 s + 1.6 s sign-off = ~39.4 s), music on the same beat;
  (c) the radio line ("Musker Chief...") starts over the space shot within the first ~2 s, then cut to the cabin (Sam: yes);
  (d) tighten the dead gaps by 2-3 s (before Cortana's lines ~1.6 s, before "please let me die" ~1.8 s) (Sam: ok);
  (e) new cover: Musk glancing at Cortana (like the story still) (Sam: yes); post text without Russia/Ukraine/war (Sam did not answer; my pick);
  (f) then an animatic (Sam's yes first), then the final. Needs Opus, medium (sound timing). Source: `source/halo_no_no.py`.
- **RETRY built (30 Oct, Opus; Sam: no cover needed, he sets it):** `source/halo_no_no_retry.py`, an edit of the approved film (untouched): kept pieces old 4.5-8.5 | 11.4-16.4 | 16.4-21.9 | 22.45-31.5 | 31.5-34.2 | 35.3-42.3; voices 7.4 s ahead over the space shot (radio at 1.5 s, cut to the cabin at 4.0 s mid-line); theme from 0:32; "Halo Ringworld" alone, 0-1.2 s. 33.25 s + 1.6 s sign-off. Gaps cut only at shot changes (about 1.7 s; inside a shot would jump). Checks: the approved film's pre-flight (same 5 named) + `retry.py check` (clean: no line cut, subtitles, voices 6 dB over). Animatic `source/data/halo-no-no/retry-animatic.mp4` sent. NEXT: Sam's yes, then `python3 source/halo_no_no_retry.py final source/data/halo-no-no/clean-retry.mp4 --nostamp` and `finish.py ... animations/halo-no-no-retry-vertical.mp4 "Elon Finishes The Fight" --y 330 --until 3.5 --signoff-speed 1.25`.
- **RETRY FINAL (30 Oct, Sam: theme +40% then final):** `MUSIC_UP = 1.40`; space duck under lines 11 dB (was 10) so 'No.' stays 6 dB clear. `animations/halo-no-no-retry-vertical.mp4` (34.8 s, 4.9 MB; render 3 min). Sent. Post text: Halo, Master Chief, Elon Musk, Cortana, Tesla Roadster; no Russia/Ukraine/war. Sam sets the cover.
- **(Old next, done:)** Sam's yes on the check sheet, then the animatic: `python3 source/halo_no_no.py final OUT --small`
  (about 5 min), send it, wait.
- **Losses and my additions Sam should know about:** the lone lead car is now the point of the V of 5; 2.5 s of the
  theme's opening is cut; the radio light (green, on the grille), the rear-window V's bobbing and the shorter jets are
  my choices. Earlier: ref 01's orange galaxy core gone (Sam's note 5); the pixel crackle as small blue and white
  squares; Cortana's small mid-air bob; the white caption with a black edge; the theme dips 7 dB under the two lines in
  shot 6. The Hook Text is added by finish.py at the end.
- **Rule requests and proposals not yet in a guide:** none (searched 30 Oct).
- **Music (Sam, 29 Oct):** the theme never stops; louder in space (shots 1, 6), quieter in the car (2-5), easing over
  0.3 s at each cut; voices at least 6 dB above it.
- **Files to open:** `notes/archive/halo-no-no.md`, `guides/satire.md`, `guides/film-quality-rules.md`, `source/halo_no_no.py`
  (`python3 source/codemap.py`), `source/halo_sets.py`, `source/halo_cast.py`.

## Plan extras (film-quality-rules 24-26)
**Ambition estimate (rule 24, 44): about 12-15% of a week.**
- New builds: Musk's face (front only, through the visor); Master Chief armour seated, front on (on `views.person`);
  anime Cortana (new head style, hologram look, about 5 poses); the Roadster cockpit (one flat painting, two
  framings); the opening space painting (planet, ring, galaxy); the ring close-up painting; the digital-discharge
  effect.
- Reused: the Roadster car (every angle, the flips) from `source/roadster.py`, recoloured red.
- No 3D builds (rule 39): every place is one flat painting per camera. The car is the Roadster film's projected car.
- Risky moves (rule 8, a clip each before the animatic): the armada entering (formation, spinners); Cortana appearing
  in the discharge; Cortana's turn to show her behind; the armada skirting the ring.
- If over budget, trim first: the turn (keep her front on), then fewer cars.

**Shots (times are estimates until the recordings are in; music starts at 0:21 of the theme):**
| shot | camera | what happens | about |
|---|---|---|---|
| 1 | wide space, upright | orange planet, Halo ring in front of it, galaxy core; Hook Text "Elon Finishes The Fight" (upper middle, 0-3.5 s); white bold caption "Halo Ringworld / Russia - Ukraine War" (lower third, 0.5-4 s); armada enters at 7.0 s (0:28 of the theme), sweeping diagonally left towards the planet, lead car alone in front, some spinning | 0-11 s |
| 2 | windscreen, facing in (two seats) | Musk in the armour at the yoke, turning it back and forth; radio line; "Sir, finishing this fight." | 11-17 |
| 3 | hard cut to Musk close-up | "If we don't stop Zelensky..." | 17-22 |
| 4 | windscreen (hard cut back) | discharge flash and pixel crackle; Cortana appears above the passenger seat; her Chungus line | 22-29 |
| 5 | hard cut to Musk close-up | "We sure will, Breeder 04." | 29-31 |
| 6 | ring close-up (Showstopper Shot) | armada skirting the ring's superstructure; over it, from inside the car, Cortana: "Musk-San, please let me die." Musk: "No." (Sam: all from space) | 31-38 |
| - | sign-off | CranbriJoos, 2 s | 38-40 |

**Eyelines (rule 25, 43):** Musk looks ahead out of the windscreen (at the lens) throughout, except a glance to
Cortana's side on "We sure will". Cortana looks at Musk.
Radio: nobody on screen.

**Sound effects (rule 26):** none (Sam: no others needed). The radio line is filtered to sound like a radio. The
discharge crackle is picture only.

**Bleeped words (rule 27):** none.

## The world (rule 1)
Space shots: painted backdrops (no rooms). Cockpit: the Roadster's two seats, camera at the windscreen facing back.
Left-hand drive: Musk on the right of the frame, the passenger seat (Cortana) on the left. Sizes from
`source/sizes.py`; the armour makes Musk about 2.1 m standing, so he fills his seat and touches the roof line.

Composition sheet sent: 29 Oct, review/halo-no-no-composition.jpg

**Shot 6, Showstopper Shot list (rule 40; Sam to approve or trim):**
- The ring's hull: a huge dark band sweeping from lower left up to top right, filling half the frame; plated in panels
  with round ports and hundreds of tiny lights (ref 02), so its scale reads.
- The ring's inner face: a thin strip along the band's top edge showing seas, land and white cloud (ref 02).
- The far side of the ring arcing high across the sky, thin, getting fainter.
- The planet behind, lower left, in shadow; the blue galaxy band top right; stars.
- About 8 Roadsters skimming the hull in a loose stream, big and near at the bottom, shrinking into the distance:
  most fly level, two or three spin nose over tail like in Roadster, each at its own speed so the stream stretches.
- ~~Each car's flat shadow on the hull~~ (Sam, 29 Oct: no car shadows).
- The camera holds still (flat painting); the cars do all the moving.
- No sounds: the theme, loud (space shot), with the last two lines over it.

## The brief as a checklist (CLAUDE.md, 18 Oct): every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word) | done? |
|---|------|------|
| 1 | The Halo ring visible against an orange planet. | yes: shot 1, the ring over the planet's lower half |
| 2 | The Halo theme playing from .21 seconds into the track. | yes: `THEME_FROM = 21.0` |
| 3 | White bold text appears for a few seconds: "Halo Ringworld" / "Russia - Ukraine War" | yes: white bold, lower third, 0.5-4 s |
| 4 | From .28 in the theme track, a fleet of Tesla Roadsters enter the scene, streaking in Armada formation towards the Halo. | yes: `T_ARMADA = 7.0` (0:28) |
| 5 | Some are spinning in space, just like in Roadster. Others fly straight, including the one flying in front of the armada on its own. | yes: 4 of 15 spin nose over tail; the lead car flies alone in front |
| 6 | Spaceship armada sweeping diagonal left towards planet with Halo Ringworld visible in the distance (ref 01). | yes: streaming in from the right towards the planet and ring |
| 7 | Cut to Tesla Roadster interior, camera at windscreen position and facing in. | yes: shots 2 and 4 |
| 8 | At the driving wheel is Elon Musk in Master Chief's armour. It is clearly Elon Musk through the armour's view screen. | yes: face through the gold visor |
| 9 | He's turning the steering back and forth. | yes: `yoke_turn` (held, then turned the other way) |
| 10 | Voice over the radio: "Musker Chief, you mind telling me what you're doing in that Roadster?" (sounds like it's coming through the radio) | yes: subtitles now; `radio()` filter ready for the recording |
| 11 | Musk (serious): "Sir, finishing this fight." | yes, line 2 |
| 12 | Zoom in on Musk. (Sam, 29 Oct: a hard cut to the close-up) | yes: hard cut to shot 3 |
| 13 | Musk: "If we don't stop Zelensky from using the Halo, all life on Earth (Sam, 31 Oct: subtitle changed from "in the galaxy"; the recording is unchanged) could be wiped out." | yes, line 3 |
| 14 | Back to windscreen shot. | yes: shot 4 |
| 15 | Showcase shot: Anime Girl Cortana appears, holographic and smaller, above the opposite seat, standing mid-air, after a sudden bright light of digital discharge and pixelated crackling. | yes: one-frame flash, pixel crackle, she forms in bands over the seat |
| 16 | All of her movements are overemphasised and enthusiastic, occasionally shoving forward her breasts or showing her curvaceous butt. | yes: appear, point, kawaii, thrust (side on), turn (her behind) |
| 17 | Anime Cortana: "Oh, Musker Chief, we're going to make him look like such Le Epic Chungus!! Kawaiii!!" | yes, line 4 |
| 18 | Zoom back into Musk. (hard cut) | yes: hard cut to shot 5 |
| 19 | Musk: "We sure will, Breeder 04." | yes, line 5 (with a glance at her) |
| 20 | The Roadster Armada approaching the Halo Ringworld in the famous shot from the close-up reference (02), skirting alongside its superstructure. | yes: shot 6, 8 cars skimming the hull (ref 02 layout) |
| 21 | Anime Cortana: "Musk-San, please let me die." | yes, line 6 over shot 6 |
| 22 | Musk: "No." (Sam, 29 Oct: lines 21-22 all from space, over the ring shot) | yes, line 7 over shot 6 |
| 23 | The joke: Musk thinks he's saving the world by taking weapons away from Ukraine but he's actually being a massive dweeb. | yes: the script as written, played straight |
| 24 | No other sound effects are needed. | yes: none (radio filter only) |
| 25 | Everything 2D, except Anime Girl Cortana and the Roadster Armada. | yes: paintings 2D; Cortana and the armada 3D |
| 28 | Hook Text: "Elon Finishes The Fight" (Sam, 29 Oct). | yes: `HOOK` (finish.py adds it) |
| 26 | Usage is incredibly tight: be efficient, keep the action simple. | yes: about 12-15% of a week planned |
| 27 | The theme music should always be playing, quieter but still noticeable in the Roadster scenes and louder in the space scenes. | yes: `music_gain` (space loud, cabin -11 dB, 0.3 s eases, dips under the space lines) |
| 29 | Planning: the acting list, one row per line (rule 74) |  |
| 30 | Planning: the riskiest moves as 2-3 s clips, a "Rehearsal clips sent:" line (rule 8) |  |

## Benchmarks (rule 3): each place beside its reference, `review/halo-no-no-sets.jpg` (`python3 source/halo_sets.py sheet OUT`)
| place | item | ours |
|---|---|---|
| shot 1 (ref 01) | big orange-brown planet on the left, cut by the frame edge | yes, banded and blotched, one outline |
| | its night side top-left | yes, a dusk band then the night side |
| | thin dark ring tilted in front of its lower half | yes, the near half dark hull with tiny lights, the far half a pale strip |
| | the galaxy, back right | ref 02's blue stripe (Sam, note 5: one galaxy in both space shots), not ref 01's core |
| | violet and blue nebula | yes, flat lumps, no outline (light, not a thing) |
| | dense small stars | yes, round dots only (no four-point stars: off-style) |
| | room for the Hook Text (top) and the caption (lower third) | yes, dark sky at the top; the caption sits over the planet's lower part |
| | an open lane on the right for the armada | yes |
| | the grey warship (ref 01) | left out: the brief has only the Roadsters |
| shot 6 (ref 02) | the dark hull band sweeping from the top left down to the lower right | yes, a true circle projected (`RING_CAM`), so the sweep is right |
| | hull panels, round ports, hundreds of specks of light | yes |
| | the far side rising up the right as a thin strip of seas, land, cloud | yes, with grey rim walls |
| | the planet behind on the left | yes, lower left, its night side away from the light |
| | the blue galaxy band top right | yes, behind the far arc |
| | stars and nebula | yes |
| | no car shadows | yes (Sam, 29 Oct) |
| | room for the cars to skim the hull | yes: the space under the hull, the frame's lower half |
| cabin (refs 03-05) | white sport seats, headrest built in, shoulder wings, grey bolsters | yes |
| | the black ROADSTER plate with red letters on each headrest | yes (Musk's helmet hides his) |
| | black glass roof in a black frame | yes, two panels onto space |
| | black centre console, the screen between the seats | yes (the screen from behind, clear of Musk's arms) |
| | red trim light | yes: doors, rear bulkhead, under the dash's edge |
| | black yoke | yes (`halo_cast.yoke`) |
| | the rear window onto space, a Roadster drifting past | yes (Sam's yes, 29 Oct); the car is white like the armada (Sam: the Roadster film's white car) |
| | dark doors with handles; dash with tweeter grilles and defroster slots | yes |

## References as checklists (guides/satire.md): `references/halo-no-no/`
| reference | what it shows | ours matches? |
|---|------|------|
| 01 | opening layout: big orange-brown planet left, dark shadow side top-left; thin dark ring tilted in front of its lower half; bright galaxy core centre; a grey warship and small ships right, heading left | |
| 02 | ring close-up: the dark hull band sweeping from left to lower right then up, panelled with round ports and specks of light; inner surface a thin strip of oceans, land and cloud; planet behind left; blue galaxy band top right | |
| 03-06 | Roadster: red body, black glass roof, white sports seats with red ROADSTER on the headrests, black yoke steering, black centre console, a screen on the dash, red trim light | |
| 07-09 | Elon Musk: straight-on (08), three-quarter in a suit (07), smiling (09); receding hairline, swept hair, long face, heavy brows, small eyes, thin lips, soft jaw | |
| 10-12 | Master Chief (Campaign Evolved): olive green plates, gold visor, grey undersuit, chest plate with a ridge, big shoulder plates, side helmet lights | |
| 13-15 | Cortana (Campaign Evolved): blue, circuit lines, short bob | |
| 16 | Chief beside Cortana: her height and place beside him | |
| 20-21 | Musk talking: mouth shapes, teeth show little, lower lip full; short cropped hair in 20 | |
| 24-25 | Musk comic drawings (Sam, 29 Oct): 25 the clearest: hair swept up and back, parted on his right, deep temples, heavy straight brows close over hooded almond eyes, long nose with a round tip, defined upper lip, smirk | |
| 22-23 | Musk cartoons (Sam, 29 Oct: what to exaggerate): high forehead with deep M-shaped receding temples, hair swept up into a tuft, wide face with full apple cheeks and deep smile folds, small narrowed eyes with crow's feet, a long nose with a round bulb tip and flared nostrils, thin upper lip over a fuller lower one, round chin with a dimple, ears sticking out | |
| 17-19 | anime Cortana: big eyes, glossy bob with a long fringe lock, bodysuit with white panel lines (18), the look to copy | |

## Notes
| # | shot | time | note | status |
|---|------|------|------|--------|
| 1 | cast | - | Musk not quite identifiable: use the cartoon refs 22-25 | rebuilt from refs 08, 22-25: high forehead, deep receding temples, hair swept up, wider face, hooded eyes, long bulb nose, defined lips, goatee (new kind) |
| 2 | cast | - | a neck in his helmet, like Damon in Roadster | neck into the undersuit collar (new kind) |
| 3 | cast | - | one Cortana pose really thrusting her breasts towards him | new side-on pose 'thrust' on "Le Epic Chungus": back arched, chest pushed at him, fists behind her (new kind) |
| 4 | cast | - | his head fills the helmet: only a thin gap to the helmet wall | visor reshaped round his head, head enlarged (new kind) |
| 5 | sets | - | two different galaxies (refs 01 and 02): keep ref 02's blue stripe | one `galaxy_band` in both space shots; ref 01's orange core gone (new kind) |

Decisions made:
- Audio: `source/audio/halo-theme.mp3` (Sam, 29 Oct), 2:58 long; film starts at 0:21, armada enters at 0:28.
- Answers 29 Oct: Sam records all voices later; build and time from the script with subtitles first. Hard cuts to
  the close-ups (no zoom). The last two lines play over the ring shot (from space). The car is the Roadster film's
  white car (`source/roadster.py`), interior from refs 03-05. Flat cartoon style for space. Cortana: flat, see-through
  blue with scan lines and a slight glow (Sam's exception, like Poker Mon's beam); a grown woman in the bodysuit of
  ref 18, fan-service played as cringe, never explicit. Musk: face clearly through a see-through gold visor, no light
  streak (it might hide him), no exaggeration (likeness straight). About 15 cars in shot 1, 8 in shot 6. Shot 6 is
  a Showstopper Shot (rule 40 list before building). Hook Text: "Elon Finishes The Fight".
- Musk talking references: 20, 21 (Sam, 29 Oct).
- Composition sheet: Sam said proceed (29 Oct); the shot 6 list and my two additions stand.
- Cast (29 Oct): Musk's visor made taller than the real helmet's so his whole face shows and talks (my call, flagged);
  the helmet's inside kept dark grey (brown read as long hair). Cortana: the high-collared bodysuit of ref 18, about
  0.6 m tall; poses appear, point, kawaii (fists by her cheeks, chest out, a wink), turn (from behind, hip popped,
  looking back over her shoulder: rule 38 exception).
- Music never stops (Sam, 29 Oct): louder in the space shots (1, 6), quieter but noticeable in the cockpit (2-5, 7-8), easing
  down and up over about 0.3 s at each cut; the voices stay at least 6 dB above it (pre-flight checks).
- Cast sheet (Sam, 29 Oct): yes to the taller visor, the high-collared bodysuit (ref 18) and the Roadster drifting past
  the back window in the car shots; **no car shadows on the ring**. Cast approved; on to the sets.
- Sets built 29 Oct in `source/halo_sets.py` (sheet `review/halo-no-no-sets.jpg`). Shot 6 follows ref 02's layout (the
  hull from the top left down to the lower right, the far side rising up the right), not my list's "lower left up to
  top right": flagged to Sam. The cars will skim under the hull, near at the bottom left, shrinking towards the turn.
- Sets sheet (Sam, 29 Oct): one note (5, the galaxy), then "go": on to `source/halo_no_no.py`.
- Stills and clips sent 29 Oct (`review/halo-no-no-stills.jpg`, three clips).

## Exceptions
| check | who | why | looked at full size |
|---|---|---|---|
| ALLOWED_POPS | cortana | Part of the film Sam approved and posted on 30 Oct; this 19 Nov edit only removes a caption line, so the picture is otherwise unchanged. | no: unchanged from the posted film |
| THREE_QUARTER_OK | s4 | Same: in the approved, posted film; this edit does not touch shot 4. | no: unchanged from the posted film |
