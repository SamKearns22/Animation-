#!/usr/bin/env python3
"""waitcheck: one wait per render (Sam's Y, 29 Nov; saved example notes/learn/waiting-checks/sam-29nov.md).

A chat waiting on a render writes "still drawing, frame 384 of 557" again and again, and each one is a step that
costs. The rule: one long wait per render; a wait that times out is restarted without a message; a status line
only when something changed (the frame number moved on, it finished, it failed).

MAP
  status_text() ... does a message only say the render is still going (no new fact)?
  repeats() ....... a list of message texts -> the status-only ones repeated without the frame number moving
  faults() ........ a transcript (.jsonl) -> repeats among its assistant messages
  test ............ `python3 source/waitcheck.py test`: Sam's three messages are caught; a moving frame number,
                    a finish and a failure pass

    python3 source/waitcheck.py TRANSCRIPT.jsonl
"""
import json
import re
import sys

STILL = re.compile(r'\b(still (drawing|running|rendering|going)|carry on (once|when)|waiting loops?)\b', re.I)
FRAME = re.compile(r'frame\s+(\d+)\s+of\s+(\d+)', re.I)
DONE = re.compile(r'\b(finished|done|failed|error|crashed|took \d)', re.I)


def status_text(text):
    """True for a message that only says the render is still going."""
    if DONE.search(text) and not STILL.search(text):
        return False
    return bool(STILL.search(text))


def repeats(texts):
    """Status-only messages whose frame number did not move since the last status-only one."""
    out, last = [], None
    for i, t in enumerate(texts):
        if not status_text(t):
            continue
        m = FRAME.search(t)
        frame = int(m.group(1)) if m else None
        if last is not None and (frame is None or frame <= last):
            out.append((i, t.strip()[:80]))
        if frame is not None:
            last = frame if last is None else max(last, frame)
        elif last is None:
            last = -1
    return out


def faults(path):
    texts = []
    for line in open(path):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get('type') != 'assistant' or d.get('isSidechain'):
            continue
        c = d.get('message', {}).get('content', [])
        if isinstance(c, str):
            texts.append(c)
        else:
            texts.extend(b.get('text', '') for b in c if b.get('type') == 'text')
    return repeats(texts)


SAM = ["Those were only the waiting loops timing out. The render itself is still running, at frame 384 of 557.",
       "The animatic is at frame 384 of 557 and still drawing. I'll carry on when it finishes.",
       "The animatic is still drawing, at frame 384 of 557. I'll carry on once it finishes."]


def selftest():
    bad = []
    if len(repeats(SAM)) != 2:
        bad.append(f"Sam's three messages: {len(repeats(SAM))} repeats found, wanted 2")
    if repeats([SAM[0], "Still drawing, at frame 480 of 557."]):
        bad.append('a frame number that moved was called a repeat')
    if repeats([SAM[0], 'The animatic finished in 6 minutes. Sending it now.']):
        bad.append('a finish was called a repeat')
    if repeats([SAM[0], 'The render failed at frame 400: out of disk space.']):
        bad.append('a failure was called a repeat')
    return bad


if __name__ == '__main__':
    if sys.argv[1:] == ['test']:
        b = selftest()
        print('FAIL: ' + '; '.join(b) if b else 'ok: three repeated messages caught; progress, finish, failure pass')
        sys.exit(1 if b else 0)
    r = faults(sys.argv[1])
    for i, t in r:
        print(f'message {i}: repeated status: {t}')
    print(f'{len(r)} repeated status message(s)')
