#!/usr/bin/env python3
"""The handover check (Job Q, Sam 13 Nov): nothing Sam says in a chat is dropped between chats.

Why: on Blessed, notes N8-N10 sat unread when chat 5 broke before writing them (chat 6 read only the notes file), and
note 47's second half ("his face still needs work") was marked done with the first half and fell out of two handovers.
Closest before it: CLAUDE.md "Fresh chats and the handover", rule 30, ledger.py; nothing checked a handover.

MAP
  log .............. UserPromptSubmit hook: each message Sam types is saved to notes/ledger/sam/CHAT.md (a background
                     step waits up to 20 s for the chat record to drop seeds and notices), committed
                     and pushed at once (in the background), so a chat that breaks mid-turn still leaves his words on
                     GitHub for the next chat. Costs nothing in the chat.
  end .............. before a chat hands over: reads this chat's own record (free, no list_events) and flags
                     (1) a message of Sam's with no reply after it, (2) an ask in his message that the film's notes do
                     not carry (asks(): each sentence of a message is one ask; carried(): a notes line holds most of
                     its words, and its note number when it has one: note 47's 'face' half), (3) "clip sent" with no
                     file sent, (4) an 'override' Sam never typed (chat 5 read "don't stop for any Y" as one)
  start ............ first thing in the next chat: `start PARENT_SESSION` reads the saved log from (1) and runs (2)
                     against the notes as they stand; a chat with no log falls back to `dump`
  open_notes() ..... in start (startup-fixes 3, 16 Nov): prints "Where things stand" and the unticked notes, which
                     the chat reads in place of the notes file
  start_card() ..... in start (R16 C2, 29 Nov): the pack section and notes sections the Read line names, and the
                     file:lines of each code name on "For Claude" (touch.py index); kittest start_card_steps
  floor ............ R16 C1, PAUSED (29 Nov): floor_faults is built and kit-tested but not run at the end until Sam's wider plan
  routine .......... in end (R16 C3): a Sonnet chat whose own words are over 1.25 x the Sonnet median (routine_faults)
  acting ........... in end (rule 74, Sam 28 Nov): an acting list never sent to Sam (acting_sent_faults)
  crowd ............ in end (rule 94, Sam 28 Nov): a group in the brief with no variety offered to Sam (crowd_offer_faults)
  beats ............ in end (R10, Sam 5 Dec): a new film drawn before Sam agreed its beat sheet (beat_sheet_faults)
  branches ......... in end (startup-fixes 2, 16 Nov): every branch source/branches.py lists (work never on the main
                     line, last 7 days) must be merged or named in the notes
  reach ............ in end (R12, 26 Nov): a chat that used the code finder edited a file the finder does not search
                     for that film (a blind spot), or one no show call pointed to (reach_faults); a chat with no
                     show call is the live reminder's (.claude/hooks/finderwarn.py)
  model ............ in end and start: the Next line may not join Opus work with Sonnet work (render, finish.py,
                     sending, filing) nor give Sonnet a fix or build (Sam, 15 Nov: chat 30 rendered on Opus)
  watcher .......... in start: the watcher's standing BROKEN list and any system with no promise (source/watcher.py)
  shared ........... in end (named-lines change 3): a check fix written in one film's code stops the handover until
                     moved to the shared tools or Sam says it stays (shared_faults, film_check_fixes)
  kittest .......... in end (named-lines change 4, on chain A's gate): a kit test red at two handovers in a row, or
                     unable to run, stops the handover (kittest_gate_faults; notes/logs/kittest-reds.log). Rule 90
                     (source/kitfilm.py): only a film's first chat runs the stale tests here; other chats run only a
                     never-passed (new) test and print the "suggest a full check to Sam" line after a big change;
                     start (kitfilm.at_start) starts the first chat's background run
  dump ............. list_events results saved to files (kinds ["user"], only when there is no log; never page a
                     whole chat: the newest pages, back to the last handover commit's time)
  sam_messages() ... Sam's own typed messages from any of the three sources (no tool results, task or system
                     notices, seed prompts from a parent chat, Stop-hook feedback, image stubs)

    python3 source/handover.py end [--film blessed]                (prints faults only; exit 1 if any)
    python3 source/handover.py start session_01ABC... [--film blessed]
    python3 source/handover.py dump FILE1 [FILE2 ...] --film blessed [--notes notes/blessed.md]
"""
import glob, json, os, re, subprocess, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGDIR = os.path.join(ROOT, 'notes', 'ledger', 'sam')
NOT_SAM = ('<task-notification', '[SYSTEM NOTIFICATION', 'Stop hook feedback', '[Image:', '<system-reminder',
           '<command-', 'Caveat:', '<local-command', '[Request interrupted', '<agent-message', '[Subagent hand-back',
           '<cross-session-message')        # tool-health-fix 2 (7 Dec): another chat's message, not Sam's typing
# A chat's opening instructions written by the chain (pasted or sent), never Sam's own words: one pattern, shared with
# toolhealth's handover test (tool-health-fix 2, 7 Dec: 8 such messages were saved as Sam's in a week).
CHAIN_RE = re.compile(r'First check you can (?:save|push) to GitHub|^\s*(?:For Claude:\s*)?(?:Animation project|Open Wounds)'
                      r'[^\n]{0,80}\bchat \w+\b.*\b(?:Opus|Sonnet)\b'
                      r'|^\s*(?:For Claude:\s*)?[A-Z][\w -]{2,40} job,? chat \w+ \((?:Opus|Sonnet|Fable)\b', re.S)
STOP = set('''about above after again also among apart because been before being below between both but can cant
could does doesnt dont down each even every explain from have having here hers into just keep like make more most much
must need needs only other over same seem shall should some still such than that thats their them then there these
they thing think this those though through thus very want wants were what when where which while whom whose why will
with within without would your youre yours the and for are was its his him her she has had not too now why how who
did get got going look looks really instead please also back away don't i'm it's there's'''.split())


# ------------------------------------------------------------------------------------------------ Sam's messages
def _text(content):
    if isinstance(content, str):
        return content
    if any(c.get('type') == 'tool_result' for c in content):
        return ''
    return '\n'.join(c.get('text', '') for c in content if c.get('type') == 'text')


def _is_sam(text):
    t = text.strip()
    return bool(t) and not t.startswith(NOT_SAM) and not CHAIN_RE.search(t)


def sam_messages(path):
    """[(iso time, text)] of Sam's typed messages in one source: a chat record (.jsonl), a list_events result saved
    to a file, or a saved log (notes/ledger/sam/CHAT.md). Also [(time, 'claude', text, sent files)] for replies when
    the source has them (chat records only): see turns()."""
    return [(t, x) for t, who, x, _ in turns(path) if who == 'sam']


def turns(path):
    out = []
    raw = open(path, encoding='utf-8', errors='replace').read()
    if path.endswith('.md'):                                       # the saved log: '### TIME' then the text
        for m in re.finditer(r'^### (\S+)\n(.*?)(?=^### |\Z)', raw, re.S | re.M):
            if _is_sam(m.group(2)):                                # older logs kept helpers' reports
                out.append((m.group(1), 'sam', m.group(2).strip(), []))
        return out
    i = raw.find('{"ccr"')
    if i >= 0:                                                     # list_events result(s)
        for blob in re.finditer(r'\{"ccr".*?\}\}\s*(?=</other-session|\Z)', raw[i:], re.S):
            try:
                data = json.loads(blob.group(0))['ccr']['data']
            except ValueError:
                continue
            for e in data:
                kind = next((k for k in e if k not in ('created_at',)), None)
                c = (e.get(kind) or {}).get('internal_anthropic_catchall') or e.get(kind) or {}
                msg = c.get('message') or {}
                txt = _text(msg.get('content') or '')
                if kind == 'user':
                    seed = c.get('client_platform') in (None, 'claude_code_mcp_seed')
                    if not seed and not c.get('isSynthetic') and not c.get('isReplay') and _is_sam(txt):
                        out.append((e['created_at'][:19], 'sam', txt.strip(), []))
                elif kind == 'assistant' and txt.strip():
                    out.append((e['created_at'][:19], 'claude', txt, []))
        return sorted(out)
    failed = set()                     # status chat (21 Nov): chat 26's clip was refused by the permission check, yet
    for ln in raw.splitlines():        # counted as sent and Sam was told "I sent you a short clip"
        if '"tool_result"' in ln:
            try:
                for c in (json.loads(ln).get('message') or {}).get('content') or []:
                    if isinstance(c, dict) and c.get('type') == 'tool_result' and (
                            c.get('is_error') or re.search(r'denied|not sent|rejected', _text(c.get('content') or ''), re.I)):
                        failed.add(c.get('tool_use_id'))
            except (ValueError, AttributeError):
                pass
    for ln in raw.splitlines():                                    # a chat record
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        msg, t = d.get('message') or {}, (d.get('timestamp') or '')[:19]
        if d.get('type') == 'user' and not d.get('isMeta') and not d.get('isSidechain'):
            if (d.get('origin') or {}).get('kind') or d.get('promptSource') == 'system':
                continue                                           # seeds, task notices, peers
            txt = _text(msg.get('content') or '')
            if _is_sam(txt):
                out.append((t, 'sam', txt.strip(), []))
        elif d.get('type') == 'assistant' and not d.get('isSidechain'):
            for c in msg.get('content') or []:
                if c.get('type') == 'text' and c['text'].strip():
                    out.append((t, 'claude', c['text'], []))
                elif c.get('type') == 'tool_use' and c.get('name') == 'SendUserFile' and c.get('id') not in failed:
                    out.append((t, 'sent', '', [os.path.basename(f) for f in c['input'].get('files', [])]))
    return out


# ------------------------------------------------------------------------------------------------ asks and carrying
def _stem(w):
    for suf in ('ements', 'ement', 'ments', 'ment', 'ingly', 'ing', 'edly', 'ly', 'ed', 'es', 's', 'e'):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[:-len(suf)]
    return w


def _num(tok):
    return re.sub(r'\.?0+$', '', tok) if '.' in tok else tok


def words(text):
    """Content words (stemmed) and number tokens (times, ranges: they count double, as anchors)."""
    t = text.lower().replace('’', "'")
    nums = {_num(n) for n in re.findall(r'\d+(?:[.-]\d+)?', t) if len(n) >= 3 or '-' in n}
    ws = {_stem(w) for w in re.findall(r"[a-z]+", t) if len(w) >= 4 and w not in STOP}
    return ws, nums


def asks(text):
    """Each sentence of Sam's message (and each half of a 'but') with 2+ content words is one ask; short answers
    (Y, N, numbers) are no asks. Returns [(note number or None, ask text)]."""
    m = re.match(r'\s*(?:note\s*)?N?(\d{1,3})\s*[:.)\-–]\s+', text, re.I)
    note = m.group(1) if m else None
    body = text[m.end():] if m else text
    out = []
    for s in re.split(r'(?<=[.?!;])\s+|\n+|\s+but\s+|--', body):
        ws, nums = words(s)
        if len(ws) + len(nums) >= 2 or (ws and nums):
            out.append((note, s.strip()))
    return out


DONE = re.compile(r'(?i)\b(done|fixed|answered|closed|removed|built)\b')


def _norm(s):
    return re.sub(r'\s+', ' ', s.lower()).strip(' .?!')


def carried(ask, lines, note=None, new=None):
    """The notes line that carries this ask, or None. It names the note's number (when it has one) and holds half the
    ask's weight: each content word weighs by how rare it is in the notes (head, shot, check weigh little; pool,
    table, journalists a lot), a time or range double. Unnumbered asks need 2+ words. A line that marks the note done
    must carry the ask in its own words, not by quoting Sam (note 47: 'answered' while his face was still open); a
    question is carried by 'answered' on its numbered line."""
    import math
    ws, nums = words(ask)
    if not ws and not nums:
        return 'no words'
    question = ask.rstrip().endswith('?') or re.match(r'(?i)\s*(why|how|explain)\b', ask)
    bags = [words(ln) for ln in lines]
    n = len(lines) + 1
    df = {w: sum(w in b[0] for b in bags) for w in ws}
    df.update({x: sum(x in b[1] for b in bags) for x in nums})
    wt = {k: (2 if k in nums else 1) * (math.log(n / (1 + v)) + 0.1) for k, v in df.items() if v}
    if not wt:                     # none of its words is anywhere in the notes
        return None
    total = sum(wt.values())       # (Sam's words the notes never use say nothing either way: left out)
    if new is not None:            # only what was written after Sam said it carries it (N8 repeated old note 43)
        lines = [ln for ln in lines if ln in new]
    if note:                       # a bullet listing many notes ('45 ... face; 46 ...; 47 ...'): only 47's part
        num = re.compile(rf'(?<![\d.]){note}(?![\d.])')
        lines = [seg for ln in lines for seg in (ln.split(';') if '|' not in ln else [ln]) if num.search(seg)]
    for ln in lines:
        if note and DONE.search(ln):
            if question and re.search(r'(?i)\banswered\b', ln):
                return ln
            ln = _norm(ln).replace(_norm(ask), ' ')
        lw, ln_nums = words(ln)
        got = [k for k in wt if k in lw or k in ln_nums]
        if (note and got) or (sum(wt[k] for k in got) >= 0.5 * total and len(got) >= min(2, len(wt))):
            return ln
    return None


def note_lines(notes_path):
    """The notes file (a path, .gz too) as lines to search: each bullet or table row, continuation lines joined on."""
    import gzip
    out, cur = [], ''
    for ln in (gzip.open if notes_path.endswith('.gz') else open)(notes_path, 'rt', encoding='utf-8'):
        if re.match(r'\s*([-*|#]|\d+[.)])', ln) or not ln.strip():
            if cur:
                out.append(cur)
            cur = ln.strip()
        else:
            cur += ' ' + ln.strip()
    if cur:
        out.append(cur)
    return out


TICKED = re.compile(r'(?i)^\s*(fixed|done|ticked|built|answered|dropped|merged|kept off|n/?a|yes|y)\b|\[x\]|✓')


def open_notes(notes_path):
    """startup-fixes 3 (Sam, 16 Nov): what a chat reads of the notes at start, in place of the whole file (~3.6k
    tokens a chat): the "Where things stand" section word for word, then every unticked note: a '- [ ]' line, or a
    table row (under a 'done?' or 'status' column) whose last cell is blank or not done. carried() still checks the
    whole file."""
    out, cur, sec, stand, head, col = [], None, '', [], None, False
    lines = open(notes_path, encoding='utf-8').read().split('\n')
    for ln in lines:
        if ln.startswith('#'):
            sec, head, col = ln.lstrip('#').strip(), None, False
            cur = 'stand' if re.match(r'(?i)where things stand', sec) else None
            if cur:
                stand.append(ln)
            continue
        if cur == 'stand':
            stand.append(ln)
            continue
        row = None
        if re.match(r'\s*[-*] \[ \]', ln):
            row = ln.strip()
        elif ln.startswith('|'):
            cells = [c.strip() for c in ln.strip().strip('|').split('|')]
            if head is None:
                head, col = cells, bool(re.match(r'(?i)(done\??|status)$', cells[-1]))
            elif col and not set(''.join(cells)) <= set('-: ') and any(cells[:-1]) and not TICKED.search(cells[-1]):
                row = '| ' + ' | '.join(cells) + ' |'
        elif not ln.strip():
            head, col = None, False
        if row:
            if not out or out[-1][0] != sec:
                out.append((sec, []))
            out[-1][1].append(row)
    text = '\n'.join(stand).rstrip()
    for s, rows in out:
        text += f'\n\n## Unticked: {s[:80]}\n' + '\n'.join(rows)
    return text + ('' if out else '\n\n## Unticked: none')


CARD_LINES = 60                                            # a section printed on the start card, at most


def _sections(text, level=2):
    """{heading text: body} for every heading of a markdown file (level 2 and 3)."""
    out, cur = {}, None
    for ln in text.split('\n'):
        m = re.match(r'(#{2,3}) (.+)', ln)
        if m:
            cur = m.group(2).strip()
            out[cur] = []
            continue
        if cur is not None:
            out[cur].append(ln)
    return {k: '\n'.join(v).strip() for k, v in out.items()}


def _stand_line(notes_text, label):
    """The text of one Where-things-stand line ('Read', 'For Claude'), joined over its wrapped lines."""
    stand = notes_text[notes_text.find('Where things stand'):] if 'Where things stand' in notes_text else notes_text
    m = re.search(r'(?m)^- \*{0,2}' + re.escape(label) + r':?\*{0,2}:?(.*(?:\n {2,}.*)*)', stand)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''


def _code_names(line):
    """'stepcost.py split(); facehouse.hair_fit/stubble, handover.py start' -> [(module, name or path, kind)];
    kind 'def' (look it up), 'cmd' (a word after FILE.py: its def, else its branch in main), 'file' (a path or glob).
    Only modules that are files in source/ count, so plain words are never taken for code."""
    out, seen = [], set()
    have = lambda m: os.path.exists(os.path.join(ROOT, 'source', m + '.py'))
    for path in re.findall(r'(?:notes|guides|story|tests)/[\w*./-]*\w', line):
        out.append((path, '', 'file'))
    for m in re.finditer(r'(?<![\w/.])([a-z_]\w*)\.py[ ]+([a-z_]\w*)(\(\))?', line):
        if have(m.group(1)):
            out.append((m.group(1), m.group(2), 'def' if m.group(3) else 'cmd'))
    for m in re.finditer(r'(?<![\w/.])([a-z_]\w*)\.((?!py\b|md\b|json\b)[A-Za-z_]\w*(?:/[A-Za-z_]\w*)*)', line):
        if have(m.group(1)):
            out += [(m.group(1), n, 'def') for n in m.group(2).split('/')]
    return [x for x in out if not (x in seen or seen.add(x))]


def start_card(notes_path, packs=None, idx=None):
    """R16 C2, the start card (Sam's "Okay", 29 Nov): in the one start step, the job pack's section and the notes'
    sections the handover's Read line names, word for word, and for each code name on its "For Claude" line the
    file and line numbers to open (from touch.py's index), so the next chat's first real step is the work itself.
    A name not found is said, never dropped. Returns the card's lines."""
    text = open(notes_path, encoding='utf-8').read()
    read, forc = _stand_line(text, 'Read'), _stand_line(text, 'For Claude')
    out = []
    packs = packs or os.path.join(ROOT, 'guides', 'job-packs.md')
    if read and os.path.exists(packs):
        for head, body in _sections(open(packs, encoding='utf-8').read()).items():
            short = head.split(' (')[0].split(':')[0].strip()
            if short and re.search(r'(?i)(?<![\w])' + re.escape(short) + r'(?![\w])', read):
                out.append(f'START CARD, pack: guides/job-packs.md "{head}"')
                out += body.split('\n')[:CARD_LINES]
    secs = _sections(text)
    nums = []
    for m in re.finditer(r'(?i)sections? ([\d ,and]+)', read):
        nums += re.findall(r'\d+', m.group(1))
    quoted = re.findall(r'"([^"]+)"', read)
    for head, body in secs.items():
        if re.match(r'(?i)where things stand', head):
            continue
        if any(re.match(re.escape(n) + r'\.', head) for n in nums) or any(q.lower() in head.lower() for q in quoted):
            out.append(f'START CARD, notes: {os.path.relpath(notes_path, ROOT)} "{head}"')
            out += body.split('\n')[:CARD_LINES]
    names = _code_names(forc)
    if names:
        if idx is None:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import touch
            idx = touch.load()
        defs = idx['defs']
        out.append('START CARD, code to open (file:first-last line, read only these lines):')
        for mod, n, kind in names:
            if kind == 'file':
                import glob
                hits = glob.glob(os.path.join(ROOT, mod))
                out.append(f'  {mod}: {len(hits)} file(s)' if hits else f'  {mod}: NOT FOUND')
                continue
            ids = [i for i in defs if i == f'{mod}.{n}' or i.startswith(f'{mod}.') and i.endswith('.' + n)
                   or re.match(re.escape(mod) + r'(_\w+)?\.' + re.escape(n) + '$', i)]
            if kind == 'cmd' or not ids:
                f = os.path.join(ROOT, 'source', mod + '.py')
                hit = None
                if os.path.exists(f):
                    for k, ln in enumerate(open(f, encoding='utf-8'), 1):
                        if re.search(r"(cmd|argv\[\d\]|a\[0\]|what)\s*==\s*'" + re.escape(n) + "'", ln):
                            hit = k
                            break
                if hit:
                    out.append(f'  source/{mod}.py:{hit} the "{n}" command')
                    continue
                if not ids:
                    near = [i for i in defs if i.startswith(mod) and n.lower() in i.rsplit('.', 1)[1].lower()][:3]
                    out.append(f'  {mod} {n}: NOT FOUND' + (f' (near: {", ".join(near)})' if near else ''))
                    continue
            for i in sorted(ids, key=len)[:2]:
                d = defs[i]
                out.append(f"  {d['file']}:{d['line']}-{d.get('end', d['line'])} {i.split('.', 1)[1]}"
                           + (f" ({d['doc'][:70]})" if d.get('doc') else ''))
    return out


# ------------------------------------------------------------------------------------------------ the checks
def check(tr, lines, old=None):
    """Faults, one line each, for a chat's turns tr against the film's notes lines. old: the notes lines as they were
    when Sam said it (a list, or a function of the message's time): only lines written since carry his message."""
    def new_at(t):
        o = old(t) if callable(old) else old
        return None if o is None else set(lines) - set(o)
    faults = []
    sams = [x for x in tr if x[1] == 'sam']
    said = ' '.join(x[2] for x in sams).lower()
    last_reply = max((x[0] for x in tr if x[1] in ('claude', 'sent')), default='')
    for t, _, text, _ in sams:
        if any(x[1] == 'claude' for x in tr) and t > last_reply:
            faults.append(f'UNANSWERED {t[11:16]}: "{text[:90]}" (no reply after it: the chat broke)')
        for note, a in asks(text):
            if not carried(a, lines, note, new_at(t)):
                tag = f'note {note}' if note else t[11:16]
                faults.append(f'NOT CARRIED {tag}: "{a[:100]}" (no line in the notes holds it)')
    sent = {f for x in tr if x[1] == 'sent' for f in x[3]}
    for t, who, text, _ in tr:
        if who != 'claude':
            continue
        for m in re.finditer(r'(?i)(?:(?:clips?|sheet|animatic|picture)s?\b[^.\n]{0,30}?\s(?<!be )(?<!been )(?:is\s+|are\s+|was\s+)?(?<!be )sent\b|\b(?:sent|sending)\s+(?:you\s+)?(?:a\s+|the\s+|an\s+)?(?:short\s+|new\s+|quick\s+)?(?:clip|sheet|animatic|picture|video))[^.\n]*', text):
            files = re.findall(r'[\w.-]+\.(?:mp4|jpg|png|gif)', m.group(0))
            if any(x[1] == 'sent' for x in tr) is False or any(f not in sent for f in files):
                faults.append(f'NOT SENT {t[11:16]}: "{m.group(0)[:80]}" (no such file was sent in this chat)')
        if re.search(r'(?i)\boverride\b', text) and 'override' not in said and re.search(
                r"(?i)(as an? |treat\w* (it )?as |counts? as |Sam'?s? )override", text):
            faults.append(f'OVERRIDE {t[11:16]}: the chat treats something as an override, but Sam never typed '
                          f"'override' (rule 85)")
    return faults


def _film_notes(film, notes=None):
    p = notes or os.path.join(ROOT, 'notes', f'{film}.md')
    if not os.path.exists(p):
        sys.exit(f'handover: no notes file {p}; pass --film or --notes')
    return note_lines(p)


def notes_before(film, when):
    """The film's notes lines as they stood just before `when` (ISO time), from git; None if git has no copy."""
    rel = f'notes/{film}.md'
    c = subprocess.run(['git', '-C', ROOT, 'log', '--all', '-1', '--format=%H', f'--before={when}', '--', rel],
                       capture_output=True, text=True).stdout.strip()
    if not c:
        return None
    import tempfile
    p = os.path.join(tempfile.mkdtemp(), 'old.md')
    open(p, 'w').write(subprocess.run(['git', '-C', ROOT, 'show', f'{c}:{rel}'], capture_output=True, text=True).stdout)
    return note_lines(p)


def _run(tr, film, notes=None):
    seen = {}
    old = None if notes or not film else (lambda t: seen.setdefault(t, notes_before(film, t)))
    return check(tr, _film_notes(film, notes), old)


ROUTINE = re.compile(r'finish\.py|`final (?![^`]*--span)[^`]*`|final render|\banimatic\b[^.;]{0,12}\brender|\brender[^.;]{0,20}'
                     r'\banimatic|send(ing)? the (animatic|final)|\bfiling\b', re.I)
BUILDING = re.compile(r'\bfix(es|ing)?\b|\bbuild|\bplan(ning)?\b|\bnotes? round', re.I)


def model_faults(film, notes=None):
    """Each job on its own model (Sam, 15 Nov: chat 30 ran a fix AND the animatic render on Opus; the 10 Nov rule
    guarded only the step up to a stronger model, and nothing checked it). The handover's Next line must not join
    Opus work with Sonnet work (render, finish.py, sending, filing) or give Sonnet a fix or a build."""
    p = notes or os.path.join(ROOT, 'notes', f'{film}.md')
    if not film and not notes or not os.path.exists(p):
        return []
    nxt = next((ln for ln in open(p, encoding='utf-8') if ln.lstrip('- *').lower().startswith('next')), '')
    out = []
    if re.search(r'\bopus\b', nxt, re.I) and not re.search(r'\bsonnet\b', nxt, re.I) and ROUTINE.search(nxt):
        out.append('MODEL: the Next line gives Opus routine work ("' + ROUTINE.search(nxt).group(0) + '"): split it, '
                   'Opus for the fix, then a Sonnet chat (opened by the Opus one) for the render, finish.py and sending '
                   '(CLAUDE.md, Models by stage)')
    if re.search(r'\bsonnet\b', nxt, re.I) and not re.search(r'\bopus\b', nxt, re.I) and BUILDING.search(nxt):
        out.append('MODEL: the Next line gives Sonnet a fix or a build ("' + BUILDING.search(nxt).group(0) + '"): '
                   'Opus (medium for a fix from a clear plan) does that, then opens the Sonnet chat')
    return out


def kept_report_faults(film, root=None, tracked=None):
    """Chat 22 (Sam, 26 Nov): a clean render was pushed without its body-check report, so the next chat's send gate
    refused the animatic and a whole chat was spent. Every kept video of the film in animations/drafts has its report
    (VIDEO.bodycheck.json) next to it AND committed; a missing one is a fault at the start and at the end of a chat.
    Also says, once the film is kept, whether the fresh critique (rule 89) is still to do."""
    root = root or ROOT
    d = os.path.join(root, 'animations', 'drafts')
    slug = (film or '').replace('_', '-')
    out = []
    vids = [os.path.join(d, f'{slug}-{k}.mp4') for k in ('clean', 'animatic')]
    vids = [v for v in vids if slug and os.path.exists(v)]
    if not vids:
        return out
    if tracked is None:
        try:
            tracked = set(subprocess.run(['git', 'ls-files', '-co', '--exclude-standard', 'animations/drafts'], cwd=root,
                                         capture_output=True, text=True, check=True).stdout.split('\n'))
            gone = set(subprocess.run(['git', 'ls-files', '-o', '--exclude-standard', 'animations/drafts'], cwd=root,
                                      capture_output=True, text=True, check=True).stdout.split('\n'))
            tracked -= gone                                   # untracked files are not on GitHub yet
        except Exception:
            tracked = None
    for v in vids:
        rep = v + '.bodycheck.json'
        rel = os.path.relpath(rep, root)
        if not os.path.exists(rep):
            out.append(f'REPORT: {os.path.relpath(v, root)} has no body-check report ({os.path.basename(rep)}): the send '
                       'gate will refuse it. Make it (humancheck.Writer / film_engine render writes it) and commit it with the video')
        elif tracked is not None and rel not in tracked:
            out.append(f'REPORT: {rel} is not committed: the next chat will not have it (git add it and push)')
        else:
            try:
                crit = json.load(open(rep)).get('critique')
            except (OSError, ValueError):
                crit = None
            if not crit and v.endswith('animatic.mp4'):
                out.append(f'CRITIQUE: {os.path.basename(v)} has no fresh critique yet (rule 89): critique.py pack, a NEW helper, '
                           'then humancheck.py critiqued, before it can be sent')
    return out


def draft_faults(film, notes=None):
    """Rule P16 (Sam, 15 Nov: animatic 2 was lost with its chat, so a 3-second fix meant a 30-minute redraw): once a film's
    notes say an animatic was sent, its latest animatic and clean render are in animations/drafts/ and pushed."""
    p = notes or os.path.join(ROOT, 'notes', f'{film}.md')
    if not film or not os.path.exists(p) or not re.search(r'animatic \d+ sent', open(p, encoding='utf-8').read(), re.I):
        return []
    d = os.path.join(ROOT, 'animations', 'drafts')
    slug = film.replace('_', '-')
    if all(os.path.exists(os.path.join(d, f'{slug}-{k}.mp4')) for k in ('animatic',)):
        return []
    return ['DRAFT: the notes say an animatic was sent, but animations/drafts/' + slug + '-animatic.mp4 is '
            'not on file (rule P16): save them (finish.py does it for the next one) and push']


NUMS = 'three|four|five|six|seven|eight|nine|ten|eleven|twelve|dozen|dozens|hundreds|thousands|several|many|[3-9]|[1-9][0-9]+'
PEOPLE = r'(?:men|women|people|lads|boys|girls|kids|soldiers|officers|police|protesters|guards|workers|fans|students|children)'
GROUP = re.compile(r"\b(crowds?|marche?s|marchers|mob|gangs?|protests?|protesters|rioters?|riots?|audience|army|choir|children|families|players"
                   r"|queue of " + PEOPLE + r"|tower of|in a (?:small )?boat|(?:a|the) group|the (?:men|lads|boys|gang|others)\b"
                   r"|(?:all|the) (?:" + NUMS + r") of them|(?:" + NUMS + r") (?:of them|" + PEOPLE + r")(?! (?:across|wide|long|tall|high)))\b", re.I)


def crowd_offer_faults(film, notes=None):
    """Rule 94 (Sam's Y, 28 Nov, The Patriot 5: "when you're building a crowd of people for a reason, you will suggest
    a way that you can diversify the crowd a little bit with their behaviour and actions. And I can approve or
    disapprove"): a film whose brief puts a group on screen must record "Crowd variety offered to Sam: DATE" (the
    offer made, whatever he answered). Example: notes/learn/crowd-offer/ (The Patriot 5's notes before the offer)."""
    p = notes or os.path.join(ROOT, 'notes', f'{film}.md')
    if not film or not os.path.exists(p):
        return []
    s = open(p, encoding='utf-8').read()
    m = re.search(r'^## The brief as a checklist.*?(?=^## )', s, re.S | re.M)
    hits = sorted({g.group(0).lower() for g in GROUP.finditer(m.group(0) if m else '')})
    if not hits or re.search(r'crowd variety offered to sam', s, re.I):
        return []
    return [f'CROWD: the brief has a group on screen ({", ".join(hits[:4])}) but no "Crowd variety offered to Sam: DATE" '
            'line (rule 94, Sam 28 Nov): before their movements are built, offer Sam in plain words a few ways to make '
            'them a little different in what they do and how they move (timing, size of moves, small actions, '
            'personalities); his yes or no either way; then write the line']


def acting_sent_faults(film, notes=None):
    """Rule 74 (Sam, 28 Nov, The Patriot 5: "Please make sure acting notes are provided after the initial questions"):
    a film whose notes hold an acting list must say it was sent to Sam ("Acting notes sent to Sam: DATE"), in plain
    words, shot by shot, in the reply after his answers to the first questions (notes/learn/acting-sent/)."""
    p = notes or os.path.join(ROOT, 'notes', f'{film}.md')
    if not film or not os.path.exists(p):
        return []
    s = open(p, encoding='utf-8').read()
    m = re.search(r'^## Shots and the acting list.*?(?=^## )', s, re.S | re.M)
    rows = [l for l in (m.group(0).splitlines() if m else []) if l.startswith('| ') and not l.startswith('| line')]
    if not rows or re.search(r'acting notes sent to sam', s, re.I):
        return []
    return ['ACTING: the notes hold an acting list but no "Acting notes sent to Sam: DATE" line (rule 74, Sam 28 Nov): '
            'send it to Sam in plain words, shot by shot, after his answers to the first questions, then write the line']


BEATS_FROM = datetime(2026, 12, 5)   # R10 (Sam, 5 Dec: "start it"): films whose screenplay came on or after this


def beat_sheet_faults(film, notes=None, beats=None, code=None):
    """R10 (Sam, 26 Nov, Open Wounds chat 39: "Reserve job but just the beat sheet"; started 5 Dec): before any
    drawing of a new film, a beat sheet per shot (guides/beat-sheet-template.md: for each line what the person wants,
    feels, what the viewer must notice, where the laugh is), agreed by Sam on his phone. A film whose screenplay was
    given on or after 5 Dec ("Screenplay and title: given DATE", written by kitfilm.py begin), once drawing has started
    (its film code exists, or its notes hold an acting list), must have notes/FILM-beats.md with "Beat sheet agreed by
    Sam: DATE". Practice jobs (Kind: practice) and older films are left alone. Example: notes/learn/beat-sheet/."""
    p = notes or os.path.join(ROOT, 'notes', f'{film}.md')
    if not film or not os.path.exists(p):
        return []
    s = open(p, encoding='utf-8').read()
    m = re.search(r'screenplay and title: given (\d{1,2} \w{3} \d{4})', s, re.I)
    try:
        if not m or datetime.strptime(m.group(1), '%d %b %Y') < BEATS_FROM:
            return []
    except ValueError:
        return []
    if re.search(r'^kind: practice', s, re.I | re.M):
        return []
    code = code or os.path.join(ROOT, 'source', film.replace('-', '_') + '.py')
    act = re.search(r'^## (?:Shots and )?the acting list.*?(?=^## |\Z)', s, re.S | re.M | re.I)
    rows = [l for l in (act.group(0).splitlines() if act else []) if l.startswith('| ') and not l.startswith('| line')]
    if not (os.path.exists(code) or rows):
        return []
    b = beats or os.path.join(os.path.dirname(p), f'{film}-beats.md')
    if os.path.exists(b) and re.search(r'beat sheet agreed by sam: *\d', open(b, encoding='utf-8').read(), re.I):
        return []
    return ['BEATS: drawing has started on a new film with no beat sheet agreed by Sam (R10, Sam 5 Dec): write one block '
            'per shot from guides/beat-sheet-template.md (wants, feels, notice, laugh for each line), send it to Sam, '
            f'and when he says Y write "Beat sheet agreed by Sam: DATE" at the top of notes/{film}-beats.md']


def changed_films():
    """Film modules (source/NAME.py with SHOTS) whose code this chat changed: uncommitted, or committed on this branch
    and not yet on the main line (so `end` runs before the main-line push, as the handover order says)."""
    main = 'origin/claude/create-claude-md-oe8z4g'
    out = subprocess.run(['git', '-C', ROOT, 'diff', '--name-only', f'{main}...HEAD'], capture_output=True, text=True).stdout
    out += subprocess.run(['git', '-C', ROOT, 'status', '--porcelain'], capture_output=True, text=True).stdout
    films = set()
    for m in re.finditer(r'source/([a-z][a-z0-9]*(?:_[a-z0-9]+)*)\.py', out):
        parts = m.group(1).split('_')
        for k in range(len(parts), 0, -1):          # protest_tiers_sets -> protest_tiers (the film's main module)
            base = '_'.join(parts[:k])
            f = os.path.join(ROOT, 'source', base + '.py')
            if os.path.exists(f) and re.search(r'^SHOTS\b', open(f, encoding='utf-8').read(), re.M):
                films.add(base); break
    return sorted(films)


def quick_faults(films=None):
    """Late-faults change 1 (Sam's 1, 16 Nov; notes/proposals/late-faults.md): a chat that changed a film's code runs its
    quick check (preflight --text) before it hands over; each fault is fixed, or waived in the notes' "## Exceptions"
    with a reason (pre-flight then drops it). COULD NOT TEST (an undeclared list) counts as a fault. At red the
    handover still goes, these listed first."""
    out = []
    for film in (changed_films() if films is None else films):
        tmp = os.path.join('/tmp', f'handover-quick-{film}')
        try:
            r = subprocess.run([sys.executable, os.path.join(ROOT, 'source', 'preflight.py'), film, tmp, '--text'],
                               cwd=os.path.join(ROOT, 'source'), capture_output=True, text=True, timeout=600)
            txt = r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            out.append(f'QUICK CHECK: {film}: did not finish in 10 minutes (run preflight.py {film} OUT --text by hand)')
            continue
        lines = [ln.strip()[2:] for ln in txt.splitlines() if ln.startswith(' - ')]
        lines += [ln.strip() for ln in txt.splitlines() if 'COULD NOT TEST' in ln.upper() and not ln.startswith(' - ')]
        if r.returncode not in (0, 1) and not lines:
            lines = ['the quick check stopped: ' + (txt.strip().splitlines() or ['no output'])[-1][:160]]
        out += [f'QUICK CHECK {film}: {x[:220]}' for x in lines]
        try:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import ledger
            d = ledger.load(film)
            d.setdefault('quick_checks', []).append({'at': datetime.now(timezone.utc).isoformat(timespec='minutes'),
                                                     'faults': len(lines)})
            ledger.store(d)
        except Exception:
            pass
    return out


def end_stamp(rec, stops=()):
    """`end` ran in this chat: one line in notes/logs/handover-end.log, so the next chat's `start` can tell. With
    closed faults still open (lesson 7 step 3) the line says REFUSED and the next chat's start stops on it."""
    os.makedirs(os.path.join(ROOT, 'notes', 'logs'), exist_ok=True)
    with open(os.path.join(ROOT, 'notes', 'logs', 'handover-end.log'), 'a', encoding='utf-8') as f:
        sid = os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID', '').split('_')[-1] or os.path.basename(rec or '-')[:8]
        mark = f'REFUSED {len(stops)}: ' + ' | '.join(x[6:90] for x in stops) + '\t' if stops else ''
        f.write(f'{datetime.now(timezone.utc).isoformat(timespec="minutes")}\t{mark}{sid}\n')


def unrouted_faults(rec):
    """The proposal route (Sam, 15 Nov): a change put to Sam that the Stop hook blocked once and then let through
    (stop_hook_active) is logged by propose.py; the handover names each one so it is routed, not forgotten."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import propose
    chat = os.path.basename(rec or '')[:8]
    return ['STOP: UNROUTED: ' + ln + f' (route it, then `python3 source/propose.py settle {chat} "routed: NAME"`, or '
            f'`... settle {chat} "false block: why"`; naming it in the notes does not clear it: lesson 7 step 3)'
            for ln in propose.unrouted_for(chat)] if rec else []


def rule_faults():
    """Lesson 7 step 2 (Sam's option 1): no rule without a working check. A new rule (rulebook row or CLAUDE.md
    rule) with no saved bad example in source/rule_proofs.json, a "by hand" status: closed (STOP), never
    named away. A proof whose kittest failed is a plain RULE line (the watcher's broken list: fix or name)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ruleproofs
    return [('RULE: ' if ' is BROKEN: ' in f else 'STOP: RULE: ') + f.split('|', 1)[1]   # a broken proof: the watcher's
            for f in ruleproofs.faults()]                                                  # list (fix or name); a new rule with no example: closed


# ------------------------------------------------------------------ named-lines changes 3 and 4 (Sam's Y, 23 Nov)
CHECK_FIX = re.compile(   # a check's input or a check itself, written in one film's code (learn.md: 10 in 3 films)
    r'^\s*def (scene|solids\w*|layers|draw_order|cam_for|audits|checks|mouths_seen|movers|effect_points|LINE_SUBJECTS|'
    r'\w+_faults|\w+_check)\(|^\s*(SET_FEET|PROP_SIZES|OUTFIT|JOKE_PROPS|EFFECTS)\s*=|_voice\s*=|_stretches\s*=|'
    r'\b(humancheck|HC|clipcheck|audit|voices|viewchecks|kitchecks)\.\w*(check|faults|solid\w*)\(')
KITREDS = os.path.join(ROOT, 'notes', 'logs', 'kittest-reds.log')
KITLOG = os.path.join(ROOT, 'notes', 'logs', 'kittests-last.log')


def _film_prefixes():
    """Each film's code-file prefixes: its name (grand_theft_autism) and its initials (gta), from its notes file."""
    out = {}
    for p in glob.glob(os.path.join(ROOT, 'notes', '*.md')) + glob.glob(os.path.join(ROOT, 'notes', 'archive', '*.md')):
        n = os.path.basename(p)[:-3]
        if re.search(r'handovers|review|template|^_|next-jobs|proposal|plain|-chats$', n):
            continue
        n = re.sub(r'-notes$', '', n)        # a posted film's notes are archived as NAME-notes.md (GTA: the kittest
        #                                      move_to_shared_catches_film_fixes was red from that, Brexit chat 2)
        out[n.replace('-', '_')] = n
        parts = n.split('-')
        if len(parts) >= 2:
            out[''.join(w[0] for w in parts)] = n
    return out


def film_check_fixes(diff):
    """[(file, film, line)]: added lines of a unified diff that write a check's input or a check in one film's code."""
    pre, out, cur = _film_prefixes(), [], None
    for ln in diff.splitlines():
        if ln.startswith('+++ '):
            f = ln[4:].strip()
            f = f[2:] if f.startswith('b/') else f
            stem = os.path.basename(f)[:-3] if f.startswith('source/') and f.endswith('.py') else None
            cur = None
            if stem:
                for k in sorted(pre, key=len, reverse=True):
                    if stem == k or stem.startswith(k + '_'):
                        cur = (f, pre[k])
                        break
        elif cur and ln.startswith('+') and not ln.startswith('+++') and CHECK_FIX.search(ln[1:]):
            out.append((cur[0], cur[1], ln[1:].strip()[:100]))
    return out


def _keep_notes(film):
    """The film's notes file, live or archived (a finished film's code can still be changed), or None."""
    for p in (os.path.join(ROOT, 'notes', f'{film}.md'), os.path.join(ROOT, 'notes', 'archive', f'{film}.md'),
              os.path.join(ROOT, 'notes', 'archive', f'{film}-notes.md')):
        if os.path.exists(p):
            return p
    return None


def shared_faults(since=None, diff=None):
    """The "move to shared" stop (named-lines change 3; Sam, 23 Nov: "rules need to be constructed that they work in
    this way, they are not film specific"): each check fix written in one film's code since the last handover (a film
    with its own renderer counts) stops the handover until it is moved to the shared tools, or the film's notes have
    an Exceptions row `| stays in film | FILE | why | Sam's Y DATE |`."""
    if diff is None:
        ends = os.path.join(ROOT, 'notes', 'logs', 'handover-end.log')
        me = os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID', '').split('_')[-1]
        prev = [ln.split('\t')[0] for ln in (open(ends, encoding='utf-8') if os.path.exists(ends) else [])
                if ln.strip() and ln.split('\t')[-1].strip() != me]
        since = since or (prev[-1] if prev else '1 day ago')
        # the NET change since then (Open Wounds chat 13: a film-only check moved to the shared kit two commits later
        # still stopped the handover when each commit's patch was read on its own)
        base = subprocess.run(['git', '-C', ROOT, 'rev-list', '-1', f'--before={since}', 'HEAD'],
                              capture_output=True, text=True).stdout.strip()
        if base:
            r = subprocess.run(['git', '-C', ROOT, 'diff', base, '--', 'source/'], capture_output=True, text=True)
            diff = r.stdout
        else:
            r = subprocess.run(['git', '-C', ROOT, 'log', f'--since={since}', '-p', '--no-merges', '--format=', '--',
                                'source/'], capture_output=True, text=True)
            w = subprocess.run(['git', '-C', ROOT, 'diff', 'HEAD', '--', 'source/'], capture_output=True, text=True)
            diff = r.stdout + w.stdout
    out, seen = [], set()
    for f, film, line in film_check_fixes(diff):
        notes = _keep_notes(film)
        txt = open(notes, encoding='utf-8').read() if notes and os.path.exists(notes) else ''
        if re.search(rf'^\|\s*stays in film\s*\|[^\n]*{re.escape(os.path.basename(f))}[^\n]*Sam', txt, re.M | re.I):
            continue
        if (f, line) in seen:
            continue
        seen.add((f, line))
        out.append(f'STOP: MOVE TO SHARED: {f} ({film}): "{line}" is a check fix in one film\'s code: move it into the '
                   f'shared tools (kitinputs, takes, the template) so every film gets it, or ask Sam; his Y goes in '
                   f'its notes\' Exceptions as | stays in film | {os.path.basename(f)} | why | Sam\'s Y DATE |')
    return out


def _since_last_end():
    """The time of the last handover end by another chat (shared_faults' window), else '1 day ago'."""
    ends = os.path.join(ROOT, 'notes', 'logs', 'handover-end.log')
    me = os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID', '').split('_')[-1]
    prev = [ln.split('\t')[0] for ln in (open(ends, encoding='utf-8') if os.path.exists(ends) else [])
            if ln.strip() and ln.split('\t')[-1].strip() != me]
    return prev[-1] if prev else '1 day ago'


def _edited_source(since):
    """source/*.py files THIS chat changed since then: its own commits (the Claude-Session line names the chat; work
    merged in from other chats is theirs) and what is not yet committed."""
    me = os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID', '').split('_')[-1]
    git = lambda *a: subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True).stdout
    names_ = git('diff', '--name-only', 'HEAD', '--', 'source/').split()
    names_ += git('ls-files', '--others', '--exclude-standard', '--', 'source/').split()
    if me:
        for blk in git('log', f'--since={since}', '--no-merges', '--name-only',
                       '--format=@@%(trailers:key=Claude-Session,valueonly,separator=)').split('@@')[1:]:
            head, _, body = blk.partition('\n')
            if head.strip().endswith(me):
                names_ += body.split()
    return sorted({os.path.basename(f) for f in names_ if re.fullmatch(r'source/[^/]+\.py', f)})


REACH_FREE = {'kittests.py'} | {f for f in os.listdir(os.path.join(ROOT, 'source')) if f.startswith('kittests_')}  # a round adds its test here


def reach_faults(edited=None, shows=None, files_fn=None, notes_fn=None):
    """R12 (Sam, 26 Nov, Open Wounds chat 39: "It should cover everything in the project that we use!!"): in a chat
    that used the code finder (page.py FILM show), every code file it then edited must be (1) one the finder searches
    for that film (page.files: its own code plus the shared kit and checks it imports), else the finder has a blind
    spot; and (2) one a show call pointed to, else the finder missed the note's code and the chat found it by hand.
    edited: [file names]; shows: {film: {files the show calls pointed to}} for THIS chat; a chat with no show call is
    the live reminder's (finderwarn), not this check's. Settled by a notes line `finder reach: FILE (why)`."""
    since = None
    if edited is None or shows is None:
        since = _since_last_end()
    if edited is None:
        edited = _edited_source(since)
    if shows is None:
        me = os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID', 'local').split('_')[-1][-8:]
        from datetime import datetime as _dt
        try:
            t0 = _dt.fromisoformat(since).replace(tzinfo=None).isoformat(timespec='seconds')
        except ValueError:
            t0 = ''
        shows = {}
        for lg in glob.glob(os.path.join(ROOT, 'notes', 'logs', '*-show.log')):
            for ln in open(lg, encoding='utf-8'):
                p = ln.rstrip('\n').split('\t')
                if len(p) >= 6 and p[5] == me and p[0] >= t0:
                    pts = shows.setdefault(os.path.basename(lg)[:-len('-show.log')], set())
                    pts.add(p[3].split(':')[0])
                    pts |= set(p[6].split(',')) if len(p) > 6 else set()
    if not shows:
        return []
    if files_fn is None:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import page
        files_fn = lambda film: [os.path.basename(f) for f in page.files(film)]
    notes_fn = notes_fn or (lambda film: open(_keep_notes(film), encoding='utf-8').read() if _keep_notes(film) else '')
    covered = {film: set(files_fn(film)) for film in shows}
    pointed = set().union(*shows.values())
    said = ' '.join(notes_fn(film) for film in shows).lower()
    out = []
    for f in edited:
        if f in REACH_FREE or re.search(rf'finder reach:[^\n]*\b{re.escape(f.lower())}', said):   # one line may name several
            continue
        if not any(f in c for c in covered.values()):
            out.append(f'FINDER REACH: this chat used the code finder ({", ".join(sorted(shows))}) and then edited {f}, '
                       f'which the finder does not search for that film: a blind spot. Make page.files reach it (the '
                       f'film imports it?), or write `finder reach: {f} (why)` in the notes')
        elif f not in pointed:
            out.append(f'FINDER MISSED: this chat edited {f}, but none of its show calls pointed there: the finder '
                       f'missed the note\'s code and it was found by hand. Add the note to the finder replay, or write '
                       f'`finder reach: {f} (why)` in the notes')
    return out


def _kit_stale():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import kitstamps
    st, secs = kitstamps.stale(kitstamps.test_names())
    return st, kitstamps.estimate(st, secs)


def _kit_run(names, kitlog):
    """Run only these kit tests now, on this chat's final code; the result to kitlog. False when it could not finish."""
    with open(kitlog, 'w') as f:
        try:
            subprocess.run([sys.executable, os.path.join(ROOT, 'source', 'kittests.py'), '--names', ','.join(names)],
                           stdout=f, stderr=subprocess.STDOUT, cwd=ROOT, timeout=2400)
        except subprocess.TimeoutExpired:
            return False
    return True


def _kit_busy():
    return subprocess.run(['pgrep', '-f', 'source/kittests.py'], capture_output=True).returncode == 0


def kittest_gate_faults(kitlog=KITLOG, reds_log=KITREDS, sid=None, stale_fn=None, run_fn=None, film=None,
                        first_fn=None, new_fn=None, busy_fn=None, major_fn=None, marks_path=None):
    """named-lines change 4 (Sam's Y, 23 Nov), on chain A's gate: a kit test red at this handover and at the one
    before it (another chat), or one that could not run (it crashed, or no finished run is on record), stops the
    handover (STOP: closed, never named away). This handover's reds are written to notes/logs/kittest-reds.log.
    Rule 90 (kit-tests-per-film, Sam 25 Nov; source/kitfilm.py): only a film's FIRST chat runs and waits for the kit
    tests here (the stale ones, notes/kittest-stamps.tsv, on the chat's final code); every other chat runs only a
    test that has never passed (a new tool's own kit test) and, when its own changes made more than 20 tests stale,
    prints one plain line suggesting a full check to Sam (run only on his Y). The film's final runs the rest
    (finish.py). Fix 1: the stale run was inside the Override branch (without Override it never ran); now Override
    only skips it, logged."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import kitfilm
    real = kitlog == KITLOG or stale_fn is not None
    out = []
    if real:
        sid_k = sid or kitfilm.sid_now()
        first = kitfilm.AT_START and (first_fn or kitfilm.started_here)(sid_k)   # at_start wrote this chat's start row
        #                                                   (Sam, 5 Dec: AT_START False, no start run: never waits)
        busy = (busy_fn or _kit_busy)
        if first:
            if stale_fn is None and __import__('override').active():    # Sam's typed Override: no run, no wait,
                st, _ = _kit_stale()                                      # named and logged; they stay stale, so
                if st and __import__('override').skip(f'kit tests: {len(st)} stale not run at this handover'):
                    return [f'KIT TESTS skipped by Override: {len(st)} stale, not run (the final runs them)']
            if busy():                  # the start-of-film run (only the stale tests) is not finished yet
                return ['STOP: KIT TESTS STILL RUNNING (the start-of-film run, notes/logs/kittests-last.log): wait for '
                        'it to finish, then run end again']
            st, est = (stale_fn or _kit_stale)()
        else:
            st = (new_fn or kitfilm.never_green)()        # a new tool's own kit test, once
            est = 60.0 * len(st)
            line = (major_fn or kitfilm.major_line)()
            if line:
                out.append(line)
            if not st:
                return out                                # rule 90: no run, no wait, no reds row
        if st:
            print(f'handover: {len(st)} kit tests to run ({"first chat of the film" if first else "never passed: new"}): '
                  f'running them now, about {max(1, round(est / 60))} min', flush=True)
            if not (run_fn or _kit_run)(st, kitlog):
                return out + ['STOP: KIT TESTS COULD NOT RUN: they did not finish in 40 min: run `python3 '
                              f'source/kittests.py --names {",".join(st)} > notes/logs/kittests-last.log 2>&1`, then end again']
        else:
            os.makedirs(os.path.dirname(kitlog), exist_ok=True)
            with open(kitlog, 'w') as f:
                f.write('kittests: all passed (0 run: every test fresh on its stamps)\n')
    txt = open(kitlog, encoding='utf-8', errors='replace').read() if os.path.exists(kitlog) else ''
    if 'kittests:' not in txt:
        if _kit_busy():                            # the start-up run is not finished yet
            return ['STOP: KIT TESTS STILL RUNNING (the start-up run, notes/logs/kittests-last.log): wait for it to '
                    'finish, then run end again']
        return ['STOP: KIT TESTS COULD NOT RUN: no finished kit-test run on this machine: run `python3 source/kittests.py '
                '--stale > notes/logs/kittests-last.log 2>&1`, then end again']
    import kitmarks                                # tool job (Sam's Y, 2 Dec): every red carries a one-word mark
    fails = kitmarks.reds(txt)
    crashed = sorted({n for n, d in fails if d.startswith('crashed:')})
    red = sorted({n for n, _ in fails} - set(crashed))
    sid = sid or os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID', '').split('_')[-1] or 'local'
    rows = [ln.rstrip('\n').split('\t') for ln in (open(reds_log, encoding='utf-8') if os.path.exists(reds_log) else [])
            if ln.count('\t') >= 2]
    prev = [r for r in rows if r[1] != sid]
    before = set(filter(None, prev[-1][2].split(','))) if prev else set()
    rows = [r for r in rows if r[1] != sid] + [[datetime.now(timezone.utc).isoformat(timespec='minutes'), sid,
                                                  ','.join(red + crashed)]]
    os.makedirs(os.path.dirname(reds_log), exist_ok=True)
    with open(reds_log, 'w', encoding='utf-8') as f:
        f.write(''.join('\t'.join(r) + '\n' for r in rows[-60:]))
    out += [f'STOP: KIT TEST COULD NOT RUN: {n} (it crashed): a test that cannot run tests nothing; make it run here'
            for n in crashed]
    marks = kitmarks.open_marks(path=marks_path)
    st_of = {n: kitmarks.state(n, marks) for n in red}
    out += [f'STOP: KIT TEST RED, NOT MARKED: {n}: say what it is: python3 source/kitmarks.py mark {n} '
            'real|out-of-date|known "owner" "why" (real: fix it before the film goes on)' for n in red if st_of[n] == 'new']
    out += [f'STOP: KIT TEST RED AT TWO HANDOVERS IN A ROW: {n} (red at {prev[-1][0]} too; marked {st_of[n]}): fix it '
            '(or the tool it tests) before handing over' for n in red if n in before and st_of[n] in ('real', 'out-of-date')]
    out += [f'STOP: KNOWN KIT TEST RED LEFT TOO LONG: {n} ({marks[n]["owner"]}\'s, limit {marks[n]["until"]}): fix it, '
            'or mark it again with why' for n in red if st_of[n] == 'overdue']
    out += [f'KIT TEST RED: {n} (marked {st_of[n]}: {"fix before the film goes on" if st_of[n] == "real" else "update the test"}'
            '; red again at the next handover stops it)' for n in red if n not in before and st_of[n] in ('real', 'out-of-date')]
    kn = [n for n in red if st_of[n] == 'known']
    if kn:
        out.append(kitmarks.known_line(kn, marks))
    return out


CASTSTAMPS = os.path.join(ROOT, 'notes', 'logs', 'castsheet-stamps.tsv')   # B5: a clean cast's files, stamped


def castsheet_faults(film):
    """Open Wounds chat 6 (Sam's notes 5 and 7): every woman in a new film's cast reads as a woman in every turned
    view, every man as a man, and each woman is on HER OWN build (measured from her photos, or Sam's words approving
    it), and no line runs up from the crotch (note 8, chat 7): source/castsheet.py build. And (Right first time, 4 Dec)
    no line inside a part and no colour touching another without its line (onepart.part_faults). A fault stops the handover; finished films written before the rule (people.old_cast) are not asked."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import people
    if not film or people.old_cast(film) or not os.path.exists(os.path.join(ROOT, 'story', f'{film}-people.txt')):
        return []
    import castsheet
    import kitstamps
    import onepart
    # check audit B5 (Sam's Y, 26 Nov): only a new or changed cast is checked again. A clean run leaves a stamp of
    # every file it read (the kit tests' own record, kitstamps); while none of them has changed, the cast is not
    # re-drawn at every handover (24 of 65 refused handovers were this check repeating the same unchanged faults).
    name = f'castsheet:{film}'
    if not kitstamps.stale([name], CASTSTAMPS)[0]:
        return []
    t0 = datetime.now(timezone.utc)
    run = lambda: (castsheet.build_faults(film) + castsheet.crotch_faults(film) + castsheet.teeth_faults(film)
                   + castsheet.seated_faults(film) + castsheet.judge_faults(film)
                   + onepart.part_faults(film))   # Right first time, limit 1: the one backup (no line inside a
    #                                                part, no colour touching another without its line; new films)
    faults, reads = kitstamps.traced(run)
    if not faults and reads is not None:
        kitstamps.write_green([(name, reads, (datetime.now(timezone.utc) - t0).total_seconds())], CASTSTAMPS)
    return [f'STOP: CAST SHEET: {x}' for x in faults]


def _safe(name, fn):
    """Lesson 7 step 3, fail closed: a handover check that cannot run stops the handover; it is never skipped."""
    try:
        return fn()
    except Exception as e:
        return [f'STOP: CHECK COULD NOT RUN: {name} ({type(e).__name__}: {e}); fix the check, then run end again']


def branch_faults(film, notes=None):
    """startup-fixes 2 (Sam's Y, 16 Nov): CLAUDE.md "merge or name every branch the start lists". A fresh scan
    (source/branches.py: work from the last 7 days whose newest version never reached the main line or this copy);
    each branch still listed must be named in the film's notes (with what was decided), else it is a fault."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import branches
    p = notes or os.path.join(ROOT, 'notes', f'{film}.md')
    text = open(p, encoding='utf-8').read() if film and os.path.exists(p) else ''
    try:
        left = branches.unsettled(text)
    except Exception as e:
        return [f'BRANCH: the branch scan failed ({e}); run python3 source/branches.py scan']
    return [f'BRANCH not merged or named in the notes: {branches.line(b).strip()}' for b in left]



TAG = re.compile(r'(?i)should\s+have\s+caught')
SAW = re.compile(r'(?i)critique\s+saw')       # check audit (Sam's "1. Y", 26 Nov): did the fresh-eye critique see it too?


def note_tags(notes_path, col=None):
    """check-catches change 2 (Sam's Y, 20 Nov): Sam's numbered notes (the "## Notes" table) as {number: tag}, the
    tag being the "should have caught" cell (a check's name, or "none"); None when the table has no such column.
    Only rows with words in their note cell count (the template's empty row 1 does not)."""
    if not notes_path or not os.path.exists(notes_path):
        return {}
    tags, head, on = {}, None, False
    for ln in open(notes_path, encoding='utf-8'):
        if ln.startswith('#'):
            on, head = bool(re.match(r'#+\s*Notes\b', ln)), None
            continue
        if not on or not ln.startswith('|'):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if head is None:
            head = [c.lower() for c in cells]
            continue
        if set(''.join(cells)) <= set('-: ') or not re.match(r'^\d+[a-z]?$', cells[0]):
            continue
        ni = next((i for i, h in enumerate(head) if h.startswith('note')), 3)
        if ni >= len(cells) or not cells[ni]:
            continue
        ti = next((i for i, h in enumerate(head) if (col or TAG).search(h)), None)
        if col is not None and ti is None:
            return {}                               # an older table without the column: nothing asked
        tags[cells[0]] = cells[ti] if ti is not None and ti < len(cells) else None
    return tags


class _NoFilm(Exception):
    pass


def tag_faults(film, notes=None):
    """change 2: the handover refuses while any of Sam's notes lacks "should have caught: CHECK / none"; the tags and
    the count go into the film's record (ledger notes_tags), so misses are counted without guessing."""
    p = notes or (film and os.path.join(ROOT, 'notes', f'{film}.md'))
    tags = note_tags(p)
    if not tags:
        return []
    try:
        if not film:
            raise _NoFilm()
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import ledger
        d = ledger.load(film)
        if d.get('notes_tags') != tags:
            d['notes_tags'] = tags
            ledger.store(d)
    except _NoFilm:
        pass                                        # a notes file with no film (a test): nothing to record
    except Exception as e:
        return [f'TAG: the notes\' tags could not be saved to the record ({e})']
    out = [f'TAG: note {n} has no "should have caught" (a check\'s name, or none): add it to the notes table'
           for n, t in tags.items() if not t]
    saw = note_tags(p, SAW)                         # the critique column, on tables that have it (template, 27 Nov)
    out += [f'TAG: note {n} has no "critique saw it?" (yes, no, or no critique: did the fresh-eye critique flag '
            'this before Sam did?)' for n, t in saw.items() if not t]
    return out


def record_faults(rec):
    """check-catches change 1 (Sam's Y, 20 Nov): this chat ran pre-flight but the check record holds nothing from it."""
    if not rec or not os.path.exists(rec):
        return []
    films, start = set(), None
    for ln in open(rec, encoding='utf-8'):
        try:
            x = json.loads(ln)
        except ValueError:
            continue
        start = start or x.get('timestamp')
        for c in (x.get('message') or {}).get('content') or []:
            if isinstance(c, dict) and c.get('type') == 'tool_use':
                films |= set(re.findall(r'preflight\.py\s+([\w-]+)\s', str((c.get('input') or {}).get('command', ''))))
    if not films or not start:
        return []
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ledger
    return [f'RECORD: pre-flight ran on {f} in this chat but the check record (notes/ledger/{f.replace("_", "-")}/'
            'checks.jsonl) holds nothing from it: find why it did not save before handing over'
            for f in sorted(films) if not (ledger.record_since(f, start) or ledger.record_since(f.replace('_', '-'), start))]


def cost_faults(film, notes=None):
    """Job 2 (Sam, 19 Nov): the cost line is recorded at every handover, quietly (costline.py; never shown, Sam 26 Nov)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import costline
    try:
        return costline.faults(film, notes)
    except Exception as e:
        return [f'COST: the cost line could not be recorded ({e})']


def routine_faults(rec):
    """R16 C3 (Sam's Y, 29 Nov): a routine (Sonnet) chat whose own words are over a quarter above the Sonnet median
    is named at its handover, with the three ways to write less (stepcost.routine_words_fault)."""
    if not rec or not os.path.exists(rec):
        return []
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import stepcost
    model = ''
    for raw in open(rec, encoding='utf-8', errors='replace'):
        if '"model"' in raw and '"assistant"' in raw:
            try:
                model = json.loads(raw)['message'].get('model', '')
            except Exception:
                continue
    if 'sonnet' not in model.lower():
        return []
    sp = stepcost.split(rec)
    f = sp and stepcost.routine_words_fault(sp.get('named'))
    return [f] if f else []


FLOOR_K = 90          # R16 C1 (Sam's Y, 29 Nov): a chat's start-up reading, k tokens; 93-98k with every add-on on
FLOOR_DENY = ('mcp__193aa71a-e1ba-4374-927d-ae293678fa1e', 'mcp__1a59c906-04da-521d-bda7-7f71b9f9e01c')


def floor_faults(rec=None, floor_k=None, settings=None):
    """R16 C1: the two add-ons no film uses (a web fetcher and a documents tool) are blocked in this project only
    (.claude/settings.json permissions.deny; Sam keeps them elsewhere in the app). A FLOOR line when the block is gone,
    or when this chat's start-up reading is over FLOOR_K (an add-on came back, perhaps under a new name)."""
    out = []
    settings = settings or os.path.join(ROOT, '.claude', 'settings.json')
    try:
        deny = json.load(open(settings, encoding='utf-8')).get('permissions', {}).get('deny', [])
    except Exception:
        deny = []
    miss = [d for d in FLOOR_DENY if d not in deny]
    if miss:
        out.append(f'FLOOR: the project block on unused add-ons is missing ({", ".join(miss)}) in .claude/settings.json (R16 C1)')
    if floor_k is None and rec and os.path.exists(rec):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import stepcost
        floor_k = (stepcost.start(rec) or {}).get('floor_k')
    if floor_k and floor_k > FLOOR_K:
        out.append(f'FLOOR: this chat started on {floor_k}k tokens of reading (limit {FLOOR_K}k): an add-on is back '
                   '(it may have a new name): list the mcp__ names in the start-up and add them to the project deny list')
    return out


def size_faults(film, notes=None):
    """Status check (Sam, 21 Nov: "everything needs checking"): CLAUDE.md "Reading little" keeps a film's notes under
    4,000 words, and "The handover" keeps ONE "Where things stand" of 15 lines at most. Nothing checked either: by
    chat 26 Grand Theft Autism's notes were 11,031 words and the handover 22 lines."""
    p = notes or (film and os.path.join(ROOT, 'notes', f'{film}.md'))
    if not p or not os.path.exists(p):
        return []
    text = open(p, encoding='utf-8').read()
    out, words = [], len(text.split())
    if words > 4000:
        out.append(f'NOTES: {os.path.relpath(p, ROOT)} is {words:,} words (CLAUDE.md "Reading little": under 4,000). '
                   f'Move ticked notes and finished sections to notes/archive/{os.path.basename(p)[:-3]}-notes.md, '
                   'keeping the brief checklist, the estimate, open notes and Where things stand')
    lines = text.splitlines()
    heads = [i for i, ln in enumerate(lines) if ln.startswith('#') and 'where things stand' in ln.lower()]
    if len(heads) > 1:
        out.append(f'HANDOVER: {len(heads)} "Where things stand" sections; keep ONE, move the old ones to '
                   f'notes/archive/{os.path.basename(p)[:-3]}-handovers.md')
    if heads:
        i, n = heads[-1] + 1, 0
        while i < len(lines) and not lines[i].startswith('#'):
            n += bool(lines[i].strip())
            i += 1
        block = '\n'.join(lines[heads[-1]:i]).lower()
        if 'rule request' not in block:
            out.append('HANDOVER: no "Open rule requests" line (CLAUDE.md: search the notes for rule requests not yet '
                       'written and list them, "none" if none)')
        if n > 15:
            out.append(f'HANDOVER: "Where things stand" is {n} lines (CLAUDE.md: 15 at most); move detail to the notes '
                       'or the "For Claude" line')
    return out


def push_faults(rec):
    """Status check (Sam, 21 Nov): CLAUDE.md "Models and chats": push notifications when a render or long job
    finishes, fails or needs Sam, and at every stage end. Chat 26 handed over (a stage end) with none; nothing checked.
    A call the app skips because Sam is watching still counts: the chat tried."""
    if not rec or not os.path.exists(rec):
        return []
    for ln in open(rec, encoding='utf-8', errors='replace'):
        if 'PushNotification' not in ln:
            continue
        try:
            m = json.loads(ln).get('message') or {}
        except ValueError:
            continue
        if m.get('role') == 'assistant' and any(isinstance(b, dict) and b.get('type') == 'tool_use'
                                                and b.get('name') == 'PushNotification' for b in m.get('content') or []):
            return []
    return ['PUSH: no push notification in this chat; send one at the handover (what is done, what Sam is needed for), '
            'and when a render or long job finishes or fails (CLAUDE.md, Models and chats)']


def ledger_faults(film, rec=None):
    """Status check (Sam, 21 Nov): the budget tracker's record of notes, repeated notes and finished stages. On Grand
    Theft Autism every chat's row read 'auto, 0 notes, 0 repeats' (nobody ran `ledger.py log`), and none of the 11
    stages was marked done. This chat must log its row (the forecast and stage stop were deleted, Sam 26 Nov)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import ledger
    try:
        d = ledger.load(film)
    except Exception:
        return []
    if not d.get('chats'):
        return []
    out, sid = [], ledger.this_sid()
    chat = os.path.basename(rec)[:8] if rec else None
    row = next((c for c in d['chats'] if (sid and c.get('sid') == sid) or (chat and c['chat'] == chat)), None)
    if row and row.get('stage') in ('auto', '', None):
        out.append(f'LEDGER: this chat never logged its stage and Sam\'s notes: run python3 source/ledger.py log {film} '
                   '--stage STAGE --notes N [--repeat "the note | what would have caught it"] (0 notes is fine if none came)')
    if row and row.get('repeats_maybe') and not row.get('repeats'):   # cost audit (Sam, 21 Nov): notes counted for him
        for n in row['repeats_maybe'][:3]:
            out.append(f'REPEAT?: Sam\'s note "{n}" matches one in the film\'s notes from before (rule 30): if it is a '
                       f'repeat, find why the first fix failed and log it (ledger.py log {film} --repeat "note | what would '
                       'have caught it"); if not, say so in the notes')
    return out


def catalogue_faults(film, rec=None):
    """Rule 28's check (tool job, 2 Dec; was by hand): at the end of a build chat (stage cast, sets, moves or learn),
    every set, person, prop, effect or places-kit piece new since the film began has a catalogue row
    (source/catalogue.py stage_faults; kittest catalogue_rows_before_build_ends)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import catalogue
    import ledger
    try:
        d = ledger.load(film)
    except Exception:
        return []
    sid, chat = ledger.this_sid(), (os.path.basename(rec)[:8] if rec else None)
    row = next((c for c in d.get('chats') or [] if (sid and c.get('sid') == sid) or (chat and c['chat'] == chat)), None)
    return catalogue.stage_faults(film, ledger.stage_name((row or {}).get('stage')))


def freeze_faults():
    """One route to the kit (Sam's Y, 20 Nov): old-film files loaded, steps swapped and the like may never rise;
    every finished film keeps its bookmark (source/freeze.py)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import freeze
    try:
        return freeze.count_faults() + freeze.bookmark_faults()
    except Exception as e:
        return [f'FREEZE: the count could not be made ({e}); run python3 source/freeze.py count']


def sentence_faults():
    """startup fixes 4 (Sam's Y, 16 Nov): no CLAUDE.md sentence lost; text leaves only word for word (sentences.py)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import sentences
    try:
        return sentences.faults()
    except Exception as e:
        return [f'SENTENCE: the check failed ({e}); run python3 source/sentences.py check']

def report(faults, where):
    for f in faults:
        print(f)
    stops = [f for f in faults if f.startswith('STOP:')]
    if stops and __import__('override').skip('handover stops: ' + ' | '.join(stops)):
        return 0
    if stops:
        print(f'handover REFUSED: {len(stops)} closed fault(s) (lines starting STOP:). These are never cleared by naming '
              'them in the notes: fix each, then run end again (lesson 7 step 3, fail closed).')
    print(f'Checks: handover check {where}: ' + (f'{len(faults)} to settle before handing over (each: fix, '
                                               f'write it in the notes, or answer it)' if faults else 'clean'))
    return 1 if faults else 0


def this_record():
    recs = glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl'))
    return max(recs, key=os.path.getmtime) if recs else None


# ------------------------------------------------------------------------------------------------ the hook
def _not_typed(text, transcript):
    """True when the chat record shows this prompt came from a parent chat's seed, a task notice or a peer."""
    try:
        tail = open(transcript, 'rb').read()[-400_000:].decode('utf-8', 'replace').splitlines()
    except (OSError, TypeError):
        return False
    for ln in reversed(tail):
        if '"type":"user"' not in ln.replace(' ', ''):
            continue
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        if _text((d.get('message') or {}).get('content') or '').strip() == text:
            kind = (d.get('origin') or {}).get('kind')
            if kind in TYPED:
                return False
            return bool(kind in ROBOT or d.get('promptSource') == 'system')
    return None


# cost-fixes chat D (17 Nov): nothing Sam typed was saved after 16 Nov 19:02. The app (2.1.x) now stamps a typed
# message with an origin too ("human", "person", "remote" ...), and any origin at all read as "not typed". Only these
# kinds are robots; an unknown kind with no promptSource "system" counts as Sam (the watcher compares saved vs record).
TYPED = {'human', 'person', 'remote', 'composer', 'voice-call', 'suggestion', 'channel'}
ROBOT = {'task-notification', 'peer', 'coordinator', 'auto-continuation', 'plugin', 'observer-activity'}


def log_hook():
    """UserPromptSubmit: hand Sam's message to a background step that saves it to notes/ledger/sam/CHAT.md and
    commits and pushes it. The hook runs before the chat record holds the prompt, so a parent chat's seed or a task
    notice can only be told apart a moment later: the background step waits for the record (up to 20 s)."""
    try:
        inp = json.load(sys.stdin)
    except ValueError:
        return
    text = (inp.get('prompt') or '').strip()
    if not _is_sam(text):
        return
    inp['sid'] = os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID', '') or inp.get('session_id', 'local')
    inp['at'] = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S')
    subprocess.Popen([sys.executable, os.path.abspath(__file__), '_late', json.dumps(inp)],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


def _late(inp, wait=20):
    import time
    text = inp['prompt'].strip()
    for _ in range(wait * 2):
        seen = _not_typed(text, inp.get('transcript_path'))
        if seen is not None:
            break
        time.sleep(0.5)
    if seen:
        return
    if seen is None:                           # never found in the record: saved anyway, marked (watcher counts it)
        text += '\n(handover log: not found in the chat record after 20 s; saved as Sam\'s)'
    sid = inp['sid']
    tail = sid.split('_')[-1][-8:].lower()
    os.makedirs(LOGDIR, exist_ok=True)
    p = os.path.join(LOGDIR, f'{tail}.md')
    new = not os.path.exists(p)
    with open(p, 'a', encoding='utf-8') as f:
        if new:
            f.write(f'# Sam\'s messages, chat {sid} (handover.py log)\n\n')
        f.write(f'### {inp["at"]}\n{text}\n\n')
    if any(os.path.exists(os.path.join(ROOT, '.git', x)) for x in ('MERGE_HEAD', 'rebase-merge', 'rebase-apply')):
        return
    rel = os.path.relpath(p, ROOT)
    block = f'### {inp["at"]}\n{text}\n\n'
    import mainline                              # startup-fixes 1 (16 Nov): straight onto the main line, never via
    add = lambda old: None if old and block in old else (old + block if old else open(p, encoding='utf-8').read())
    mainline.to_main({rel: add}, "Sam's message saved (handover log)", root=ROOT)   # a claude/chat-XXXX branch
    # (5t3vj4eb and phxjozvs never reached the main line that way)
    subprocess.run(['git', '-C', ROOT, 'add', rel], capture_output=True)
    subprocess.run(['git', '-C', ROOT, 'commit', '-q', '-m', "Sam's message saved (handover log)", '--', rel],
                   capture_output=True)



POSE_JOB = re.compile(r'pose[- ]kit|new pose|pose job', re.I)
POSE_SAY = ("POSE JOB: say to Sam in your first reply: \"Using the default pose tool (the full body posed by its joints, "
            "your posted outfit laid on top unchanged) unless you say otherwise.\" Method: guides/pose-kits.md. Another "
            "tool is fine when the pose needs it (Sam, 26 Nov): name it and why in that same line. Nothing stops a handover.")


def pose_job_lines(film, notes=None):
    """pose-kit-format C3 as Sam changed it (26 Nov: "No hard stop on handover. Just tell me you're using the default
    tool when you start unless I say otherwise"): a film whose Where things stand names a pose kit, a new pose or a pose
    job gets the line to say; no refusal anywhere."""
    nf = notes or (film and os.path.join(ROOT, 'notes', f'{film}.md'))
    if not nf or not os.path.exists(nf):
        return []
    t = open(nf, encoding='utf-8', errors='replace').read()
    i = t.find('## Where things stand')
    if i < 0:
        return []
    j = t.find('\n## ', i + 5)
    return [POSE_SAY] if POSE_JOB.search(t[i:j if j > 0 else None]) else []


LEARN_FIRST = ("LEARN-FIRST (rule 91, Sam's pick, 26 Nov: \"you will remind me of your Rule 91 suggestions and we will "
               "manually choose them\"; movements and camera views added, Sam's pick 1): remind Sam in one line of these, "
               "each offered as a grey practice clip with its time; build without waiting unless he picks one:")


def pose_families():
    """The families in guides/pose-kits.md, The Learn-First rule: (name, proven, words, to learn)."""
    t = open(os.path.join(ROOT, 'guides', 'pose-kits.md'), encoding='utf-8').read()
    i = t.find('## The Learn-First rule')
    blk = t[t.find('```', i) + 3:t.find('```', t.find('```', i) + 3)] if i >= 0 else ''
    out = []
    for ln in blk.strip().splitlines():
        p = [x.strip() for x in ln.split('|')]
        if len(p) >= 4:
            out.append((p[0], p[1] == 'yes', [w.strip().lower() for w in p[2].split(',') if w.strip()], p[3],
                        p[4] if len(p) > 4 else ''))
    return out


def learn_first_lines(film=None, text=None):
    """Rule 91 (the Learn-First rule): every pose family the job names (the film's brief checklist, Where things
    stand and moves file, or `text`) that the default pose tool is not proven on gets the rule and what must be
    learned. Never refuses (Sam: no hard stop on handover). Kittest learn_first."""
    if text is None:
        t = ''
        nf = film and os.path.join(ROOT, 'notes', f'{film}.md')
        if nf and os.path.exists(nf):
            n = open(nf, encoding='utf-8', errors='replace').read()
            for h in ('## Brief checklist', '## Where things stand'):
                i = n.find(h)
                if i >= 0:
                    j = n.find('\n## ', i + 5)
                    t += n[i:j if j > 0 else None]
        mf = film and os.path.join(ROOT, 'story', f'{film}-moves.txt')
        if mf and os.path.exists(mf):
            t += open(mf, encoding='utf-8', errors='replace').read()
        text = t
    low = text.lower()
    need = []
    for name, proven, words, learn, clip in pose_families():
        hit = [w for w in words if re.search(r'\b' + re.escape(w), low)]
        if hit and not proven:
            need.append(f"  {name} (named: {', '.join(hit[:3])}): learn {learn}"
                        + (f"; grey practice clip: {clip}" if clip else ''))
    return [LEARN_FIRST] + need if need else []


def next_model(film, notes=None):
    """The model the film notes' Next line gives the next chat: the first model named on it ('' when none)."""
    p = notes or (film and os.path.join(ROOT, 'notes', f'{film}.md'))
    if not p or not os.path.exists(p):
        return ''
    nxt = next((ln for ln in open(p, encoding='utf-8') if ln.lstrip('- *').lower().startswith('next')), '')
    m = re.search(r'opus|sonnet|haiku|fable', nxt, re.I)
    return m.group(0).lower() if m else ''


def chain_model_lines(film, notes=None, model=None, record=None):
    """Cost-spike fix 6 (Sam's Y, 27 Nov; the animatic chat that switched to Opus partway): this chat should run on
    the model its handover names (--model, else the notes' Next line). Says STOP at once when it does not, and
    leaves the expectation for the chain guard hook (.claude/hooks/chainguard.py), which says it again if the model
    switches partway."""
    want = (model or next_model(film, notes) or '').lower()
    if not want:
        return []
    sys.path.insert(0, os.path.join(ROOT, '.claude', 'hooks'))
    import chainguard
    import modelguard
    rec = record or this_record()
    chainguard.expect(want, rec)
    got = chainguard.family(modelguard.served_model(rec))
    if got and got != chainguard.family(want):
        return [f'STOP (model): this chat runs on {got}; its handover names {want}. Open the {want} chat now '
                f'(create_session with model "{want}", the project attached, the same handover) and do no work here '
                '(CLAUDE.md, Models and chats; Sam\'s word override skips this)']
    return [f'model: this chat runs on {got or "?"}, as its handover names ({want}); the chain guard watches for a switch']


def appcost_faults():
    """Cost-spike fix 7: the app's own cost figure for this chat is on record (ledger.py appcost)."""
    import ledger
    return ledger.appcost_faults()


FIXING = re.compile(r'\bfix(es|ing)?\b|\bnotes? round|\bround of (sam\'s )?notes', re.I)


def fixpack_faults(film, notes=None):
    """Cost-spike fix 4 (Sam's Y, 27 Nov): a handover whose Next is a fixing chat names the one-page fix pack
    (guides/fix-pack.md) on its Read line, so the fixing chat reads that page, not the guides."""
    p = notes or (film and os.path.join(ROOT, 'notes', f'{film}.md'))
    if not p or not os.path.exists(p):
        return []
    text = open(p, encoding='utf-8').read()
    i = text.find('## Where things stand')
    part = text[i:] if i >= 0 else text
    nxt = next((ln for ln in part.splitlines() if ln.lstrip('- *').lower().startswith('next')), '')
    read = next((ln for ln in part.splitlines() if ln.lstrip('- *').lower().startswith('read')), '')
    if FIXING.search(nxt) and 'fix-pack' not in read:
        return ['READ: the Next chat fixes notes, so its Read line names guides/fix-pack.md (the one page a fixing '
                'chat reads; cost-spike fix 4)' + ('' if read else '; there is no Read line')]
    return []


def nocheck_faults(film, notes=None):
    """Fix pack step 4 (Sam's Y, 27 Nov: "find why nobody saw it, and fix or add the test", on every note): a row of
    the film's notes table marked fixed names the check that now catches it ("Check: ...") or says why none can
    ("No check: ..."). The replay test (27 Nov) fixed five notes' pictures and left no check on any of them.
    Sam, 3 Dec: notes are artistic choices (taste and direction) or mistakes (what was described did not come out
    right); a row whose status or should-have-caught cell says "choice" needs no check or tool."""
    p = notes or (film and os.path.join(ROOT, 'notes', f'{film}.md'))
    if not p or not os.path.exists(p):
        return []
    out = []
    for ln in open(p, encoding='utf-8').read().splitlines():
        cells = [c.strip() for c in ln.strip().strip('|').split('|')] if ln.lstrip().startswith('|') else []
        if len(cells) < 2 or not re.match(r'^\d+(\.\d+)?$', cells[0]):
            continue
        last = cells[-1].lower()
        if re.search(r'\bchoice\b', last) or re.search(r'\bchoice\b', ' '.join(cells[-3:-1]).lower()):
            continue      # Sam, 3 Dec: an artistic choice is made, never fed back as a problem (no check, no tool)
        if last.startswith('fixed') and not any(w in last for w in ('check', 'prevention', 'kittest', 'tool:')):
            out.append(f'NO CHECK: note {cells[0]} is marked fixed but says neither what kind of note it was nor what '
                       f'now prevents it: an artistic choice ("choice: ..."; nothing to prevent) or a mistake '
                       f'("Tool: X can no longer draw it", "Check: ..." or "No check: why"); if unsure, ask Sam '
                       f'(fix pack step 1)')
    return out


def estimate_faults(films_path=None, notes=None, before=None):
    """Sam (27 Nov): "The next time I say a film is posted and closed (not Open Wounds) check back in on what you just
    said and ensure that it is true": the 27 Nov savings estimate (30-40% off a film, notes rounds about halved, still
    about 3x the 15% target). Once a film not on the 27 Nov list is posted, the notes must hold '## Estimate checked'."""
    films_path = films_path or os.path.join(ROOT, 'source', 'data', 'freeze', 'films.json')
    notes = notes or os.path.join(ROOT, 'notes', 'cost-spike-fix.md')
    before = before or os.path.join(ROOT, 'source', 'data', 'estimate-27nov-before.json')
    try:
        new = sorted(set(json.load(open(films_path))) - set(json.load(open(before))) - {'brexit-is-done', 'open-wounds'})
    except Exception:
        return []
    if not new or '## Estimate checked' in open(notes, encoding='utf-8').read():
        return []
    return [f'ESTIMATE: {new[0]} is posted: check the 27 Nov savings estimate against its real cost and tell Sam '
            f'plainly, calling the film by its title (notes/cost-spike-fix.md, "Estimate to check")']


def touch_faults():
    """Cost-spike fix 1 and 5 (Sam's Y, 27 Nov): the who-uses-this index (source/touch.py) is fresh and can read every
    file, and every big code file opens with a MAP that matches it (source/maps.py)."""
    import maps
    import touch
    return touch.stale_faults() + maps.faults()


def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    opt = lambda k: rest[rest.index(k) + 1] if k in rest else None
    pos = [a for i, a in enumerate(rest) if not a.startswith('--') and (i == 0 or not rest[i - 1].startswith('--'))]
    if cmd == 'log':
        __import__('hookran').ran('handover.py log')
        log_hook()
        return 0
    if cmd == '_late':
        _late(json.loads(rest[0]))
        return 0
    if cmd == 'end':
        rec = this_record()
        film = opt('--film')
        if not film:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import ledger
            film = ledger.film_of(rec)
        nf = opt('--notes')
        checks = [('quick', quick_faults), ('notes', lambda: _run(turns(rec), film, nf)),
                  ('model', lambda: model_faults(film, nf)), ('draft', lambda: draft_faults(film, nf)), ('acting', lambda: acting_sent_faults(film, nf)), ('crowd', lambda: crowd_offer_faults(film, nf)), ('beats', lambda: beat_sheet_faults(film, nf)), ('report', lambda: kept_report_faults(film)),
                  ('unrouted', lambda: unrouted_faults(rec)),
                  ('branch', lambda: branch_faults(film, nf)), ('sentence', sentence_faults), ('freeze', freeze_faults),
                  ('cost', lambda: cost_faults(film, nf)), ('size', lambda: size_faults(film, nf)), ('routine', lambda: routine_faults(rec)),
                  ('ledger', lambda: ledger_faults(film, rec)), ('catalogue', lambda: catalogue_faults(film, rec)), ('push', lambda: push_faults(rec)),
                  ('tag', lambda: tag_faults(film, nf)), ('record', lambda: record_faults(rec)),
                  ('rule', rule_faults), ('shared', shared_faults), ('reach', reach_faults), ('kittest', lambda: kittest_gate_faults(film=film)),
                  ('castsheet', lambda: castsheet_faults(film)), ('touch', touch_faults),
                  ('fixpack', lambda: fixpack_faults(film, nf)), ('nocheck', lambda: nocheck_faults(film, nf)), ('estimate', estimate_faults), ('appcost', appcost_faults)]
        faults = [f for name, fn in checks for f in _safe(name, fn)]   # lesson 7 step 3: a crash is a STOP
        end_stamp(rec, [f for f in faults if f.startswith('STOP:')])
        return report(faults, f'(end of chat, {film})')
    if cmd == 'start':
        tail = pos[0].split('_')[-1][-8:].lower()
        p = os.path.join(LOGDIR, f'{tail}.md')
        for f in model_faults(opt('--film'), opt('--notes')):    # a mixed job is split before any work starts
            print(f)
        for f in chain_model_lines(opt('--film'), opt('--notes'), opt('--model')):   # cost-spike fix 6
            print(f)
        for f in kept_report_faults(opt('--film')):              # chat 22: a missing report is found first, not at the send
            print(f)
        try:                                                     # rule 90: the kit tests at a film's first chat only
            import kitfilm
            for ln in kitfilm.at_start(opt('--film')):
                print(ln)
        except Exception as e:
            print(f'BROKEN (kitfilm): the start-of-film kit check could not be set up ({e})')
        try:                                                     # early-warning (Sam's 1, 17 Nov): broken first
            import watcher
            for ln in watcher.start_lines():
                print(ln)
        except Exception as e:
            print(f'BROKEN (watcher): the watcher could not run at start ({e})')
        if opt('--film'):                                        # brexit-is-done chats 22-23 (Sam, 26 Nov): the send
            try:                                                 # gate was first asked at send time, two chats late
                import glob
                import humancheck
                for v in sorted(glob.glob(os.path.join(ROOT, 'animations', 'drafts', f"{opt('--film')}-*.mp4"))):
                    for f in humancheck.send_faults(v):
                        print('SEND GATE (now, not at send time): ' + os.path.relpath(f, ROOT) +
                              (' A missing record can only come from drawing the film again (a whole-film render: '
                               'Sonnet), so plan that redraw first.' if 'no body check record' in f else ''))
            except Exception as e:
                print(f'BROKEN (send gate at start): could not check the drafts ({e})')
        if opt('--film'):                                        # pose-kit-format C1 (Sam's Y, 26 Nov): the film's
            try:                                                 # own chats billed elsewhere are moved to it, quietly
                import ledger
                moved = ledger.rebook(opt('--film'))
                if moved:
                    print(f"ledger: {len(moved)} of {opt('--film')}'s chats were billed to other jobs; moved to it")
            except Exception as e:
                print(f'BROKEN (ledger rebook at start): {e}')
            for ln in pose_job_lines(opt('--film'), opt('--notes')):
                print(ln)
            for ln in learn_first_lines(opt('--film')):   # rule 91, the Learn-First rule
                print(ln)
        try:                                                     # Sam's Y, 2 Dec: weekly for process work
            import costbook
            ln = costbook.stale_line()
            if ln:
                print(ln)
        except Exception as e:
            print(f'BROKEN (costbook at start): {e}')
        try:                                                     # Sam's Y, 2 Dec: the account letter, asked once
            import ledger
            if os.environ.get('CLAUDE_CODE_ACCOUNT_UUID') and not ledger.account_letter():
                print('ACCOUNT: this Claude account has no letter yet. In your first message, ask Sam in one plain '
                      'question which of his three accounts this is (A the first he used, B the second, C the third; '
                      'name the email the app shows), then python3 source/ledger.py account set LETTER')
        except Exception as e:
            print(f'BROKEN (account letter at start): {e}')
        nf = opt('--notes') or (opt('--film') and os.path.join(ROOT, 'notes', f"{opt('--film')}.md"))
        if nf and os.path.exists(nf):                            # startup-fixes 3: read this, not the whole file
            print(f'handover: the notes to read ({os.path.relpath(nf, ROOT)}; nothing else of it unless a note names it):')
            print(open_notes(nf))
            try:                                                 # R16 C2: the start card
                for ln in start_card(nf):
                    print(ln)
            except Exception as e:
                print(f'BROKEN (start card): {e}')
        if opt('--film'):                                        # Sam's Y, 15 Nov: chats 29/31 grepped instead
            print(f'handover: for each note, look at the code with ONE step: python3 source/page.py {opt("--film")} '
                  'show "the note\'s words" --shot SHOT --at SECONDS --who WHO (shot, time and who from the notes table; ~40 lines, '
                  'the functions it touches); never grep or sed a film file first')
        ends = os.path.join(ROOT, 'notes', 'logs', 'handover-end.log')
        parent = pos[0].split('_')[-1]
        mine = [ln for ln in (open(ends, encoding='utf-8') if os.path.exists(ends) else []) if ln.split('\t')[-1].strip() == parent]
        if mine and '\tREFUSED ' in mine[-1]:                   # lesson 7 step 3: the last chat handed over closed
            print('STOP: the last chat handed over with closed faults still open (' + mine[-1].split('\t')[1] + '): '
                  'settle them first (handover.py end shows how); no other work until then')
        if not mine:
            print(f'handover: the last chat ({pos[0][-8:]}) has no `handover.py end` on record: run '
                  '`python3 source/handover.py end --film FILM` now and settle what it lists before new work')
        if not os.path.exists(p):
            print(f'handover: no saved log for {pos[0]}; list_events kinds ["user"], newest pages only, then `dump`')
            for f in freeze_faults():
                print(f)
            return 2
        return report(_run(turns(p), opt('--film'), opt('--notes')) + freeze_faults(), f'(start, {pos[0][-8:]})')
    if cmd == 'dump':
        tr = sorted(x for f in pos for x in turns(f))
        return report(_run(tr, opt('--film'), opt('--notes')), '(from list_events)')
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
