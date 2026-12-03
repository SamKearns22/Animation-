# Kit list rows in the store (moved 2 Dec 2026, tool audit stage 1)

These rows pointed at older films' own code, now in `store/source/`. Not for new films: each film draws again from
its saved copy (`python3 source/freeze.py recut NAME`). Each row as it stood in guides/kit-catalogue.md:

| Hangar and space shots (Roadster) | `source/roadster.py` | `roadster.py cast` | space in Dam's coloured pencil |
| Space, flat cartoon (Halo No-No): planet (bands, dusk and night side, any light direction), the Halo ring small and tilted, the blue galaxy band, nebula, stars; the Halo ring close-up (a true circle projected through `RingCam`: hull panels, ports, lights; the far side's seas, land, cloud) | `source/halo_sets.py` (`space_wide`, `ring_close`, `_planet`, `galaxy_band`, `RingCam`, `ring_point`) | `python3 source/halo_sets.py sheet OUT.jpg` | paintings, rule 39; anything flown along the ring: `halo_no_no._ring_view` (a roadster.View on the ring's axes) |
| Tesla Roadster cabin from the windscreen facing back (white sport seats with ROADSTER plates, glass roof, rear window onto space, red trim, dash) | `source/halo_sets.py` (`cabin_back`, `cabin_front`, `cam_wide`, `cam_close`) | same sheet | one painting, two framings; space through every window; a car drifting past the rear window (`drift`) |
| The Traitors winner's room (pointed arch, lattice, panelled walls, fire baskets, torches, candles; round table, gold coin pile) painted all round, with a camera that turns on the spot (`PanCam`) | `source/patriots4_room.py` | 2D panorama; sheet: `patriots4_room.py OUT.jpg` |
| A real-camera wide view of that room (pinhole in the plan's metres): people placed at their plan marks at true sizes, a round table and coin pile in true perspective, the painted room behind turned for the camera's offset; a body turned to the table with the face to the lens | `source/patriots4_wide.py` | `patriots4_wide.py OUT.jpg [T]` |
| Benjamin Netanyahu (navy suit, blue or red tie, flag pin) | `source/netanyahu_cast.py` | likeness head; moods incl. shouting; sheet: `netanyahu_cast.py sheet OUT.jpg` |
| Matt Damon | `source/roadster.py` | |
| Elon Musk in Master Chief's Mark V armour, seated at the Roadster yoke (face through a see-through gold visor; yoke turned; glance) | `source/halo_cast.py` (`chief`, `musk_face`, `yoke`) | front on, seated; sheet: `halo_cast.py sheet OUT.jpg` |
| Anime Cortana as a flat hologram (see-through blue, scan lines, slight glow: Sam's exception; forms out of a discharge) | `source/halo_cast.py` (`cortana`, `hologram`; poses appear, point, kawaii, thrust (side), turn (back), stand) | discharge flash and pixel crackle: `halo_no_no.discharge` |
| Darth Maul (black hooded cloak, hood up or down; painted face, horns) with the double-bladed red lightsaber | `source/maul_cast.py` (`MAUL`, `MAUL_HOOD`, `saberstaff`, `pose`) | every view; moods 'neutral' (glare), 'snarl' + talking; poses 'stand', 'present', 'attack', 'strike'; sheet: `maul_cast.py sheet OUT.jpg` |
| Tesla Roadster (every angle) | `source/roadster.py` | |
| Double-bladed lightsaber (either blade on or off, turns with the hand in 3D, flat house-style blades) | `source/maul_cast.py` (`saberstaff`) |
| Crabs (Strictly Crabs) | `source/strictly_crabs_*.py` | realistic, not house style |

## The catalogue's picture entries for the same pieces (were in `source/catalogue.py` ENTRIES)

```python
    ('Sets', 'Hangar (Roadster)', 'roadster.py', ('frame', 'roadster', 2.0)),
    ('Sets', 'Space: planet, Halo ring, blue galaxy (Halo No-No)', 'halo_sets.py', ('frame', 'halo_no_no', 9.0)),
    ('Sets', 'Halo ring close-up, armada skimming it (Halo No-No)', 'halo_sets.py', ('frame', 'halo_no_no', 33.0)),
    ('Sets', 'Roadster cabin from the windscreen (Halo No-No)', 'halo_sets.py', ('frame', 'halo_no_no', 13.0)),
    ('People', 'Matt Damon, the Roadster', 'roadster.py', ('cast', 'roadster')),
    ('People', 'Benjamin Netanyahu', 'netanyahu_cast.py', ('cast', 'netanyahu_cast')),
    ('People', 'Darth Maul (hood up or down, saberstaff)', 'maul_cast.py', ('cast', 'maul_cast')),
    ('People', 'Musk in Master Chief armour, anime Cortana hologram', 'halo_cast.py', ('frame', 'halo_no_no', 27.2)),
```

## Moved 3 Dec 2026 (tool audit stage 2)

| Open water under the sea at dusk, painted by view direction for ANY moving camera (Flying Whales opener): flat bands deep navy to bright blue with hand-cut edges, a warm glow dome on the sun's side, the surface from below (ripple shapes fixed on the water, the gold window overhead, a hard far edge), swaying light shafts, drifting specks, bubble streams from given points, a fish shoal that scatters from given bodies, `haze(d)` distance fade | `source/flying_whales_under.py` (`compose(cam, t, sprites, blowhole, since, pod_key)`, `set_pod`, `water`, `HAZE`) | `python3 source/flying_whales_under.py sheet OUT.jpg`; `python3 source/benchmark.py flying_whales_under OUT.jpg` | about 1 s a frame at full size (2 s with `ss=2`) |
| Offshore oil rig (Jackdaw-style) in 31 breakable pieces at real size, painted flat through one locked camera: yellow jacket legs and X bracing, three deck storeys each in two halves (open cellar with pipes and lifeboats, clad mezzanine with the JACKDAW board, top deck with lit windows), crane, derrick, stacks, modules, stair tower, helideck on its truss with the orange chute, walkway stub, flare boom with a flickering flame, foam at the legs. A piece moved by `xf` is repainted in perspective; anything below the sea is cut off | `source/flying_whales_rig.py` (`draw(base, t, xf, gone, extra)`: `extra` sorts other sprites (whales) in among the pieces by distance; `PARTS`, `PARENT`, `part_box`, `rot`, `FLARE_TIP`, `flame`, `foam`) | `python3 source/flying_whales_rig.py sheet OUT.jpg` (whole, numbered pieces, a break test, close-up); `check` (line check) | about 8 s to paint the whole rig once, then cached; a moved piece about 0.2 s |
| Flight paths for flying creatures in metres, for one locked camera (Flying Whales rig scene): smooth curves through waypoints, the key moments (surfacing, each hit) pinned to times, speed changing evenly between pins and checked never to drop into a hit; the pose follows the path and banks by the pull of the turn (upside down over a loop); a hit test lists every rig piece each body touches, and when, against a planned list | `source/flying_whales_paths.py` (`KEYS`, `HITS`, `KNOCK_ONS`, `pos`, `vel`, `pose`, `span`, `SURFACE`, `contacts`) | `python3 source/flying_whales_paths.py sheet OUT.jpg` (the paths through the camera and from above, with times), `speeds`, `contacts` | instant; the hit test about 2 s |
| A structure wrecked piece by piece (Flying Whales rig): each hit from the hitters' paths knocks pieces loose (thrown the way the hitter went, tumbling, falling, splashing into the sea and sinking under the waterline, never standing on an end), holes others, bends others; pieces ride what they hang on; the whole thing tips and slides under; a 2-frame freeze and a camera jolt on each hit; every effect timed from the hits | `source/flying_whales_wreck.py` (`story`, `rig_state`, `effects`, `shake`, `shift`, `Fall`, `check`) with `flying_whales_rig.draw(swap=...)` | `python3 source/flying_whales_wreck.py table` / `check` | worked out once at start (1.5 s); about 5 s a full-size frame with everything |
