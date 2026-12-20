#!/usr/bin/env python3
"""limits: automatic limits on printouts and pictures (reserve job R13; Sam, 26 Nov, Open Wounds chat 39: "Why not?"
to one sheet of pictures, rule 48, and "Why would you only partly keep to it?" to printouts cut to the faults, rule 19).
Prevention, not a reminder: both rules were kept by hand.

WHAT CLAUDE CODE LETS A HOOK DO (checked 5 Dec, honest limits)
  A hook that runs AFTER a step (PostToolUse) can only ADD words for Claude; it cannot shorten what the step printed
  (only an outside MCP tool's answer can be replaced). So the cut is made BEFORE the step (PreToolUse), by changing the
  step itself ('updatedInput'):
  - a shell command is wrapped so its printout goes to a file and only the first 70 and last 30 lines come back, with
    a line saying how many were dropped, where the whole printout is kept and how to ask for a part;
  - a whole-file read (no offset or limit given) of a text file over 120 lines is limited to its first 120 lines,
    with the same kind of line (an explicit offset/limit is always obeyed: that is how a part is asked for).
  tool-health-fix 7 (7 Dec): a cut keeps every fault line from the middle too (up to 30); Grep gets a cap of 80 lines
  unless one is given; an outside (MCP) tool's long answer is cut AFTER it runs (PostToolUse 'updatedMCPToolOutput',
  tested live on 7 Dec: 200 lines came back as 101). NOT covered: Glob (its own cap of 100 files), web pages read by
  a helper (they come back as its short report), a picture from a web browser, and a command run in the background
  or one that calls 'exit' (wrapping would lose its printout; it runs as it was).
  Pictures: a hook sees a picture only when Claude opens a picture file with the Read tool (.png .jpg .jpeg .gif
  .webp). A second picture opened within 3 steps of the last is refused once with "put these on one sheet" and the
  one-step sheet command; asking for the same picture again goes through (a single detail can still be looked at).
  Pictures that come back from other tools (a browser screenshot) are not seen.

    PreToolUse, matcher "*":    python3 .claude/hooks/limits.py           (counts steps; acts on Bash and Read)
    python3 .claude/hooks/limits.py cut FILE       print FILE cut to the limit (the wrapper calls this)
    python3 .claude/hooks/limits.py sheet OUT A.png B.png ...   one labelled sheet from picture files
    python3 .claude/hooks/limits.py test
Escape: put  # all  in a shell command to print it whole.

MAP
  wrap(cmd) ...... the shell command, wrapped so its printout is cut (None when it must run as it was)
  cut_text() ..... the first HEAD and last TAIL lines of a long printout and the 'lines cut' line
  decide() ....... the PreToolUse answer for one step (state per chat in ~/.claude/limits/)
  sheet() ........ several picture files on one labelled sheet
"""
import json, os, re, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.abspath(__file__)
STATE = os.path.expanduser('~/.claude/limits')
KEEP = '/tmp/claude-limits'
CAP, HEAD, TAIL = 120, 70, 30           # past 120 lines: first 70 + last 30 come back
MCP_CHARS = 12000                       # an outside tool's answer longer than this is cut too
GREP_CAP = 80                           # search results: at most 80 lines unless a cap is given
NEAR = 3                                # a second picture within 3 steps of the last is refused once
HELPER_PICS = ('/review/np/', '/source/data/critique/')   # the name test's and the critique's packs: never locked
IMG = re.compile(r'\.(png|jpe?g|gif|webp)$', re.I)
MARK = 'limits.py cut'                  # a wrapped command carries this; never wrapped twice


LIVE = os.path.join(STATE, 'live.log')      # R13 (9 Dec): each real cut and refusal, for tool health's real-use test


def live(kind, what, log=None):
    if os.environ.get('LIMITS_NOLOG') and not log:   # test cuts are not real use (a test gives its own log)
        return
    try:
        os.makedirs(os.path.dirname(log or LIVE), exist_ok=True)
        with open(log or LIVE, 'a') as f:
            f.write(f'{int(time.time())}\t{kind}\t{what}\n')
    except OSError:
        pass


def live_seen(days=7, log=None):
    """{kind: count} of real cuts ('cut', 'read', 'grep', 'mcp') and picture refusals ('picture') in the last days."""
    since, seen = time.time() - days * 86400, {}
    try:
        for ln in open(log or LIVE):
            t, k = ln.split('\t')[:2]
            if float(t) >= since:
                seen[k] = seen.get(k, 0) + 1
    except (OSError, ValueError):
        pass
    return seen


def note(dropped, a, b, n, path):
    return (f"[LIMITS: {dropped} lines cut here (lines {a}-{b} of {n}). The whole printout is kept in {path}. "
            f"To see a part: sed -n '{a},{min(b, a + 99)}p' {path} (keep each ask under {CAP} lines), or grep in it. "
            f"Put  # all  in the command to print it whole.]")


FAULT_RE = re.compile(r'\b(?:FAIL(?:ED|S)?|[Ee]rror|ERROR|Traceback|Exception|STOP|REFUSED|[Rr]efused|broken|partly|'
                      r'WARN(?:ING)?|[Ff]atal|[Dd]enied|BAD|[Mm]issing|not found)\b')
FAULT_MAX = 30                          # tool-health-fix 7: up to 30 fault lines from the cut middle are kept


def cut_text(text, path):
    """Past CAP lines: the first HEAD and last TAIL lines, AND every fault line in between (up to FAULT_MAX: errors,
    FAIL, STOP, refused, partly, broken ...), each cut run marked (tool-health-fix 7, Sam 7 Dec: the cut kept the
    first and last lines, not the faults, so a fault in the middle of a long printout was never seen)."""
    lines = text.split('\n')
    if lines and lines[-1] == '':
        lines = lines[:-1]
    n = len(lines)
    if n <= CAP:
        return '\n'.join(lines), 0
    keep = [i for i in range(HEAD, n - TAIL) if FAULT_RE.search(lines[i])][:FAULT_MAX]
    out, prev, dropped, first = lines[:HEAD], HEAD, 0, True
    for i in keep + [n - TAIL]:
        if i > prev:
            a, b = prev + 1, i
            out.append(note(b - a + 1, a, b, n, path) if first else f'[LIMITS: lines {a}-{b} cut]')
            first, dropped = False, dropped + b - a + 1
        if i < n - TAIL:
            out.append(lines[i])
        prev = i + 1
    return '\n'.join(out + lines[n - TAIL:]), dropped


def wrap(cmd, background=False):
    """The command, run in this same shell (so cd and set variables still carry), its printout (both streams) kept in a
    file, then printed cut; the command's own exit status is kept. None: run it as it was."""
    if not cmd.strip() or background or MARK in cmd or re.search(r'#\s*all\b', cmd):
        return None
    # R13 (9 Dec): a command that calls exit or exec runs in a sub-shell, so exit ends only that and the printout
    # still comes back cut (a folder change inside it does not carry; the command ended anyway)
    o, c = ('(', ')') if re.search(r'(^|[;&|\n(\s])(exit|exec|logout)\b', cmd) else ('{', '}')
    return (f'mkdir -p {KEEP}; __limits_o={KEEP}/print-$$-$RANDOM.txt; {o}\n{cmd}\n{c} > "$__limits_o" 2>&1 < /dev/null; '
            f'__limits_s=$?; python3 "{HERE}" cut "$__limits_o"; (exit $__limits_s)')


def _load(sid, state_dir):
    os.makedirs(state_dir, exist_ok=True)
    p = os.path.join(state_dir, re.sub(r'[^\w.-]', '_', sid or 'local') + '.json')
    st = {'step': 0, 'pic': None, 'again': None}
    try:
        st.update(json.load(open(p)))
    except (OSError, ValueError):
        pass
    return p, st


def _lines(path):
    try:
        with open(path, 'rb') as f:
            head = f.read(4096)
            if b'\0' in head:
                return 0                         # not text (the Read tool shows it its own way)
            return head.count(b'\n') + sum(c.count(b'\n') for c in iter(lambda: f.read(1 << 16), b''))
    except OSError:
        return 0


SAY_SHEET = ("PICTURES: this is the second picture within {near} steps (the last was {last}). Rule 48: look at "
             "several pictures once, on one sheet, never one at a time. In one step: python3 .claude/hooks/limits.py "
             "sheet /tmp/claude-limits/sheet.jpg {last} {this}  (any number of picture files), then open that one "
             "sheet; for a film's frames: python3 source/sheet.py FILM TIMES... If this one picture truly must be seen "
             "alone, open it again: the second ask goes through.")


def decide(inp, state_dir=STATE):
    name, tin = inp.get('tool_name'), dict(inp.get('tool_input') or {})
    sp, st = _load(inp.get('session_id'), state_dir)
    st['step'] += 1
    out = None
    if name == 'Bash':
        if re.search(r'\bsheet(\.py)?\b', tin.get('command', '')):
            st['pic'] = None                     # a sheet is being made: the pictures before it are on it
        w = wrap(tin.get('command', ''), bool(tin.get('run_in_background')))
        if w:
            tin['command'] = w
            out = {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'updatedInput': tin}}
    elif name == 'Grep' and tin.get('head_limit') in (None, 0):
        # tool-health-fix 7: search results get the same kind of cap (the tool's own default is 250 lines)
        tin['head_limit'] = GREP_CAP
        out = {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'updatedInput': tin, 'additionalContext':
               f'[LIMITS: search results capped at {GREP_CAP}; give head_limit and offset to see more.]'}}
    elif name == 'Read':
        path = tin.get('file_path', '')
        if IMG.search(path) and any(h in path.replace('\\', '/') for h in HELPER_PICS):
            pass        # a helper's own pack (Sam's Y, 20 Dec): helpers run side by side share the chat's id, and the
            #             lock refused two of them their only picture (Commons build chat 6); never counted or blocked
        elif IMG.search(path):
            last = st.get('pic') or {}
            if st.get('again') == path or 'sheet' in os.path.basename(path).lower():
                st['again'] = None
            elif last and last.get('path') != path and st['step'] - last.get('step', -99) <= NEAR:
                st['again'] = path
                why = SAY_SHEET.format(near=NEAR, last=last['path'], this=path)
                out = {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                              'permissionDecisionReason': why}}
                live('picture', path, None if state_dir == STATE else os.path.join(state_dir, 'live.log'))
            if not out:
                st['pic'] = {'step': st['step'], 'path': path}
        elif tin.get('offset') is None and tin.get('limit') is None:
            n = _lines(path)
            if n > CAP:
                tin['limit'] = CAP
                say = (f"[LIMITS: {path} has {n} lines; only lines 1-{CAP} were read. Ask for a part with offset and "
                       f"limit (e.g. offset {CAP + 1}, limit 100), or use the code finder for the lines a note touches.]")
                out = {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'updatedInput': tin,
                                              'additionalContext': say}}
                live('read', path, None if state_dir == STATE else os.path.join(state_dir, 'live.log'))
    json.dump(st, open(sp, 'w'))
    return out


def cut_file(path):
    """The wrapper's last step: print the kept printout, cut; a short one's file is removed (nothing to ask back)."""
    try:
        text = open(path, encoding='utf-8', errors='replace').read()
    except OSError:
        return
    shown, dropped = cut_text(text, path)
    if shown:
        print(shown)
    if dropped:
        live('cut', path)
    else:
        try:
            os.remove(path)
        except OSError:
            pass


def sheet(out, paths, width=540, cols=None):
    from PIL import Image, ImageDraw
    ims = [Image.open(p).convert('RGB') for p in paths]
    cols = cols or min(3, len(ims))
    tiles = []
    for p, im in zip(paths, ims):
        h = max(1, int(im.height * width / im.width))
        t = Image.new('RGB', (width, h + 24), 'white')
        t.paste(im.resize((width, h)), (0, 24))
        ImageDraw.Draw(t).text((6, 5), os.path.basename(p)[:80], fill='black')
        tiles.append(t)
    rows = [tiles[i:i + cols] for i in range(0, len(tiles), cols)]
    H = sum(max(t.height for t in r) for r in rows)
    S = Image.new('RGB', (width * cols, H), (200, 200, 200))
    y = 0
    for r in rows:
        for i, t in enumerate(r):
            S.paste(t, (i * width, y))
        y += max(t.height for t in r)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    S.save(out, quality=88)
    print(out)
    return out


def cut_mcp(inp):
    """PostToolUse on an outside (MCP) tool: a long text answer is cut the same way, the whole kept in a file
    (tool-health-fix 7; Claude Code lets a hook replace an outside tool's answer: updatedMCPToolOutput)."""
    resp = inp.get('tool_response')
    changed = [False]

    def one(t):
        if not isinstance(t, str) or (t.count('\n') + t.count('\\n') < CAP and len(t) < MCP_CHARS):
            return t
        if t.count('\n') < CAP:                 # one long line (a JSON answer): split at its own line breaks
            t = t.replace('\\n', '\n')
        os.makedirs(KEEP, exist_ok=True)
        path = os.path.join(KEEP, f'mcp-{os.getpid()}-{int(time.time() * 1000) % 100000}.txt')
        open(path, 'w', encoding='utf-8').write(t)
        changed[0] = True
        live('mcp', path)
        return cut_text(t, path)[0]
    if isinstance(resp, str):
        new = one(resp)
    elif isinstance(resp, list):
        new = [dict(b, text=one(b.get('text'))) if isinstance(b, dict) and b.get('type') == 'text' else b for b in resp]
    elif isinstance(resp, dict) and isinstance(resp.get('content'), list):
        new = dict(resp, content=[dict(b, text=one(b.get('text'))) if isinstance(b, dict) and b.get('type') == 'text'
                                  else b for b in resp['content']])
    else:
        return None
    if not changed[0]:
        return None
    return {'hookSpecificOutput': {'hookEventName': 'PostToolUse', 'updatedMCPToolOutput': new}}


def main():
    try:                                   # Sam, 21 Nov: every switched-on step leaves a 'seen running' mark
        sys.path.insert(0, os.path.join(ROOT, 'source'))
        import hookran
        hookran.ran('limits.py')
    except Exception:
        pass
    try:
        inp = json.load(sys.stdin)
        out = cut_mcp(inp) if inp.get('hook_event_name') == 'PostToolUse' else decide(inp)
    except Exception:
        return                             # never break a chat over a limit
    if out:
        print(json.dumps(out))


def test():
    """Self-test on plain cases; the kit tests (kittests_health limits_*) use chat 39's own examples."""
    import subprocess, tempfile
    os.environ['LIMITS_NOLOG'] = '1'
    bad = []
    d = tempfile.mkdtemp()
    w = wrap('cd /tmp && seq 1 500; false')
    r = subprocess.run(['bash', '-c', w + '; echo "status=$? dir=$PWD"'], capture_output=True, text=True)
    lines = r.stdout.strip().split('\n')
    if len(lines) != HEAD + 1 + TAIL + 1 or 'LIMITS: 400 lines cut' not in r.stdout or 'status=1 dir=/tmp' not in lines[-1]:
        bad.append(f'wrap: want 101 lines, 400 cut, status 1 and cd kept; got {len(lines)} lines, last {lines[-1]!r}')
    w = wrap('cd /tmp; seq 1 500; exit 3')
    r = subprocess.run(['bash', '-c', w + '; echo "status=$?"'], capture_output=True, text=True)
    if 'LIMITS: 400 lines cut' not in r.stdout or 'status=3' not in r.stdout:
        bad.append(f'exit: want its printout cut and status 3; got {r.stdout[-120:]!r}')
    for c in ('seq 1 500 # all', ''):
        if wrap(c):
            bad.append(f'wrapped {c!r}, which must run as it was')
    st = os.path.join(d, 'st')
    s = lambda n, i: decide({'tool_name': n, 'tool_input': i, 'session_id': 't'}, st)
    a, b = s('Read', {'file_path': '/x/a.png'}), s('Read', {'file_path': '/x/b.png'})
    c = s('Read', {'file_path': '/x/b.png'})
    if a or not b or 'one sheet' not in json.dumps(b) or c:
        bad.append(f'pictures: want first quiet, second refused once, its second ask through; got {a}, {b}, {c}')
    print('limits test: ' + ('OK' if not bad else 'FAILED: ' + '; '.join(bad)))
    return 1 if bad else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['cut'] and len(a) == 2:
        cut_file(a[1])
    elif a[:1] == ['sheet'] and len(a) >= 3:
        sheet(a[1], a[2:])
    elif a == ['test']:
        sys.exit(test())
    else:
        main()
