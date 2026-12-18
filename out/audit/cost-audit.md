---
title: "Cost audit of the last four films"
subtitle: "18 December 2026 · process work, kept apart from any film's cost"
---

# The short answer

The last four films cost **36% of a week on average**, against your aim of 15–20%. To reach it, the average has to fall by about **45–55%**. The easy savings I can see add up to roughly **10–12 points per film**, which takes an average film to about 24–26%. Reaching 20% or below also needs fewer redraws of faults after the storyboard. That means the tools must catch more before you see it.

# 1. What each film cost

| Film | Planned | Spent | Over plan | Chats | Steps |
|---|---|---|---|---|---|
| dwpd | 15% | 24.7% | +9.7 (1.6x) | 15 | 1,848 |
| Huangderful | 27% | 35.0% | +8.0 (1.3x) | 16 | 1,864 |
| Coplifting | 22% | 51.2% | +29.2 (2.3x) | 30 | 3,102 |
| Vetoed | 20% | 33.6% | +13.6 (1.7x) | 19 | 2,097 |
| **All four** | | **144.5%** | | **80** | **8,911** |

- Two things are wrong, not one: the **plans** were already above 15–20% for two films (27 and 22), and **every film then overran its plan**.
- Left out: "Right First Time" is a tool job, so it is not counted as a film. Two chats run after Vetoed was posted (lessons and tool fixes) are still in Vetoed's total (about 4 points). Taking them out, Vetoed is about 29%.
- How sure are the figures? Vetoed's are all estimates, not the app's own figures. On the chats since 9 December where both exist, the estimate has been within about 10% of the app's figure. On early-December chats it ran up to a quarter high. So Vetoed is probably 30–34%, not 20.

# 2. Where the money goes

Every step re-reads the whole chat so far. A chat ends at about 215,000 words-worth of history on average, so every extra step costs more than the last. Across the four films, by kind of step:

| Kind of step | Share of cost | Points (of 144.5) |
|---|---|---|
| Claude's own thinking and writing | 30% | 43 |
| Hunting through the shared tool code by hand (grep, find, head) | 18% | 27 |
| Start-up reading at the top of every chat | 12% | 18 |
| Notices, reminders and messages | 8% | 12 |
| Searching the film's own files | 4.5% | 6.5 |
| Pictures looked at | 4% | 6 |
| Renders | 3% | 4 |
| Chat left idle, then re-read in full ("memory lapses") | 3% | 4 |
| Everything else | about 20% | |

Other measures:

- **Opus carried 88% of the spend.** Sonnet costs about half as much per step (0.8–1.0 points per 100 steps, against 1.6–2.4 for Opus).
- **23 of the 80 chats ran past 140 steps.** They cost 55 points, 38% of everything.
- **Start-up reading per chat did not fall after the 9 December trim.** It was 46,000, 43,000, 54,000 and 52,000 words-worth per chat, in the order dwpd, Huangderful, Coplifting, Vetoed. Vetoed ran after the trim and was no lighter than Coplifting before it.

# 3. Where in a film the cost lands

Stage marks exist for only three films (dwpd, Coplifting, Vetoed), and most chats are labelled "automatic", so this is rough.

- **The early stages held to plan.** Up to the end of the storyboard: Vetoed 4.1 against 5.1 planned, Coplifting 9.4 against 11, dwpd 4.4 against 6.5.
- **Everything after the storyboard ran over.** That covers movement, animatics, note rounds and the final.
  - Vetoed: about 29.5 spent against 16 planned.
  - Coplifting: about 42 against 11 planned.
  - dwpd: about 20 against 8.5 planned.
- So **82–88% of the money is spent after the storyboard**, where faults come back to be redrawn.
- Vetoed's own record shows the kind of thing that came back: the pistol drawn 1.8x too big, the match not at real size, the chair jumping on the axe's return, four wrong frames in the final, and the bottle vanishing. Each was caught after the build, not before it.
- **I cannot yet price this rework.** The records show 0 rounds and 0 notes for Vetoed and Huangderful, and 1 note for Coplifting. A note table for every note of yours was added on 18 December (Vetoed fix 4), so the next film will show it.

# 4. What would bring the cost down

Savings are my estimates, per film, in points of a week. None of them cuts quality.

| # | Change | What I found | Saving per film |
|---|---|---|---|
| 1 | Stop hunting by hand; use the code finder | 4,651 hand hunts against 143 uses of the finder (3%). Today only a reminder appears after each step, and the reminders cost too (about 5 points over the four films). | 2–4 |
| 2 | Run routine work on Sonnet, as the rulebook already says | Vetoed had 1 Sonnet chat in 19, yet it re-rendered the animatic three times, ran the final, and did the logs. Coplifting had 9 of 30. | 3–5 |
| 3 | Cut the start-up reading back to about 30,000 | It is 12% of cost and did not shrink after the trim. Find what was added. | 1.5–2.5 |
| 4 | Hand over before 140 steps, never past 150 | 23 chats ran over and carry 38% of the cost. | 1–2 |
| 5 | Never leave a chat idle over an hour | About 1 point per film is lost to re-reading after gaps. The rule exists; make the tool end the chat with the handover first. | about 1 |
| 6 | Stop faults reaching the animatic | The fixes from the Vetoed lessons (props at life size, vanishing-things check, the 4-frame engine fix, the approved-parts catalogue) are the first of these. Their saving can only be measured on the next film. | unknown yet; this is the lever that gets below 20% |

Total of 1 to 5: about **9–14 points**, so an average film of about 36% would land near **24–26%**.

# 5. Honest limits

- Reaching 15–20% **is not guaranteed** by the above. Levers 1–5 alone stop at about 24%. The last 5 points have to come from fewer redraws (lever 6) and from reusing finished parts.
- The planned numbers are also too high for two films; plans of 22–27% cannot meet a 15–20% aim.
- Stage marks and note counts are missing on most chats, so I cannot say how much each round cost. The note table added on 18 December starts to fix this.
- A film's cost here is the ledger's figure. Where the app's own figure was not imported, it is an estimate.

# 6. Decisions needed

1. Y or N: the tools refuse a plain hand search of the shared tool code and give the finder's answer instead (lever 1).
2. Y or N: animatic re-renders, final render, saving and logs always start as their own Sonnet chat, and the handover refuses to carry them on in Opus (lever 2).
3. Y or N: open a tool job to find why the start-up reading did not fall, and cut it to about 30,000 (lever 3).
4. Y or N: set the next film's plan at 20% or below, with the later stages planned at what they really cost.

# This audit's own cost

This is process work, so it is kept off every film's 15%.
