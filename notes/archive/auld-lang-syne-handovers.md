
## Moved 31 Dec, 17:14
- **Rules that bite next:** 86, 3, 38
- **Done:** 31 Dec: nine side chats opened, one a group, Opus on Extra, as Sam asked; who draws what: notes/auld-lang-syne-parts.md. Song chosen by Sam: music/auld-lang-syne-vocals.mp3.
- **Who does what:** settled at the top of notes/auld-lang-syne-parts.md. "Auld Lang Syne New Year's version" (session_01GznaAUixTyra7wiC63qXbu) keeps the scene chats and shows Sam their pictures; "Creative commons Auld Lang Syne backing tracks" (session_01GznaARa8ZUURXcUbHdNW2W) does the running order, timing, joining, and asks Sam about the film. Sam's scenes: notes/auld-lang-syne-scenes.md.
- **Front on only (Sam, 31 Dec, 14:00):** "save on usage only draw front on images of characters unless required by the scene"; which scenes need more: notes/auld-lang-syne-parts.md, top.
- **Next:** each scene chat pushes its own small clip, to exact frames (animations/parts/auld-PART.mp4; table at the foot of notes/auld-lang-syne-scenes.md); then `python3 source/auld_lang_syne.py state`, `join out/auld-lang-syne-rough.mp4`, look, and send Sam the rough version; after his yes, full-size clips (auld-PART-full.mp4) and `join OUT full`. The blessed scene is on Sam's other account (notes/auld-lang-syne-blessed.md).
- **Round two (31 Dec, 16:12): notes/auld-lang-syne-round2.md wins over every older page.** Main chat session_01GznaASUifJrhEmmkuGgCJH; nine scene chats opened.
- **Needs Sam (old, answered 16:03):** the ending with Badenoch and Burnham, which he is writing. (Agreed 31 Dec: the order; Jensen's spy is one of Huang-derful's dancers in red; the gang drop into the travellers' boat; the protest is in, Trafalgar Square on New Year's night.)
- **Read:** guides/job-packs.md "Plan"
- **Done, shared:** the song's Scots words are taught to the mouths (source/data/sounds.json, 31 Dec).
- **Lost / Added:** my first places (a pub, a computer hall, a beach) went when Sam's scenes came: notes/auld-lang-syne-scenes.md.
- **Open rule requests:** none
- **For Claude:** parts are auld_PART (story/auld_PART-*.txt, source/blocks_auld_PART.py, source/places_auld_PART.py). Branches named, not merged (other jobs): claude/children-kit, claude/dumbsday-v2-beards, freeze/dumbsday-v2, claude/patriots-2-new-chat5.


## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/auld-lang-syne-handovers.md)
- **Rules that bite next:** 86, 3, 38
- **Main chat:** session_01GznaASUifJrhEmmkuGgCJH. Brief and Sam's words: notes/auld-lang-syne-round2.md (wins over every older page).
- **Done at full size (animations/parts/auld-PART-full.mp4), looked at:** moscow, protest, binface, hutt, blessed, musk, ending1.
- **Joined film sent to Sam, 17:06:** `python3 source/auld_lang_syne.py join OUT.mp4 full` (90 seconds to make; 98.0 s long; refuses a wrong length). Nobody has listened to it.
- **Four chats stopped from Sam's side about 16:51 to 17:01, each waiting for Sam's own Y there (never draw round the stop):**
  - trump: the two turned heads from 4.6 s ("really horrible and out of proportion"); full clip of 16:47 in the film as a stand-in.
  - kyiv: one seamless clip, arms round each other at the start; half built on claude/auld-kyiv2 (ba5e4c0), crashes at 1.65 to 1.9 s; 16:47 clip stands in.
  - boats: seamless, natural, dynamic, whole boat at the end, active expressive gang; claude/auld-boats2 (3b83a83), not looked at. Two faults to fix: a gang arm across the woman in green's face at 13.3 s; end closer. Sam must pass the SMALL clip before any full size.
  - ending2: first 12 pictures to match ending1's new last one (the crowd jumps at 87.67 s); its fix is drawn in its own chat, not pushed.
- **Then:** split boats' full size over the free chats with --span --nostamp --nosubs (exact frames, n/12 s), join, look, send.
- **Needs Sam:** post now or wait for the four (asked 17:07 in the main chat). Hook Text is Sam's to give.
- **Read:** guides/job-packs.md "Plan"
- **Open rule requests:** none
- **For Claude:** source/blocks_face.py changed at 16:56 (split lip): don't merge the main line into a chat with kept pictures before it has drawn. Branches named, not merged (other jobs): claude/children-kit, claude/dumbsday-v2-beards, freeze/dumbsday-v2, claude/patriots-2-new-chat5.
