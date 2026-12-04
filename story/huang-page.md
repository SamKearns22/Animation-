# huang: the page a notes round reads (python3 source/page.py huang; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## huang_hair3d.py (944 lines)
- 86: CUTS (data)
- 136: `_pushed` (chat 4, Sam: "worth learning how other satirical animators handle it") a cartoonist pushes the traits that
- 154: STEP_V (data)
- 155: STEP_PSI (data)
- 158: `_table` A (deg, value) table read at angle psi (the same both sides: |psi|).
- 163: `_signed` A (deg, value) table read at the signed angle psi (-180..180, round the back joined up).
- 171: `_lumps` A fixed pattern of soft lumps over the skull (-1..1 about 0), a function of where a point is on the head, so
- 184: `_locks` Points along the edge (0..1): locks of hair ending in tips, at fixed angles round the head.
- 195: `mirror_cut` The same haircut seen in a mirror (every signed angle, the lean, the parting and the sweep turned over).
- 212: `class Solid` The haircut as a solid: the skull's surface (the head's own rings) from the crown down to the cut's edge, and
- 319: `_splat` Screen pixels (in box) and depth of points (x, z, v) in frame f: the nearest per pixel.
- 338: `_grow` Fill the gaps between splatted points (the nearest depth wins).
- 346: `_outline_of` 
- 360: `front_frame` A TurnFace at 0 degrees laid exactly on the front head's frame (same middle, same top).
- 367: `_box` 
- 378: `_screen` Points (x, v, z) to screen (sx, sy) and depth Z (larger = nearer), as bob3d._splat places them.
- 386: `_mirrored` The person drawn flipped (views.snap: a turn to our left is the right turn drawn mirrored).
- 391: `seen_mask` The haircut's visible shape on screen: hair wherever it is nearer than the head or off the head.
- 436: `_strand_paths` Strands on the outer surface as 3D paths, combed back ('back' flow): over the top, each strand in one upright
- 549: `_arc` How far each point of the even surface lies from the front hairline, along the head front to back (face
- 565: `_level_paths` The top's strands as level lines (chat 4, note 20: the lines must follow the sweep): on the swept side each
- 602: `_swept_paths` The top's strands with a sweep: each in an upright plane turned across the head (X + k (Z - zref) = xs: it
- 644: `_loose_paths` Loose ends (chat 3): short strands springing out of the top and sides, as 3D curves from a root on the outer
- 678: `_strands` 
- 721: `draw` The solid haircut on the head (drawn after the face and ears): one filled shape inked round once, strands
- 750: `_tones` Flat light and dark areas on the hair (chat 4, what cartoonists do: hair as a few big masses shaded in flat
- 806: `_flicks` The loose ends added to the hair's seen shape before its one outline is found (chat 3: drawn as ink strokes
- 831: CHECK_YAWS (data)
- 832: DEBUG (data)
- 835: `_hair_px` 
- 842: `measure` Each view's hair read off the drawn pixels: {yaw: dict(top, low, ink, bits)} in face heights from the hair's
- 883: `faults` Rule 97's check: one haircut seen from every side. Faults: ink lines inside the hair (pieces meeting); the hai
- 908: BEFORE_SOLID_HAIR (data)
- 912: `flat_hair` Rule 97's guard (Sam, 3 Dec, on Jensen's cast v1: "you are clearly using the wrong tool for the hair"): the
- 931: `sheet` For Sam: the head close up at each turn and the full figure at the same turns (bob3d's sheet). The close-ups'

## huang_jacket.py (70 lines)
- 11: `leather_top` Jensen Huang's black leather jacket, worn OPEN (Sam on cast v1, 3 Dec: "I want an open jacket look, black
- 53: `leather_back` The leather jacket from behind: the stand collar round the neck (as wide as the neck's flare there, as the zip
- 69: `B_lt` 

## huang_mouth.py (73 lines)
- 8: GRIN_REF (data)
- 11: `house_mouth` His mouths for the moods: 'soft' (closed, corners up a little, earnest), 'grin' (open, top teeth, corners

## huang-people.txt (1 people; a note on a person changes their lines)
- 5: huang (Jensen Huang, NVIDIA's founder and boss: silver hair swept up and back, thin half-rim glasses, the broad): head: house huang, hair back, look detail; outfit: jumper , shirt , no tie; extras: leather; trousers: ; shoes: ; body: , man

(The shared code this film uses, 335 files, is mapped in story/huang-page-shared.md: show and find search it too; do not read it whole.)
