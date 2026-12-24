# Tool audit: the ONE list (chat 2, 2 Dec 2026)

Every tool, kit piece, guide, note and picture folder, sorted into **use** (stays where it is) or **store** (moved to
the closed store, `store/`, never deleted), with what replaced it and why. Evidence: notes/archive/tool-audit-findings.md
(chat 1: the import map, recorded runs of the last 5 films and DWP'd, the finders on the DWP'd case); this chat: the
import map again with loads inside functions, by name (`import_module`, `__import__`), by file name (`x.py`) and the
films the kit tests use as test subjects; every guide section scanned for the files it names; the kit list row by row.
Sam's plain version: notes/archive/tool-audit-list-plain.md.

**The rule behind it (Sam, 2 Dec):** only the last 5 posted films must redraw, and only from their saved copies
(`freeze.py`, never live code). Last 5: Patriots 5, Huwbris, Open Wounds, Grand Theft Autism, Milburn (not Halo No-No:
posted 30 Oct). New films never touch old ideas or old code. Things are moved, never deleted.

**The store was deleted on 24 Dec 2026 (Sam's Y)**; how to look at a file from it: the top of guides/kit-catalogue.md. What it was: `store/` at the top of the project, mirroring where things came from (`store/source/`, `store/guides/`,
`store/notes/` ...); `store/REGISTER.md` lists every item: where it was, the date, what replaced it, why. Outside
`source/`, so the code finder, the who-uses index, the kit tests and the start-up never reach it. The guards that make
it closed (searches skip it, a file in it refuses to run, the start-up check) are a later chat.

## Counts
- Code files in `source/`: 378. Older films' own: 143 (A 55 store now; B 88 still loaded by current code).
  Last 5 films' own: 25 (stay: Sam's last-5 rule, though they redraw from saved copies). DWP'd: dwp_screen (in work).
- Shared files: 210; chat 1's recorded runs: 49 run in a film in work, 32 only in the last 5, 117 in none (C).
- Kit list rows: 13 of older films' rows go now with A (plus 8 of the catalogue's sheet entries); 65 shared rows: 60
  use, 5 store later (D).
- Guides: 14 live + 7 old plans + 6 Yuletide (E). Notes: 51 loose, 130 proposals, 254 lessons, 490 cost records (F).

## The finding that matters most
**New films still touch old films' code, through the starting template itself.** `satire_template.py` (every new
film starts from it) loads `mossad.py` (Mossad's brows, mouths and hair, patched into Burnham's body on import) and
`mossad_audio.py` (the sound mastering); `voices.py` and `signoff.py` load `burnham_film.py` (the sound loader);
Grand Theft Autism and Milburn take `ed.py`'s ink colour; Patriots 5's Patriot wears `patriots3_cast.py`'s clothes;
`people.py` builds from Blessed's cast and sets; `places.py` from Remakes' and Blessed's sets; `limbs.py` from Pee Pee
and Cry Minister. These are shared kit living under film names. Stage 2 lifts each piece into a kit file with a kit
name (same drawing, checked pixel for pixel), then the film file goes to the store. Until then those 88 stay.

### A. Store now (stage 1): older films' own code that nothing current loads (55 files)

Replaced by: each film's saved copy (`freeze.py` draws it from there); new films use the kit. `regress.py`: replaced by `freeze.py`.

| file | film | what it was |
|---|---|---|
| `animation_test_audio.py` | Yuletide animation test (not posted) | The animation test's soundtrack, cut from the trailer score (music/horror-trailer-score.m4... |
| `bayeux.py` | Bayeux Season Pass | The Bayeux Tapestry Season Pass: a video-game season pass trailer for a 950-year-old tapes... |
| `bayeux_stitch.py` | Bayeux Season Pass | The Bayeux Tapestry Season Pass: the tapestry, stitched in code. |
| `bayeux_story.py` | Bayeux Season Pass | NEW STORY CHAPTER: BAYEUX: ENDLESS CONQUEST. Three new scenes stitched in the tapestry's s... |
| `bayeux_story_post.py` | Bayeux Season Pass | MAP: story post for DLC (Bayeux Season Pass): the film's opening up to the end of the titl... |
| `bayeux_weapons.py` | Bayeux Season Pass | The Season Pass weapons, stitched into Sam's reference scenes. |
| `beaver_asteroid.py` | Dam | Beaver vs Asteroid: a 45 second coloured-pencil animation. |
| `channel_trailer.py` | channel trailer | MAP: channel trailer story post (Sam, 3 Nov): nine best bits, cut on the beat of the DLC r... |
| `concept_mother.py` | Yuletide (not posted) | Early concept still (superseded by shot.py and shots/): the mother at her kitchen island a... |
| `duel.py` | Bingo Bingo short (not posted) | duel: a 30-second wordless short with the Bingo Bingo pair (Zack and the advisor), made to... |
| `ed_variants.py` | Listening and Learning | Listening & Learning: subtle character redesigns inside the ORIGINAL look. |
| `elder_swindon.py` | Elder Swindon | Elder Scrolls: Swindon. A parody of the Elder Scrolls VI: Sentinel name-reveal teaser, bea... |
| `elder_swindon_comp.py` | Elder Swindon | elder_swindon_comp: the rough composition sheet for Elder Scrolls: Swindon (rule 11): the ... |
| `elder_swindon_extras.py` | Elder Swindon | elder_swindon_extras (kept from a duplicate build, 8 Nov; port the people and vehicles ont... |
| `elder_swindon_ground.py` | Elder Swindon | elder_swindon_ground: the near-real ground for Elder Scrolls: Swindon (rule 61 MAP below). |
| `flying_whales.py` | Flying Whales | Flying Whales: the film file (copied from source/satire_template.py, 1 Nov; no cast: no pe... |
| `halo_cast.py` | Halo No-No | Halo No-No's cast (notes/archive/halo-no-no.md): Elon Musk in Master Chief's armour (front on, sea... |
| `halo_no_no.py` | Halo No-No | Halo No-No (notes/archive/halo-no-no.md): Elon Musk, in Master Chief's armour, flies a Roadster ar... |
| `halo_no_no_retry.py` | Halo No-No | Halo No-No, the retry cut (Sam, 30 Oct: the first post stalled at 214 views, 10% to the en... |
| `halo_sets.py` | Halo No-No | Halo No-No's places (notes/archive/halo-no-no.md), each a flat painting per camera (film-quality r... |
| `halo_story.py` | Halo No-No | Story post still for Halo No-No: Musk and Cortana in the car, Musk looking over at her, tw... |
| `horror_preflight.py` | Yuletide horror trailer (not posted) | Pre-flight for the horror trailer: every frame of every shot checked BEFORE anything is re... |
| `horror_trailer_music.py` | Yuletide horror trailer (not posted) | Horror trailer score (about 60.9 seconds), built from our Deck the Halls piano. |
| `hutt.py` | Andrew Hutt | Andrew the Hutt: a silent satire short for TikTok (1080 x 1920, 12 fps, about 19 s). |
| `islamocommunism_model_body.py` | Islamocommunism | MAP  islamocommunism_model_body (was model_body_test; filed on the film side 26 Nov, freez... |
| `maul_cast.py` | Netan-Yahoo | Darth Maul, satire parody in the house style (Sam, 26 Oct), from Sam's six photos (referen... |
| `netan_yahoo.py` | Netan-Yahoo | NETAN-YAHOO! (TikTok satire; brief prompts/netan-yahoo.md, notes notes/netan-yahoo.md). An... |
| `netan_yahoo_comp.py` | Netan-Yahoo | Netan-Yahoo! rough composition sheet (rule 11): the plan from above and the key shots, on ... |
| `netan_yahoo_plan.py` | Netan-Yahoo | Netan-Yahoo! the world in metres (rule 1): one source for the composition sheet and the fi... |
| `netanyahu_cast.py` | Netan-Yahoo | Benjamin Netanyahu, satire caricature in the house style (Newsdesk, Sam 26 Oct), from Sam'... |
| `park.py` | The Park | The Park: a one-man, pigeon-gag short. Usage: python3 source/park.py OUT.mp4 [--scale 0.5]... |
| `patriots2.py` | The Patriots 2 | The Patriots 2: the protester writes the RNLI a letter, has a heart attack, and the NHS tr... |
| `patriots3_compose.py` | The Patriots 3 | Patriots 3: the rough composition sheet (film-quality rule 11): the key shots through the ... |
| `patriots3_cut.py` | The Patriots 3 | Cut Sam's one-take test recording (audio/patriots3-test-all.m4a) into the film's lines (pl... |
| `patriots4.py` | Patriots 4 | Patriots 4 (TikTok satire): the Celebrity Traitors winner's table. Romesh and Bash name th... |
| `patriots4_compose.py` | Patriots 4 | Patriots 4: the rough composition sheet (film-quality rule 11): the key shots through the ... |
| `patriots4_plan.py` | Patriots 4 | Patriots 4: the world drawn once, in metres (guides/film-quality-rules.md, rule 1). Every ... |
| `patriots4_room.py` | Patriots 4 | Patriots 4: the winner's room, painted once all the way round (film-quality rule 39: 2D, n... |
| `patriots4_wide.py` | Patriots 4 | Patriots 4: the wide view across the table from 1:30 (shots 9 'his view' and 13 'reaction'... |
| `professional.py` | A Professional (not posted) | A Professional: a TV series' spokesperson calmly insists that explorer Steve Backshall, st... |
| `protest_tiers_roughs.py` | Protest Tiers | Protest Tiers: pencil roughs of the four re-staged scenes (rule 11 composition sheet). |
| `rap_vertical.py` | Andrew (rap battles) | TikTok versions of the two Oxford rap battle films, following guides/tiktok-design.md. |
| `regress.py` | tool for old films | regress: prove a change to the shared code leaves the finished films exactly as they were. |
| `remakes_panels.py` | Remakes | Remakes critique panels: one clean sheet per character (no names, no references), for crit... |
| `roadster.py` | Roadster | Roadster: the Tesla Roadster 'flying car' demo that keeps flipping, out through the hangar... |
| `russiadent.py` | Russiadent Evil | Russiadent Evil: the Kremlin's spokesman calmly says all is well while a zombie outbreak t... |
| `salt.py` | The Salt | The Salt: a short comedy animation in pencil. |
| `strictly_crabs_film.py` | Strictly Crabs | Strictly Crabs Dancing: join the three parts into the whole film, then the TikTok version. |
| `strictly_crabs_titles.py` | Strictly Crabs | Strictly Crabs Dancing: swap 'Come' for 'Crabs' in the screen-recorded ident. |
| `strictly_judges.py` | Strictly Crabs | Strictly Crabs Dancing: the judges (Satire style), after the crab dance. Widescreen 1280 x... |
| `terfwarts_compose.py` | Terfwarts | Terfwarts: the rough composition sheet (film-quality rule 11): the key shots through the p... |
| `thepark.py` | The Park | The Park, rebuilt as a full Satire-style film (from satire_template.py). Sam's voice and b... |
| `traitors_story.py` | The Traitors | The Traitors, TikTok Story teaser (Sam, 17 Oct): Claudia says "Donald," under the cranberr... |
| `trial_lineup.py` | budget job trials (not posted) | trial_lineup: the five of Remakes' line-up shot (S10) as Glimpses, built for budget trial ... |
| `trial_link.py` | budget job trials (not posted) | trial_link: Young Link (the 2026 remake's design) rebuilt from scratch for the budget tria... |

### B. Older films' code still loaded by current code (89 files): store in stage 2, after its loader is cut or its piece is lifted into the kit

| file | film | loaded by current code | also loaded by these old files |
|---|---|---|---|
| `ad_vanced_notice.py` | Ad-Vanced Notice | ai_tells_lab |  |
| `ad_vanced_notice_cast.py` | Ad-Vanced Notice | ai_tells_lab, kittests_faces, lying_flat | ad_vanced_notice, ad_vanced_notice_comp, ad_vanced_notice_fx, ad_vanced_notice_s |
| `ad_vanced_notice_comp.py` | Ad-Vanced Notice | (only through the old files at right) | ad_vanced_notice, ad_vanced_notice_sets, ad_vanced_notice_street |
| `ad_vanced_notice_fx.py` | Ad-Vanced Notice | (only through the old files at right) | ad_vanced_notice |
| `ad_vanced_notice_sets.py` | Ad-Vanced Notice | (only through the old files at right) | ad_vanced_notice, ad_vanced_notice_fx, ad_vanced_notice_street |
| `ad_vanced_notice_street.py` | Ad-Vanced Notice | kittests_running | ad_vanced_notice |
| `blessed.py` | Blessed | acting, kittests_handovers, kittests_health, people, places | blessed_sets |
| `blessed_cast.py` | Blessed | kittests_handovers, people | blessed, blessed_jury, blessed_sets, blessed_walliams |
| `blessed_checks.py` | Blessed | (only through the old files at right) | blessed |
| `blessed_jury.py` | Blessed | people | blessed |
| `blessed_sets.py` | Blessed | places, places_outside, places_parts, places_rooms, places_tables | blessed, blessed_checks |
| `blessed_walliams.py` | Blessed | people | blessed |
| `burnham.py` | King in the North (Burnham) | kittests | ad_vanced_notice, ad_vanced_notice_street, blessed, blessed_checks, blessed_jury |
| `burnham_b.py` | King in the North (Burnham) | (named by current code: a test subject or a switch) |  |
| `burnham_c.py` | King in the North (Burnham) | (named by current code: a test subject or a switch) |  |
| `burnham_film.py` | King in the North (Burnham) | milburn, milburn_voice, patriots5, signoff, voices | blessed, cryminister, flying_whales_sound, midterminal, mossad, mossad_audio, pe |
| `cryminister.py` | Cry Minister | limbs |  |
| `daughter.py` | Yuletide test | checks | shot |
| `deck_the_halls.py` | Deck the Halls (Yuletide music) | (only through the old files at right) | flying_whales_sound |
| `ed.py` | Listening and Learning | gta_cars, gta_rehearse, milburn_forest, milburn_props, milburn_sets | ad_vanced_notice_cast, ad_vanced_notice_comp, ad_vanced_notice_sets, ad_vanced_n |
| `flying_whales_fx.py` | Flying Whales | gta_rehearse | ad_vanced_notice_fx, flying_whales_wreck |
| `flying_whales_opener.py` | Flying Whales | (only through the old files at right) | flying_whales_sound, flying_whales_under |
| `flying_whales_paths.py` | Flying Whales | (only through the old files at right) | flying_whales_sound, flying_whales_wreck |
| `flying_whales_rig.py` | Flying Whales | (only through the old files at right) | flying_whales_paths, flying_whales_wreck |
| `flying_whales_sea.py` | Flying Whales | gta_opener | ad_vanced_notice_sets, flying_whales_fx, flying_whales_opener, flying_whales_pat |
| `flying_whales_sound.py` | Flying Whales | (only through the old files at right) | protest_tiers |
| `flying_whales_under.py` | Flying Whales | (only through the old files at right) | flying_whales_opener |
| `flying_whales_wreck.py` | Flying Whales | (only through the old files at right) | flying_whales_sound |
| `islamocommunism.py` | Islamocommunism | ai_tells_lab |  |
| `islamocommunism_cast.py` | Islamocommunism | (only through the old files at right) | islamocommunism, islamocommunism_set |
| `islamocommunism_office.py` | Islamocommunism | (only through the old files at right) | islamocommunism |
| `islamocommunism_set.py` | Islamocommunism | (only through the old files at right) | islamocommunism, islamocommunism_office, protest_tiers, protest_tiers_sets |
| `kitchen.py` | Yuletide test | checks | shot |
| `midterminal.py` | MidTerminal | (named by current code: a test subject or a switch) |  |
| `midterminal_cast.py` | MidTerminal | (only through the old files at right) | ad_vanced_notice_cast, ad_vanced_notice_comp, blessed_cast, islamocommunism_cast |
| `midterminal_moves.py` | MidTerminal | (only through the old files at right) | islamocommunism, midterminal |
| `midterminal_set.py` | MidTerminal | (only through the old files at right) | islamocommunism, islamocommunism_office, islamocommunism_set, midterminal, midte |
| `mossad.py` | Mossad | satire_template | ad_vanced_notice, blessed, cryminister, islamocommunism, midterminal, patriots3, |
| `mossad_audio.py` | Mossad | kittests_houseline, kittests_late_nov, milburn, milburn_voice, patriots5, satire_template, signoff, voices | ad_vanced_notice, blessed, cryminister, flying_whales_sound, islamocommunism, mi |
| `mother.py` | Yuletide test | checks | daughter, shot |
| `newsdesk_cast.py` | Netan-Yahoo | (only through the old files at right) | newsdesk_set |
| `newsdesk_props.py` | Netan-Yahoo | (only through the old files at right) | newsdesk_cast, newsdesk_set |
| `newsdesk_set.py` | Netan-Yahoo | (only through the old files at right) | blessed_checks, blessed_sets |
| `patriots3.py` | The Patriots 3 | kittests_drawing |  |
| `patriots3_act.py` | The Patriots 3 | kittests_drawing | patriots3, patriots3_fx |
| `patriots3_bunker.py` | The Patriots 3 | kittests_drawing | patriots3_act, patriots3_room |
| `patriots3_cast.py` | The Patriots 3 | kittests_drawing, kittests_running, patriots5_cast | patriots3, patriots3_act, patriots3_bunker, patriots4_cast, remakes_cast |
| `patriots3_coast.py` | The Patriots 3 | (only through the old files at right) | patriots3 |
| `patriots3_fx.py` | The Patriots 3 | (only through the old files at right) | patriots3 |
| `patriots3_plan.py` | The Patriots 3 | (only through the old files at right) | patriots3, patriots3_act, patriots3_coast, patriots3_fx, patriots3_room |
| `patriots3_room.py` | The Patriots 3 | (only through the old files at right) | patriots3 |
| `patriots4_cast.py` | Patriots 4 | kittests_handovers | midterminal_cast |
| `peepee.py` | Pee Pee | limbs | ad_vanced_notice, cryminister, islamocommunism, midterminal, mossad, patriots3,  |
| `poker_mon.py` | Poker Mon | (named by current code: a test subject or a switch) |  |
| `poker_mon_cast.py` | Poker Mon | lying_c | poker_mon, poker_mon_room, power_crime_cast, power_crime_set |
| `poker_mon_room.py` | Poker Mon | (only through the old files at right) | poker_mon, power_crime, power_crime_set |
| `polanski.py` | Bingo Bingo | mounts, reel |  |
| `power_crime.py` | Power Crime | kittests_houseline |  |
| `power_crime_cast.py` | Power Crime | (only through the old files at right) | ad_vanced_notice_street, power_crime |
| `power_crime_set.py` | Power Crime | (only through the old files at right) | power_crime |
| `prepper.py` | Prepper Minister | (named by current code: a test subject or a switch) |  |
| `prepper_cast.py` | Prepper Minister | gta_rehearse | patriots3_cast, prepper |
| `prepper_fx.py` | Prepper Minister | catalogue, milburn_forest | patriots3_fx, prepper |
| `prepper_plan.py` | Prepper Minister | (only through the old files at right) | prepper, prepper_set |
| `prepper_robot.py` | Prepper Minister | (only through the old files at right) | prepper |
| `prepper_set.py` | Prepper Minister | (only through the old files at right) | prepper, prepper_fx |
| `press_secretary.py` | Press Secretary | subtitles | blessed |
| `protest_tiers.py` | Protest Tiers | (named by current code: a test subject or a switch) |  |
| `protest_tiers_cast.py` | Protest Tiers | kittests_handovers | protest_tiers |
| `protest_tiers_sets.py` | Protest Tiers | (only through the old files at right) | protest_tiers |
| `rap.py` | Andrew (rap battles) | (only through the old files at right) | sam |
| `remakes.py` | Remakes | kittests_drawing, kittests_faces |  |
| `remakes_cast.py` | Remakes | (only through the old files at right) | remakes, remakes_sets |
| `remakes_creatures.py` | Remakes | kittests_faces | remakes, remakes_cast, remakes_sets |
| `remakes_sets.py` | Remakes | kittests_faces, places, places_outside, places_parts | blessed_checks, blessed_sets, remakes |
| `sam.py` | Sam | (named by current code: a test subject or a switch) |  |
| `satire_parts.py` | Bingo Bingo | (only through the old files at right) | polanski |
| `series.py` | Bingo Bingo / pose reel | reel |  |
| `shocking.py` | Shocking Behaviour | (named by current code: a test subject or a switch) |  |
| `shocking_cast.py` | Shocking Behaviour | kittests_faces | newsdesk_cast, shocking |
| `shot.py` | Yuletide test | checks |  |
| `terfwarts.py` | Terfwarts | (named by current code: a test subject or a switch) |  |
| `terfwarts_cast.py` | Terfwarts | (only through the old files at right) | terfwarts |
| `terfwarts_plan.py` | Terfwarts | (only through the old files at right) | terfwarts |
| `terfwarts_sets.py` | Terfwarts | (only through the old files at right) | terfwarts |
| `traitors.py` | The Traitors | (named by current code: a test subject or a switch) |  |
| `traitors_cast.py` | The Traitors | (only through the old files at right) | midterminal_cast, newsdesk_cast, patriots4_cast, remakes_cast, shocking_cast, tr |
| `walker.py` | Cry Minister | (only through the old files at right) | cryminister |
| `whale.py` | Flying Whales | kittests, kittests_houseline | ad_vanced_notice_sets, flying_whales_fx, flying_whales_opener, flying_whales_pat |

The kit list rows that go with A (moved to `store/guides/kit-catalogue-stored.md`): the Roadster hangar and space,
Halo No-No's space and cabin, The Traitors winner's room and its wide view (Patriots 4), Netanyahu, Matt Damon, Musk in
Master Chief armour, Cortana, Darth Maul and his lightsaber, the Tesla Roadster, the Strictly crabs. The catalogue's
picture entries for the same (`catalogue.py` ENTRIES: Roadster hangar, Halo space x3, Damon, Netanyahu, Maul, Musk)
move to the store's copy too. Kept for now because the catalogue draws a kept piece through them: `prepper.py`,
`poker_mon.py`, `traitors.py` (their sets and casts are loaded by the kit).

## C. Shared files not run by any recent film (stage 3, after one recorded run of every kit test confirms)
- **Store:** the Yuletide 3D pencil style (`cache character checks clothes graphite hair hat materials mh_lab rig
  sdf3d props lookbook_check`; replaced: the flat house style); the pencil styles (`pencil pencil_cartoon`; Dam and the
  rap battles only); one-offs and finished test benches (`add_title assemble ai_tells_lab bench_blender critbench
  ll_looks metrics_chart metrics_data ow_room_plan pose_test tiktok_overlay arm3d_film head3d_film`); `reel.py` and
  `series.py` (the October pose reel; nothing current runs it).
- **Store after one change each:** `round.py` (replaced by `look.py`, 29 Nov; rule 19's check column still names it:
  change the column on Sam's yes); `held3d.py` (the kit list calls it kit, no recent film ran it: confirm first);
  `kit.py landmarks.py perform.py stage.py` (the first flat-cartoon polish: the template loads them, but no recent film
  ran them; cut them from the template, then store).
- **Use (checked this chat):** `mounts.py` (the only horse; pre-flight runs its check), `sizes.py` (pre-flight and
  the template), `compare.py` (the side-by-side with the photo; the watcher and the likeness check name it),
  `housestyle.py` (pre-flight's house-style check). Build-time tools for a new cast: `agelines beardkit nametest
  wikifetch`. The chat tools and checks (run as commands): `actcheck audit branches camfeel castjudge castsheet
  catalogue checkaudit checkcards checkreplay checkverdicts codemap costbreak costline critique cutmatch dearest
  eyesread blankcheck finish fn follow_line freeze handover hook_text hookcheck hookran join kitfilm kitinputs kitstamps
  ledger linecheck look mainline maps movesize musiccheck notesteps override page paperlook passcheck plainwords
  planning plan posecheck posegallery preflight propose readtime report rough ruleproofs satire_template seeing
  seenchecks sentences setcheck sheet signoff staging stepcost still toolhealth touch viewchecks voices waitcheck
  waivers watcher whophotos`, and the 49 files that run when a film in work draws.

## Old-or-new switches (stage 2)
Each names films that keep the old way; with the last 5 drawn from saved copies, only films in work need an old side,
and none does now (Patriots 5 is posted). **Store the old side of:** `people.BEFORE_DEFAULTS`, `BEFORE_SEX`,
`BEFORE_SEATED`, `BEFORE_BODY`, `BEFORE_POOL`; `acting.BEFORE_MOVES_KIT`; `sitting.py`'s "old films keep
`moves.seated`"; `people_turned.FAITHFUL`; `faces.py`'s separate mouth channel. **The old seated legs**
(`views.seated_lower`, R7) go when DWP'd's screen character moves to the solid body (DWP'd's own open question:
`dwp_screen.Rig._seated_leg` is the last caller in work); then the refusal (an old way stops a new film and names the
new one) is one of the guards.

## D. The kit list's 65 shared rows
- **Use (60):** sets, places (and the building site pieces), people (and Walliams, the turned heads, facepick,
  facehouse, the balaclava, collars, age lines, beards, the name test), lying (all three rows), wolves, the horse, the
  walking boat, the small-boat disguise, the sitting kit (seats, desks, stand-up: current; only its old seated pose is
  a switch above), the bare seated body, Hook Text, one line weight, word times, voice clean-up, eyes, the moves kit,
  the rough and the shot board, the pose gallery, the turned head, the turning camera, the hand check, the look check,
  the contact sheet, the fresh-eye critique, the handover check, the kit tests per film, the check audit, the
  plain-words check, the proposal route, the dearest things, the page finder, the template's `--nostamp`, the kit
  tests, pre-flight (both rows), the flip check, the render lock, the hiss check, subtitles, the three moves rows, the
  dark sleeve, the mouth with no face, the exceptions list, camera feel.
- **Store later (5):** the R7 seated legs (row marked SUPERSEDED: after DWP'd moves off it), the horror trailer
  props (`props.py`, Yuletide), `round.py`'s row (replaced by `look.py`; its row should name `look.py`), the critic
  test bench (`critbench.py`, a finished bench), the two held-prop rows (`held3d.py`: confirm first).

## E. Guides, section by section
- **Use as they are:** film-quality-rules (the rulebook), job-packs, fix-pack, kit-catalogue (after A's rows go),
  pose-kits, pose-gallery, critique-checklist, tiktok-design, rule-history, preflight (all five stages current),
  reference-pack (movement references: style, not tools).
- **satire.md:** use, with two lines to correct in stage 3: "Movement" names `stage.py` (series.Room) and `reel.py`
  (old tools, C), and the line on `walker.py` (already retired); "Sound (all in `mossad_audio.py`)" points at an old
  film's file (follows stage 2's lift into the kit). Every rule in it is Sam's lesson and stays.
- **best-practice.md:** use; "1.3b Keeping old films working" is replaced by the saved copies and Sam's last-5 rule
  (store that section); 1.2's pointers to `kit.py` follow C; the rest is Sam's lessons.
- **figure-rig.md:** the October body system. `figure.py` and `limbs.py` still draw every flat person, so the guide
  stays named by job-packs for now; its sections 5b (`kit.py` polish) and 9 ("still missing", October) are old: store
  them in stage 3 with `kit.py`.
- **Store:** `guides/yuletide/` (6, the separate 3D experiment; job-packs names it: keep that one pointer to the store),
  `guides/archive/` (7 old plans; 4 named by nothing).

## F. Notes
- **Use:** each film's notes file (`brexit-is-done`, `disgraced`, `dwpd`, `dwp-screen`, `halo-no-no` as the record of
  Sam's notes), `_template`, `next-jobs`, the live job notes (tool-audit-job/-findings/-list, bare-seated-body-job,
  bob-3d-job, cost-spike-fix, tool-cost-job, r16-startup-trim, instructions-cleanup, check-audit, check-audit-29-nov,
  r7 (241 names: the R7 lessons), proposal-route (propose.py names it as its design), crowd-pool, pose-test, seeing-test, steps-breakdown, session-value,
  brexit-is-done-sets), `learn/` (254 lessons the checks keep), `ledger/` (490 cost records), `logs/`, `proposals/`
  (130: each holds Sam's decision; the proposal tool reads them; records, not instructions), `sam-notes/`, `seeing/`.
- **Store (stage 3), each confirmed finished first:** `next-chat-prompt.md` (a start-up message for Open Wounds chat
  12, 24 Nov), and the finished jobs: budget-job, check-repairs, cost-diagnosis, cost-fixes, framing-research,
  goals-review-14-nov, house-look, job-e-measurements, job-j-proposals, job-k-ai-tells, morning-report, one-route-kit,
  overnight-run, preflight-audit, ranking-list, real-cost,
  real-cost-answer, remakes-final-handover, system-audit-12-nov, system-audit-report, tool-job-universal-handover,
  trial_link, trial_lineup, trim-speedup-handover.

## G. Pictures and other folders (stage 3)
- **Use:** `animations/` (the posted videos: the freeze check compares against them), `references/faces/` (famous
  faces: reused), `source/audio/` takes of the last 5, `story/` cast and moves files of the last 5 and films in work.
- **Store:** per-film reference photos of older films, `concept-art/` and `lookbook/` old looks, older films' data
  folders in `source/data/` and `source/shots/`, `source/strictly_crabs/` (the crab film's browser renderer).

## H. GitHub copies
Leave (580; the start-up lists only the last 7 days; deleting is hard to undo).

## The stages
1. **This chat:** A's 55 files, the regress tool, and their kit list rows and catalogue entries -> `store/`.
   DONE 2 Dec: kit tests the same before and after (301 pass; the same 13 already failing); DWP'd 0 pixels
   differ; last 5 freeze check ok; freeze count not risen.
2. Lift the old-film pieces the kit still loads (B) into kit files, pixel for pixel; then B and the old sides of
   the switches -> store.
   PART DONE 3 Dec (chat 3): places, limbs, subtitles, lying, mounts, the posted films' sound, ink, sea, fire and
   flashes lifted (setparts, testpeople, seascape, fxsprites, flashes, audiokit.syllable_beats); 11 of B's files +
   the limbs tryouts + Job I's sheet stored (store/REGISTER.md). Left: the Blessed bench with the switches' old sides,
   patriots5_cast's jacket, the catalogue tiles, the kit tests' old-film subjects (notes/archive/tool-audit-findings.md,
   "Chat 3", last bullet); 78 of B still in source/.
3. C, the guide sections, the finished notes, the pictures.
4. The guards: searches skip `store/`; a stored file refuses to run in a new film and names the new way; the start-up
   check (a film in work loading the store or an old way is a fault); Sam's last-5 rule into the rulebook with its check.
