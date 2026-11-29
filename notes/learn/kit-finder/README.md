# Kit finder replay (R16 chat 4, 29 Nov): measurement only, not wired into anything (Sam's Y needed)
- qs.py: 20 building questions taken from Patriot 5's handovers (Q1) + 7 held out, written before the prototype ran (Q2);
  each with the file that holds the answer.
- replay_find.py: today's page.py find on Q1 (top 3 right: 8/20; Q2: 2/7). It only sees files the film imports, so
  checks (blankcheck, eyesread, whophotos, unison) and kit the film reaches indirectly are invisible to it.
- kitfind_proto.py + replay2.py: one index of every def in source/*.py (kit tests left out, other films' files weighted
  down), names x3, file name x2, docstring and MAP line x1, rarer words count more. Top 3 right: Q1 16/20, Q2 5/7
  (one change made after the first run: kit tests left out, because they are tests, not kit).
  Run: python3 notes/learn/kit-finder/replay2.py notes/learn/kit-finder
