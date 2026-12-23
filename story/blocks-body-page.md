# blocks-body: the page a notes round reads (python3 source/page.py blocks-body; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## blocks_body.py (1133 lines)
- 28: HERE (data)
- 30: INK (data)
- 34: `_lib` 
- 44: _L (data)
- 50: `unit` 
- 55: `Rx` 
- 60: `Ry` 
- 65: `Rz` 
- 70: `ortho` 
- 75: `between` The smallest turn that takes direction a to direction b.
- 86: `dk` 
- 91: BONES (data)
- 92: B (data)
- 93: PARENT (data)
- 97: SG (data)
- 98: GRIP (data)
- 102: TORSO (data)
- 109: MAN (data)
- 110: WOMAN (data)
- 111: SK (data)
- 112: CAST (data)
- 129: FACE (data)
- 132: `frame` A standing frame, arms hanging. Bones named in k are given as 3x3 turns.
- 152: YS (data)
- 156: `class _At` The spine's point at a height (metres up the straight body from the hip joints).
- 165: `joints` Every joint (metres, the room) of `who` in frame F.
- 205: `two` The middle joint between a and b, bent towards pole; b comes in if it is out of reach. Returns (middle, b).
- 218: `reach` Bend a leg ('legL') or arm ('armR') so its ankle or wrist is at target (w: how much). Changes F's bones; the
- 243: PARTS (data)
- 245: PID (data)
- 246: NP (data)
- 247: GROUP (data)
- 248: JUMP (data)
- 249: OWN (data)
- 265: CHAIN (data)
- 271: `class Mesh` 
- 328: `bend` The line a-b-c with its corner rounded.
- 338: `along` 
- 343: `body_ring` The body's cross-section at height y: centre, across, front, half width, how far to the front, to the back.
- 361: `on_body` The point on the front (or back) of the body x metres to the person's left of the middle, at height y.
- 369: `ring_pts` 
- 376: `strip` A patch lying on a surface: pt(x, y) between xl(y) and xr(y).
- 383: `_hand` 
- 406: `_shoe` 
- 441: HEAD (data)
- 443: HH (data)
- 444: EX (data)
- 447: `class Head` The head's surface: pt(az, y) round it, at(x, y) straight onto the face; lift pushes out from it.
- 483: `_hairline` How far down the hair comes, going round from the front (a: degrees from straight ahead).
- 497: `_head` 
- 543: `_face` 
- 623: `_hair` 
- 671: `smooth_line` 
- 682: TH (data)
- 683: WEAR (data)
- 688: `shapes` The person's solid pieces. view: the way to the camera (the far arm and leg are drawn a shade darker).
- 781: `_clothes` What is drawn on the clothes: necklines, shirt front, lapels, tie, seams, belt, pockets.
- 840: RODS (data)
- 844: `rods` The body as rounded rods (from, to, radius).
- 860: `class Loose` A person's skirt, coat tails and ponytail, stepped through time: step(J, t) -> what shapes() draws.
- 996: `class Cam` at: where it stands; to: what it looks at; lens: how tall the picture is, in metres, at `to`.
- 1019: `draw` Everyone in one picture (RGB, at cam.ss times the size). people: joints from joints() (with J['loose']); props
- 1070: `_shadow` One soft flat shadow on the floor: under everything near it, smaller and fainter as the person leaves the grou
- 1102: `small` 
- 1108: `paper` The house look: laid on paper (the shared tool, unchanged).
- 1114: `turnsheet` 

(The shared code this film uses, 487 files, is mapped in story/blocks-body-page-shared.md: show and find search it too; do not read it whole.)
