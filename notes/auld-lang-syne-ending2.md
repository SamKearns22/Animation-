# Auld Lang Syne: ending2 (the last scene)

**Where it stands (31 Dec):** finished: small clip animations/parts/auld-ending2.mp4, full size animations/parts/auld-ending2-full.mp4 (124 pictures, 12 a second, 10.333 s). Redraw: `python3 source/auld_ending2.py final OUT.mp4 [--small]` (about 2 minutes).

- It is its own file, source/auld_ending2.py (no people kit, no plan): each picture comes from the time alone. The house paper is laid by `house_look.apply`, as every film; the black and the words are left clean, so the cranberry stays cranberry.
- 0 s the Eye from the South Bank, Big Ben, crowd, fireworks; 1.8 s all London; 2.0-2.8 cloud; 3 s the curve of the Earth; 4.2 s the whole Earth; 4.3-6.4 the beaver; 6.8 black; 7.0 HAPPY NEW YEAR.
- The beaver is Dam's, drawn from Dam's own frames (Sam, 31 Dec: "The Beaver is the one from Dam"): scruffy coat of fine hairs, round black eyes with a white dot, two orange teeth, black clawed paws, leaves, blue-white fire. NEVER sleepy lids: that one (from the unused profile picture) Sam hates, and it is deleted from the project.
- The map is Natural Earth (public domain), kept in source/data/auld_ending2_world.npz; the Thames was placed by hand from its true bends.
- Traps: Big Ben turned so one clock face looks at us (two looked like a pair of cartoon eyes); lamps are laid after the blocks, or the roofs hide them.
- The join (16:40): the first picture is ending1's last (source/data/auld_ending1_last.png, from its small clip), shrinking with the wheel and melted into my own drawing by 0.28 s; same wheel, sky, paving and pull-back speed. If ending1 changes its last picture, replace that file and redraw.
- The parks (Sam: "London parks look a bit weird, rest of city looks great"): smooth dark blobs before; now the real parks in their true shapes with trees, lakes and lamplit paths.
- The crowd has its backs to us, watching the fireworks (Sam, through the main chat, 31 Dec). Until ending1's new clip is in, only its wheel, sky and far bank melt into mine; then put its last picture in source/data/auld_ending1_last.png and set CROWD0 = True.
