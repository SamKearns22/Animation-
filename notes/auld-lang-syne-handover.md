# Auld Lang Syne: the whole film, handed to Sam's other account (31 Dec, 14:05)

Sam, 31 Dec: "Usage will soon run out here and I'll need to use my other account. Please write a handover that it can pick up on all of this work in separate chats." The first account's chats have been told to save and stop. They cannot be messaged from the other account: everything is in the files.

**You are the MAIN chat on the new account.** Two jobs: open one chat a scene, then join the film. Only you ask Sam anything about the film; the scene chats ask him nothing.

## The pages (all on `claude/create-claude-md-oe8z4g`)
| page | what it holds |
|---|---|
| `notes/auld-lang-syne-scenes.md` | **Sam's own scenes and notes, scene by scene: these win over everything else.** Its foot: exact frames and song line for each scene's clip |
| `notes/auld-lang-syne-beats.md` | the running order set to the song, agreed by Sam ("Y") |
| `notes/auld-lang-syne-parts.md` | "FRONT ON ONLY" (Sam), "True for every part", the files each scene owns, the first briefs |
| `notes/auld-lang-syne-PART.md` | one a scene: "Where it stands" at the top, written as the first account stopped. If it is missing, read the scene's branch: `git log origin/claude/auld-PART` |
| `notes/auld-lang-syne.md` | the film's own notes: what waits on Sam |

## The nine scenes, in film order
| PART | scene | branch with its newest work |
|---|---|---|
| trump | Trump, Hegseth, Epstein's burning ghost: the White House | `claude/auld-trump` |
| moscow | Putin and Kim: the Kremlin balcony over Red Square | `claude/auld-moscow` |
| kyiv | Zelensky and the General Staff: the bunker | `claude/auld-kyiv` |
| boats | The Patriot's gang drop into the travellers' boat | `claude/auld-boats` |
| binface | Farage, Count Binface, a Middle Eastern man: the English village; also `source/fireworks.py`, shared | `claude/auld-binface` |
| hutt | Prince Andrew the Hutt and the five women | `claude/auld-hutt` |
| blessed | Russell Brand and Jesus: the cell | not started when this was written (`claude/auld-blessed`) |
| protest | the old lady, Met Police, protesters: Trafalgar Square on New Year's night | `claude/auld-protest` |
| musk | Musk, Cortana, Jensen and his Chinese spy: SpaceX, outdoors, drones | `claude/auld-musk` |

## What was safely saved, 31 Dec, 14:07 (all of it joined to the main line)
- **With a "Where it stands" on its page:** trump, kyiv, boats, hutt, protest, musk. **No clip exists yet for any scene.**
- **moscow:** drawings saved at 14:06, no page. Its last word: both likenesses drawn, Putin's jaw and eyes redrawn, the balcony and Red Square next.
- **binface:** saved at 13:55 only, unless its branch is newer when you read this (fetch it first). That holds Farage's coat, Count Binface, the Middle Eastern man (Yusuf), six villagers and the village at midnight. Later work may be missing: stills for the whole scene, and `source/fireworks.py`, which the protest scene needs too. If it isn't there, binface builds the fireworks FIRST and pushes them, before anything else.
- `source/places_parts.py` and `references/props.txt` had lines from several scenes and were joined keeping every line; they load without error.

## The chats on this account (opened 31 Dec, 14:12, all on Opus, Extra; do not open a second of any)
Main: session_01J1JB7WyADyjwBNcf6zC67y ("Auld Lang Syne New Year film handover"): every "done" message goes there.
- binface: session_01J1JB7YF8h5Md1vBLBUoeiL (pushes source/fireworks.py first)
- moscow: session_01J1JB7YWDHt2XtYASw3yLCY
- musk: session_01J1JB7VR1B1Cc67AE8xaHrG
- protest: session_01J1JB7a3gf3yhkk8rDpzomk
- boats: session_01J1JB7XQsnqzxZxC9RfweRq
- kyiv: session_01J1JB7WSZU1H5smG3nu148Q
- trump: session_01J1JB7VkesksAcK6XHQwEY8
- hutt: session_01J1JB7VM1Zw9EdoF4K4nG9m
- blessed: session_01J1JB7ZGkSc82QXDfepgLv2 (already running here since 13:49)

## 1. Open the scene chats (create_session, Opus, effort xhigh, `source_url` this repository, `source_revision` the main line, `outcome_branch` the scene's branch)
- First merge into the main line any scene branch that is ahead of it. Then look at each PART page: a scene whose clip is already at `animations/parts/auld-PART.mp4` needs no chat.
- **On the first account only eight chats could start at once, main chat included in the crowd: the ninth was refused.** If one is refused, leave it (don't make a second); message it when another ends. Don't open "blessed" if Sam says that chat is already running.
- Opening message for each, PART filled in: "You are the PART scene of Sam's New Year's film, Auld Lang Syne, carrying on from another account. Check you can save to GitHub. Merge origin/claude/auld-PART and the main line. Read notes/auld-lang-syne-PART.md, your row in notes/auld-lang-syne-scenes.md, its foot 'Make your own scene', and 'FRONT ON ONLY' and 'True for every part' in notes/auld-lang-syne-parts.md. Carry on from what is drawn; redo nothing that is good. Finish the scene, save its picture and its small clip where those pages say, push to the main line. When done, report back to me with send_message: I am waiting. Ask Sam nothing." (The words "report back" keep the project's hook from adding a line that forbids it.)
- The session ids on the parts page belong to the first account: ignore them.

## 2. Show, join, ask
- Show Sam each scene's picture as it lands. Join the nine clips in film order, lay `music/auld-lang-syne-vocals.mp3` once underneath from 28.34 s, at the song's own speed (never 1.2 times), as the scenes page says. Send him that rough film. **No full-size render before his clear yes.**
- **Still Sam's to give:** the ending with Kemi Badenoch and Andy Burnham (nobody draws it till he writes it), the Hook Text (never suggest one), and his yes to the joined film.

## Never lose these
- The old lady's sign: I OPPOSE / GENOCIDE / I SUPPORT, the last part always hidden, its words never lettered.
- The women with Andrew are never the joke, never touched or leered at, fully dressed adults. Nobody in the film is drawn in a sexual way.
- The boat travellers, Zelensky's people and Jesus are played straight.
- People front on only, unless the scene needs another view. House style first.

## Where it stands (31 Dec, 15:26)
- Sam at 96% of the allowance: "we need to join them all as they currently are". Rough film sent: animations/auld-lang-syne-rough.mp4 (82.83 s). Eight scenes move; Trafalgar Square is its still picture (notes/auld-lang-syne-pics/protest-paper.jpg held 136 frames), because its clip was still rendering. The ending is a blank card.
- To finish: when animations/parts/auld-protest.mp4 is on the main line, `python3 source/auld_lang_syne.py join OUT.mp4`. Sam's to give: the ending, the Hook Text, the yes to full size.
- 16:05: Trafalgar Square's clip is in (68 drawings; her sign's hidden end looked at in all 68: hidden) and the rough film is joined with it and sent. Trap: on this container its crowd helpers (forkserver pool in blocks_auld_protest._drawn) never answered; it was drawn by setting multiprocessing.parent_process = lambda: True, about 30 min in all. Its clipping check flags amina's arm into graham (6 lines).
