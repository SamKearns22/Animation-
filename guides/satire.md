# Satire-style film: how it is made

For every TikTok film. The rules are the rulebook, `guides/film-quality-rules.md`; this page is the method. Read only the sections the handover names.
**Contents:** Start · The look · Getting a likeness and a prop right · Movement · One set, one plan · Staging and acting · Subtitles and sound · Render

## Start
1. **A film is its words.** `python3 source/film_plan.py new NAME` makes the film's code (nothing in it to change) and three text files in `story/`: `NAME-people.txt` (who they are; words: top of `source/people.py`), `NAME-places.txt` (the sets in metres and the cameras; `source/places.py`) and `NAME-plan.txt` (lines, shots, where people stand and look, what they feel and do, each tied to a time or to a word as it is said; every word: top of `source/film_plan.py`; a person's mark is metres on the place's own plan, the same numbers as the places file). Worked example: `story/engine-proof-plan.txt`.
2. `python3 source/blocks_people.py missing NAME`: who and what cannot be drawn yet (a real person with no traced head, a garment nobody has drawn). Build it or tell Sam.
3. `python3 source/film_plan.py faults NAME`, seconds, before drawing anything: what cannot be drawn as written, by line number; what jumps at a cut; who says a line with no feeling or does nothing; how big each face will be. Put it right in the text.
4. **What looks after itself:** eyes (a speaker at whom he speaks to, the rest at the speaker; write `looks` only for a look that means something), changes carried over a cut (`join: later` when time has passed), people walking round furniture and each other, chairs, held things fetched and put back, hands letting go, nods the right size. Every stills, check and video step prints `DONE FOR YOU` (read it: the framing may want to follow) and `CANNOT` (mend it in the plan, never in the drawing).
5. What the plan has no words for goes in the film's own `extra(t)`: tell Sam, and if a second film needs it, give the plan the word. Build only what the camera shows.
6. `python3 source/NAME.py cast OUT.png`: the cast sheet, front, side and back, plus any view the script needs, and for the key reaction a numbered strength sheet (1 slight, 6 huge). Sam approves it before anything moves. Then `stills OUT_DIR T T ...`, one per shot; his notes come back in one batch.
- **A remake** starts the same way: bring over the story, recordings and timing, never the old code, and keep its camera angles, order and timing unless Sam says otherwise.
- **References:** say early which photos are still missing (the room from several angles and empty, props, the person front and side). For anyone famous: 3 or more straight-on, close, unsmiling photos, a three-quarter, one talking, and one or two caricatures Sam likes (they show what to push; where they disagree, the photos win).

## The look
**One look for everything (Sam, 27 Dec: "Ensure our art style here remains our house style in all clips including practice clips").** Every film, animatic, clip, still and practice clip has the house look by itself: a film from its plan, a practice clip from `source/practice.py`, both through `film_engine.render`. Never a grey version, and no script of its own that writes a video past them. **The rough paper look is the house style (Sam, 27 Dec, shown both side by side: "1. Is the house style"; `notes/christmas-preach-pics/two-looks.png`, the left column).** Christmas Preach's posted final is NOT the reference: it was drawn by mistake in the clean line of the films before 26 Dec.
Sam, 23 Dec: keep the "Filmcow" art style, "more deadpan, a little flatter, but still detailed enough to identify individuals".
**What "FilmCow" means here (Sam, 25 Dec: "a flat 2D deadpan style", the essential style since the very first videos; "it should be in the house style document"):** plain flat shapes in one even dark line; a still camera and a plain set; faces that hold
still and act with little; something absurd said completely straight. The first film, Listening and Learning, is the reference (`animations/listening-and-learning-vertical.mp4`), then Milburn. It is paper cut-outs, never a puppet and never 3D.
- **Mouths are 2D paper cut-outs** (Sam, 25 Dec: "2D dialogue paper cut outs like we did for all of our previous films"; his pick, version 1): one fixed flat mouth swapped for the next and held, on a face that stays still. Corners level, up or down with the feeling; no lips unless the person's are full. The same for a shout, a gasp or a laugh. Never a mouth that stretches or slides from shape to shape, never a jaw or chin that drops. By itself: `source/blocks_speech.py`.
- **The face acts on the words that matter** (the same pick): in each phrase the brows or lids move once with a small dip of the head, and hold; the rest stays still. By itself too. A turn of feeling in a line is still the plan's: give the face a new look on its word.
- **The rough paper look (Sam, 26 Dec: "I think I want the original option 1 with the scissor cut edges. I like the calmer eyes too"):** an uneven pen line, outside edges cut in straight snips, pencil in the hair, duller warmer
  colours, longer shadows (a hard edge made them blink), more grain, lids a little low. By itself in every new film (`source/rustic.py`); never drawn by hand, never made smoother. A film started before it says `look: smooth` at the top of its plan.
- **Flat 2D.** One flat colour a shape, one thin outline round every outside edge and between any two colours. No gradients, glows or airbrush; no darker shadow side on a face or clothes (seams, collars and creases stay). Any other shading, and every shadow on the ground, is one hard-edged flat shape. The paper, light edges and soft shadows are laid by the engine over every drawing, never by a film.
- **The people stay as the kit draws them now** (Sam, 26 Dec, shown three flatter ways: "Keep it with how it is now"): faces, necks, and the way a head shakes and nods (the rough line is laid on them; nothing else of them changed). Not to be flattened further unless he asks (notes/look-3d-job.md).
- **What makes a drawing look AI-made, so never:** blushed cheeks, a ring, shine or sparkle in the eye, lashes, lid shadow, brow hairs, two-tone lips, shiny hair, thick lines that swell, wide staring eyes, every feature pushed at once. Faces: plain iris and pupil, lids a little low, a deadpan resting face; the likeness is in the traced shapes.
- **Hand-cut, slightly lumpy shapes,** never perfect ovals or ruler-straight boxes; invented people a touch uneven. Every copy differs in colour, size and facing. Hands are plain circles with props laid over them, except a hand that points (`guides/figure-rig.md` 5).
- **Hair is one shape with one outline;** nothing peeks out behind it. An eye is one opening between two lids, the iris cut to it. A pattern on clothes bends round the body. Lettering is drawn once, large, and scaled.
- **Detail goes where the eye should go:** faces, hands, the key prop; the rest is simpler. A detail too small to read looks like a glitch: give it a clear outline at phone size, or ask Sam whether to keep it.
- **Deadpan faces, hard cuts,** a close-up for the reaction that matters, no title.
- **No cartoon shorthand** (sweat drops, anger veins, stars, motion lines) unless Sam asks: show it with the face and body. Dust, smoke and explosions are many irregular pieces that thin out, never stars or a white flash.
- **Nothing blank:** every wall and building in view has windows, doors, signs, drainpipes or posters. Signs are neutral and true to the place; **never add a joke Sam hasn't approved:** put it to him as a question with the cast sheet.
- **A crowd from behind is never one repeated block** (Sam: it "screams drawn with AI"): each has their own shoulders, lumpy head, haircut and real clothing detail.

## Getting a likeness and a prop right
- **Never draw blind.** No reference: stop and ask Sam; never from memory.
- **A reference is a checklist.** Write down what it shows (how many, colours, positions, which way it faces, brands, proportions; read every word on it), then `python3 source/compare.py REF OURS OUT.jpg` and tick each one before sending.
- **A likeness:** write the four things a stranger would know them by before tracing (`notes/blocks-faces.md`); look beside two photos, one turned; judge at phone size. An invented person is compared with our real ones, so nobody looks like a politician by accident.
- **Size a room by heads, beside a finished film** (Sam, 28 Dec, First Strike: "normal and logical, proportioned, and not a caricature of objects and people ... a much more understated look, like we've done for our previous films"). Our heads are drawn about 33 cm tall, so a true-metre desk buries a person. Behind a lectern: chin to desk top 1.2 to 1.45 heads, the desk 2.7 heads wide, its badge under 1 head, a wall sign about 2.5 heads wide and clear ABOVE the head; plain walls, fine lines. Look at a still of ours beside `animations/press-secretary-vertical.mp4` at 26 s before showing him.
- **Real sizes.** Everything is its real size in metres (`source/sizes.py`; add a missing one after looking it up); everything drawn is put in the film's list with its size by itself (`source/proprows.py`). People at their real heights beside each other. Skirts start at the waist, suit jackets end below the hips, a knee-length hem sits at the knee. Never resize a person to fit a prop: change the pose.

## Movement
Any move is a word in the plan: `walks`, `runs`, `sits`, `nods`, `shakes` (a "no"; from the front only), `holds`, `hand R:`, `arms:`, `does:` (`source/blocks_acts.py`, `source/blocks_dance.py`). The body, the hands and the numbers: `guides/figure-rig.md`.
- **A turn is a straight swap** from one drawing to the next, never a squashed in-between.
- **Eyes and jokes snap; bodies and feelings ease** (Sam, 16 Oct). A head lifting into a new held pose blends over about 0.7 s.
- **A little slower than you think:** hold each pose about a second; walks and runs keep their real speed.
- **Every action has beats:** set-up, action, contact, follow-through, settle; slow into it, fast through the contact, slow out. Who does what to whom reads in one look, and the result stays.
- **No blink on a key face.** No return to rest just before a cut.
- **Crossing the screen keeps its direction** over a cut unless the plan says it turns round.

## One set, one plan
- **Every place is lines in `story/NAME-places.txt`.** Start from a furnished one (`ready: office`, grand office, living room, meeting room, waiting room, street, high street; `story/ready-places.txt`), make it the film's own (its colours, `without:`, pieces of its own: words at the top of `source/places_furniture.py` indoors, `source/places_street.py` outdoors), and draw a missing piece there as a new kind from a real photo listed in `references/props.txt`, so the next film has it too.
- **Every shot is a camera on that one plan:** close-ups and reverse angles show the same room, furniture and props. Never redraw a place by hand for one shot. A thing seen in more than one place (a vehicle, a chair) is one drawing at one size beside its people. With the camera at eye height, every standing adult's eyes sit on the horizon. The camera may stand inside a wall: that wall is taken away.
- **Everything on a table or shelf has one place in the plan.** A busy scene is busy in every shot. A new prop goes on the cast sheet beside a person.
- **What moves is moved by something:** the hand is on it for the whole touch, and seen. Loose things behave as pieces: stacks topple, a glass tips before it spills, a long piece lands lying down, what is dropped or thrown goes the way it was pushed, scatters unevenly, lands and stays there. If the script says somebody hits something, they really touch it. Damage and stains stay to the end of the film.
- Things on the floor are drawn before the people; effects land on a surface, cut to its outline; writing the audience must read is never covered.

## Staging and acting
- **Natural, moderate movement** (Sam, 16 Oct): never stock-still like a robot or scarecrow, never frantic unless the script says so: weight shifts, glances, small gestures, a sigh. Idle life is a held pose with a small shift now and then, never a looping sway. If unsure what suits a person or scene, describe it to him before the stills. A dead-still hold that is the joke is fine.
- **A talking head tilts and nods with the voice,** never a still "talking photo" (Sam, 11 Nov).
- **Eyes jump** to a new thing in one drawing; only following something that moves is smooth.
- **People react before a hit lands** (Sam): anyone about to be struck sees it coming and backs away, raises hands, cowers.
- Background people behave normally, with relaxed faces; nobody looks at the camera unless the script says so. Anyone in a close-up is also seen in a wide shot.
- A small or distant person reacts with the whole body; a face-only reaction is for close shots.
- **Would a stranger name the right feeling at phone size?** Ask it of every key face. Sad or weary: brows up in the middle, mouth corners down. Calm upward curves read as content, even mid-sigh.
- **Compose the frame, not only the floor:** each action has its own area; never pile them in one corner. Every prop a joke needs is at least 40 dots of the 1920.
- A dial or score on screen sits inside the safe area, big enough to read on a phone, with no decorative icons beside it (Sam: cluttering); a long number is shown short (1.3M), the full figure on a plate.
- A selfie: the phone arm runs out of the frame towards us, and we never see a phone in that hand.

## Subtitles and sound
- **Subtitles:** two to five words at a time, each on its first word, never ahead of the voice; a punchline gets its own. Spelled as spoken; words are never disguised. Sam's times refer to the last video he watched.
- **Voices only** unless the script or Sam asks for effects. No room tone or background hum: silence stays silent. An effect starts when it really starts, one per hit, only with it in frame. A join in a song skips or doubles no beat.
- **Cut a recording only in a moment of silence;** lines recorded in one go and played back to back stay one unbroken piece. The tail of a word is kept, the voice softened and the loudness set by the tools (`takes.clean`, `finish.py`): never squash a voice to make it loud.
- **A bad sound:** first a clip of the original beside ours at the same volume, to learn where the fault is. A sound fix goes to Sam as sound over one still before any render. What the check prints as `QUESTION FOR SAM` (wind rumble, dead silence, a jump in volume) may be meant: ask, change nothing.
- A line said faster than 220 words a minute: add a short breath where two takes join; if it still runs fast, say so, never paraphrase.
- Speech-to-text starts a word too early at a take's first word and after a pause: set those from the sound itself.

## Render
- **An animatic is always `--small`:** `python3 source/NAME.py final source/data/NAME-clean.mp4 --small`, then `python3 source/finish.py source/data/NAME-clean.mp4 animations/NAME-vertical.mp4 --film NAME` (subtitles, Hook Text). The final, after Sam's clear yes, is the same without `--small`.
- **A clip** of a moment: `final OUT.mp4 --small --span T0 T1`. One shot again: `--redo SHOT`. A subtitle or Hook Text note: change the words and run `finish.py` again (seconds, no render). A sound note: rebuild only the sound.
- A small fix to a finished film is spliced in (`--span ... --nostamp`, `source/splice.py`), never a full re-render without his Y. Join clips with `source/join.py`. To shorten a moment, draw it shorter: never cut frames out of a finished render.
- **Stop a background job with its own task stop,** never `pkill -f`. Never send a file older than the code. Say how long it will take.
- **A fault in one piece is a fault of its kind:** fix every piece like it, not only the one named. A fault the check prints that is meant (a stunned stare, a body thrown) is said to Sam on the "Checks:" line.
