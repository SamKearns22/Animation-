# The children (Sam, 29 Dec)

**Sam, word for word:** "The fixes look very good. 1. Our children look...not good." Then: "Our people look like people, our children look like Christmas elves."
A practice job on the kit, no film. The before picture: animations/children-before.jpg (5, 8 and 11 year olds; front, turned, side; faces under it).

## Where things stand
- **Rules that bite next:** Statement Three (house style first), 104 (beside real photos), 30
- **BUILT 30 Dec** (chat "children", branch `claude/children-kit`, which starts from `claude/magical-galileo-4lu9bl`). Before and after sent to Sam: animations/children-after.jpg
- **PASSED, for now. Sam, 30 Dec: "It'll do for now".** Use them in every new film. Not a full "good": if he raises the children again, start from what he says, not from this as finished
- **Needs Sam:** nothing
- **SWITCHED ON 2 Jan** (chat on `claude/children-switch-on`; `claude/children-kit` merged into the main line, nothing left on it). Every film drawn from now on gets these children. FINISHED: nothing to do
- **Looked at, 2 Jan:** the line-up matches what Sam passed. Stills before and after: this_again 12 (10 dot for dot the same; the two of Dubai differ only at its running children), patriots-2-new 12 (11 the same; one differs, only at the boy in the boat). Not checked: commons (minutes a frame). Kit tests as before: knee_one_shape still red, red on the main line without this too
- **Mended on the way:** `blocks_dubai` (built after the children) asked for the old one-age face, which no longer fits the bodies: now by age. `blocks_folk.head('boy')` with no age now refuses and says what to ask for
- **If redrawn, children change in:** This Again (Dubai, far off), patriots-2-new (the boy in the boat), auld_boats, patriot-christmas. The finished videos stay as they are
- **Branches, 2 Jan:** `claude/this-again-final` holds nothing that is not on the main line. `claude/dreamy-turing-samdxf` (sitting) waits for Sam in its own chat: not merged, not ours
- **To change them later:** `blocks_young.STYLE` / `ROUND` (how childlike the face is), `blocks_shapes.KIDS` (the body). Still to learn: bunches on a turned head
- **Not yours:** Keyboard Karen; Harry and Ron (their own traced heads); the neck of the grown-ups (his choice, never raise it)

## How it works now (30 Dec)
- **`source/blocks_young.py`:** `young(P, age, sex)` takes a finished grown-up head and grows it back; any haircut, nose, face shape, glasses, skin. `GROWN` holds the measured shares, `STYLE` and `ROUND` what is added on top for looks (most at 5).
- **The growth figures were checked and replaced.** From memory they were near for boys, but girls are further grown at every age. Now the 3D Facial Norms study (2,024 people of 3 to 40, https://stacks.cdc.gov/view/cdc/39061; read the PDF itself: a page reader garbled its charts into the tables). NOT from it, still from memory: skull height, ear, neck.
- **Asked for by age everywhere:** the stand-ins (boy_5 ... girl_15: face 'made-boy-5'), `blocks_folk.someone` and `folk` (crowds), a film's people file (`head: child 7`). The old 'invented-boy' and 'invented-girl' tracings are no longer used by these.
- **New cuts:** fringe (boys), bobfringe, longfringe (girls); `KIDCUT` is each age's own when nothing is said. **Bunches were tried and taken out:** on a turned head the far one lay on the face, so the kit can't draw them yet ("hair bunches" in a people file still gives a bun).
- **Side view:** its chin was one fixed number for everybody (`blocks_side.FLAT`); a child's head now carries its own (`P['side']`).
- **Body, `blocks_shapes.KIDS`:** longer legs, shorter trunk, neck as short as our grown-ups' (`blocks_young.body`), head drawn at the grown-ups' own scale, trainers (`trainers=1`, `blocks_flat._shoe`).
- **Looked at:** 8 children in four views; 32 mixes of haircut, skin, glasses, face shape, nose; jumper, skirt, sitting; a mixed crowd; the children of patriot-christmas load. Beside ten real photos (looked at only, not kept: stock pictures). Not looked at: children walking or in uniforms.
- Grown-ups: six builds, front and side, dot for dot the same. Kit tests: 1 passed, 1 red (knee_one_shape, red since 20 Dec).
- **Look again:** `notes/learn/body-kit/kidfaces.py` (heads, large), `kidline.py` (whole people on one floor), `kidsheet.py` (the before and after picture).

## Why they look like elves (measured: `python3 notes/learn/body-kit/facesize_table.py`)
Share of the head's own width, our grown man, our child of 5 to 11, and what the child should be (our grown man x how a real five-year-old compares with a real man):
| | grown | our child | should be, at 5 |
|---|---|---|---|
| head's height | 1.47 | **1.18** (as wide as tall) | about 1.35 |
| eye's length | .216 | **.179** | .205, and rounder: a child's eye opens as far as a man's |
| across both eyes | .69 | **.56** | .65 |
| nose's width | .21 | **.13** | .18 |
| mouth's width | .34 | **.22** | .28 |
| eyes down to chin | .75 | **.48** | .61 |
| ear | .39 | .30 | .37 |
1. **The face:** small grown-up features bunched in the middle of a big round head, lids half down, creases over the eyes, painted lips. A toddler's skull with an adult's face: an elf.
2. **One face for every age and both sexes** (`blocks_shapes.HEADS`: 'invented-boy', 'invented-girl' at 5, 8 and 11): the five-year-old is the eleven-year-old made smaller.
3. **The body:** the T-shirt hangs like a tunic (its hem is .36 of the height from the floor; a real child's is about .46), over short thin legs and big slip-on shoes; a long thin neck like a stalk (`neck=66` in a child's bigger units); the hair is a helmet, with a pointed bit at the nape side on; side on the nose is a box.

## The way to mend it (as decided 29 Dec; built, above)
- **Grow the child's face from our grown-up drawings, which look like people:** in `blocks_folk` a function `young(P, age, sex)` that takes a finished head of `invented-man` or `invented-woman` (any haircut, face shape, nose, glasses) and moves every point by how real faces grow. Then every age has its own face and every haircut works. `head(base=...)` and `blocks_shapes.HEADS`, `blocks_people._head`, `blocks_folk.someone` ask for it by age. Keep the grown-up's units, so sizes come out right beside grown-ups (then `unit` = the grown-up's metres a unit / the child's `size`).
- **Growth, a child's measure as a share of the same grown-up's (5, 8, 11 years):** skull height .94 .96 .975 · skull width .915 .94 .955 · eyes to chin .775 .845 .895 · cheeks' width .835 .875 .92 · jaw's width .82 .865 .91 (rounder, no corners) · eye length .88 .92 .955 · eye opening and iris 1.0 at every age · between the eyes .895 .94 .97 · nose width .80 .84 .88, its height .735 .80 .87, how far it stands out about .65 .75 .85 · lip to nose .80 .86 .91 · mouth .76 .84 .90 · ear .87 .92 .95. **These are Farkas's tables FROM MEMORY: check them first.** What was read (PubMed 1643058, 1643060; 1,594 children): the mandible does most of its growing before 5, face height and width grow evenly after 5; girls finish at 12, boys at 15; upper lip nearly grown at 5, the nose grows most from 5 to 18. A dead end: the free text gives no table
- Style on top, lightly: iris about a tenth bigger, brows thinner and paler, no lid crease, no lip paint, softer nose line, thinner lashes for girls.
- **Body, `blocks_shapes.KIDS`:** hem up to the crotch line, legs their real share (inside leg 44 to 47 in 100 of the height, less what our bigger head takes), short neck (chin to collar about 2 cm), proper trainers. The side depth of children is already real (CDC, 7,119 children: references/anatomy/README.md).
- **Real photos beside them** (rule 104), four ages, front, side and turned, before Sam sees it. Look at phone size: "Would a stranger say child, and how old?"
- **Tools:** `notes/learn/body-kit/kids.py ROOT OUT.png boy_5,girl_5,...` (front, turned, side, faces), `skullpic.py ROOT OUT.png WHO,...` (a turned head beside a true turn), `bodyaudit.py`. Turned heads read hair and skull depth from the head's own `side` drawing: move those points too (`hair.side`, `profile`, `back`, `edge`, `ear`, `strands` with `side=1`)
- Children in posted films stay as they are. Who uses them now: `story/*-people.txt` lines with an age under 18.
