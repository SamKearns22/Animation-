# The children (Sam, 29 Dec)

**Sam, word for word:** "The fixes look very good. 1. Our children look...not good." Then: "Our people look like people, our children look like Christmas elves."
A practice job on the kit, no film. The before picture: animations/children-before.jpg (5, 8 and 11 year olds; front, turned, side; faces under it).

## Where things stand
- **Rules that bite next:** Statement Three (house style first: read `guides/satire.md` "The look"), 104 (beside real photos), 30 (why the first go failed, told to him)
- **Done (chat body-audit, 29 Dec):** looked at, measured, cause found (below). Nothing drawn yet
- **Next:** Opus, high effort (a new drawing tool). Build it, look, send Sam one before and after picture, his Y. Then switch it on for everyone
- **Build on branch `claude/magical-galileo-4lu9bl`** (the mended bodies and turned heads; Sam: "very good"). It is NOT on the main line yet: Keyboard Karen's main chat merges it once Sam passes the animatic. So no kit code of this job on the main line before that; notes and pictures may go there
- **Needs Sam:** nothing yet
- **Not yours:** Keyboard Karen (it has no children); Harry and Ron (their own traced heads); the neck of the grown-ups (his choice, never raise it)
- **Read:** this page; notes/body-audit-job.md (its last two parts); guides/satire.md "The look"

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

## The way to mend it (decided; not started)
- **Grow the child's face from our grown-up drawings, which look like people:** in `blocks_folk` a function `young(P, age, sex)` that takes a finished head of `invented-man` or `invented-woman` (any haircut, face shape, nose, glasses) and moves every point by how real faces grow. Then every age has its own face and every haircut works. `head(base=...)` and `blocks_shapes.HEADS`, `blocks_people._head`, `blocks_folk.someone` ask for it by age. Keep the grown-up's units, so sizes come out right beside grown-ups (then `unit` = the grown-up's metres a unit / the child's `size`).
- **Growth, a child's measure as a share of the same grown-up's (5, 8, 11 years):** skull height .94 .96 .975 · skull width .915 .94 .955 · eyes to chin .775 .845 .895 · cheeks' width .835 .875 .92 · jaw's width .82 .865 .91 (rounder, no corners) · eye length .88 .92 .955 · eye opening and iris 1.0 at every age · between the eyes .895 .94 .97 · nose width .80 .84 .88, its height .735 .80 .87, how far it stands out about .65 .75 .85 · lip to nose .80 .86 .91 · mouth .76 .84 .90 · ear .87 .92 .95. **These are Farkas's tables FROM MEMORY: check them first.** What was read (PubMed 1643058, 1643060; 1,594 children): the mandible does most of its growing before 5, face height and width grow evenly after 5; girls finish at 12, boys at 15; upper lip nearly grown at 5, the nose grows most from 5 to 18. A dead end: the free text gives no table
- Style on top, lightly: iris about a tenth bigger, brows thinner and paler, no lid crease, no lip paint, softer nose line, thinner lashes for girls.
- **Body, `blocks_shapes.KIDS`:** hem up to the crotch line, legs their real share (inside leg 44 to 47 in 100 of the height, less what our bigger head takes), short neck (chin to collar about 2 cm), proper trainers. The side depth of children is already real (CDC, 7,119 children: references/anatomy/README.md).
- **Real photos beside them** (rule 104), four ages, front, side and turned, before Sam sees it. Look at phone size: "Would a stranger say child, and how old?"
- **Tools:** `notes/learn/body-kit/kids.py ROOT OUT.png boy_5,girl_5,...` (front, turned, side, faces), `skullpic.py ROOT OUT.png WHO,...` (a turned head beside a true turn), `bodyaudit.py`. Turned heads read hair and skull depth from the head's own `side` drawing: move those points too (`hair.side`, `profile`, `back`, `edge`, `ear`, `strands` with `side=1`)
- Children in posted films stay as they are. Who uses them now: `story/*-people.txt` lines with an age under 18.
