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
