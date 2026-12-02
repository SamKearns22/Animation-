# TikTok design rules (CranbriJoos)

The TikTok details: use these for every video made for TikTok, in any chat. Every rule, with its check, is in the
rulebook (`guides/film-quality-rules.md`); how we work with Sam is in `CLAUDE.md`. The research behind the posting
advice is in `research/`.

**Contents:** Account · The video file (size, safe area, captions) · The title card (only when Sam asks) · Hook Text ·
Strategy · Sign-off · Cover · Posting.

## Account
- Name **CranbriJoos**, handle **@cranbrijoos** (the same on TikTok and X). Bio (3 Nov): **"Jokes about UK politics, global events and other nonsense. Follow to 'lmao'. All opinions are your own. "Superlative cinematography" -- a crow I showed this to."**
- Profile picture: the beaver close-up in white fire (`profile/`).
- Identity: deadpan comedy animation. Comedy is set-up and payoff: never open on the punchline, and never
  put text on screen or in the post that gives the joke away.

## The video file
- **1080 × 1920 (9:16), MP4 (H.264, AAC), 12 or 24 fps.** Under 50 MB; aim for well under 25 MB.
  Pencil-textured films need a target bitrate (about 3.4 Mb/s for 45 s gives ~20 MB); flat cartoon styles
  are small at CRF 20.
- **Made vertical from the start where possible.** A widescreen (16:9) film is converted like this:
  - scale it up so the picture is about a third larger than simply fitting the width, cropping only empty
    background at the sides - first measure how wide the figure and captions ever get, so nothing
    important is cut;
  - the picture sits in the middle of the frame, **untouched**;
  - above and below: a soft glow made from a heavily blurred copy of the picture's own top and bottom
    edges, fading into the scene's background colour (no hard bars, no stretched streaks, no blurred
    zoomed copy of the picture).
- **Keep clear of TikTok's own overlays** (measured on a real post, 1080 x 1920 frame):
  - **top 16% (0-310 px):** the LIVE / Following / Friends / For You tabs and the "Story" button;
  - **right-hand 16% (x > 900 px), from about 45% down:** the profile picture, like, comment, save and share
    buttons;
  - **bottom 22% (y > 1500 px):** the username, post text, promotion button and progress bar.
  - So the **safe area is x 60-900, y 310-1500**. Titles, captions and faces must stay inside it.
- **Captions** for any speech, burned in, readable on a phone, **every line inside the safe area**:
  - never trust captions burned into a widescreen original when enlarging it - measure the widest line
    from the script text itself (every line, not sampled frames: sampling missed the longest line and it
    ran off both edges of a posted video);
  - best: draw the captions fresh onto the vertical frame, wrapped to at most 700 px wide (balanced rows),
    centred on the frame (x = 540), just below the picture or the faces (director's choice on The Patriots).

## The title card
No title by default (Sam, 15 Oct); the Hook Text opens the film instead. When Sam asks for a title:
- Bold Impact-style capitals (Anton), **cranberry red (178, 24, 52)**, letters widened 20%, thick black
  outline (`source/add_title.py`).
- **Never a held title card on TikTok.** Our first two posts (Sept 30) lost most viewers in the first 3
  seconds - average watch 3.6-4.6 s - while the title sat over a still scene; the retention graph fell off a
  cliff there. So:
  - **the first frame moves, with sound from the start** (the story begins at once - still never the
    punchline);
  - the title is on screen **at most 1 second**, or sits **small** (about 40% of the width, high in the safe
    area) while the action plays underneath, fading after 2 seconds;
  - the director prefers the **same title size on every film** (Anton at about 200, which makes capitals
    about 148 px tall, as on Dam and Listening & Learning), so the in-video title is full size and on screen
    for about the first second only (gone by 1 s, 1.6 s at most);
  - the full-size title lives on the **cover** (chosen when posting) and in the post text instead.
- **Tight set-ups:** TikTok viewers give a video seconds, not minutes. Cut the set-up to the shortest version
  that still lands the joke (aim for 15-30 s in all).
- **Jokes early (Sam, 16 Oct):** the first laugh within about 5 seconds (open mid-situation; the Hook Text sets the
  scene); the best joke before the halfway point, never saved for the end; under about 40 s unless the laughs keep
  coming. Evidence: Press Secretary (60 s, best jokes late) averaged 9.3 s watched, 1.8% to the end, 0 shares, 691 views;
  Bingo Bingo (51 s, an outburst in the first seconds) averaged 24.9 s (49%), 29% to the end, 107 shares, 16,200 views
  and 30 followers (about 1.9 per 1,000) after a day. Check the script against this rule before staging any film.
- On the cover: as big as fits within the safe width. A long title goes on two lines of equal size.
- **Standard title size** (so the profile grid matches): capitals about 148 px tall per line, as in
  Listening & Learning (`title_lines` in `source/burnham.py`); two words go on two lines. On TikTok it is
  shown at this size on the opening frame for 1 second at most, over moving picture, so that frame can be
  picked as the cover; never over a face (open on background and move to the character as it fades).
- **Placed in empty space inside the safe area**, never over a face and never in the top 16% (TikTok's
  tabs cover it - a posted title sat under them): in a converted widescreen film, just above the picture,
  its top edge no higher than 330 px; in a film made vertical, a third of the way down, over background.
  Fit it within the safe width (840 px), so it may be a little smaller than the full frame width.
- **Check before posting:** overlay the safe-area guides on a frame from the title, the widest caption and
  the busiest moment, and look at it.
- Always drawn fresh at 1080 × 1920 (never an enlarged copy of a smaller title), onto an untitled render.

## Hook Text (Sam, 15 Oct)
- **Sam writes it; never suggest one** (CLAUDE.md, Sam 27 Nov): leave it blank until he gives it.
- A short line at the start that introduces the joke's situation (e.g. "Zack Polanski this week"); the eye reads the
  concept, then the viewer stays to see where the joke goes. Never gives the punchline away.
- **Readability first, not our title style:** TikTok's own caption look - TikTok Sans Bold, sentence case, black on
  a white rounded box (one box per row), near the middle of the safe area, over the moving picture, never over a face.
- Pops in 0.5 s into the film (rule 75: a quick pop) and stays through the opening shot (about 3-4 s, a quick fade
  at the first cut).
- `python3 source/hook_text.py IN.mp4 OUT.mp4 "Line" [--until 3.6] [--y 880]`, always onto an untitled render: keep
  the untitled final in `source/data/FILM/` (not on GitHub) so the line can be changed without a re-render.
- The cranberry style stays for **titles** only (the cover and the 1-second opening title).

## Strategy (Sam, 15 Oct)
- **The account's thing:** breaking news and current cultural satire, alongside some pure comedy. Topics follow the
  news; the style stays consistent. The Salt is the one recurring comedy bit (a fixed day each week, also fills
  slow news days).
- **The account is the series:** the same look, the same Hook Text pattern on news films (e.g. "[Name] this week"),
  and a short signature sign-off, so viewers learn what they will get and follow for the next story.
- **Recurring politicians are the cast:** build each caricature once and reuse it whenever they are back in the news.
- **Two speeds:** a same-day reaction (15-25 s, two people, the satire method kept small) and a feature within 48 hours
  (30-45 s) for big stories. News films go up as soon as they are ready; timeliness beats the ideal posting slot.
- **Profile:** pin the three best films; playlists by politician if available; post text uses the story's search words.
- **Goalposts:** mid-Nov ~1,000+ views typical, 200-300 followers; mid-Jan 2,000-3,000 typical, 1,000+ followers,
  a breakout on a big story; autumn 2027 ~10,000 followers.
- **Weekly check:** news-to-post time; followers per 1,000 views (about 1-3 on 15 Oct, aim 10); average watch as a
  share of length, news and Salt separately. Results so far (15 Oct): the three under 30 s held viewers best
  (Mossad 56%, Cry Minister 47%, The Park 41%); the 50-60 s films sat at 19-35%.

## Sign-off (Sam, 15 Oct): on every video
- **1 second, on every film from Patriots 5 (Sam, 30 Nov):** twice the speed of the original 2 s, so fewer viewers
  swipe away before the end ("watched full video" counts only those who reach the last frame; Shorts and Reels judge the
  same way). Sam chose it from side-by-side tests at 0.5 s and 1 s on the end of Huwbris. `finish.py` does this by
  default (`--signoff-speed 1.25` gives the old 1.6 s only if Sam asks). Keep follow lines short enough to read in 1 s.
  (Before: 1.6 s from 2 Nov, Halo No-No and Patriots 4 on.)
- The last second of every TikTok video, after the final line: the profile picture in the middle on white, the fire
  dancing, the beaver (never blinking) holding a white CranbriJoos carton (red trim, red balloon logo, "Cranbri" larger
  than "Joos"); as Sam's slurp plays his mouth and teeth vanish into a small black O round the straw, his eyes widen,
  and the juice climbs the straw at the pace of the slurp. `source/signoff.py` (clip on its own: `signoff.py clip OUT`).
- **The follow line (Sam, 12 Nov, rule 52):** Hook Text style, two rows at most, top left just below the tabs, tilted
  7 degrees down to the right with a soft shadow, ending in 👉 towards TikTok's + follow button; pops in on the first frame.
  One line per film from `story/follow-lines.md`, in order (why each line: `research/follow-cta-plan.md`). The same
  file goes to YouTube Shorts.
- The carton's three cranberries sit wholly in the white space between "Joos" and the red band along the bottom (Sam, 16 Oct:
  they used to overlap the band); fixed in `signoff.py`, so every sign-off has it.
- Always applied by the finishing step: `python3 source/finish.py CLEAN.mp4 OUT.mp4 --film NAME` (a satire film: its
  `HOOK` and subtitles), or `python3 source/finish.py CLEAN.mp4 OUT.mp4 ["Hook Text"]`.
- Watch its cost: compare "watched full video" and followers per 1,000 views over the next 4-5 posts with the
  posts before it.
  Baseline before the sign-off (Bingo Bingo, 3.5 h after posting): 3,476 views, average watch 19.8 s (39%), 22% to
  the end, 5% likes, 5 followers = about 1.4 per 1,000 views.
  At 16 h (third wave, UK morning): 10,400 views (first breakout to 10K), average watch 23.9 s (47%), 28% to the end,
  6.3% likes, 58 shares (1 in 180), 66 saves, 17 followers = about 1.6 per 1,000 views. Sam accepts a small dip in completion for the brand identity.

## Cover
- Chosen in the TikTok app when posting ("Edit cover"): a frame that intrigues without spoiling the joke,
  ideally the character mid-line. It cannot be changed after posting.

## Posting
- **Timing (Sam's TikTok Analytics, 14-19 Oct, UK time; one week only, so re-check next week):** weekdays post about
  4pm, ahead of the 4-9pm peak (busiest hours were 5pm Fri, 7pm Thu, 8pm Wed); weekends post about 10am, ahead of the
  11am peak (Sat and Sun both peaked at 11am). Never 1am-6am (dead every day). Bigger or smaller days follow what was
  posted, not just the clock. The wider evidence on timing is weak and mixed: see `research/tiktok-posting-research.md`.
- Post text: short and dry, with the title and a question that invites replies. Pin that question as a comment.
- **The director writes the post text and the pinned question himself. Claude never suggests lines or wording
  for them** (it can still suggest a cover frame).
- **Hashtags (Sam, 9 Nov):** at every final Claude suggests five, only if each is decent: a real search term people use
  (the person, place or news story), said as checked or unchecked. No #animation, #fyp or joke tags, none that give
  away the twist. Sam names the news story with each screenplay (recorded in the brief checklist). Evidence:
  `research/tiktok-posting-research.md` section 7; why (views log): `story/metrics.md`.
  **Start the candidate list from the film itself (Sam, 2 Dec, Patriots 5: "why did you miss #DannyTommo"):** the first
  candidates are the names in the Hook Text and the screenplay (the person, the story), searched as tags before any
  generic UK or comedy tag. Then check each tag's newest posts (the post-search provider; TikTok's own tag pages are
  closed to the tools): every post carries the tag, the newest are from the last few days, and typical views.
- Reply to comments in the first hour. Keep the next video ready within 24-48 hours.
- X gets the original widescreen version.
