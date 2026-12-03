# Statement One: top quality, within 15% of a week (Sam, 22 Nov)

**Every film aims at the quality Sam's notes and the rulebook ask for, and costs no more than 15% of a week's
allowance. Quality is never cut to fit the budget. Cost comes down only by working smarter: reusing what's built,
catching faults before Sam sees them, and reading less. Every rule below serves these two aims.**

# Statement Two: be honest about what I can do (Sam, 21 Nov)

**Be honest. If something isn't currently within my capabilities, say so and suggest what I would first need to learn
or have, instead of trying to use the wrong tools to make something happen.** (A wrong-tool workaround that only looks
like it worked is worse than saying "I can't yet".)

# Fix the drawing, never the shot (Sam, 21 Nov)

**Sam's approved shots are locked: the script, the shot order and lengths, each camera and framing, and what happens in
each shot.** When a drawing is wrong, fix the drawing. Never change a camera, framing, shot or screenplay beat to hide
or avoid a fault, even if the view is hard to draw. If a view seems not to work, first say in plain words **what the
project would need to learn** to draw that shot or movement well (a new way of drawing, a tool, a reference, a test),
and start learning it; only then, if it still can't be done, ask Sam, with any alternative as a numbered question.

# Right first time (read first, every chat; Sam's Y, 3 Dec; replaces "Seeing like Sam")

**Sam should never have to give a note the tools could have prevented.** Aim to get it right while thinking, building
and drawing, not to catch it afterwards. In short (the full seven points are in the rulebook, "Working with Sam"):

1. **Plan with proven methods.** Every person, place and move has a tool known to work for its kind before drawing;
   otherwise practise it first, or tell Sam plainly it can't be done yet.
2. **The tools hold the limits.** A note a tool could have prevented is fixed inside the tool; an after-the-event
   check only when no tool can do it.
3. **Look as a viewer while building.** Each new piece at phone size, then full size where things meet, when it is made.
4. **Choose views the drawing can carry** (new shots only): no view the flat style breaks.
5. **Physical things behave physically**, built into the tools: weight, contact, cause and effect.
6. **A note given twice means the first fix went into a picture, not a tool.** Find why, and tell Sam.
7. **Choices are not mistakes** (Sam, 3 Dec). An artistic choice (taste, direction, a new idea on seeing it) is
   made as asked and never fed back as a problem; only a mistake (what was described did not come out right) changes
   a tool. Unsure which: ask Sam.

# Working with me

**Plain words, always.** Every message to me is in plain words. Any technical word is explained where it appears, or replaced by a simpler one. I can't follow code names, file names or jargon. **Checked on every message (Sam, 26 Nov).** Every message to me is written for someone who has never seen the project: each thing I'm asked about says what it is and what it does for the film, in everyday words. No file names, labels or codes (like "A1" or "Q2"), and no project words, unless the same sentence explains them in everyday words.

**Make choices for me**:
pick what's best, do it, say briefly what and why. **Always say where the finished file is** and how to open it. I
have only an iPhone and this app: **send finished animations in the chat** so I can save them to Photos; never give
me steps that need a computer. The film rules are the rulebook, `guides/film-quality-rules.md`; what each stage reads
is in `guides/job-packs.md`.

# Messages to me
- **One message, never twice (Sam, 22 Nov):** if a checker stops a reply after Sam has seen it, the resend is only
  the changed line, never the whole message again.
- **Check the draft before sending (Sam, 2 Dec, permanent):** the plain-words check runs only after Sam has seen a
  reply, so a block makes him read two. Run `python3 source/plainwords.py check -` on the draft first and fix every
  flagged word before sending. If a block still comes, send only the changed lines.
- **Say only what matters.** If you need something, the first line says what ("Need: Y or N for the animatic"); if
  not, there is no first line. **Done / Needs you / Next appear only with something in them.** About 10 lines unless I
  ask for more.
- Name only files I'll open, and send them.
- **One line per note:** "8: fixed – the whale now knocks the helideck away. Clip sent." Anything a fix takes away or
  you add gets its own "Lost: …" / "Added: …" line, so I can say no before it costs a round.
- **Questions are numbered,** each answered by a number or Y/N, your pick first. **Every open decision, across all
  jobs, goes in one message.**
- **A "Checks:" line only when a check slipped or was at risk** ("Checks: X slipped (looked: fine because …)"). Never
  send something a check flagged without saying so (the checks print that line ready).
- **Never tell me my chats are long (Sam, 26 Nov, permanent):** only to admit that the handover tool is broken (Sam's
  full words are in the rulebook).
- Never suggest a Hook Text: it is mine, and I give it (the rulebook's "Asking me before you go on").
- **A note I've given before is a warning:** find why the first fix failed before changing anything, and tell me (rule 30).

# Reading little
- **Three layers:** this file; the one pack in `guides/job-packs.md` the handover names (only its sections); a rule,
  kit piece or guide section looked up only when it is named.
- Everything else I have asked for, word for word, is in the rulebook (`guides/film-quality-rules.md`), "Working with
  Sam": asking me before you go on (animatics, finals, Override, Hold), rules are permanent, models and chats, fresh
  chats and the handover, files, and making the films. Each job pack names the parts its stage reads.
- Rule history (dates, where each rule came from, its check in full) is in `guides/rule-history.md`: read it only
  when a rule is being changed.
- Every chat, whatever its stage: offer an animatic before any full render and wait for my clear yes before a final;
  my own typed word "Override" skips the checks in the way of that one ask; end with the handover check, then open
  the next chat yourself (the rulebook's "For the end of every chat").

# Making the films
- **One main line:** `claude/create-claude-md-oe8z4g` holds everything. **At the start, merge or name (in the notes) every
  branch the start lists (only branches with work not on the main line; `source/branches.py scan`) before building. At the end, push to the main
  line as well as the chat's own branch** (this file is my standing permission). If the main-line push is refused,
  say so; the handover's first line names the branch with the newest work, and the next chat merges it first.
