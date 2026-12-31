# Auld Lang Syne, the part "protest": Trafalgar Square on New Year's night

## Where it stands (31 Dec, second account)
- **NOT DONE when this was saved (stopped, 15:23):** the clip is not in `animations/parts/` and nobody has watched it; the check of her sign on all 68 frames had given no result; the clipping check has not run.
- **Sam, in this scene's own chat, 31 Dec:** "I want this scene based off the characters and crowd from Power Crime Action." and "You can rebuild the crowd from scratch but keep the crowd mass, make sure you include the same cop and lady protestor with the sign, just remade". Done that way; it replaces the invented protesters of the morning.
- **Picture:** `notes/auld-lang-syne-pics/protest-group.jpg` (sent to Sam). **Small clip:** `animations/parts/auld-protest.mp4`, 68 drawings, 12 a second. Make it again: `python3 source/auld_protest.py final source/data/auld_protest-small.mp4 --small --nostamp`.
- **What happens:** to 2.83 (a beat of the song) everybody, the Gallery and the fireworks; then the same spot nearer: the lady and the senior officer side by side. All sing and sway, police too. No arrest, no guns.
- **Parody, our own drawings:** the officers who arrested her sing in the New Year beside her.

## Who is who (from the old film, animations/power-crime-action-vertical.mp4)
oldlady: her pink frock, white curls, big round glasses striped pink and white | senior: the officer in the blue sunglasses | walter: the man in rust, the FREE PALESTINE board in front of his face | hassan: maroon, dark glasses | idris: mauve, long grey hair, keffiyeh | desmond: tall, bald, mauve-grey over pale blue |
graham: the teal jumper | leonard: beige jacket, glasses | steward: the orange tabard | amina: navy, keffiyeh | jenkins: ginger, black body armour, no gun | bobby, constable (arms folded), sergeant, policewoman: the long yellow coats.
**The crowd:** 83 more behind them, `ROWS` in `source/blocks_auld_protest.py`: rows of mostly older people on folding chairs, coats in the old film's colours, keffiyehs, FREE PALESTINE and CEASEFIRE NOW boards, and those who stand at the back under big flags all flying one way.

## Her sign (Sam's rule)
I OPPOSE / GENOCIDE / I SUPPORT, and nothing else is lettered in any file: the card is blank below, and walter's board hides the blank part. `python3 source/auld_protest_sign.py` proves it on all 68 frames (0 dots may be seen), and that it can see (without the board it finds thousands). Run it again if the camera,
she or walter is moved; both views stand on one spot, so what is hidden from one is hidden from the other.

## Chosen without asking
- Two views where the running order says one shot (a wide one, then nearer from the same spot, cut on the beat).
- The board man's face stays behind his board, as in the old film.
- Added to the old film's square: lit windows, night, the column's foot and a lion at the right (the old film showed them looking the other way).

## For the film
- Files: `source/auld_protest.py`, `story/auld_protest-plan.txt`, `-people.txt`, `-places.txt`; clothes, signs, flags and crowd `source/blocks_auld_protest.py`; the square `source/places_auld_protest.py`.
- The crowd is drawn once for each view (2 minutes for the wide, 7 for the nearer) and kept in `out/`, which is not on GitHub: a new chat draws it again by itself. Never run two such draws at once: they use up the memory. A drawing then takes about 40 s at full size, a few seconds small.
- `arms: placard | aloft | stick`; `holds: both oppose | both free | R flag`; crowd only: `board`, `tall`.

## Plan extras (rules 24, 26, 28, 100)
| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage |
|---|---|---|---|---|
| the fifteen from Power Crime Action | NEW, story/auld_protest-people.txt, blocks_auld_protest | - | flat, front on | drawn |
| the crowd, its boards and flags | NEW, blocks_auld_protest.crowd | board 56 x 34 cm, flag 108 x 64 cm; 1x | flat cards, front on | drawn |
| her sign, the FREE PALESTINE board | NEW, blocks_auld_protest | 47 x 54 cm, 78 x 37 cm; 1x | flat | drawn |
| Trafalgar Square at night | NEW, places_auld_protest | Gallery 136 m; 1x | references/power-crime-action | drawn |
| fireworks | KNOWN, source/fireworks.py | - | - | drawn |
