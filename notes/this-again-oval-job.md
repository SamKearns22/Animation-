# This Again…, part A: the two men and the Oval Office (shots 1 and 8)

**Done, 2 Jan 2027.** Pictures: `notes/this-again-pics/oval-shot-1.jpg`, `oval-shot-8.jpg` (1080 x 1920, paper look). Moving: `notes/this-again-pics/oval-practice.mp4` (small, silent, 10 s: shot 1 is 0 to 5.5, shot 8 is 5.5 to 10; made-up timing).
Drawn by its own small film, so nothing of the main plan is touched: `python3 source/this_again_oval.py stills DIR 1.5 6.85` (20 s a picture).

## For the film: what the main chat copies
**1. Into `source/this_again.py`, straight after the `film_plan.film(...)` line** (both men turned a little in, all through; without it they face us square on and his eyes no longer meet the missile):

    import blocks_hold                   # noqa: E402
    blocks_hold.turns(FROM_PLAN, dict(hegseth=[(-1., -.7, -.5)], trump=[(-1., .6, .25)]))      # noqa: F821

**2. Into `story/this_again-plan.txt`.** People and place are already in `story/this_again-people.txt` and the block `# place: oval` of `story/this_again-places.txt`.

    ## shot oval 1: to TIME
    view: oval desk
    people: trump, hegseth
    trump: at -0.03 6.62, faces us
    hegseth: at 0.63 5.55, faces us
    trump sits: 0.46, slumped
    hegseth sits: 0.81
    trump hand R: on the desk .13 .05
    trump looks: down | at hegseth from "Hey"
    trump face: listless
    hegseth plays: toys sat
    hegseth face: intent

    ## shot oval 8: to end +.9
    (the same lines again, whole, but `trump looks: at hegseth`: the other shots come between, so nothing carries over)
    trump shrugs: slight at "Eh"

- The lines: `line 1 hegseth: Hey, Democrats get in tomorrow. What do you want to do today?` and `line 2 trump: Eh. Let's just have a normal day.` Mouths, blinks and brows follow Sam's recording by themselves.
- Any length works: the toys never stop and nothing is tied to a time but the shrug, which is tied to the word.

## What is new, and its numbers
- **`plays: toys sat`** (source/toys.py): one sweep of the plane every 1.55 s, fast through the bottom, slow as it turns over; the missile noses after it; eyes and head on the missile always. Both hands 25 cm or more above his seat, no toy within 15 cm of his mouth (`toys.py check` measures it).
- **`sits: H, slumped`**, **`shrugs: slight at TIME`** (source/film_plan.py, blocks_people.shrug): .8 s, a hand on a desk stays put.
- **Looking at somebody while either is sat** now goes by how high they sit (Trump looked level at a man 30 cm above him: both were measured standing).
- **An arm laid on a desk** has its own line all the way round (it ended in a jagged edge with a scrap of ink beside it). Every film gets this.
- Looks: trump `listless`, hegseth `intent`. The desk: `top bare` (no telephone: Hegseth would be sitting on it). The flags stand a little to the sides of where Auld Lang Syne had them, so the plane flies against plain curtain most of the way.

## What it cannot do, and what to know
- Trump's left hand is in his lap, out of sight behind the desk.
- The plane turns over in one or two drawings at each end of its sweep: seen still, there it is thin.
- Trump's eyes start down on the desk and lift to Hegseth on "Hey"; in shot 8 they are on him from the cut.
- **Changed after the first hand-over (2 Jan, 09:45 UTC): Trump's mark is `-0.03 6.62` and his hand `on the desk .13 .05`** (at 6.5 his tummy was 11 cm inside the desk top: hidden, but the clipping check stops a film for it). Both pictures now pass it.
- The plan reads clean but for one line in the practice, "hegseth's left hand jumps": only because the practice puts the two shots side by side.
- Subtitles fall on the desk and Hegseth's legs, clear of both faces.
- After joining the main line (2 Jan, 09:20 UTC) the shared places file could not be read: nobody had registered `tehran` and `moab desert`. The main chat added the import lines at the same time as I did, and those are kept; the oval picture is the same dot for dot after the join.
- Each place's block in story/this_again-places.txt reads; the template's `office` view was taken out of it.
- **Sam, 2 Jan: "Trump 3/4 face doesn't look right in terms of proportions ... doesn't adapt to the individual".** He was right: every turned head was the front drawing slid by one rule. Trump now has his own (`three` in references/faces/trump/trace.py), measured on the photo Sam sent; nothing in the plan changes. Hegseth still has the general one.
- His shut mouth had lost its line whenever his head also nodded (my bug in the new head, mended in blocks_face._slid); `listless` turns its ends down more.
- **Hegseth's turned face is passed as it is** (Sam, 2 Jan, asked whether to redo it: "Actually his turned face looks amazing here."). Leave it alone.

## Sam's notes on the animatic (2 Jan, passed on by the main chat), done in the film's own plan
- **"Currently Hesgeth needs a lap. Currently his torso just meets his legs in a flat way. I think our sitting kits know how to do this?"** They did, for crowds on benches only. Now everybody sat facing us has one. Sam: "The lap doesn't look great": it stays as it is for animatic 2, and the whole kit job goes to his other account (notes/lap-kit-job.md). I said no photo existed: there was one, references/sitting/legs-dangling-from-desk-edge.jpg.
- **"Have Hesgeth more focussed on his toys in this scene, following the plane around with his eyes"**: eyes lead, head a beat behind, all the way round (they were on the missile).
- **"he can be looking at Trump in the final scene"**: shot 8 is `hegseth plays: toys held` and `hegseth looks: at trump`; toys still, face turned and down to him. So shot 8 no longer opens on shot 1's drawing.
- **Hegseth's head can now turn either way, whichever way his body faces** (`head_own`).
