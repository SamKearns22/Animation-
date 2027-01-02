# This Again: old handovers

## Until the third animatic, 2 Jan 2027
- **Rules that bite next:** 3, 97, 104. This is the film's main chat: it asks Sam about the film
- **Done:** 2 Jan: brief written down, have/adapt/new list, news checked, reference links in references/this-again/sources.tsv (still to find: a Dubai policeman's uniform, a Tehran street from the ground, a Shahed close up), Nightfall measured, beats in notes/this-again-beats.md
- **Next:** beats agreed 2 Jan; five side chats opened (notes/this-again-parts.md), Opus, high; this chat writes the plan, cuts the song, joins
- **Needs Sam:** his recording of the two lines and the spare first sentence
- **Read:** (which sections of which guide; nothing else)
- **Lost / Added:** (what fixes took away, what I added)
- **Open rule requests:** (or "none")
- **For Claude:** (code names, files, commands; the film's `MAP` is in its first lines)

## Until the go for the final, 2 Jan 2027
- **Rules that bite next:** 3, 97, 104. This is the film's main chat: it alone asks Sam about the film
- **Done:** third animatic sent 2 Jan (animations/this-again-vertical.mp4, 59 s, small size): his voice, every note of rounds 1 and 2, the new desert, the louder piano
- **Next:** his Y or notes. On a clear Y, the final: `python3 source/this_again.py final source/data/this_again-clean.mp4` (no --small), then `python3 source/finish.py source/data/this_again-clean.mp4 animations/this-again-vertical.mp4 --film this_again`. Opus, medium
- **Needs Sam:** Y or notes; when he posts (today with the lap as it is, or later with the proper lap, which needs "today" re-recorded for "tomorrow"); his Hook Text
- **The lap:** his other account works on branch claude/magical-thompson-api6wc (not merged: not finished at 11:25, 2 Jan). When he says it is done: merge it, redraw shots 1 and 8 only
- **Read:** this file's Notes; nothing else
- **Lost / Added:** added in the desert (chat B, his ask there): shock ring, burning wreckage, the blast racing under us. Nothing lost
- **Before posting:** look at the news again (Facts checked); give him the credit line in music/README.md for the caption
- **Open rule requests:** none
- **For Claude:** redraw one shot: `python3 source/this_again.py final source/data/this_again-pN.mp4 --small --nosubs --span A B` (--nosubs, or finish.py lays a second subtitle on top); cuts at 0, 6.25, 13.75, 21.25, 30.25, 36.25, 45.25, 54.25, 59 s; join with ffmpeg concat and the plan's own soundtrack(), then finish.py. Branch claude/children-kit is another job's, not merged

## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Rules that bite next:** 3, 70, 104. Sam, 2 Jan 11:55: "The laps are finished. Not going for a hook text. Once everything in, go for final render, sonnet chat." That is his clear Y for the final; nothing is left to ask him
- **Done:** everything is in the plan: his notes of rounds 1 and 2, the desert he passed, the louder piano, the finished laps (merged from claude/magical-thompson-api6wc; passed by him there: "That looks so, so much better"). Shots 1 and 8 redrawn small with the laps and looked at
- **Next (Sonnet, low: a routine render from a finished plan):** the final. In the background: `nohup python3 source/this_again.py final source/data/this_again-clean.mp4 > /tmp/final.log 2>&1 &` (no --small, no --span). See frames moving within 2 minutes; tell Sam 25, 50 and 75% in one line each. If it dies, start the same command again: drawn pictures are kept. Then `python3 source/finish.py source/data/this_again-clean.mp4 animations/this-again-vertical.mp4 --film this_again` and look at one sheet: every cut (0, 6.25, 13.75, 21.25, 30.25, 36.25, 45.25, 54.25, 59 s), every subtitle, and the size (1080x1920, 59 s)
- **The final is with** session_01J1JB7Yg3dRCo9F2RBEcFf2 ("This Again… final render"), opened 2 Jan 12:12 UTC; do not open it again. It is the film's main chat now; the chat before it is finished
- **NEW, Sam's Y, 2 Jan 12:21: Trump's redrawn face goes into this final** (references/faces/trump/trace.py on the main line; notes/this-again-oval-job.md, last section). Only the two Oval Office scenes change, and both are DONE at full size (12:45 UTC, looked at, clipping check clean, shadows steady): `animations/parts/this-again-oval-1.mp4` (from 0 s) and `this-again-oval-8.mp4` (from 54.25 s). **So: let your render run on as it is, redraw nothing; then** `python3 source/splice.py source/data/this_again-clean.mp4 source/data/this_again-clean-face.mp4 0:animations/parts/this-again-oval-1.mp4 54.25:animations/parts/this-again-oval-8.mp4`, **then finish.py on that file.** Do not send Sam the film with the old face.
- **Draw nothing, change nothing:** a fault goes to Sam in one line, with what it is and when
- **Send Sam:** the film in the chat; the caption's credit line, needed by the song's licence: 'Nightfall' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au ; and one line: "Democrats take Congress tomorrow" is true only if it is posted on 2 January (Washington time); the news was looked at again at midday, 2 Jan: strikes going on, no ceasefire
- **No Hook Text** (his choice). The plan's "trump does nothing while hegseth says it" is meant: he is listless, and Sam passed it
- **Read:** this block only
- **For Claude:** the automatic clipping check cannot read the people of Dubai or the air base: say so on the Checks line; both were looked at by eye. Branch claude/children-kit is another job's, not merged
