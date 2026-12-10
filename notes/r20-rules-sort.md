# R20: sort the rulebook (Sam, 9 Dec; process job, costed apart from any film)

Sam, 9 Dec: the rule sheet should be condensed, reorganised and sorted so less is read; rules a tool simply does should be
part of the kit, not rules to read ("Right first time").

## Where things stand
- Done: rules 8, 50, 48, 88, 63, 65 deleted; 39 rules moved to "Built in" (tags beside the code, `builtin.py`); 25 left as
  rules (17 to read, 8 marked ASK); rule 93 wins and every send advises; rule 89 advice only; rule 59 wins over the 26 Nov line.
- Next (Sonnet, medium): only on Sam's answers to the ASK questions: make likeness, woman or man, room tone and voice polish
  automatic (small); hair, beards and eye-lines one priced job each; leave moves by numbers; make rule 14's refusal advice only.
- Needs Sam: the five ASK questions (small ones automatic Y/N; medium ones priced later Y/N; leave moves by numbers Y/N;
  rule 14 refusal advice only Y/N; saved example for rule 102 Y/N).
- Open: 23 built-in rules name no test (a listed gap, Sam's Y, 9 Dec); rule 90's two named tests do not exist (names removed).
- Read: `guides/film-quality-rules.md`; `guides/kit-catalogue.md` "Built in"; `guides/rule-history.md` "Changes of 9 Dec" and
  "Sorting pass".
- For Claude: source/builtin.py (tags, `check`, `untested`); kittest `built_in_table_from_tags`.

## Sam, 10 Dec
- Sam: "Explain 3" (moves by numbers: answered in chat) and "room tone shouldn't be a check we need anymore and can be deleted entirely from project."
- Next (Opus, medium; a fix): delete room tone entirely: rule S3 (already out of the rulebook? no: it is an ASK row), `filmkit.hiss_check` and its kittest `hiss_heard_only_between_lines`, the calls in the films (about 17 files: grep -il "room tone|hiss" source), `rule_proofs.json` entry, catalogue lines, and any code that ADDS room tone. Keep every film's output sound as it is today unless a film actually lays room tone. Tell Sam what went (one "Lost:" line). Then the other four ASK questions still wait on Sam.
