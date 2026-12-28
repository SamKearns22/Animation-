# TikTok: the file, the Hook Text, posting

**Contents:** Account · The video file · Hook Text · Title and sign-off (only when asked) · What holds viewers · Posting

## Account
- **CranbriJoos**, @cranbrijoos (TikTok and X). Bio (3 Nov): **"Jokes about UK politics, global events and other nonsense. Follow to 'lmao'. All opinions are your own. "Superlative cinematography" -- a crow I showed this to."** Picture (Sam, 28 Dec): the words "Cranbri Joos" poured in cranberry juice, red on white (`profile/socials/`, one file per app).
- **The account's thing** (Sam, 15 Oct): breaking news and current cultural satire, in one consistent look; real politicians are the cast, built once and reused when they are back in the news. The Salt is the one recurring comedy bit. A same-day reaction is 15-25 s with two people; a feature is 30-45 s within 48 hours.

## The video file
- 1080 x 1920, MP4, made vertical from the start; under 50 MB, aim well under 25.
- **Keep clear of TikTok's own buttons.** Faces, subtitles and Hook Text stay inside **x 60-900, y 310-1500**: the top 310 dots, the bottom from 1500, and the right-hand side from 900 across (from about 45% down) are covered by the app.
- Subtitles at most 700 wide, two rows, centred, below the faces. Look at the busiest frame, the widest subtitle and the Hook Text with the safe area drawn on.
- A widescreen film made vertical: the picture untouched in the middle, about a third larger than fitting the width (crop only empty sides), a soft blurred glow of its own edges above and below. X gets the widescreen version.

## Hook Text (Sam, 15 Oct)
- **Sam writes it; never suggest one.** Leave it blank until he gives it. Every word starts with a capital.
- It sets up the situation and never gives the punchline away.
- **The look (Sam, 18 Nov):** TikTok's own white box, black bold letters, one box a row, as the diagonal card (`'tilt': -7`) in every film's `HOOK`; only `y`, `x`, `w` and `until` change. It pops in at 0.5 s, holds through the opening shot (about 3-4 s), and never covers a face, a held thing, a sign or the opening action.
- `finish.py` puts it on, so a change costs seconds. A missing emoji: `source/fonts/emoji/<hex>.png` from fonts.gstatic.com/s/e/notoemoji/latest/<hex>/512.png.

## Title and sign-off (only when Sam asks)
- **No title by default** (15 Oct). If asked: cranberry red capitals (178, 24, 52), thick black outline (`source/add_title.py`), about 148 dots tall, in empty space inside the safe area, over a moving picture for a second at most.
- **No sign-off by default** (18 Dec). `finish.py ... --signoff` adds the 1-second beaver with the next line from `story/follow-lines.md`; ask Sam for new lines when they run out.

## What holds viewers (from his own numbers)
- **The first frame moves, with sound.** A held title card lost most viewers in 3 seconds.
- **Jokes early** (Sam, 16 Oct): the first laugh within about 5 s, the best before halfway, under about 40 s unless the laughs keep coming. Best jokes late: 9.3 s watched of 60. An outburst in the first seconds: 24.9 s of 51, and 30 followers.
- Films under 30 s held best (41-56% watched); 50-60 s films 19-35%. Say so if a script breaks this.
- Weekly: news-to-post time, followers per 1,000 views (aim 10; it was 1-3), share watched. The record: `story/metrics.md`. Goals (Sam, 15 Oct): mid-January 2,000-3,000 views typical and 1,000 followers; autumn 2027, about 10,000 followers.

## Posting
- **News films go up as soon as they are ready.** Otherwise weekdays about 4pm, weekends about 10am (UK, from one week in October: re-check). Never 1am-6am.
- **Sam writes the post text and the pinned question; never suggest wording for them.** You can suggest a cover frame: a face mid-line that doesn't spoil the joke (it can't be changed after posting).
- **Hashtags (Sam, 9 Nov):** at every final suggest five, only if each is a real search term, said as checked or unchecked. Start from the names in the Hook Text and the screenplay (Sam, 2 Dec: "why did you miss #DannyTommo"), then each tag's newest posts (through the post-search provider; TikTok's own tag pages are closed to the tools). No #animation, #fyp or joke tags, none that gives away the twist.
- Why, and the evidence: `research/tiktok-posting-research.md`. Pin the three best films on the profile. TikTok's AI label is for realistic AI content: our flat cartoons with Sam's own voices are not that. Words are never disguised in subtitles: plain ones did not hold a film back. Reply to comments in the first hour.
