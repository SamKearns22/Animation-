"""kittests_dumbsday_lessons: the repairs from Dumbsday's lessons (Sam's "Y to all", 20 Dec; notes/dumbsday-lessons.md).
Each test puts the old behaviour back for a moment and passes only if the old one fails and the new one holds.

    python3 source/kittests.py --names NAME
"""
import json
import os
import sys
import tempfile

from kittests import test  # noqa: F401  (the shared helpers stay in kittests.py)

HERE = os.path.dirname(os.path.abspath(__file__))


def _record(lines):
    p = tempfile.mktemp(prefix='kt-rec-', suffix='.jsonl')
    with open(p, 'w', encoding='utf-8') as fh:
        for i, (shape, text) in enumerate(lines):
            fh.write(json.dumps({'type': 'user', 'timestamp': f'2026-12-19T10:{i:02d}:00',
                                 'message': {'role': 'user', 'content': text}, **shape}) + '\n')
    return p


@test
def turns_reads_typed_messages():
    """Dumbsday lessons 1 (Sam's Y, 20 Dec): the end-of-chat checks read 0 of Sam's messages, because turns() skipped
    any line with an origin and the app stamps his typed ones origin "human", promptSource "sdk" (session 8421f59b).
    A record of that shape: Sam's two typed notes are read; the parent's seed (a task notice), a chain-written opening
    stamped "human" (as nxtzghzw.md saved one) and a peer are not; Sam's words above a pasted handover still are. The
    old test reads none of Sam's, and the ledger's note count goes from 0 to 3."""
    import handover as H
    import ledger as L
    typed = {'origin': {'kind': 'human'}, 'promptSource': 'sdk'}
    rec = _record([
        ({'origin': {'kind': 'task-notification'}, 'promptSource': 'system'},
         'Read CLAUDE.md. First thing: `python3 source/handover.py start session_x --film dumbsday`.'),
        (typed, "Vetoed, chat 3 (Opus, high): the movement.\nFirst run `python3 source/handover.py start s --film v`"),
        (typed, "Thor's cape goes through his arm at 12 seconds"),
        ({'origin': {'kind': 'peer'}}, 'Chat 2 finished the costume sheet.'),
        (typed, 'The close ups are too close. And Yelena does not look at whoever speaks'),
        (typed, 'Please carry on with the axe.\n\nHandover: axe chat 3 to 4. READ THIS FIRST.'),
    ])
    bad = []
    got = [x for _, x in H.sam_messages(rec)]
    want = ["Thor's cape", 'The close ups', 'Please carry on']
    if [g[:len(w)] for g, w in zip(got, want)] != want or len(got) != 3:
        bad.append(f'new: read {[g[:20] for g in got]}, want {want}')
    n, _ = L.count_notes(rec, 'no-such-film')
    if n != 3:
        bad.append(f'new: ledger counted {n} notes, want 3')
    keep = H._robot
    H._robot = lambda d: bool((d.get('origin') or {}).get('kind') or d.get('promptSource') == 'system')   # the old way
    try:
        old = H.sam_messages(rec)
        n0, _ = L.count_notes(rec, 'no-such-film')
    finally:
        H._robot = keep
    if old or n0:
        bad.append(f'the old way read {len(old)} messages, counted {n0} (expected 0: the test does not tell them apart)')
    os.remove(rec)
    return not bad, '; '.join(bad) or 'typed messages read (3), seeds and peers dropped; the old way read 0'
