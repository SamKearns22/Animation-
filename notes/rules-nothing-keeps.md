# Rules nothing keeps by itself (24 Dec, from the remaining-checks chat; opens `notes/archive/rules-into-tools-job.md`)

Counted from the films' notes tables ("seen before", repeats) and today's reading of the code. Worst first. "Silent" = the tool says nothing when the rule is broken.
**Two things stand in the way of nearly every row:** (1) House of Commons and Patriot Christmas draw with a renderer of their own, so nothing in the shared render or `finish.py`
reaches them unless they call it (Patriot Christmas's final has no clipping record at all); (2) a film made from its plan (`film_plan.py`) sets `PROP_SIZES=[]` and has no `DRAWN`, so
"real sizes" and "head moves" answer "did not run" on every new film.

| # | Rule | Sam had to say it | Nearest tool | What stands in the way |
|---|---|---|---|---|
| 1 | Nothing passes through anything: a prop, another person, his own arm through his own clothes (17, P10) | GTA 20 Nov; Open Wounds 26 Nov; Patriots 5 n29, n37, n40 ("I've mentioned arm clicking like 3 times now"); Huang-derful 24, 55, 61; Coplifting; Vetoed 7, 8 ("the clipping errors seem ceaseless"); Patriot Christmas 34 | `cover.nearest`, `world.py` | who is in front is kept in the drawing on plan films only; through-things are judged after the render, never refused or moved while posing; own renderers skip both |
| 2 | Acting big enough, and a face for every person on every line, silent ones too (96, 74) | Blessed 32; Patriots 5 n26, n32 to n35 ("weak acting"), n51; Patriot Christmas 13, 20 | `actingset.py`, the plan's lines | silent: a person with no face or move for a line is drawn at rest and nothing says so (acting chat's: send it to them) |
| 3 | The one the shot is about is big enough on a phone (10, S1) | Vetoed 11, 12, 13 (three times); Birthday 3 | `film_plan` prints face sizes | silent on size against his last film. Sam said N to a tool for this on 18 Dec (`notes/archive/vetoed-lessons-job.md` 7): ask before building |
| 4 | Nothing appears, vanishes or jumps in the middle of a shot (6, M1) | Open Wounds 15; Huang-derful 15; Vetoed 5, 14, 15; Patriot Christmas 24, 32 | `film_plan.faults` says it for people | people only, plan films only; props, set pieces and lines on a face are not covered; the pop finder went off every video on 24 Dec (Sam: "Y, unless it can be made to work properly"): this row, built into the plan and the drawing, is how it is made to work |
| 5 | Everything its real size, props and clothes (O4, 104) | Huang-derful 57 (hat); Vetoed 1, 9, 10 (pistol, bottle, tie); Commons 12 (the box) | `sizes.py` | a list each film must fill in; a new film's is empty; nothing says "no real size known for this" |
| 6 | A move takes the time it takes; feet never glide (M2, 102) | Open Wounds 13, 22 (the pounce); Blessed 32; Vetoed 3 (the walk-in) | recorded moves; `moveplan.py` | stride and path speed are not tied for a typed path; `moveplan` is opt-in |
| 7 | A nod or lean is seen but never comic (92) | Open Wounds 23.1, 24.1, 26 | `movesize.py` | measures old-kit people only; the head move itself has no limits in the flat kit |
| 8 | A pose carries over a cut | Patriots 5 (2 to 3, 3 to 4); Patriot Christmas 26, 28 | acting chat's work today (changes carry over the cut) | plan films only; ask them what is left |
| 9 | A hand is on what it holds or rests on, for the whole touch (78, 98, 41) | Open Wounds 19; Patriots 5 n27; Disgraced (hands beside the armrest); Huang-derful 27, 61 | `touching.py`, `sitting.py` (old kit); `flatprop.py` | the touching tool places hands on old-kit people only; the flat kit does not say when a hand cannot reach |
| 10 | House style: flat 2D, circle hands, one line (S3) | Huang-derful (the opening); Patriot Christmas 2, 3, 5, 7 (children's eyes) | plan films draw flat by default; `flat2d.py` at the send | speaks only at the send; a new kind of person can still be given eyes or mouth of its own |
| 11 | Start from the approved version: the same face, lens and set as last time (28) | Huang-derful 39 (Trump); Patriots 5 n46; Birthday 3, 4; Patriot Christmas 10 | `kitlist.py`, the catalogue | filled by reading; nothing compares the new drawing with the approved one |
| 12 | Hair and head from the photos; a bald head is not a big one (97, 20) | Blessed 1, 2, 29; Huang-derful 20 (given 16 Nov too); Commons 20 (glasses) | `likeness.py`, `blocks_face` | run by hand, front on only |
| 13 | One light and one set of sizes for one place, from every camera (1) | Patriots 5 n43, n44, n47, n48 | the plan's one place (places chat today) | sizes: kept once a place is in the plan. Light: nothing |
| 14 | Words and props read at phone size (18, O3) | Vetoed 9; Patriot Christmas 14, 22 | none | nothing knows a prop's words or how big they come out |
| 15 | Clothes beside a real photo before Sam sees them (104) | Patriots 5 n3 to n5; Open Wounds 24.4 (the tie ridge, twice); Vetoed 1, 2 | `garmentcheck.py compare` | by hand; not run on Patriot Christmas |
| 16 | Eyes on whoever they speak to (43) | Patriot Christmas 19; Disgraced 2 | acting chat's work today | plan films only |
| 17 | A fix is compared before and after at the moment he saw it (105) | Dumbsday (three finals with beard faults) | `fixcheck.py` | by hand: 9 notes on 2 films, none of Patriot Christmas's 37 |
| 18 | A fresh pair of eyes on anything new (89) | asked 9, 14 Nov | `critique.py` | by hand: skipped on Birthday, Dumbsday 2D and Patriot Christmas. It named Vetoed's bottle ("reads as a tube, no cap, label or neck") on 17 Dec, before Sam did, and nobody acted on it |

**About how Claude works; no drawing tool can hold them:** the board before any movement (11), the beat sheet and acting notes agreed first (74), learn-first offers (86), crowd ways offered
(94), every sound asked for in one message (26), notes restated before fixing (87), plain words to Sam, never saying chats are long (the cost watch still tells a chat to say it: with the
"picking up a chat" chat).

**Kept already, unasked (leave alone):** who stands in front on a plan film; swears (`finish.py`); one loudness; captions; no old file standing in for a failed render; a small fix spliced, not
redrawn; a stand-in or borrowed head refused; a broken tipped head refused; a prop kind with no photo refused.

## After the rules-into-tools job (24 Dec): who keeps each row on a film made from its plan
- **Kept unasked, and said when it cannot be:** 1 (through things: `physical.py`; the arm through his own chest is told), 2 (told: `playing.acting`), 4 (props, chairs, acts, people), 5 (`physical.sized`), 6 (walks; an act's way is told),
  7 (`film_plan.nod_size`), 8 and 16 (`playing.py`; up and down were swapped until today), 9 (`physical.let_go`, `reaches`), 10 (plan films draw flat only), 11 (people: `blocks_people.as_before`), 13 (sizes: one plan).
- **Said, never kept:** 3 (face sizes beside films he liked), 14 (`physical.readable`: letters under 24 dots; words on a held thing: no kit thing has words yet).
- **Still rests on Claude:** 12 (likeness and hair by eye), 13's light, 15, 17, 18.
- **Films with their own renderer (House of Commons, Patriot Christmas) are reached by none of this.**
