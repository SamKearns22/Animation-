# Vetoed's end-of-film kit tests (18 Dec, kitfilm.py lessons vetoed): 36 red, named here (not fixed)

9 are this container's, not the kit's: 5 need the sound library 'soundfile' (not installed here), 4 need saves older than this copy's history.
The other 27 are real reds to fix in a kit-repair job (most touch the people kit and checks changed on 17 Dec):

- check_audit_lists_and_flags_repeats: 716 checks listed; known four MISSING; repeats right
- checks_follow_the_drawing: 40 s: the boat's near side not recorded
- disgraced_animatic3_beats: N5: the first line is not Sam's new words; N8: no gesture towards Huw on "you"
- face_lines_open: crashed: substring not found
- finished_films_keep_their_bookmark: FREEZE: animations/acting-startle-retimed.mp4 belongs to no film in source/data/freeze/films.json: add it, then run python3 source/freeze.py tag --push; FREEZE
- hair_fits_photos: worst outline / hairline gap: now 0.188 / 0.116, a flat cap 0.228 / 0.111
- head_moves_sized_from_distance: old fixed amounts out of the window: 14 (nod at 1.0: 4 px, nod at 0.5: 2 px, nod at 0.25: 1 px); sized now: chin up small at 1.0: 6 px; chin up house at 1.0: 6 px;
- huw_closed_mouth_level: 19.6: ends 27.5 px apart, upright ink 40 px; 32.4: no mouth found
- kit_lines_open: open lines drawn closed in the people kit: 0 (before R17: 0)
- lifted_kit_loads_no_old_film: all clear; old limbs caught: None
- maps_on_big_files: a big file with no MAP named; MAP added with the code unchanged; a rename caught and remade; in the code now: ['source/clipcheck.py: its generated MAP no longer matches its def
- movers_never_meet_head_on: old table: 24 meetings ([(2.32, 'wolf 2 (pass 2)', 'guest 0 (pass 4)', 0.53), (3.1, 'wolf 3 (pass 3)', 'guest 1 (pass 5)', 0.07)]); now: [(2.7, 'wolf 2 (pass 2)', 'gues
- named_lines_body_each_answered: --named alone held: False; each line answered passes: True; one reason for the list refused: True
- old_sides_only_for_finished_films: old-or-new lists still in the kit: ['BEFORE_BODY']
- override_word: no Override: refused False; Sam typed it: sent True; chat wrote it: ignored True; older message: ignored True; a chat's opening prompt: ignored True; skip logged False
- people_from_a_description: crashed: David Walliams (TEST ONLY: never in a film; his head is his own part) (three): would be drawn with the old plain stand-in head (retired, Sam 5 Dec): give them 
- pose_gallery: 28 poses; failing views {'hands up': {'behind', 'side'}, 'pointing': {'behind', 'three-quarter', 'mirrored', 'three-quarter back', 'side'}, 'salute': {'three-quarter back', 'behind'
- raised_arms_whole_from_behind: crashed: 'float' object cannot be interpreted as an integer
- routine_words: 46cfe473 (31.5% words) not named
- short_sleeve_has_no_bar_at_its_root: new film: sleeve not filled with no outline plus a side-and-cuff line: [('line', True), ('poly', True)]
- shoulder_cap_seen: old: [('L', 'cap'), ('L', 'seam')]; memory fixed only: []; now: clean
- side_brow_stops_at_the_temple: crashed: grand-theft-autism: jason, lucia, her: the body line must say woman or man (e.g. 'body: 1.70 m, woman'; Sam's note 5)
- side_by_side_out_of_reach: first waves: [(2.76, 'guest 3 (pass 3)', 'guest 2 (pass 4)', 0.14), (3.16, 'guest 2 (pass 4)', 'guest 0 (pass 5)', 0.88), (3.24, 'guest 3 (pass 3)', 'guest 0 (pass 5)',
- solid_room_lists_only_seen_touches: crashed: 'float' object cannot be interpreted as an integer
- takes_cleaned_and_registered: cleaned, registered; the template plays the shared loader, Milburn does not
- tip_switch_off_unchanged: crashed: Command '['/usr/local/bin/python3', '/home/user/Animation-/source/../notes/learn/head-tip/locked.py']' returned non-zero exit status 1.
- turned_heads_for_anyone: crashed: The driver (side): would be drawn with the old plain stand-in head (retired, Sam 5 Dec): give them their own head (people.install, or traitors_cast.hang for an o

This container's 9:
- acting_rows_every_shot: COULD NOT TEST: the GTA notes are not in this copy's history
- arm_round_shoulders_rests_on_top: crashed: No module named 'soundfile'
- body_check_back_view: crashed: COULD NOT TEST: 9067f25d is not in this copy's history
- body_check_curled_v4: crashed: COULD NOT TEST: 560d946d is not in this copy's history
- body_check_shot4_v4: crashed: COULD NOT TEST: 560d946d is not in this copy's history
- far_collar_wing_turned: crashed: No module named 'soundfile'
- santa_hat_one_size: crashed: No module named 'soundfile'
- set_piece_parts_in_order: crashed: No module named 'soundfile'
- tipped_head_whole: crashed: No module named 'soundfile'
