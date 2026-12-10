#!/usr/bin/env python3
"""watcher: the early-warning system (early-warning Option 1, Sam's 1 on 17 Nov, PLUS Sam: "it needs to adapt to new
systems we build too"). Every automatic system has a PROMISE (the real result it must reach) and a PROOF read from
the real record, never from the system's own report.

Why: chat switching, the people kit and the code finder all failed silently last week, and Sam found each one days
later; the message saver stopped on 16 Nov 19:02 and nobody saw. Checks read notes, background steps hid errors,
and a seen fault had no owner.

R21 (Sam's Y, 10 Dec, "go with the trimmed version"): the watcher keeps only its core live checks: every automatic
helper is wired to a real file and seen running (the saver of Sam's messages, the chain guard, the code finder
reminder and the rest are each a hook), and no built tool is left switched off. It no longer repeats the rule
paperwork (ruleproofs.py and its handover-end gate do that) nor "has no promise" complaints (`watcher.py unlisted`
stays, by hand), and it has no daily count line. It is silent unless a core check is broken. A fault is owned by its
whole id (kind:hash of its text) for 7 days only, so a new fault is never silenced by an old entry of the same kind.

MAP
  PROMISES ........ one entry per system: id, promise (plain words), proof: a live check below, 'kittest NAME', or
                    'named: why there is no live check' (read by toolhealth.py and checkcards.py; a missing entry is
                    listed by hand with `watcher.py unlisted`, never at start or Stop, R21)
  systems() ....... what exists now, found by reading: every hook command in .claude/settings.json, every
                    *_faults check in source/handover.py, every source tool the job packs name (guides/job-packs.md)
  live checks ..... the core only (R21): hooks (every hook command points at a real file, the watcher is wired, every
                    promised hook file is wired), notrun (a switched-on hook never seen running here), unwired (a
                    built tool nothing switches on)
  fault_id() ...... kind:hash of the whole fault text: the id a fault is owned by
  BROKEN .......... notes/logs/broken.md on the main line: a standing list; a fault is owned for 7 days from its
                    line (added or named, `watcher.py name ID "why"`), then it is said again if still broken
  stop ............ Stop hook: runs the core checks (a few seconds); silent when they hold; a fault not owned blocks
                    once with ONE plain line for Sam ("Broken: what, in plain words; fixing it first"). No daily line
  start ........... in handover.py start: the BROKEN list, any unwired tool, the kit-test marks
  replay .......... kittest watcher_catches_last_weeks_four: the trimmed checks, ownership per fault with its expiry,
                    a silent Stop when all holds

    python3 source/watcher.py check            (all live checks on this chat; prints faults)
    python3 source/watcher.py unlisted         (by hand: systems with no promise)
    python3 source/watcher.py name ID "why"    (a chat owns a fault: named, off the standing list)
    python3 source/watcher.py kittests-bg      (a film's first chat, kitfilm.at_start: the stale kit tests in the background, result to notes/logs)
"""
import glob, json, os, re, subprocess, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'source'))
sys.path.insert(0, os.path.join(ROOT, '.claude', 'hooks'))
LOGS = os.path.join(ROOT, 'notes', 'logs')
BROKEN = 'notes/logs/broken.md'
OWN_DAYS = 7                                    # R21: a fault is owned this long from its line in BROKEN
KITLOG = os.path.join(LOGS, 'kittests-last.log')     # local to the chat's machine: the background run's result
STATE = os.path.expanduser('~/.claude/watcher')

PROMISES = {
    'methods.py': ('a new film\'s notes get the proven way to draw each kind of thing it has, and say plainly which kinds have no proven way yet, at its start', 'kittest methods_read_at_start'),
    'phonelook.py': ('a new or changed person, place or pose gets one phone-size picture the moment the tool makes it, with a line saying where; finished films draw nothing', 'kittest phone_picture_as_each_piece_is_made'),
    'actingset.py': ('a film after DWP\'d draws its feelings and gestures from the set Sam passed, never a guessed setting; DWP\'d and earlier films are untouched', 'kittest acting_set_automatic'),
    # hooks (.claude/settings.json)
    'setup.sh': ('the tools are installed and the newest main line is fetched before Sam\'s first message',
                 'live hooks'),
    'costwatch.py': ('every step of every chat is priced; amber and red are said at 250k / 370k', 'kittest cost_watch_lines'),
    'handover.py log': ('every message Sam types is saved to notes/ledger/sam/ and pushed to the main line', 'live saver'),
    'ledger.py auto': ('every chat has a cost row with its steps, kinds and search record', 'kittest cost_rows_reach_the_main_line'),
    'plainwords.py hook': ('every reply to Sam is read for file names, labels, code and unexplained project words, and sent back once to be rewritten; the second try goes through and is logged (notes/logs/plainwords.log); never loops (Sam, 26 Nov)', 'kittest plain_words_every_message'),
    'plainwords.py learn': ('when Sam says he does not understand or asks to explain, the message he answered is saved as a new example and its words go on the plain-words list (Sam, 26 Nov)', 'kittest plain_words_every_message'),
    'propose.py hook': ('no change is put to Sam without the proposal route; every block is logged in full (notes/proposals/guard-blocks.jsonl) and asks for one "Correction:" line, never the reply again (Sam\'s "One message, never twice", 22 Nov; guard-film-questions Change 1); a wrong or full resend is a let-through listed by handover end', 'kittest proposal_route_hook'),
    'modelguard.py': ('no routine work (finish.py, a whole-film render, a splice) runs on Opus or Fable', 'live guard'),
    'triggerguard.py': ('no scheduled task starts a fresh chat on each firing (it gets no project and the default model); a chat with the project is woken instead', 'kittest scheduled_task_guard'),
    'humancheck.py sendgate': ('no clip reaches Sam without a body check record, clean or each line answered in the notes (named-lines)', 'kittest body_send_gate'),
    'finderwarn.py': ('a chat that hand-searches a film\'s code before using the finder is told so at once', 'live finder'),
    'limits.py': ('a shell printout past 120 lines comes back as its first 70 and last 30 lines with how to ask for a part; a whole-file read past 120 lines reads the first 120; a second picture file opened within 3 steps is refused once with "put these on one sheet" (R13)', 'kittest limits_cut_chat39_printouts'),
    'watcher.py stop': ('the core checks (every helper wired and running, no built tool left off) run at the end of every reply; silent unless one is broken, then one plain line for Sam (R21)', 'kittest watcher_catches_last_weeks_four'),
    # handover checks (source/handover.py)
    'model_faults': ('a Next line never joins Opus work with Sonnet work', 'named: the old word check; replaced by modelguard.py once it has caught everything this caught'),
    'kept_report_faults': ('a kept animatic or clean render has its body-check record beside it, found at hand-over, not at the send', 'kittest kept_report_travels'),
    'freeze.py': ('the count of old-film loads and the bookmarks of finished films', 'kittest finished_films_keep_their_bookmark'),
    'freeze_faults': ('old-film loads never rise and every finished film keeps its bookmark', 'kittest finished_films_keep_their_bookmark'),
    'floor_faults': ('two unused add-ons stay blocked in this project and no chat starts on over 90k tokens of reading (R16 C1)', 'kittest startup_floor'),
    # pack tools (guides/job-packs.md)
    'catalogue.py': ('the kit list is current', 'live kits'),
    'codemap.py': ('every film file opens with a MAP', 'named: used by hand'),
    'compare.py': ('two renders compared side by side', 'named: used by hand'),
    'critique.py': ('fresh-eye critique packs', 'named: the critique gate (rule 89) in preflight'),
    'finish.py': ('Hook Text and sign-off on every animatic and final', 'named: rule 75 checks in preflight'),
    'handover.py': ('nothing Sam says is dropped between chats', 'live saver'),
    'kittests.py': ('every kit check passes against the fault that taught it', 'live kittests'),
    'toolhealth.py': ('every essential tool is tested at each film\'s start and end for what it still reaches (computed from the project as it is now) and how it did on the last week\'s real records; one plain line per tool for Sam: working / partly / broken / not built (R14, Sam 26 Nov)', 'kittest tool_health_report'),
    'kitfilm.py': ('the kit tests run at a film\'s first chat and its final, never at every machine start or handover; a big kit change is suggested to Sam (rule 90, Sam 25 Nov)', 'named: the per-film kit check; its old gate test went with handover end (Sam, 7 Dec)'),
    'costbook.py': ('the process breakdown\'s numbers are rebuilt from the cost records, never typed by hand (Sam\'s Y, 2 Dec)', 'kittest process_numbers_rebuilt'),
    'kitmarks.py': ('every kit-test red carries a one-word mark the next chat sees (real, out of date, or known with an owner and a 7-day limit); an unmarked or overdue red stops the handover (Sam\'s Y, 2 Dec)', 'kittest kit_reds_marked'),
    'kitstamps.py': ('only the kit tests whose files changed run again, and no animatic or final on files a kit test has not passed on (Sam\'s pick 1, 25 Nov)', 'kittest kit_tests_rerun_only_what_changed'),
    'ledger.py': ('every film\'s cost is recorded', 'kittest cost_rows_reach_the_main_line'),
    'page.py': ('a note finds its code in one step', 'live finder'),
    'plan.py': ('the plan stage', 'named: used by hand'),
    'posegallery.py': ('pose sheets', 'named: used by hand'),
    'preflight.py': ('no animatic or final with an open fault (rule 59)', 'named: film_engine refuses a render without its pass'),
    'rough.py': ('the rough sheet', 'named: used by hand'),
    'waivers.py': ('no warning waves through in a bunch: each one left on a film has its own written answer, and a check that could not see the film is cured, never answered (rule 59, lesson named-lines)', 'kittest named_lines_each_answered'),
    'override.py prompt': ('Sam\'s typed word "Override" skips the checks between him and that one ask, each skip logged and named (rule N27)', 'kittest override_word'),
    'audiokit.py': ('the shared voice clean-up: takes.py loads no finished film for it (freeze count back to 20)', 'kittest takes_loads_no_film'),
    'kitinputs.py': ('every check gets its inputs from the kits and the drawing, so no new film starts blind; the film\'s own inputs always win (lesson named-lines, change 3)', 'kittest named_lines_shared_inputs_milburn'),
    'takes.py': ('the voice check hears the cleaned take the film plays, and says so when it reads a raw file the film does not play (lesson named-lines, change 3)', 'kittest takes_cleaned_and_registered'),
    'staging.py': ('no shot reaches Sam as a clip or animatic before he has seen its framing (rule 11, lesson staging-stills)', 'kittest staging_stills_milburn_replay'),
    'satire_template.py': ('a new satire film starts from the house template', 'named: used by hand'),
    # cost-spike fix (Sam's Y, 27 Nov)
    'seeing.py': ('the four extra ways of watching a moving span are advice only and see a vanish', 'kittest seeing_views_see_a_vanish'),
    'facepick.py': ("a real person's head is picked from their photos and drawn on the house head, naming the hair piece that fits or NEW", 'kittest facepick_beard_from_any_front'),
    'parts.py': ('a big shared file kept in parts is still one module: setters from outside reach every part, and the finder, lookup and stamps see all of it', 'kittest parts_one_namespace'),
    'touch.py': ('"what uses this, which checks rerun" is answered exactly in one step', 'kittest touch_index'),
    'touch.py hook': ('after an edit to code the chat is told the one line of kit tests to rerun', 'kittest touch_index'),
    'notesteps.py': ('a note past 12 steps is asked what is stuck; past 20 it stops and is reported', 'kittest notes_step_counter'),
    'chainguard.py': ('every chat in the chain runs on the model its handover names; create_session always passes one', 'kittest chain_model_lock'),
}


# ------------------------------------------------------------------------------------------------ what exists
def systems():
    """Every system that exists now, found by reading (so a new one is seen without anyone listing it)."""
    found = set()
    try:
        hooks = json.load(open(os.path.join(ROOT, '.claude', 'settings.json')))['hooks']
    except (OSError, ValueError, KeyError):
        hooks = {}
    for groups in hooks.values():
        for g in groups:
            for h in g.get('hooks', []):
                m = re.search(r'([\w.-]+\.(?:py|sh))"?\s*(\w+)?', h.get('command', ''))
                if m:
                    found.add(m.group(1) + (' ' + m.group(2) if m.group(2) else ''))
    try:
        found |= set(re.findall(r'^def (\w+_faults)\(', open(os.path.join(ROOT, 'source', 'handover.py')).read(), re.M))
    except OSError:
        pass
    try:
        packs = open(os.path.join(ROOT, 'guides', 'job-packs.md'), encoding='utf-8').read()
        found |= {m for m in re.findall(r'(?:source/|`)([a-z_]+\.py)', packs)
                  if os.path.exists(os.path.join(ROOT, 'source', m))}
    except OSError:
        pass
    return found


def unlisted():
    """Systems with no promise, and promises whose proof names a kittest that does not exist."""
    out = sorted(s for s in systems() if s not in PROMISES)
    try:
        tests = set(re.findall(r'^@test\ndef (\w+)', ''.join(open(f, encoding='utf-8').read() for f in __import__('kitstamps').kit_files()), re.M))
    except OSError:
        tests = set()
    if tests:
        out += [f'{s} (its proof names kittest {p.split()[1]}, which does not exist)' for s, (_, p) in PROMISES.items()
                if p.startswith('kittest ') and p.split()[1] not in tests]
    return out


# ------------------------------------------------------------------------------------------------ live checks
def wiring_faults(path=None):
    """check audit C5 (Sam's Y, 26 Nov): one check that every switched-on step is wired, points at a real file, and
    has been seen running (was two: hook_faults and ran_faults)."""
    return hook_faults() + ran_faults(path)


def hook_faults():
    """Every hook command in settings.json points at a file that exists; the watcher itself is wired in."""
    out = []
    try:
        hooks = json.load(open(os.path.join(ROOT, '.claude', 'settings.json')))['hooks']
    except (OSError, ValueError, KeyError) as e:
        return [f'hooks|.claude/settings.json cannot be read ({e}): no automatic system runs']
    cmds = [h.get('command', '') for gs in hooks.values() for g in gs for h in g.get('hooks', [])]
    for c in cmds:
        m = re.search(r'"?\$CLAUDE_PROJECT_DIR"?/([\w./-]+)', c)
        if m and not os.path.exists(os.path.join(ROOT, m.group(1))):
            out.append(f'hooks|a hook points at a missing file: {m.group(1)}')
    if not any('watcher.py' in c for c in cmds):
        out.append('hooks|the watcher is not wired into the Stop hook')
    # status chat (Sam, 21 Nov): modelguard.py was built and promised on 17 Nov but never wired into settings.json, so
    # it never ran for four days and nothing said so. Every promised hook file must be in a hook command.
    for f in sorted(glob.glob(os.path.join(ROOT, '.claude', 'hooks', '*.py'))):
        name = os.path.basename(f)
        if name in PROMISES and not any(name in c for c in cmds):
            out.append(f'hooks|{name} has a promise but is not wired into .claude/settings.json: it never runs')
    return out


# Sam, 21 Nov: "Why are tools built then not enabled? Keeps happening. Please ensure that doesn't happen again."
# Why it kept happening: systems() found tools only from the wiring, so a tool never wired was invisible; each tool's
# kittest called it directly (it works when called, never that anything calls it); and a job was ticked when its file
# and test existed. So the watcher now also finds tools from the FILES (every hook file, every source tool an adopted
# proposal names), flags any that nothing switches on (unwired), and flags a switched-on step never seen running
# (ran_faults, from the marks source/hookran.py leaves).
OFF = {                    # a tool deliberately not switched on, and why (a chat names it here, Sam sees it in notes)
    'bench_move.py': 'the test-space tool for learning solid-body moves (Sam, chat 32): run by hand by each bench chat '
                     '(named in the film handover and notes/bench/learn-step.md); joins a job pack when the skill passes',
}
SWITCHES = ('.claude/settings.json', '.claude/hooks/setup.sh', 'source/handover.py', 'guides/job-packs.md', 'CLAUDE.md',
            'guides/film-quality-rules.md')   # 29 Nov: most of CLAUDE.md moved there word for word


def _read(rel, text=None):
    if text is not None:
        return text
    try:
        return open(os.path.join(ROOT, rel), encoding='utf-8', errors='replace').read()
    except OSError:
        return ''


def built_tools():
    """Every tool that exists, found from the files: each file in .claude/hooks, and each source or hook tool an
    adopted proposal names. -> {file name: where it was found}"""
    out = {}
    for f in glob.glob(os.path.join(ROOT, '.claude', 'hooks', '*.py')) + glob.glob(os.path.join(ROOT, '.claude', 'hooks', '*.sh')):
        out[os.path.basename(f)] = 'a hook file'
    for f in glob.glob(os.path.join(ROOT, 'notes', 'proposals', '*.md')):
        txt = _read(os.path.relpath(f, ROOT))
        if not re.search(r'^Status: adopted', txt, re.M):
            continue
        import freeze                              # a film's own files are not tools
        for m in set(re.findall(r'(?:source/|\.claude/hooks/)([a-z_]+\.(?:py|sh))', txt)):
            if freeze.FILM.match(m[:-3]):
                continue
            if os.path.exists(os.path.join(ROOT, 'source', m)) or os.path.exists(os.path.join(ROOT, '.claude', 'hooks', m)):
                out.setdefault(m, 'named by adopted proposal ' + os.path.basename(f)[:-3])
    return out


def unwired(settings_text=None):
    """Tools that exist but nothing switches on: not in a hook command, the start-up script, the handover check, the
    job packs or CLAUDE.md, and (for a source tool) not imported or run by any other source file. settings_text: test
    a different settings.json (the kittest replays 17 Nov's)."""
    hooks_txt = _read('.claude/settings.json', settings_text)
    others = ''.join(_read(r) for r in SWITCHES[1:])
    out = []
    for name, why in sorted(built_tools().items()):
        if name in OFF:
            continue
        stem = name.rsplit('.', 1)[0]
        on = name in hooks_txt or (why != 'a hook file' and name in others)
        if not on and why != 'a hook file':
            for f in glob.glob(os.path.join(ROOT, 'source', '*.py')):
                b = os.path.basename(f)
                if b in (name, 'kittests.py', 'watcher.py'):
                    continue
                t = _read(os.path.relpath(f, ROOT))
                if re.search(rf'^\s*(?:import|from)\s+{stem}\b|\bimport .*\b{stem}\b|{re.escape(name)}', t, re.M):
                    on = True
                    break
        if not on:
            out.append(f'unwired|{name} is built ({why}) but nothing switches it on: wire it (a hook in '
                       f'.claude/settings.json, handover end, or a job pack) or name why in watcher.py OFF')
    return out


def ran_faults(path=None):
    """A step switched on in .claude/settings.json that has never been seen running on this machine, though its event
    has happened in this chat (Sam's prompt for UserPromptSubmit, the chat's start for SessionStart, a tool it
    watches for PreToolUse/PostToolUse; Stop steps from the second reply on)."""
    import hookran
    try:
        hooks = json.load(open(os.path.join(ROOT, '.claude', 'settings.json')))['hooks']
    except (OSError, ValueError, KeyError):
        return []
    tools, prompts, started = set(), 0, None
    if path and os.path.exists(path):
        for line in open(path, encoding='utf-8', errors='replace'):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if started is None and d.get('timestamp'):
                try:
                    started = datetime.fromisoformat(d['timestamp'].replace('Z', '+00:00')).timestamp()
                except ValueError:
                    pass
            if d.get('type') == 'user' and isinstance(d.get('message', {}).get('content'), str):
                prompts += 1
            for c in (d.get('message', {}).get('content') or []) if isinstance(d.get('message', {}).get('content'), list) else []:
                if isinstance(c, dict) and c.get('type') == 'tool_use':
                    tools.add(c.get('name'))
    out = []
    begun = hookran.since()
    late = begun is None or started is None or begun > started + 300   # marks began mid-chat: judge only steps that keep firing
    for event, groups in hooks.items():
        if late and event in ('SessionStart', 'UserPromptSubmit', 'Stop'):
            continue
        for g in groups:
            matcher = g.get('matcher', '') or ''
            for h in g.get('hooks', []):
                m = re.search(r'([\w.-]+\.(?:py|sh))"?\s*(\w+)?', h.get('command', ''))
                if not m:
                    continue
                name = m.group(1) + (' ' + m.group(2) if m.group(2) and not m.group(2).startswith('test') else '')
                if event == 'SessionStart':
                    due = os.environ.get('CLAUDE_CODE_REMOTE') == 'true'
                elif event == 'UserPromptSubmit':
                    due = prompts >= 1
                elif event == 'Stop':
                    due = prompts >= 2
                else:
                    due = bool(tools) if matcher in ('', '*') else any(re.fullmatch(matcher, t or '') for t in tools)
                if due and hookran.last(name) is None:
                    out.append(f'notrun|{name} is switched on ({event}) but has never been seen running here: '
                               f'check its hook line and that it leaves its mark (source/hookran.py)')
    return out


def check(path, film=None):
    faults = []
    # check audit (Sam's Y, 26 Nov): the saver, model-guard, finder and kit-test re-checks are gone (C1-C4: the live
    # step itself is the check: handover.py log, modelguard.py, finderwarn.py, kitfilm.py); the wiring checks are one (C5).
    # R21 (Sam's Y, 10 Dec): only the core stays: every helper wired and running, no built tool left off. Dropped: the
    # kit-list check, the rule paperwork (ruleproofs.py at handover end) and the "no promise" complaints.
    for fn in (lambda: wiring_faults(path), unwired):
        try:
            faults += fn()
        except Exception as e:                      # a check that breaks is itself a fault, never hidden
            faults.append(f'watcher|a check crashed: {type(e).__name__}: {e}')
    return faults


def fault_id(f):
    """R21: a fault is owned by its whole text, not its kind: 'kind:hash' (8 hex of the text after the |)."""
    import hashlib
    kind, _, what = f.partition('|')
    return kind + ':' + hashlib.sha1(what.strip().encode()).hexdigest()[:8]


# ------------------------------------------------------------------------------------------------ the standing list
def _put_broken(new=(), named=None):
    """Add faults to / name one on notes/logs/broken.md on the main line (in the background). Each line carries the
    fault's whole id (fault_id), so ownership is per fault (R21)."""
    import mainline
    day = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')

    def fn(old):
        lines = [ln for ln in (old or '# Broken (watcher.py): each stays until fixed or named\n\n').splitlines(True)]
        have = owned(''.join(lines))
        if named:
            lines = [ln for ln in lines if not (ln.startswith('- ') and ln.split(' | ')[1:2] == [named[0]])]
            lines.append(f'  - named {day} | {named[0]} | {named[1]}\n')
        for f in new:
            fid = fault_id(f)
            if fid not in have:
                lines.append(f'- {day} | {fid} | {f.split("|", 1)[1]}\n')
        return ''.join(lines)
    return mainline.to_main({BROKEN: fn}, 'watcher: broken list', root=ROOT)


def _main_text(rel):
    """A file as it stands on the main line (fetched by setup.sh at chat start; falls back to this copy)."""
    import mainline
    r = subprocess.run(['git', '-C', ROOT, 'show', f'origin/{mainline.MAIN}:{rel}'], capture_output=True, text=True)
    if r.returncode == 0:
        return r.stdout
    p = os.path.join(ROOT, rel)
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def standing():
    """The open faults on the standing list (main line)."""
    return [ln[2:].strip() for ln in _main_text(BROKEN).splitlines() if ln.startswith('- ')]


def owned(text=None, now=None):
    """R21: the fault ids (fault_id: kind:hash) whose line on the list, added or named, is under OWN_DAYS old. A
    whole id only: an old line of the same kind never silences a new fault, and after 7 days a fault still broken is
    said again. Old lines that name only a kind (before 10 Dec) own nothing."""
    now = now or datetime.now(timezone.utc)
    ids = set()
    for ln in (_main_text(BROKEN) if text is None else text).splitlines():
        parts = [x.strip() for x in ln.split(' | ')]
        if len(parts) < 3 or ':' not in parts[1]:
            continue
        m = re.search(r'(\d{4}-\d\d-\d\d)(?: (\d\d:\d\d))?', parts[0])
        if not m:
            continue
        when = datetime.fromisoformat(m.group(1) + 'T' + (m.group(2) or '00:00')).replace(tzinfo=timezone.utc)
        if (now - when).total_seconds() < OWN_DAYS * 86400:
            ids.add(parts[1])
    return ids


def stop(stdin=None):
    """Stop hook (R21): silent unless a core check is broken. A fault neither said in this chat nor owned (its whole
    id on the list under 7 days) blocks once, asking for ONE plain line for Sam. No daily line."""
    try:
        inp = json.load(stdin or sys.stdin)
    except ValueError:
        return
    path = inp.get('transcript_path')
    if not path or inp.get('stop_hook_active'):
        return
    os.makedirs(STATE, exist_ok=True)
    sp = os.path.join(STATE, os.path.basename(path) + '.json')
    st = {'said': []}
    try:
        st.update(json.load(open(sp)))
    except (OSError, ValueError):
        pass
    faults = check(path)
    have = owned() if faults else set()
    new = [f for f in faults if f not in st['said'] and fault_id(f) not in have]
    if not new:
        return
    st['said'] += new
    json.dump(st, open(sp, 'w'))
    subprocess.Popen([sys.executable, os.path.abspath(__file__), '_put', json.dumps(new)],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    say = ('WATCHER: ' + ' | '.join(f.split('|', 1)[1] for f in new) + '. Put ONE plain line at the top of your reply '
           'to Sam: "Broken: <what, in plain words>; fixing it first", then fix it, or name it with: python3 '
           'source/watcher.py name ID "why" (ID: ' + ', '.join(fault_id(f) for f in new) + '; owned for 7 days).')
    if __import__('override').skip('watcher stop: ' + say, path, sys.stderr):
        return
    print(json.dumps({'decision': 'block', 'reason': say}))


def start_lines():
    """For handover.py start: the standing list, any unwired tool, the open kit-test marks (R21: no UNLISTED lines,
    no rules line; ruleproofs.py speaks for itself at handover end)."""
    out = [f'BROKEN (watcher, fix or name first): {b}' for b in standing()]
    out += [f'UNWIRED (watcher): {f.split("|", 1)[1]}' for f in unwired()]
    try:                                            # tool job (Sam's Y, 2 Dec): the open kit-test marks
        import kitmarks
        ln = kitmarks.start_line()
        if ln:
            out.append(ln)
    except Exception as e:
        out.append(f'BROKEN (watcher): the kit-test marks could not be read ({e})')
    return out


def main(argv):
    cmd = argv[0] if argv else ''
    if cmd == 'stop':
        __import__('hookran').ran('watcher.py stop')
        try:
            stop()
        except Exception:
            pass                                   # never break a chat; wiring_faults sees a missing wire
        return 0
    if cmd == '_put':
        _put_broken(json.loads(argv[1]))
        return 0
    if cmd == 'name' and len(argv) >= 3:
        print(_put_broken(named=(argv[1], argv[2])) or 'could not reach the main line')
        return 0
    if cmd == 'unlisted':
        u = unlisted()
        print('\n'.join(u) or 'every system has a promise')
        return 1 if u else 0
    if cmd == 'kittests-bg':
        os.makedirs(LOGS, exist_ok=True)
        with open(KITLOG, 'w') as f:
            subprocess.run(['nice', '-n', '19', sys.executable, os.path.join(ROOT, 'source', 'kittests.py'), '--stale', '--jobs', '4'],
                           stdout=f, stderr=subprocess.STDOUT, cwd=ROOT, timeout=1800)
        return 0
    if cmd == 'check':
        recs = glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl'))
        path = argv[1] if len(argv) > 1 else max(recs, key=os.path.getmtime)
        f = check(path)
        print('\n'.join(f) or 'watcher: all held')
        return 1 if f else 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
