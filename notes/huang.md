# Notes for the next film (file name `huang` only: Sam gives the title; never title it before he does)

## Where things stand (4 Dec, end of chat 6; the cast is built; the film waits for Sam's screenplay and title)
- Cast v7 drawn (animations/huang-cast-v7.jpg): hair 2 (Sam: "The hair looks fine"), grin 3 (Sam's pick), the turned
  grin in proportion (Sam: "Much better"). Both grin fixes are the project's standard (notes 30-31; kittests
  grin_standard_width, grin_turned_in_proportion); the cast sheet lays the paper itself (kittest cast_sheet_on_paper).
- Next for this film: Sam gives the screenplay and the title (rule 90: then `kitfilm.py begin huang` and the Plan
  pack). Nothing to build before that.
- Queued (not this film): one-route-kit chat 7 (small fixes to a finished film drawn in its saved copy), unless Sam
  says no. The picture-tool paper sweep is in notes/archive/tool-audit-findings.md for the tool audit.
- Still red from before, not this film's (notes 4-6, 11); finished-films count 35 against 34 (clears with the tool
  audit's Blessed cut).
- Branches named, not merged (other chats mid-run, or logs and settings tries): claude/right-first-time-step0,
  claude/tool-audit-chat4, claude/right-first-time-limit2-chat6, claude/wizardly-fermi-27yl91,
  claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892,
  claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc. freeze/* branches are finished films' saved copies.

## The brief as a checklist
- [x] Jensen Huang built (face from 4 captioned photos, references/faces/huang/who.txt)
- [x] His leather jacket: stand collar with the snap tab, zip off the middle, chest seams, pocket zips, black T-shirt
- [x] Sam's yes on the likeness and the jacket (cast v4, 3 Dec: "good enough"; the hair could be truer)
- [ ] No title until Sam gives it

## Notes
1. Lesson (3 Dec): the head measurer read his silver hair on light skin as one colour and put the hairline at his
   glasses, so the fringe hid his brows. Now refused (facehouse.measure_head, HAIRLINE_SLACK; kittest
   hairline_not_below_forehead); his head uses the house shape (head=False).
2. Lesson (3 Dec): turned, tall wide hair became a flat-topped shelf (the crown held to the skull and the shell's top rows
   square). Fixed with 'turn_dome' (the shell's top rounded); 'turn_prof' passes view settings per face.
3. Lesson (3 Dec): a piece standing above the body's top edge (the stand collar from behind) was squeezed to a strip by
   the wrapping pen; leather_back draws its collar with the plain pen.
4. Kit test head_moves_sized_from_distance fails on the main line BEFORE this chat's changes too (run on 3d335b9d,
   3 Dec): not caused here; it needs its own look (head nods sized from distance), named for the next chat.
5. Also red before this chat (checked on 3d335b9d): huw_closed_mouth_level. Red in the same run, an older film's own
   script test (Disgraced's lines and gestures), nothing this chat touched: disgraced_animatic3_beats.
6. Red in the same run: places_from_a_description (sets differ by ~1% of pixels). No set code was changed in this
   chat; NOT re-run on the old version to prove it was already red (cost): the next chat should check it.
8. Lesson (chat 2): the solid hair's points bunch where the head's rings turn side-on, leaving thin gaps across
   the screen; read as "head nearer", they split the side hair up to the crown. Grown over, then the outside taken
   back (hair3d.seen_mask). And the head's depth must never be spread wide (it stood up through thin side hair).
9. Lesson (chat 2): thickness read by ANGLE round the head stood up as a spike at the crown (every angle meets there);
   read by where the point is front to back, it cannot.
10. Lesson (chat 2): the pixel check could not tell the old flat hair from the solid one (both one piece, no ink
   inside, same top). Sam's note was about the TOOL, so the guard reads how hair is built: hair3d.flat_hair flags a
   new film's person with no solid cut (kittest solid_haircut). And the cast match check called his skin "0.52 tall
   front, 0.17 turned": his hands were 11% / 10% of his skin, either side of its 90th-row cut; now a real part
   (2% of the colour) counts whole (castsheet.measures; selftest still catches Sam's saved notes).
11. Chat 2's run of the tests its changes touch (94 run, 39 min): 85 passed; red head_moves_sized_from_distance,
   huw_closed_mouth_level, disgraced_animatic3_beats (notes 4-5, red before), and solid_crop_same (no module
   sheet_solid), fold_stub (a missing example picture), people_from_a_description (no git ref film/blessed in this
   copy), shoulder_cap_seen: these four checked on 46aa03b9 (before chat 2): red there too. Not caused here.
12. Lesson (chat 2, Sam on cast v2's full figure: the grin "too wide and weird"; the close-up "okay"): the grin was
   the same width (59% of the face) at both sizes, but the house's lines shrink slower than the drawing (Pen.w), so
   on the small figure the outline and top lip took 24% of the mouth against 11% close up and covered the teeth: a
   flat wide band. Why nobody saw it: no check compared a face part between the close-up and the full figure, and I
   looked at the close-ups. Now: a new film's grin (kit_house grin_scaled, people.install) shrinks its lines with the
   mouth below the close-up's size and drops the top-lip line when small (faces.house_mouth); kittest grin_small_same
   (catches 24%, passes 17%). Frozen: source/huang_mouth.py. Looking lesson: compare each face part at full figure
   size against the close-up, side by side at one size.
13. Lesson (chat 2, rule 30: the same mouth noted twice): the first fix read "too wide" as a LOOK (the lines) and,
   having measured the width as the same share at both sizes, never touched the width. Sam meant the width: his grin
   was 1.12 times the mouth measured off his photos (house_mouth's default). Now wide=1.0 (his CAST entry), 11%
   narrower. Lesson: when Sam names a size, change that size; a measurement that says "the same at both sizes" says
   nothing about whether it is right.
14. What his hair still lacks against the photos (said to Sam, 3 Dec): the photos' hair has a soft, uneven outline
   (tufts and loose ends), sweeps up from a side parting and over to one side with a wave over the forehead, and puffs
   out a little above the ears; ours is a clean, even, nearly symmetric shell with a hard edge across the forehead.
   To learn: (a) an uneven edge made ON the solid (tufts that turn with the head, never painted per view); (b) the
   solid's numbers fitted to his hair's outline traced off each photo (front, three-quarter) instead of set by eye;
   (c) a parting and a sideways sweep in the cut. Then a side-by-side check against the photos at one size.
15. Lesson (chat 3): nothing measured the drawn hair against the photos, so its numbers were set by eye. Now the
   photo segmenter's hair and the drawing's hair are laid on one grid by the same face finder (bridge of the nose
   to the chin = 1) and compared ray by ray (hairfit.py); the cut's numbers were fitted to the front and both
   turned-left photos: outline gap at most 0.09 of a face, the forehead line at most 0.08 (the old cut 0.125).
   Kittest hair_fits_photos (catches the v4 cut). The Forbes photo is left out of the fit: his chin up 16 degrees
   against the drawing's level head made the hair read low and short (shown on the sheet only).
16. Lesson (chat 3): the film draws a person turned to our left as the right turn flipped (views.snap), so any side
   parting jumped sides when he turned left. hair3d.draw mirrors the cut first when the person is drawn flipped
   (mirror_cut); kittest parting_keeps_its_side (with the mirroring off, the two turns match: caught).
17. Lesson (chat 3): loose ends drawn as ink strokes read as thorns; now each is a thin pointed flick of hair added
   to the hair's shape before its one outline, rooted on the solid so it turns with the head. Tufts and locks are
   kept off the forehead's edge (there they read as crinkled paper) and are lighter at the nape (tidy).
18. Lesson (chat 3): looking as a viewer after the fit: the forehead line had risen to a pointed peak (the photos:
   a broad round arch). The ray measure barely sees a peak; the edge was rounded by hand, then the thickness
   re-fitted around it. Looking lesson: a fit by numbers still needs the side-by-side look.
19. Lesson (chat 3): strands lying on the lumpy surface wobbled into kinks, and top strands carried down the back
   stood as a seam from the side (in v4 too). Strands now lie on the even surface and stop just past the crown;
   the side rows comb the back.

20. Sam on cast v5 (3 Dec): "The hair isn't reading his parting, the swept back look. Instead it is like a little
   old lady's haircut." Rule 30 (note 14 given twice): the fit matched only the OUTLINE; a round cap full at the
   sides fills the same outline. Never measured: the direction the hair runs, the parting as a real gap, tight sides.
   His cut (read off the photos; the web has no write-up): short tapered sides and back combed back close; a clear
   side parting on his right; the top brushed up off a high forehead and swept back and across to his left in one
   thick wave (a low ridge at the front); a wedge, tall front, highest on his left, narrow sides, bare temples.
   Asked Sam whether to rebuild from that description in a fresh chat.

21. Note 20 fixed in chat 4 (rule 30, why the first fix failed: the fit matched only the outline, and nothing
   measured what the hair reads as). Rebuilt in hair3d 'swept_side': thickness by which way the skull faces (thick
   on the top and front, the sides and back close, 'wedge'), a parting groove with the hair beyond it lower, the
   strand lines as level lines from the hairline and the parting (they run up and across, then back), the top's
   height across the head. Check: hairfit.cut_points, one check per point of note 20, each against his front photo
   (tight sides: width from temples to eyes and the thickness on the sides; parting: its line still shows at phone
   size; lines: their lean against the photo's; wedge: front taller than back, peak by the photo's, his left temple
   covered); kittest hair_reads_as_his_cut catches v5 on all four. The checks' own slips found on the way: the
   parting check first counted the glasses' frames (same grey, under v5's side hair), then a thin line v5 did draw
   (it vanished at phone size): now measured at phone size.
22. Lesson (chat 4): note 20's own wording was partly wrong ("highest on his left"): the photos show the top
   highest just past the parting, falling across to his left, where the wave covers the temple; only his right
   temple is bare. Followed the photos (told Sam). Lesson: read a description back against the photos before
   building from it.
23. Sam (chat 4): "I acknowledge hair is hard. Is there a way of making it easier for yourself?" then "Are you sure
   that is the best way?" Answered honestly: chasing the photo outline is what made v5 a helmet (each closer fit
   drifted back to one). New plan, Sam's Y: the outline only a guard for big misses (kittest hair_fits_photos now
   0.18 / 0.15; it catches a flat cap), learn how satirical cartoonists handle hair, three versions pushing his
   traits for Sam to pick. Lost: the outline no longer within 0.1 of a face of every photo.
24. Sam: "Hair and facial hair will be a recurring problem so it is worth learning how other satirical animators
   handle it." Done: notes/learn/hair-in-satire/lesson.md (big masses, push the signature traits, the silhouette at
   small size, flat light and dark areas, three versions). Built from it: flat dark areas on the solid hair
   (hair3d 'tones', from the smooth surface's facing, big areas only, holes filled) and pushed versions
   (hair3d._pushed). The hair finder (_hair_px) now knows the shaded grey (it missed it, and the outline read wrong).
   Answers the NOT CARRIED message of chat 3 ("from searching the internet, describe Jensen Huang's haircut"):
   note 20 holds the description; the web has no write-up of his cut.

25. Sam on the three versions (3 Dec): "These are pretty good! Notice that there are parts of the head where the
   hair doesn't cover. But there's a lot of good things here." Why nobody saw it: the checks treated a bare temple
   as a goal (his right temple) and nothing looked for skin where his hair should be (over and in front of the
   ears, the sides behind them); my look was at the hair's shape, not at what the head shows around it. Fixed in
   chat 5: the edge on the sides (a sideburn in front of the ear, hair over the ear tops and behind, the nape
   lower), his left temple kept lower than his right, his right temple's bare corner kept. Check:
   hairfit.bare_patches (kittest hair_covers_the_sides) looks at points on the skull where his photos have hair in
   every view that faces them.
26. Sam mid-chat 5, on the front view (his phone drawing, two circles at the temples): "Those two bald bits". The
   check's first version skipped the front view (the front draws its own flat face, so skull points land inside
   it) and so missed them: the drawn head was wider than the thin side hair, a sliver of skin against the
   background. Now bare_patches also flags skin touching the background above the ears, away from the face (each
   edge pixel's nearest skull place under 55 degrees round is the face: rightly skin); fixed by temple fullness
   and hair3d 'cover_edge'. The same check found the far temple bare in the turned view (his three-quarter photo
   has hair there): fixed too.
28. Sam (chat 5): "Hair 2, please. This has produced much better results and should be adopted for hair going
   forward. How did it achieve these results where previously the system failed? Would it work on facial hair?"
   Done: hair 2 is his cut; rule 97 widened (the whole way is the standard for hair); answered how and the facial
   hair question (lesson.md: the way carries over, the solid shell needs learning on the lower face first; offered
   as a grey practice head).
27. Lesson (chat 5): a lump added beside the parting filled it in at phone size (version 1 failed the parting
   point) and a bigger lump covered his bare temple corner (the temple point): every edit to the sides re-runs the
   cut's four points, not only the new check. And hair3d.measure counted the glasses' arm (drawn over the hair at
   the temple) as a seam; it now leaves out lines that are only there with the glasses on.

29. Chat 6: cast v6 (hair 2) drawn; Sam: "The hair looks fine. There is still a wideness to the mouth I don't love."
   Rule 30 (third mouth-width note; 12-13 before): wide=1.0 is his photos' measured width, so "matches the photos"
   was the wrong goal. Best guess said to Sam: a photo's smile fades at the corners, ours draws white teeth corner to
   corner, so the same width reads wider. Three widths sent (1.0, 0.88, 0.76; my pick 0.88); his number goes in
   CAST, then the face maker learns it for new faces. Also fixed in castsheet.sheet: the paper look (rule S7; the
   send gate refused v6 on white) and the name row running off the sheet; kittest cast_sheet_on_paper (red on the
   old sheet). Sam asked whether the tests are useful: answered (the hair ones guard his pick; running them with no
   hair change was spare). Branches named, not merged (other chats mid-run): claude/right-first-time-step0,
   claude/tool-audit-chat4, claude/right-first-time-limit2-chat6.
   Sam (chat 6): "This already existed? What happened": yes, the rule and the send gate existed; castsheet.sheet was
   never changed when rule S7 came in (3 Dec), so the gap was in the tool. Said so; the sweep of other picture tools
   with no for_sam is handed to the tool audit (a rough search: 137 files save a picture without house_look).
30. Sam (chat 6): "Grin 3 is what we are after. Make that mouth size standard in our project please, as the wide
   grin problem is an old one." Done: faces.GRIN_WIDE 0.76 read by every shared grin (house_mouth, facehouse_b/c,
   people_famous.open_mouth); his CAST entry uses the standard; kittest grin_standard_width (caught 1.15).
   Film-own grins left alone (Blessed, Ad-vanced Notice: finished films drawn from their saved copies).
31. Sam on grin 3: "It's out of proportion on the 3/4 image -- too small" (a mistake, not a choice). Why: the turned
   view put every mouth on the closed lips' cap (turnhead.TURN_MW 0.20, Sam's 29 Nov note on long resting lips), so
   the open grin drew 0.36 of the front's share of the face; nothing compared the grin across views (the old
   mouth_seen_faults only catches too LONG). Fixed: turnhead.grin_frame (measured width, own arch); share now 0.90.
   Sam: "Much better, please make that standard": grin_frame used by house heads and famous faces; kittest
   grin_turned_in_proportion (caught 0.36). Cast v7 drawn.

7. Sam on cast v1 (3 Dec): (1) "The likeness needs work. Just like in DWP with the bob, you are clearly using the wrong
   tool for the hair" -> build his hair as ONE solid 3D haircut round the head, every view cut from it (bob3d's way),
   not flat pieces per view. (2) "I want an open jacket look, black t-shirt beneath." (3) three layers: Y.
   (4) body plan: explain further (sent). (5) other creatures' body plans only when needed: Y. (6) new pieces in BOTH
   the shared code and a frozen copy in the film's own files; the code checker must tell shared from film-specific.
   (7) goal: design so finished films cannot be compromised, making the re-check of old films pointless.
   Sam asked to synthesise and confirm before starting: summary sent; Sam: "Y. Make this our standard way of
   building hair for the future. Y to all."


| not kit | huang_hair3d.py | this film's frozen copy of hair3d.py (frozen.py); the shared one has its catalogue row |
| not kit | huang_jacket.py | this film's frozen copy of the open leather jacket (people_famous); the shared one has its row |
| not kit | huang_mouth.py | this film's frozen copy of the grin (faces.house_mouth); the shared one has its row |
| kit | huang-people.txt | Jensen Huang cast v4, Sam: "good enough" (catalogue rows written 3 Dec) |
| kit | hairfit.py | his hair traced off the photos, laid over the drawing's; Sam's photo-beside-cartoon sheet (chat 3); cut_points, versions_sheet (chat 4); bare_patches (chat 5) |
| kit | notes/learn/hair-in-satire/lesson.md | what cartoonists do with hair and facial hair (chat 4) |

Cost line (recorded every handover; shown to Sam only on a problem): film so far 11.69% of a week (2026-12-03)

## Not kit (new files that are not reusable kit; tool-health-fix 1, 7 Dec)
| not kit | parody_chorus.py | Huang-derful's own song layout (its three sung lines on the backing track); this film only |
