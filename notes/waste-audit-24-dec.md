# Whole-project waste audit (24 Dec; Sam: "Do a 100% project audit searching for similar waste and disruption before I Y these")

Every tracked file counted, matched by content for exact copies, and looked for by name in every live page and tool: 7,973 files, 2,967 MB. Flagged groups sampled, not every picture opened. Nothing changed. For `notes/clear-out-job.md`.

## Disrupts a chat (most first)
| what | measured | what to do |
|---|---|---|
| The cost warning | spoke 58 times in one chat, about 3,500 words, each telling it to stop and to open its reply with a "Cost:" line, against the rulebook and Sam's 26 Nov rule | question 1: `notes/patches/pause-cost-hooks.patch` |
| `story/status.md` | films posted weeks ago shown as waiting | clear-out item 2 |
| A chat takes over 2 minutes to open (21:23:01 to 21:25:18), of which the start's first look at the branches ran out its 90 s | the look reads only the last 7 days of work and took 3 s once the tips were here; the first fetch of 839 tips is the slow part | question 2; and size, below |
| Old solid people in the code | about 99 files, 57,000 of 133,000 lines by file name; a plain-words search often lands on them first | not now: House of Commons and Patriot Christmas still use some (Sam agreed, 22 Dec: they leave once nothing new loads them) |
| Notes of finished jobs; 41 unused code files; old face tool at a film's start; the room-tone question (`filmkit.py:519`) | | clear-out items 1, 3, 4 |

The guides: no pointer to a missing file. The hooks: about 25 ms each, no delay.

## Takes up room: about 1,000 of 2,967 MB looks disposable (some of it overlaps)
| what | MB | keep |
|---|---|---|
| `notes/learn/acting-library`: full-size practice sheets of the feelings he passed (the numbers are in `actingset.py`) | 346 | README, one small copy of each passed sheet |
| `animations/coplifting-rehearsal-*-frames`: 546 loose drawings of a posted film's rehearsals; no live page names them | 159 | none |
| Animatics, rehearsals and test clips in `animations/` (47 videos) | 300 | live films' (House of Commons, Patriot Christmas), anything the catalogue or a guide names |
| `animations/drafts`: should empty when a film is posted; holds Vetoed, Open Wounds, Dumbsday | 74 | live films' |
| `notes/faces-work`, `bench`, `shot4-case-study`, `morning`, `sheets`, `phone`, `r6` | 118 | sheets the catalogue names; `phone/made.tsv` |
| From before the TikTok films or for one old film: `concepts`, `concept-art`, `teaser`, `lookbook`, `refs/strictly-crabs`, `reserve`, `prompts` (21 pages, most naming files long gone; keep `_brief-skeleton.md`) | 42 | ask |
| 129 check leftovers beside videos (41 from the body check that is gone) | 7 | none |
| Exact copies: 644 files | 59 | one of each |

**Never:** finished films' final videos, Sam's recordings, references, approved faces, `source/data/whisper` (578 MB: the listening tool he asked to have kept in the project, 3 Dec).

## Branches online: 839
746 `claude/...` (old chats' copies) · **73 `freeze/...` ARE the finished films' saved copies: never delete** · 10 `frames/...` drawings kept between chats · 10 others. "Work already on the main line" must be proved for each before it goes; the two the start lists (dumbsday-v2-final, commons-build-9) stay.

## Done on Sam's "YY and 3. Just delete" (24 Dec, late; the trim chat)
- **Pictures and clips:** 1,211 files gone and the acting sheets made small: about 650 MB. All of it is in git at `8eda06f87`. Kept: every finished film's video, live films' clips, references, faces, recordings, `reserve`, `refs`, `prompts`.
- **Side copies online:** 740 of 839 are proven to be in the main project (685 by history, 55 file by file). They could NOT be deleted: GitHub access from a chat refuses it (git and the API, tried twice, the second time after Sam's "I approve GitHub access"). Do not try another way.
  They do no harm now. What was slow was not their number: the start fetched every branch whole into the project's own copy, over 1 GB of old videos. `source/branches.py` now keeps a names-only copy (`~/.cache/branches.git`, 13 MB): 3.5 s from nothing, the same two branches listed. The rest of a chat's
  opening is the project itself, 106 s to copy at 2.1 GB (measured after the pictures went).
- **The cost warning's words:** corrected and in, 24 Dec, on Sam's yes; tried on this chat's own record: it allows a short job to be finished, opens nothing with "Cost:", and tells an opened chat not to message its opener.
- **For the clear-out chat:** `handover.py` `kept_report_faults` still asks every kept animatic for a body-check report; that check went on 24 Dec, so a new film would be told to make one: take it out. **Looked at 24 Dec, 22:43: already gone from the code; nothing left to do.**
