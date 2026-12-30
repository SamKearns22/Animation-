# Tool job: the mouths, and the acting round them (its own chat, Opus, extra high effort; asked for by Sam, 25 Dec)

**Sam, 25 Dec, word for word, on Christmas Preach animatic 1:** "Hmm. Something has definitely gone wrong with our mouth movements. They have become plastic, loose and inexact. It is likely this is an unexpected result of our upgrades. Obviously, we were doing mouth movements differently (look at Milburn for example) before but this hasn't been picked up on as the kits were upgraded. I think it is interfering with the acting too. Shot 1 and 2 has no discernible facial acting beyond the flapping somewhat 3D puppet mouth.
A different chat on Opus Extra needs to investigate this issue and present informed solutions. This isn't quite the 'Film Cow' satire style that's in our MD."

**What he asked for: investigate, then PRESENT INFORMED SOLUTIONS.** He picks; nothing that every film uses is changed for good before his answer.

## Known already (from the film's chat; check it, don't trust it)
- Until 23 Dec: `source/mouths.py`, ten fixed cartoon mouths (Preston Blair's set) swapped one for another. Milburn is that way: `animations/milburn-vertical.mp4`, his takes `source/audio/milburn-*.m4a`.
- Since 23 Dec: `source/blocks_speech.py` (Lips): jaw, width, pucker and lips slide from sound to sound all the time, never a held drawing. It was made for Sam's note on Dumbsday's rough version, "make their mouth movements a bit more natural" (notes/ledger/sam/xy3y1c1t.md), so both notes must be answered: less jumpy than the first, less rubbery than this one.
- On top of it: `blocks_people.Actor.lips` opens the jaw 1.35 times wider "than life"; `blocks_face.Draw.mouth`, `_lip`, `_ln` bend the traced lips by those numbers. Is a sliding mouth on a traced lip what looks 3D?
- Acting: a feeling (`film_plan.feeling`, `actingset`, a person's own `looks`) is laid UNDER the talking mouth, and shots 1 and 2 have ONE look each for 4 and 10 seconds: `warm`, `grave` (references/faces/charles/trace.py). Brows, lids and eyes hold still while the mouth moves. How much of "no acting" is the mouth drowning the look, how much is that nothing else was planned?
- Animatic 1 has no recordings: the mouth ran on the words' spelling and guessed times. Test on a real take as well (Milburn's, or Dumbsday's), or the comparison is unfair.
- See it: `animations/christmas-preach-vertical.mp4` (shots 1, 2, 4, 6 talk), clean render `animations/drafts/christmas-preach-clean.mp4`.

## What to do
1. Watch Milburn's mouths and ours drawing by drawing, on the same words: how many different mouths a second, how long each is held, how far the jaw goes, what else on the face moves. Numbers and pictures side by side.
2. Look at how the style's own makers do it (FilmCow, and flat deadpan cartoons near it): shapes, how many, held how long, what the brows and head do on the stressed word. Sources named.
3. Trace when and why ours changed and why no check or look saw it (CLAUDE.md, rule 2: at the front, inside the tool).
4. Build two or three REAL candidates as options in the tool (off by default), each on the King saying his lines of shots 1 and 2 and on one real recording, with the paper look; at least one with facial acting on the stressed words. Flat, held drawings, the house style first (`guides/satire.md` "The look").
5. Send Sam here one short clip with the candidates labelled 1, 2, 3 beside Milburn's and today's, what each is and why, your pick first, as ONE numbered question.
On his answer: make it the one way for every film, add it to `guides/satire.md` and the catalogue, push to the main line, and write it in `notes/christmas-preach.md` "Needs" for the film's main chat.

## Limits
- Do not change the film's plan, shots or notes beyond that line; the film's chat (Christmas Preach, chat 3) is working on shots 1, 3 and 5, on `house_look.py` and on arms and hands. The mouth files are yours: `blocks_speech.py`, the mouth in `blocks_face.py`, `mouths.py`, `Actor.lips`.
- Ask Sam only about the mouths and the acting they carry (one question, one chat).

## Findings (mouths, chat 1, 25 Dec)
- **Sam, 25 Dec, while it was being built:** "I worry you no longer know what Filmcow is as it was the essential style given at the beginning of the project" / "a flat 2D deadpan style" / "it should be in the house style document that you always consult" (done: guides/satire.md, The look) /
  "what you appear to be doing is trying to animate mouths in a 3D fashion rather than using 2D dialogue paper cut outs like we did for all of our previous films" / "Do you see the code for how dialogue was done prior to our recent upgrades?" (yes: source/mouths.py, unchanged) /
  "Can you see a way of upgrading our cut-outs to be more in line with our current builds?" (yes: option 1 below).
- **What changed:** 23 Dec, the traced heads (blocks_face) got their own mouth (`blocks_speech.Lips`): one mouth stretched all the time and the chin dragged down with it (`blocks_face.jaw`). The old cut-outs were never joined to the new heads.
- **Measured on the same Milburn takes:** old: 5 to 9 swaps a second between 6 to 10 fixed shapes, each held. New: another shape on 67 to 96% of drawings (about 9 in 10), shut on 0 to 18% of them, round on 3 to 15%.
- **A second fault under it:** `Lips` was to follow how words SOUND, but knew only words typed in by hand (source/data/sounds.json); any other word ran on its spelling, and most of Christmas Preach's were not in it. Now the whole dictionary is in the project (source/data/cmudict.gz, 124,926 words), used by the new ways only.
- **Why nobody saw it:** notes/body-kit.md row 13: "NOT yet watched in motion", judged from stills; and the house style said nothing about mouths.
- **No acting:** each shot had one look, held; nothing but the mouth moved.
- **FilmCow's own way:** its maker's how-to article is gone and the archive is blocked from here. Wikipedia (Llamas with Hats, citing that article): characters drawn in Flash, lip sync done in Magpie Pro 2, moved in After Effects; Magpie Pro is a tool that gives each frame one of a set of drawn mouths.
  Their videos were NOT watched here (no video player).
## Done (Sam, 25 Dec: "1"): the one way for every film
- **His pick, 1:** the cut-outs made again for the traced heads, with the face acting on the words that matter. From `animations/mouths-options.mp4` (Milburn, today, 1, 2, 3). It is by itself in every film; the sliding mouth and versions 2 and 3 are taken out (git has them: commit 00fcef2).
- **Since the clip:** the same from the side, in beards and balaclavas; through shut teeth (two mouths, both rows); an open-mouthed feeling (shout, gasp, laugh) is a cut-out too and no longer drops the jaw; a shout is 1.4 times deeper; full lips are kept, thin ones left out; the film check reads the mouth that is drawn.
- **Where:** `blocks_speech` (Lips picks and holds, Beats acts), `blocks_face.said_as / fitted`, `blocks_side._cutout`, `blocks_people.Actor.acted / beat`, one line in `film_plan.frame`. A word in no dictionary is said aloud as it is guessed: set it with `blocks_speech.py learn WORD "SOUNDS"` (Arceus is in).
- **Look:** `notes/learn/mouths/chart.py` (every mouth on any face, any look, `@side`), `bench.py` (the King on one real take and his lines 1 and 2).
- **Films already finished** keep their videos. A film drawn again from the main line gets the new mouths.
- **Sam's words in this chat, as typed (25 Dec):** "Hmm. Maybe just follow the instructions next time." (this chat had stopped to wait instead of starting: a job page is a go) / "I worry you no longer no what Filmcow is as it was the essential style given at the beginning of the project, the very first videos." (now in guides/satire.md) / "Do you see the code for how dialogue was done prior to our recent upgrades?" (yes, source/mouths.py) / "1" (his pick)
- **This job is finished.** Sent after his pick: `animations/mouths-shots-4-and-6.jpg`.

## Second audit (30 Dec, Keyboard Karen's main chat): why his note came back
- **Sam:** "Her mouth stays wide open for 'Gaza Gaza Gaza'. The mouth shapes in general aren't quite right and don't look as good as they did in Milburn. Weird shape, too wide, not timed well."
- **Why the 25 Dec cure did not hold:** it was picked from a clip and never measured against Milburn afterwards. Two faults were in it from the first day:
  1. **Shapes:** the ten mouths were made again from a formula with Milburn's sizes, not his drawings: teeth filled the opening edge to edge (a white bean), a worried or cross face bent the whole mouth, and a wide-mouthed person's went up to 1.3 times Milburn's width. Now `blocks_face.Draw.MILBURN` is mouths.draw's own points; never wider than Milburn's; a frown hardly tips them.
  2. **Timing:** a change of mouth cost so much that small sounds were dropped: 2 to 5 changes a second here (Milburn's way 7 to 10), one open mouth held 18 drawings through "Gaza, Gaza, Gaza". Now `Lips.CHANGE, JUMP = .07, .05`: 5 to 8 here, 7.8 on his real takes (Christmas Preach, Patriots 2), shut in the pauses and on m, b, p; and it leads the sound by nearly a drawing, as Milburn's did.
- **To measure again:** changes a second (5 to 9 is right) and the longest one open mouth is held (over 5 drawings only for a drawn-out vowel).
- **Looked at:** Charles, Mackie, an invented woman, Farage, Burnham and Badenoch from the side, J and K turned in. Finished films keep their videos.
