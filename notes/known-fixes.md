# Known fixes (R9, scope cut by Sam 5 Dec): troubles that keep coming back, and the fix that already exists

Each item: the trouble, the fix, where it is. Add a line here when a fix is found that lived only in a handover.
Only items whose file exists in the project are listed.

## Reference photos and web sites
1. **Wikimedia refuses bare or fast requests** (429 "too many requests"; seen in at least 10 films, rediscovered in
   Open Wounds chat 39). Fix: use Wikimedia's own interface (the API) with a plain identity and one request every ~6 s.
   Where: `source/wikifetch.py` (`search "WORDS"`, then `get "File:NAME" OUT [WIDTH]`; only the widths it lists work).
2. **Wikimedia image links (upload.wikimedia.org) give 429 after about 5 pictures.** Fix: go through wikifetch above, or
   read the Commons page with the web page reader (firecrawl_scrape). Where: `source/wikifetch.py`; Blessed notes.
3. **Photo sites that refuse automated fetches.** Refused (11 Nov): AP, People, NYT, Independent, NPR, SCMP, Unsplash
   (safety check), Openverse (needs a login), YouTube (blocked, so no teaser screenshots). Worked: Courthouse News,
   Guardian (i.guim.co.uk, `s=none&width=1400`), BBC (ichef), Sky (e3.365dm.com), AP via WJTV.
   Where: `notes/archive/blessed-handovers.md` line 12.
4. **A refused site is not a dead end.** Sam (25 Nov): always ask him for permission for the site, as a numbered
   question, instead of quietly giving up. Where: `notes/learn/site-refusal/r7-chat1.md`.
5. **Photos of a real person must be of that person.** Every photo needs a caption line naming them in the folder's
   `who.txt`, or the face tool refuses. Where: `source/whophotos.py`; `references/faces/NAME/who.txt`.

5b. **Parliament: Hansard's web pages refuse scripts (a browser check), and there are no chamber photos in the news.**
   Fix: the official record comes whole from Parliament's open data service (hansard-api.parliament.uk/debates/debate/ID.json),
   and Parliament TV gives a still of the chamber at any second of a sitting (its thumbnail service, time=...).
   Where: `references/commons/sources.txt` (House of Commons set, 18 Dec).

## Sound and speech
6. **Word times for a spoken line: never guess.** Hear Sam's take once and save each word's start and end. The speech
   model is kept in the project (no downloading); the sound is decoded with the project's ffmpeg, as the other reader
   refuses it. Where: `source/words.py` (`times`, `text`, `track`, `at_word`); `source/data/whisper`.

## Joining and fixing finished films
7. **Joins with ffmpeg stretched a film (25 fps instead of 24; Strictly Crabs).** Fix: always join through the one join
   tool, which sets 24 fps. Where: `source/join.py` (rule S4; `guides/satire.md` line 346).
8. **A small fix to a finished film should not re-render it all.** Fix: splice the fixed shots in with `--nostamp`
   (exact frames, original sound), or trim with ffmpeg if only silence is lost. Where: the film's own `final` command,
   for example `python3 source/blessed.py final OUT.mp4 --reuse --redo SHOT --nostamp`; rule 47 in `notes/archive/rule-history.md`.

## Finding things
9. **Where is the code that draws X?** Never browse by hand: `python3 source/page.py FILM find "plain words"` searches
   every code file and gives FILE:LINE, best first. Where: `source/page.py`; `guides/job-packs.md` top.
10. **Every picture or clip sent to Sam gets the clipping check first** (his most common note; rule 99, 5 Dec).
    Where: `guides/film-quality-rules.md` rule 99.
