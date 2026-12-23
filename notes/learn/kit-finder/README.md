# Kit finder replay (R16 chat 4, 29 Nov): measurement only, not wired into anything (Sam's Y needed)
- qs.py: 20 building questions taken from Patriot 5's handovers (Q1) + 7 held out, written before the prototype ran (Q2);
  each with the file that holds the answer.
- replay_find.py: today's page.py find on Q1 (top 3 right: 8/20; Q2: 2/7). It only sees files the film imports, so
  checks (blankcheck, eyesread, whophotos, unison) and kit the film reaches indirectly are invisible to it.
- kitfind_proto.py + replay2.py: one index of every def in source/*.py (kit tests left out, other films' files weighted
  down), names x3, file name x2, docstring and MAP line x1, rarer words count more. Top 3 right: Q1 16/20, Q2 5/7
  (one change made after the first run: kit tests left out, because they are tests, not kit).
  Run: python3 notes/learn/kit-finder/replay2.py notes/learn/kit-finder

# The code helper beside the finder (cost-cutting job F, 23 Dec): NOT adopted
- 37 questions (qs.py), one fresh helper each on the cheapest current model, given only the question and a page of instructions, read-only, kept out of
  notes/. Same mark for both: the answer file in its top three. Finder 26 of 37 (20 first); helper 27 of 37 (22 first). Not clearly better.
- What the helper costs: about 6 steps, 36,000 new and 258,000 re-read tokens, 2,600 written, 17 s a question. The finder costs no tokens, about 15 s.
- They miss different ones: the helper found 7 of the finder's 11 misses; either one found 33 of 37. So a second try after the finder fails might pay; not
  tested against a chat's own search, so not claimed. Limits: run through the Explore kind (a new helper kind loads only in the next chat).
- Files: bench.py (the finder's run), finder-23dec.tsv, helper-23dec.tsv.
