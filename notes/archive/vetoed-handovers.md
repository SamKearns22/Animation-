# Vetoed: old handovers

### Plan chat handover (17 Dec)
- **Rules that bite next:** 11 (shot board before any move), 102 (moves by numbers), 38 (Trump face-on only until his turned head is built)
- **Done:** plan (17 Dec): brief, Sam's answers, beat sheet agreed with acting notes; the aide drawn (story/vetoed-people.txt; sheet sent: animations/vetoed/aide-sheet.jpg).
- **Spent against the estimate (rules 24 and 44):** plan: est 1.0 / see ledger.
- **Next:** build chat 2 (Opus, high): source/vetoed.py from the satire template; shot 1 = MidTerminal's door camera with the aide walking in; shot 2 = Huang-derful shot 4's straight-on desk camera (huangderful_s4 CAM4, trump_item, trump_arms_item), no Christmas, no cash, no Jensen; aide standing before the desk on the right, body front-on, eyes on Trump; the paper; then `rough.py board vetoed` and send it.
- **Needs Sam:** Y on the aide; Y to building Trump's side and three-quarter views (he must walk out left and back: his face is front-on only today).
- **Read:** guides/job-packs.md "Build"; guides/satire.md Start, Movement, One set one plan.
- **Lost / Added:** Added: a small flag pin on the aide's lapel (in the plan Sam saw; not drawn yet).
- **Open rule requests:** none.
- **For Claude:** midterminal_set (MS.render, DESK_CHAIR, put_seated), midterminal_moves (door_items, trump_item walk-in: use for the aide), midterminal_cast.TRUMP (raises for any non-front view), huangderful_s4 (cam4, trump_item, trump_arms_item), people.load('vetoed'), prepper_cast.glock, fxsprites fire. Practice side chat: notes/learn/vetoed-props/.


### Build chat 2, board 1 handover (17 Dec)
- **Rules that bite next:** 102 (moves by numbers), 38 (Trump face-on only until his turned head is built), 89 (props critiqued alone)
- **Done:** plan (17 Dec); build chat 2 (17 Dec): source/vetoed.py (blocking only: marks, timeline, both cameras); shot board sent and recorded (animations/vetoed/shot-board.jpg + beats-board.jpg).
- **Spent against the estimate (rules 24 and 44):** plan 1.0, board: see ledger (`ledger.py stage vetoed board` ran via sent --board).
- **Next:** on Sam's Y to the board: moves chat (Opus, high): props in from the side chat (notes/learn/vetoed-props/); moves by numbers (rule 102): the aide's walk-in with the held paper and the lay-down from MARKS['aide_lay'], Trump's stand, pistol from the jacket (prepper_cast.glock), 4 shots, reel; seated forearms on the desk (huangderful_s4 trump_joints + trump_arms_item, copied: its import turns on Christmas); then the axe, pour, match; exits left wait for Sam's answer on Trump's turned views.
- **Needs Sam:** Y to the board; Y to leaving out the two chairs before the desk; Y on the aide; Y to building Trump's turned views.
- **Read:** guides/job-packs.md "Build"; guides/satire.md Movement, One set one plan; source/vetoed.py MAP.
- **Lost / Added:** Lost (asked): the two wooden chairs before the desk. Added: a small flag pin on the aide's lapel (not drawn yet).
- **Open rule requests:** none.
- **For Claude:** vetoed.py: T (timeline estimates, no takes yet), MARKS, CAMS['desk'] = ((0.45,1.35,-2.0),(0.45,1.25,3.0),1650), WALK 0.7 m/s (faster and he reaches the lens before the cut); B.SS and body.SS both 1 for stills (people draw at body.SS). People: people.install(people.load('vetoed')) (load alone gives the retired stand-in head). Fire: MV.flames on the desk top (placeholder until fxsprites).


