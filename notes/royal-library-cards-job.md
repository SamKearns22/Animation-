# Kit job: rare Pokemon cards, a card binder and a royal library (its own chat, Opus, high; Sam's go, 26 Dec)

## 27 Dec: Sam's 16 cards put in the binder (still pictures)
- Sam sent a sheet of 16 finished cards and asked for them in the binder. They are laid in as they are, one to a pocket; Charizard and Kangaskhan, from `pokemon-cards.jpg`, fill the last two of the 18. No Arceus (his joke, 27 Dec). No character was drawn new.
- Pictures: `charles-binder-full.jpg` (the King and his binder), `binder-close.jpg` (the open binder from above), in notes/royal-library-cards/.
- **In the films too, since 27 Dec afternoon:** an open `card binder` (first 0) draws these 18 (`cards.HIS18`, cut from binder-close.jpg into references/props/royal-library-cards/his-18-cards.png). First used in Christmas Preach, shot 6b. A binder held in the hands, and one with a leaf turning, still have the old mix.
- Not done: the cards have not been matched to real cards and their prices.

## Sam's note, 26 Dec (second message): "check your work. Add Charles looking calm and satisfied towards his collection. Please make the cards actual very rare cards from Pokemon TCG."
- **Charles: done.** `head: house charles`, new look `content` in his trace file, `looks: reading` (head bowed to the case), one hand on the case; story/library_test-*.txt, view `collection`.
- **Real Pokemon cards: held back on 26 Dec; that no longer stands.** Sam's go, 27 Dec: Charizard, Blastoise, Pikachu, Kangaskhan and a shiny Arceus, for the joke that a king treats children's cards like the Crown Jewels; drawn (`source/cards_poke.py`) and passed ("Yes!"). The King never owns the Arceus. How such characters are drawn: CLAUDE.md, "Our films are parody". Fifteen more were drawn on 27 Dec, then taken out without Sam's yes; their whole file (`cards_poke2.py`) is not in the project, but is in the record of the chat session_01J1JB7Wx3zqjBE17431nJ8a at 12:24:52 UTC. On 26 Dec our own five were made rarer instead: Cindermoth first printing (stamp with a 1), Tidebell full picture, Lampowl black and gold, Goldhorn gold trophy with laurels, Mosshog silver foil. Pokemon's characters may go on the cards as part of a film's joke, in our own style, never as a copy of a real card's printed picture (Sam's Y, 27 Dec).
- **Checked, found and fixed:** a binder or card held by someone seen from behind was drawn through their back (now laid down first: `blocks_flat.CHEST_WIDE`); two zip pulls on the binder's outside; a shut binder and a cased card counted as the size of an open one and a bare one (`sizes=` in places_library, read by places, physical, proprows); jagged edges on the ivory and the glass light; a side-held card too narrow to read.
- Looked at from the front, side and behind. Head-shake frame still dot for dot the same.
- Pictures: `charles-and-his-collection.jpg`, `charles-close.jpg`, `rare-cards.jpg` in notes/royal-library-cards/ (`photos-and-ours.jpg` shows the first card designs).
- Left: the binder tucked under an arm is not drawn.


## BUILT, 26 Dec (chat 1). Waiting for Sam's look
- **The first five monsters are our own** (names, shapes, colours, card back and binder emblem invented here): Cindermoth, Tidebell, Lampowl, Goldhorn, Mosshog. The card photos are for a card's size, layout and case only. Pokemon's characters may go on the cards as part of a film's joke, in our own style, never as a copy of a real card's printed picture (Sam's Y, 27 Dec). Sam told in the chat.
- Pictures sent: `notes/royal-library-cards/photos-and-ours.jpg`, `notes/royal-library-cards/whole-scene.jpg`.
- Files: `source/cards.py` (cards, cases, binder, as lists of flat shapes; also in a hand), `source/places_library.py` (the library's pieces; cards and binder on things), `ready: royal library` + `cameras: ready` (views royal-library, royal-library-case) in `story/ready-places.txt`.
- In a plan: `A holds: R slab cindermoth shown` (cased, turned to us; without `shown` we see its back) | `R card tidebell` | `L binder` | `both binder open shown`. On things: `rare card: at X Z, depth D, card goldhorn, cased 1, lies stands`; `card binder: at X Z, depth D, lies open, page 0.3`; `ebony case: ... shows cards`.
- Test clip: `source/library_test.py` (plan clean, 13 things named, no CANNOT TELL). Head-shake frame at 1.2 s dot for dot the same before and after.


**Sam's words, 26 Dec:** "In fact, find prop photos for rare Pokemon cards, a UK royal literature library/archive, a beautiful Pokemon card collection binder", then "And build them". (Just before: "N, wait for screenplay that needs them", about photos of a mug, phone, paper and the like: leave those.)

**Photos: found** (`references/props/royal-library-cards/`, registered in references/props.txt):
- library: the real Royal Library at Windsor Castle (festival.forarthistory.org.uk, "Visit the Royal Library at Windsor Castle"). Oak bookcases floor to ceiling, old leather books in browns, reds, greens and gold; an iron-railed gallery of more shelves above; tall bright window recess; black ebony cases inlaid with ivory leaves, glass tops, open manuscripts inside; carved black chairs in dark red leather; a clock; upright panels of round miniatures; red patterned carpet on boards
- cards, each in its grading case (luxe.digital, "most expensive Pokemon cards"): Charizard 1st edition 1999, Blastoise 1999, Pikachu Illustrator 1998, gold trophy Pikachu No.1 1997, Kangaskhan 1998
- binder: two open nine-pocket pages full of cards (bleedingcool.com, Vault X review); a red leather one closed, and empty pockets with the zip (pokemondeal.com)
- Wikimedia Commons and Openverse refused with "too many requests", Royal Collection Trust's own pages refuse automatic reading: do not try to get round either. If one more view of the library is needed, search news pages.

## Build (flat 2D house style: guides/satire.md "The look", read first; one flat colour a shape, one thin line, no gradients; a card's shine is hard-edged flat shapes)
1. **Rare cards:** the five, each its own simple flat picture that is known at phone size by its creature, colours and layout (yellow border, picture box, name bar), never a pasted photo; small print as ruled marks, only the name in letters. Card 6.3 x 8.8 cm; grading case about 8 x 13.5 cm (look both up, put them in source/sizes.py). A bare card and a cased one. HELD in one hand (`holds: R card`, beside mug and phone in source/blocks_poses.py HELD; the plan picks which card), shown to us and seen from behind (blue back); also lying or standing on a surface as a set piece.
2. **The binder:** beautiful: dark red leather, stitched edge, gold tooled lines, a gold ball emblem, gold zip pull (my choice, from the photos: tell Sam). Closed and held by the hand or under the arm; open, held in both hands (its pages towards him, or turned to us); lying open on a table, two pages of nine pockets, a page that turns if it comes cheaply. Cards in it are the five above and quieter ordinary ones, no two neighbours alike. Real size looked up.
3. **The royal library:** a new places module, `source/places_library.py`, with the pieces above, each `@piece(...)` with `Fr` from places_furniture (see source/places_estate.py for how), and a READY ROOM in `story/ready-places.txt` (`ready: royal library`) with two cameras: one wide, one across a glass case. One plan in metres, true from any camera. A glass case can show cards or manuscripts (`shows cards`). No royal arms, no joke, no words Sam has not given.
4. Test clip NOT needed: one still of each, then one picture with a person in the library holding a cased card and the binder open on the case. Look at phone size and full size beside the photos (rule 104), clipping and sizes clean; `python3 source/film_plan.py faults` on the small test film. `source/proprows.py` must name them all with no `CANNOT TELL`.
5. Send Sam ONE labelled picture (photos above, ours below) and one of the whole scene. Say what was chosen. Ask only about these drawings. Where they will be used is his; if it is Christmas Preach, its main chat has that.

## Limits
- Christmas Preach's main chat has that film open: do not touch its plan, places or notes. Small edits in shared files (blocks_poses.py, sizes.py, props.txt, ready-places.txt), merge the main line often. Nothing existing may be drawn differently: one frame of the head-shake film dot for dot the same before and after.
- At the end: rows in guides/kit-catalogue.md, this page, notes/next-jobs.md, the main line.
