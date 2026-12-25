**Built since: `source/blocks_falls.py` (25 Dec). This page is the research before it.**

# Falling: what was learned (research for job R24, 24 Dec; nothing here is in the shared tools)

**Code (rough, run from this folder; needs `pip install pymunk`, MIT, and the recordings in /tmp/ref, addresses in readfbx.py):** `readfbx.py` reads the recordings and draws stick strips; `falltest.py` puts one on a flat person (`rec`, `off_mat`, `look`);
`weightfall.py` works a fall out from weight; `try2.py` the slip, `try3.py` trip, faint, steps; `clip.py OUT.mp4` the clip sent to Sam (animations/falling-test.mp4).

## Recordings of falls we may use
- **They exist, and our old note ("the free recordings hold no real fall") was wrong.** The copy on archive.org leaves out person 90 of the Carnegie Mellon library. The copy at huggingface.co/datasets/gbionics/cmu-fbx has them:
  90_16 a leap on to the face, 90_17 a banana-skin slip, 90_18 a rug pulled away, 90_12 and 90_13 a flip that ends flat on the back; 85_07 a kick that ends in a tumble and up again; 85_15 by its name only, not looked at. Terms: copy, change, use in things sold; never sell the recordings themselves.
- They were done by a stuntman on a mat, so the lying body hangs in the air (0.4 m in the slip): `off_mat` drops it to the floor and makes the drop longer (0.16 s here).
- Not usable: Ubisoft's (non-commercial, no changes), Simon Fraser's (research only). Mixamo's terms allow films but it needs an Adobe sign-in; whether it holds falls was not checked.
- None found of: a trip on to the hands, a faint, a shove, off a chair, down steps.

## What makes a fall read
- Measured in our recordings: rug pulled, from first give to flat, about 0.6 s; the slip, from the foot going to the back landing on the mat, about 0.6 s. Never slower on the way down.
- Published studies of real falls (summaries read, not the papers): wrists land about 0.7 s after balance goes, and wrists and hips land almost together (about 40 ms apart), so hands do not calmly arrive first.
- Order: the foot goes or is caught, the body carries on, arms fly to save it, hands or back land, the legs arrive last and flop, then nothing moves. The stillness after is the joke in a deadpan style (our judgement, from the general animation advice found; **FilmCow's own falls were NOT studied frame by frame**).
- The faller starts on the drawing after the hit (Sam, birthday 7: half a second late was a note). Lying faces must match the standing ones (birthday 6).

## The three ways
| way | good | weak |
|---|---|---|
| Recorded | the most lifelike, first try, flat, no stretching | only the four or so kinds above; the same fall each time |
| By weight | any body, any floor; the trip worked first try and a heavy man fell his own way; the exact moment and force of each landing is known (for sound and shake) | needs a push and poses to aim it; the faint squatted and stayed, the steps were dived over and the head went into the floor |
| Posed by hand (the kit's stumble, the trial's falls) | full control | every fall is drawn from nothing, weight has to be guessed |

**Sam chose BY WEIGHT ONLY (24 Dec: the recorded ones "looked cartoonish and didn't land right"). What follows was my advice before his answer.** Recommended: recorded where a recording exists, by weight for everything else, both handed to the same flat drawing (`blocks_acts.Q.key`, `play`, `drawn`). No new drawing of people is needed.

## Traps for the build
- An arm turned towards us reads as bent the wrong way: `start` clamps each joint. The head needs its hair's thickness (.135) or it sinks into the floor. The slip needs a real upward kick (`try2.V[1]`), else he sits down.
- Faint: the squat holds him up because hips stop on the calves; let the knees go sideways or forward and tip the trunk. Steps: less forward push; the box corners need to catch hips and shoulders.
- Not tried: cloth, hair and glasses in a fall (hanging cloth already follows in `blocks_flat._sway`), held things (let go at the start, falling as their own object), get up afterwards (`blocks_acts.get_up`, `rise` start from set poses: join needed), sound.
- pymunk is not installed in a new container: the build either installs it at the start or stores each finished fall's bones, as blocks_moves.npz does (better: films then need nothing).
