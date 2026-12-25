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
