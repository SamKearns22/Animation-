# First Strike: Pete Hegseth, his clothes, his toys and his joy (28 Dec; one of five side chats)

Read notes/first-strike-parts.md first (rules for every part), then notes/first-strike-beats.md shots 3 and 5, notes/first-strike.md "What we draw", notes/blocks-faces.md "How to draw a new face" and its verdict on the look, guides/acting-set.md.
**State:** DONE 28 Dec, proportions mended after Sam's two notes (below), clip sent to him, every check clean; waits for his word on it: head, suit, two toys, two joys and both moves, proved in a clip. "For the film" at the foot is all the main chat needs.

## From Sam, 28 Dec, in this chat (after the practice clip)
- **His recordings** ("Hesgeth dialogue including one final line, God Bless America."), saved untouched in source/audio/: first-strike-sam-lines-1-2, -lines-3-4, -line-5, -line-6, -line-7-new (.m4a). Heard: 1-2 "The United States was seconds away from a Cuban drone attack that would have levelled the entire east coast." 3.8 to 11.7 s, "This was the most dangerous moment in our nation's history." 12.6 to 16.7 s; 3-4 "Luckily, we have taken action." 3.8 to 7.1 s, "This morning, we have stopped the threat of Cuban weapon supremacy." 8.3 to 13.1 s; 5 the school trips; 6 the terrorists "neutralised"; 7 NEW, the film's last line: "God bless America."
- **Note 1:** "I like it but the proportions of everything seems off, especially in comparison to prior films"
- **Note 2:** "everything should be normal and logical, proportioned, and not a caricature of objects and people. We don't want to cross over into that overemphasized AI look, and we're aiming for a much more understated look, like we've done for our previous films. I wouldn't want our house style to lead us in this direction at all."

**What was wrong, measured with his head's height as the ruler** (Press Secretary, Midterminal, Vetoed, Milburn, Christmas Preach; sam-6 and sam-7):

| | before | finished films / photo | now |
|---|---|---|---|
| hand across | .27 | .16 to .20 | .20 |
| tie at its widest | .20 | .08 to .17 | .13 |
| toy missile | 25 cm, longer than his head is wide, and swelling up to 1.4 times | a toy a hand can hide half of | 17 cm, at most 1.12 times |
| elbows while playing | out at shoulder height, like wings | hanging | hanging (blocks_people `elbows`) |
| swoops and loops | up over his head | small | shoulder to chin |
| chin to the lectern's top | .8 to 1.0 heads | 1.4 heads (press-secretary; sam-7 1.45) | 1.45 with the lectern at `high 1.0` |
| suit check, collar, sleeves, neck, grin, bounce | bold | quiet | all brought down |

**Why it slipped:** I checked him beside photos and in his own room, never beside a finished film; the clip was sent on that. Sizes were in true metres (a 1.15 m lectern, a 25 cm toy), but our heads are larger than life (33 cm), so true-size things bury him or look huge beside him: size a thing by his HEAD, as in the finished films.

## What to draw
1. **His head,** traced from photos into references/faces/hegseth (4 or more front or three-quarter photos from several sources; `python3 source/wikifetch.py search "Pete Hegseth Pentagon 2026"` lists a dozen free ones; Sam's are references/first-strike/sam-6 and sam-7). What a stranger knows him by, from Sam's photos: dark hair swept straight back and high, greying at the sides; heavy, low, straight brows; a square jaw with light stubble; narrow eyes with lines beside them. House finish, deadpan at rest. Check each photo is him (`source/whophotos.py`).
2. **His clothes, new** (rule 104, beside sam-6 at full size): dark check suit, white shirt, navy tie with red and white stripes, a pocket square striped like the US flag, a small lapel pin, a dark watch. In story/first_strike-people.txt he is **H** (1.83 m, athletic); take out the template's two people.
3. **Two toys** (source/toys.py), real toy size, chunky and bright, held in a fist: a toy missile about 25 cm long, and a toy drone, a little cream copy of the Cuban one (references/first-strike/sam-4). Our own design, no brand.
4. **His joy, at two strengths,** as looks of his own in his trace: `toy` (shot 3) and `toy big` (shot 5). Sam: "increased levels of childlike enthusiasm, big 'playing with toys at Christmas' energy. Big 'here comes the aeroplane' as someone feeds a baby vibes." Wide open delighted smile, brows up, eyes on the toy. NOT crossed eyes, not mad, not leering: innocent joy, which is what makes it awful. It must still read while he talks.
5. **The flying,** as a move the film can call with times (rule 102; source/moveplan.py's MAP, or a new plan word if you can give every film one):
   - shot 3, `aeroplane`: one arm up, the missile in slow, coaxing up-and-down swoops towards us, as you bring a spoon to a baby; eyes and head follow it; the other hand rests on the lectern's top edge; a dive on a given word.
   - shot 5, `toys big`: bouncing on his toes, missile in one hand chasing the drone in the other in quick loops, shoulders up, breathless; the missile hits the drone on a given word; then a held, happy, silent second.
   **Both hands are always in sight above the lectern (its top is 1.15 m up). Nothing he does may look sexual: the toys fly in arcs and loops in the air out in front of him and to the sides, never pumped to and fro in one place, never at his mouth or low behind the lectern.**

## Prove it
A 5-second clip in the house look (source/practice.py) of both moves behind a plain box the lectern's size, with a mouth talking (any take will do), looked at in motion at phone size and mended before you say done.

## For the film
**See it:** `notes/first-strike-pics/hegseth-toys.jpg` (both shots, 1080x1920 paper look) and the 6.6-second practice clip `animations/first-strike-hegseth-practice.mp4`. In the real press room. Made by `python3 source/hegseth_proof.py final OUT.mp4 --nostamp` (add `--small` for half size) from story/hegseth-proof-{people,places,plan}.txt.

**People file** (in story/first_strike-people.txt already): H, `head: house hegseth`, `body: 1.83 m, build athletic, man`. His suit, tie, flag pocket square, pin, cuffs and watch come by themselves with the head.

**Plan lines to write** (story/first_strike-plan.txt; the main chat's file, so not written there by me):

    shot 3   H face: toy | toy from line 3 end              (the second half keeps the open grin once he stops talking)
             H hand L: on the lectern .30          (with the lectern at `high 1.0`, below)
             H plays: aeroplane | dive from "action"
    shot 5   H face: toy big | toy big from line 6 end
             H plays: toys big | hit from "neutralised"

- The main chat had already written both `plays:` lines when this page was finished. **Still to add there:** the two "from line N end" halves (without them his mouth shuts into a small smile when he stops), and the .30, which keeps his hand clear of the paper cup.
- The practice clip is in the real press room with its reporters, so what it shows is what the film draws.
- **The room** is the main chat's own (lectern `high 1.07`); the practice clip uses a copy of it.
- `plays:` moves his arms, toys, eyes, head, bounce and shoulders. While it is on, `looks:` and arm lines are ignored for him; he looks at the toy, and to us at the end of `toys big`.
- After `hit` the drone goes up and tips over, the missile stops, and he holds, grinning, till the shot ends. Leave at least 1 second.
- "neutralised" is now in the shared list of spoken sounds, so his mouth shapes it rightly.

**Seconds a drawing:** about 4.5 at full size in the real room, reporters included, with the machine's four jobs side by side (17 each on its own); 24 drawings of the film are 2 seconds.

**Rule on his hands, built in:** `python3 source/toys.py check` measures every drawing of both moves, bounce and shoulders counted: both hands above the lectern, toys clear of his mouth, out to the sides, never to and fro in one place. It passes.

**What it can't do**
- He plays standing and facing us only (a slight head turn is fine). From the side or back his hair has no grey in it.
- The toys are drawn from the side and a little above, never pointing straight at us: the aeroplane comes towards us by growing and dipping.
- On his toes, his whole body hops; his feet are not drawn bending. The lectern hides them.

**Shared files I added to** (small, nothing taken away): source/film_plan.py (the plan word `plays:`, looks with a two-word name, the other hand's rest while playing), source/blocks_people.py (a traced head with its own blocks_NAME.py brings its clothes by itself), source/proprows.py, source/physical.py, source/sizes.py, references/props.txt (the two toys), source/data/sounds.json ("neutralised"), source/cover.py, source/world.py (next lines).

**A false stop mended:** the clipping check said "H legs is drawn over the lectern: not sendable" in shots 3 and 5 of the film itself. Nothing was wrong in the picture: it counted black outline dots of a reporter as his hidden shoes. source/cover.py `_ray_over` now ignores outlines, as its sister `_over` always did; legs painted over the lectern on purpose are still caught (110,000 dots). And source/world.py now reads a part nearer the lens than his middle at the height the picture shows it for ITS distance: the hand resting on the lectern had read 4 cm sunk in the wood. A hand sunk 7 cm on purpose is still caught.

**Choices made:** drawn as satire of a public figure, from news photos, in our own drawing. The toy missile is stubby, white with a red nose and fins; the toy drone is a small cream copy of the Cuban one with a plain blue badge, so a stranger links it to shot 1.
