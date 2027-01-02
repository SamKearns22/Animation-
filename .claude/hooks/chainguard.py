#!/usr/bin/env python3
"""Chain guard: every chat in the chain runs on the model its handover names (cost-spike fix 6, Sam's Y, 27 Nov).

Why (Sam's weekly spike report, 27 Nov, point 4): the Brexit animatic chat was set up on Sonnet and switched to Opus
partway, then ran 3 hours and restarted 5 times on Opus. The rule ("a chat on the wrong model for its next stage opens
one on the right model, never carries on") had no check that runs during a chat: modelguard.py refuses only routine
commands, so the discussion and the restarts went on unseen; and create_session could be called with no model,
leaving the new chat on whatever the parent ran.

MAP
  family() ...... a model id -> 'opus', 'sonnet', 'haiku', 'fable' or ''.
  expect() ...... `chainguard.py expect MODEL` (handover.py start calls it from the film notes' Next line): this chat
                  should run on MODEL. Kept in ~/.claude/chainguard/CHAT.
  decide() ...... the hook. PreToolUse on create_session: refused without an explicit `model` (the handover's);
                  with one, it must be the family the film's newest Next line names (handed_model; R15, 17 Dec:
                  DWP'd chat 14 opened on Opus against a Sonnet Next line), else refused until the model or the Next
                  line is put right; then start_line() adds the start card's command to an opening message lacking it (R16, Sam's Y).
                  PostToolUse on every tool: when this chat's newest reply came from another family than expected
                  (at start, or switched partway), one line: stop, open the right chat. Said again only if the model
                  changes again. "Override" in Sam's latest message skips both (logged).
  round_effort()  an Opus chat opened on a round of Sam's notes is set to medium effort (Sam's Y, 23 Dec; rounds.py)
  test() ........ kittest chain_model_lock: the 27 Nov animatic chat's switch trips it; a right-model chat does not.

    python3 .claude/hooks/chainguard.py test
"""
import json
import os
import re
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STATE = os.path.expanduser('~/.claude/chainguard')
LOG = os.path.join(ROOT, 'notes', 'logs', 'chainguard.log')
CREATE = 'create_session'

SAY_CREATE = ("CHAIN GUARD: create_session needs the model passed explicitly (`model`: the one the handover's Next "
              "line names, e.g. \"sonnet\" for an animatic, \"opus\" for a fix), and the effort for Opus. Without it the "
              "new chat runs on whatever this one runs on (the 27 Nov animatic chat ended up on Opus). Call it again "
              "with model set.")
SAY_MISMATCH = ("CHAIN GUARD: this opens the next {film} chat on {got}, but the film's newest Next line names {want} "
                "(\"{line}\"). A chat handed to {want} must open on {want} (R15: DWP'd chat 14, 4 Dec, was opened on "
                "Opus against a Sonnet Next line). Call create_session again with model \"{want}\"; or, if this chat "
                "really needs {got} (a fix from Sam's notes, say), first rewrite the newest Next line in "
                "notes/{film}.md to name {got} and why, then call it again. Sam's word 'override' skips this.")
SAY_SWITCH = ("CHAIN GUARD: this chat was handed over for {want} but is now running on {got}{how}. Stop here: finish "
              "only a step already half done (a commit, a push), then open the {want} chat with create_session "
              "(model \"{want}\", the project attached, the same handover) and do no more work in this one "
              "(CLAUDE.md, Models and chats). Sam's word 'override' skips this.")


def family(model):
    m = re.search(r'opus|sonnet|haiku|fable|mythos', str(model or ''), re.I)
    return m.group(0).lower().replace('mythos', 'fable') if m else ''


def _chat(transcript):
    return os.path.basename(transcript or 'chat').split('.')[0]


def expect(model, transcript, state=STATE):
    os.makedirs(state, exist_ok=True)
    st = {'want': family(model), 'said': ''}
    json.dump(st, open(os.path.join(state, _chat(transcript) + '.json'), 'w'))
    return st['want']


def _served(transcript):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import modelguard
    return modelguard.served_model(transcript)


def _override(what, inp):
    try:
        sys.path.insert(0, os.path.join(ROOT, 'source'))
        return __import__('override').skip(what, inp.get('transcript_path'), sys.stderr)
    except Exception:
        return False


def _log(kind, detail, log):
    try:
        os.makedirs(os.path.dirname(log), exist_ok=True)
        with open(log, 'a', encoding='utf-8') as f:
            f.write('\t'.join([datetime.now(timezone.utc).isoformat(timespec='minutes'),
                               os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID', '')[-8:] or 'local', kind, detail]) + '\n')
    except OSError:
        pass


START = 'handover.py start'


def _parent_film():
    """This chat's session id (session_..., from the app's address) and its ledger record's film or job, for the
    start line; ('', '') when unknown (then nothing is added)."""
    sid = os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID', '')
    sid = 'session_' + sid.split('_', 1)[1] if '_' in sid else ''
    try:
        sys.path.insert(0, os.path.join(ROOT, 'source'))
        import handover, ledger
        return sid, ledger.film_of(handover.this_record()) or ''
    except Exception:
        return sid, ''


# pause-cost job (24 Dec): a finished chat woken by the chat it opened loads its whole history again. Night of 23 Dec:
# four such messages, $13.50 (3.7% of a week). The app tells an opened chat to report back "unless it asks otherwise".
WANTS = re.compile(r'report back|message (?:me|this chat)|tell this chat|send_message|@parent|do not message', re.I)
NO_REPORT = ('\n\nWhen this job is done, tell Sam in this chat and write it in the notes. Do not message the chat that '
             'opened this one: it is finished, and waking it loads its whole history again (about 1% of a week).')


def opening(tin, parent=None, film=None):
    """The opening message as it goes out: the start card's line (start_line), then NO_REPORT, each only when missing."""
    out = start_line(tin, parent, film)
    new = dict(out['hookSpecificOutput']['updatedInput'] if out else tin)
    prompt = str(new.get('prompt') or '')
    if not prompt or WANTS.search(prompt):
        return out
    new['prompt'] = prompt.rstrip() + NO_REPORT
    return {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'updatedInput': new}}


def start_line(tin, parent=None, film=None):
    """R16 part 2 (Sam's Y, 9 Dec): the next chat's opening message always names the start card. Coplifting's chats
    took a median 33 steps (0.41% of a week each, ~22% of a chat) before their first real change, against 14-20 on
    the films before, hand-reading notes and kit code the start card prints in one step. When the prompt lacks
    `handover.py start`, the line is added to it (nothing refused, nothing asked)."""
    prompt = str(tin.get('prompt') or '')
    if not prompt or START in prompt:
        return None
    if parent is None:
        parent, film = _parent_film()
    if not parent:
        return None
    line = f'python3 source/{START} {parent}' + (f' --film {film}' if film else '')
    new = dict(tin, prompt=prompt.rstrip() + '\n\nFirst step, before anything else (the start card: the notes, the '
                                              f'pack and the code to open, in one step): `{line}`')
    return {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'updatedInput': new}}


def handed_model(tin, film=None, notes=None):
    """R15 (17 Dec): (want, film, Next line) for a create_session: the family the film's newest Next line names. The
    film is the opening prompt's `--film X` (the start line), else this chat's own film. ('', film, '') when none."""
    m = re.search(r'--film\s+([\w-]+)', str(tin.get('prompt') or ''))
    film = (m and m.group(1)) or film
    if film is None:
        film = _parent_film()[1]
    try:
        sys.path.insert(0, os.path.join(ROOT, 'source'))
        import handover
        p = notes or (film and os.path.join(ROOT, 'notes', f'{film}.md'))
        if not p or not os.path.exists(p):
            return '', film, ''
        line = (handover.next_lines(p) or [''])[-1].strip()
        return family(handover.next_model(film, p)), film, line
    except Exception:
        return '', film, ''                      # never block a handover over an unreadable note


SAY_EFFORT = ("CHAIN GUARD: this opens a round of Sam's notes, so its effort was set to medium (Sam's Y, 23 Dec: the next four "
              "rounds, then compared; source/rounds.py). An effort Sam named himself, or his word 'override', leaves it as asked.")


def asked_effort(effort, path):
    """Sam, 2 Jan 2027: "if I ask for it, I want it to be an implicit override". True when one of his last typed
    messages names this effort with the model or the word effort ("on Opus Extra", "high effort")."""
    word = {'xhigh': r'(?:extra(?:[ -]high)?|x-?high)', 'high': 'high', 'max': 'max', 'low': 'low'}.get(effort)
    if not word or not path:
        return False
    sys.path.insert(0, os.path.join(ROOT, 'source'))
    import override
    try:
        raw = open(path, 'rb').read()[-4_000_000:].decode('utf-8', 'replace').splitlines()
    except OSError:
        return False
    said = []
    for ln in reversed(raw):
        try:
            t = override._text(json.loads(ln))
        except ValueError:
            continue
        if t is not None:
            said.append(t)
        if len(said) == 10:
            break
    pat = rf'\b(?:opus|sonnet|effort)\b(?: level)?[ ,:]*(?:(?:on|to|at) )?{word}\b|\b{word}[ -]effort\b'
    return any(re.search(pat, t, re.I) for t in said)


def round_effort(tin, film, line, inp=None, log=LOG):
    """Cost-cutting job E (Sam's Y, 23 Dec): an Opus chat opened on a round of Sam's notes runs on medium effort (nothing set
    it before: Birthday's ran on high). The changed input, or None (not a round, already medium, or his override)."""
    if family(tin.get('model')) != 'opus' or tin.get('effort') == 'medium':
        return None
    try:
        sys.path.insert(0, os.path.join(ROOT, 'source'))
        import rounds
        if not rounds.is_round(tin.get('title'), tin.get('prompt'), line, film):
            return None
    except Exception:
        return None                              # never block a handover
    if inp is not None and asked_effort(tin.get('effort'), inp.get('transcript_path')):
        _log('override', f'effort {tin.get("effort")} asked by Sam ({film})', log)
        return None
    if inp is not None and _override('chain guard (medium effort on a notes round)', inp):
        return None
    _log('effort', f'{tin.get("effort") or "none"} -> medium ({film}): ' + str(tin.get('title', ''))[:50], log)
    return dict(tin, effort='medium')


def decide(inp, state=STATE, log=LOG, served=None, parent=None, film=None, notes=None):
    name = str(inp.get('tool_name', ''))
    tin = inp.get('tool_input') or {}
    if inp.get('hook_event_name', 'PreToolUse') == 'PreToolUse':
        if not name.endswith(CREATE):
            return None
        if str(tin.get('model') or '').strip():
            want, fm, line = handed_model(tin, film, notes)
            got = family(tin.get('model'))
            if want and got and got != want:
                if _override('chain guard (create_session on another model than the Next line)', inp):
                    _log('override', f'create_session {got}, Next line {want}', log)
                else:
                    _log('refused', f'create_session {got}, Next line {want} ({fm}): ' + str(tin.get('title', ''))[:50], log)
                    return {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                   'permissionDecisionReason': SAY_MISMATCH.format(
                                                       film=fm, got=got, want=want, line=line[:120])}}
            eff = round_effort(tin, fm or film, line, inp, log)
            out = opening(eff or tin, parent, fm or film)
            if eff and not out:
                out = {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'updatedInput': eff}}
            if eff:
                out['hookSpecificOutput']['additionalContext'] = SAY_EFFORT
            return out
        if _override('chain guard (create_session without a model)', inp):
            _log('override', 'create_session without model', log)
            return None
        _log('refused', 'create_session without model: ' + str(tin.get('title', ''))[:60], log)
        return {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                       'permissionDecisionReason': SAY_CREATE}}
    sp = os.path.join(state, _chat(inp.get('transcript_path')) + '.json')
    try:
        st = json.load(open(sp))
    except (OSError, ValueError):
        return None
    if not st.get('want'):
        return None
    got_model = served(inp.get('transcript_path')) if served else _served(inp.get('transcript_path'))
    got = family(got_model)
    if got and got == st['want'] and (not st.get('seen') or st.get('said')):
        st.update(seen=True, said='')               # on the right model (again): a later switch is said anew
        json.dump(st, open(sp, 'w'))
    if not got or got == st['want'] or st.get('said') == got:
        return None
    st['said'] = got
    json.dump(st, open(sp, 'w'))
    if _override('chain guard (wrong model for this stage)', inp):
        _log('override', f"want {st['want']}, got {got}", log)
        return None
    _log('switch', f"want {st['want']}, got {got_model}", log)
    how = ' (switched partway)' if st.get('seen') else ''
    return {'hookSpecificOutput': {'hookEventName': 'PostToolUse',
                                   'additionalContext': SAY_SWITCH.format(want=st['want'], got=got, how=how)}}


def main(argv):
    if argv[:1] == ['test']:
        return test()
    if argv[:1] == ['expect']:
        sys.path.insert(0, os.path.join(ROOT, 'source'))
        import handover
        print('chainguard: this chat should run on ' + (expect(argv[1], handover.this_record()) or 'any model'))
        return 0
    try:
        sys.path.insert(0, os.path.join(ROOT, 'source'))
        __import__('hookran').ran('chainguard.py')
    except Exception:
        pass
    try:
        out = decide(json.load(sys.stdin))
    except Exception:
        return 0                                     # never break a chat over the guard
    if out:
        print(json.dumps(out))
    return 0


def test():
    """The fault, saved as an example: the 27 Nov Brexit animatic chat (Sam's spike report, point 4) was handed over
    for Sonnet and ran on Opus after a switch partway; and a create_session with no model."""
    import tempfile
    d = tempfile.mkdtemp()
    st, log = os.path.join(d, 'st'), os.path.join(d, 'log')
    bad = []
    C = 'mcp__claude-code-remote__create_session'
    none = os.path.join(d, 'no-notes.md')
    # R15 (17 Dec), the real case: DWP'd chat 13 opened chat 14 with model "opus" while notes/dwpd.md's newest Next
    # line read as below (handed to Sonnet); the chat ran on Opus. Now refused; "sonnet" is let through.
    dw = os.path.join(d, 'dwpd.md')
    open(dw, 'w').write('- **Next (chat 11, Sonnet):** look at frames 47.0-50.6 s at full size (sheet in the hand at '
                        'the pinch, swing, the drop, the chair\'s roll against the desk leg and her feet); then ...\n')
    ask = lambda m, prompt="DWP'd chat 14: Sam's notes on animatic 3": decide(
        {'tool_name': C, 'tool_input': {'prompt': prompt, 'model': m, 'title': "DWP'd chat 14"}}, st, log,
        parent='session_01J1JB7WPFHC8cUiwo9qTDgy', film='dwpd', notes=dw)
    r = json.dumps(ask('opus'))
    if '"deny"' not in r or 'names sonnet' not in r:
        bad.append(f'DWP\'d chat 14 opened on Opus against a Sonnet Next line was let through: {r[:200]}')
    if '"deny"' in json.dumps(ask('claude-sonnet-5-5')):
        bad.append('DWP\'d chat 14 on Sonnet, as its Next line names, was refused')
    open(dw, 'a').write('- **Next (chat 14, Opus medium): Sam\'s three notes on animatic 3.**\n')
    if '"deny"' in json.dumps(ask('opus')):
        bad.append('Opus refused after the newest Next line was rewritten to name Opus')
    if not decide({'tool_name': C, 'tool_input': {'prompt': 'animatic', 'title': 'chat 37'}}, st, log):
        bad.append('create_session without a model was allowed')
    if 'deny' in json.dumps(decide({'tool_name': C, 'tool_input': {'prompt': 'animatic', 'model': 'sonnet'}}, st, log,
                                   parent='session_01TEST', film='coplifting', notes=none)):
        bad.append('create_session with a model was refused')
    # Cost-cutting E (23 Dec): the same chat, a round of Sam's notes on a film with code, asked for on high, opens on medium
    import types
    was = sys.modules.get('rounds')
    sys.modules['rounds'] = types.SimpleNamespace(is_round=lambda t, p, ln, f, root=None: "notes on animatic" in (p or ''))
    hi = lambda p: json.dumps(decide({'tool_name': C, 'tool_input': {'prompt': p, 'model': 'opus', 'effort': 'high', 'title': 'x'}},
                                     st, log, parent='session_01TEST', film='dwpd', notes=dw))
    a, b = hi("DWP'd: Sam's notes on animatic 3"), hi('Plan the next film')
    if '"effort": "medium"' not in a or START not in a or '"effort": "medium"' in b:
        bad.append(f'a notes round was not set to medium, or a planning chat was: {a[:160]} / {b[:160]}')
    said = os.path.join(d, 'said.jsonl')
    for words, want in (('hand over on Opus Extra to fix the arm', True), ('the arm needs extra care', False), ('set the effort level to extra', True)):
        open(said, 'w').write(json.dumps({'type': 'user', 'message': {'content': words}}) + '\n')
        if asked_effort('xhigh', said) != want:
            bad.append(f'effort asked by Sam read wrongly from: {words}')
    sys.modules.pop('rounds')
    if was:
        sys.modules['rounds'] = was
    # R16 part 2 (Sam's Y, 9 Dec): Coplifting chat 8's opening message (chainguard.log, 7 Dec) named no start card
    seed = "Coplifting chat 8: Sam's view on the grabs, then the employee's arms. Read notes/coplifting.md."
    got = decide({'tool_name': C, 'tool_input': {'prompt': seed, 'model': 'opus', 'title': 't'}}, st, log,
                 parent='session_01TEST', film='coplifting', notes=none)
    new = ((got or {}).get('hookSpecificOutput') or {}).get('updatedInput') or {}
    if (not new.get('prompt', '').startswith(seed) or new.get('model') != 'opus' or new.get('title') != 't'
            or 'handover.py start session_01TEST --film coplifting' not in new['prompt']):
        bad.append(f'start line not added to an opening message without one: {new}')
    if json.dumps(decide({'tool_name': C, 'tool_input': {'prompt': 'Run python3 source/handover.py start session_01X --film r7',
                                                         'model': 'opus'}}, st, log, parent='session_01TEST', film='r7',
                         notes=none)).count('handover.py start') != 1:
        bad.append('start line added twice')
    if decide({'tool_name': 'Bash', 'tool_input': {'command': 'echo create_session'}}, st, log):
        bad.append('a Bash command was refused')
    tr = os.path.join(d, 'animatic.jsonl')
    expect('claude-sonnet-5-5', tr, st)
    served = {'m': 'claude-sonnet-5-5'}
    post = lambda: decide({'hook_event_name': 'PostToolUse', 'tool_name': 'Bash', 'transcript_path': tr}, st, log,
                          served=lambda _t: served['m'])
    if post():
        bad.append('a chat on its handover model was told to stop')
    served['m'] = 'claude-opus-5-5'                 # switched partway, as on 27 Nov
    first, again = post(), post()
    if not first or 'running on opus (switched partway)' not in json.dumps(first) or again:
        bad.append(f'switch to Opus: first {first}, repeated {again}')
    served['m'] = 'claude-sonnet-5-5'
    if post():
        bad.append('back on Sonnet but still told')
    expect('', os.path.join(d, 'free.jsonl'), st)  # no model named: never speaks
    if decide({'hook_event_name': 'PostToolUse', 'tool_name': 'Bash', 'transcript_path': os.path.join(d, 'free.jsonl')},
              st, log, served=lambda _t: 'claude-opus-5-5'):
        bad.append('spoke with no model named')
    print('chainguard test: ' + ('OK' if not bad else 'FAILED: ' + '; '.join(bad)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
