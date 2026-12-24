#!/usr/bin/env python3
"""notesteps: how many steps a chat has taken, counted silently for the film's cost record (ledger.py stage).

The counter per note and its warnings at 12 and 20 steps went on 24 Dec (Sam's Y): 91 of the 121 notes that passed 12 steps went on past 20 all the
same, and the average never fell. In git before that day.

MAP
  step() ......... PostToolUse hook: one tool call = one step; says nothing
  stage_steps() .. the steps since this chat's last stage mark, and the mark moved to now
"""
import json
import os
import sys

STATE = os.path.expanduser('~/.claude/notesteps')


def _load(sp):
    try:
        with open(sp) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def step(inp, state_dir=STATE):
    os.makedirs(state_dir, exist_ok=True)
    sp = os.path.join(state_dir, os.path.basename(inp.get('transcript_path') or 'chat').split('.')[0] + '.json')
    st = _load(sp)
    st['total'] = st.get('total', 0) + 1
    with open(sp, 'w') as fh:
        json.dump(st, fh)


def stage_steps(state_dir=None, chat=None):
    """Replay test 2 (Sam's Y, 27 Nov: "steps counted per stage and saved for good"): this chat's steps since its
    last stage mark (or its start), and the mark moved to now. ledger.py stage writes it into the film's ledger, so a
    later test compares stage with stage (the 4 Nov chats were gone: only shares of the week were left). None when
    nothing was counted."""
    state_dir = state_dir or STATE
    files = sorted((os.path.join(state_dir, f) for f in os.listdir(state_dir)), key=os.path.getmtime) \
        if os.path.isdir(state_dir) else []
    if chat:
        files = [f for f in files if os.path.basename(f).startswith(chat)]
    if not files:
        return None
    st = _load(files[-1])
    n = st.get('total', 0) - st.get('stage_at', 0)
    st['stage_at'] = st.get('total', 0)
    json.dump(st, open(files[-1], 'w'))
    return n


if __name__ == '__main__':
    try:
        import hookran
        hookran.ran('notesteps.py')
        step(json.load(sys.stdin))
    except Exception:
        pass                                         # never break a chat over a count
