#!/usr/bin/env python3
"""plainwords: every message to Sam is read for plain words before it reaches him (Sam, 26 Nov: CLAUDE.md "Checked on
every message"; R8 chat 2). A Stop hook (a script the chat app runs each time a chat finishes a reply; it can send
the reply back once with a reason) reads the reply and sends it back ONCE to be rewritten when it holds a file name,
a label or code ("R8", "A1", "Q2"), or a project word without an everyday explanation in the same sentence. It never
loops: on the second try (stop_hook_active) it lets the reply through and logs it (LET_LOG). When Sam types "I don't
understand" / "explain" (and the like), the message he replied to is saved as a new example in notes/learn/plain-words/
and the project words it used go on the checker's list (WORDS), so the same words are caught next time.

MAP
  WORDS .............. notes/learn/plain-words/words.json: project words that need an everyday explanation where
                       they appear ({"words": [...], "learned": [{"word", "from", "t"}]})
  faults(text) ....... [(kind, what, sentence)]: kinds 'file' (file names, paths), 'code' (snake_case, CamelCase,
                       `backticks`), 'label' (R8, A1, Q2, N8 ...), 'word' (a listed project word, unexplained)
  explained(sent, w) . the sentence explains the word: brackets, a dash, "which/that/meaning/means/is a/: " after it
  skip_line(line) .... lines that may hold code names: "For Claude:" (the handover's line for them), quoted blocks
  hook() ............. Stop hook: block once with the faults; on stop_hook_active let through and log; Override skips
  gate() ............. PreToolUse hook (Sam's answer 3, 5 Dec: "make the plain-words check thorough"): the caption
                       on a file sent to Sam, a push notification, and a question box's questions and choices are
                       read like a reply; a fault refuses the tool call (exit 2) BEFORE Sam sees anything, so he
                       never gets two; Override skips. texts_of(tool, input) picks the words Sam will read.
  learn() ............ UserPromptSubmit hook: Sam's "I don't understand"/"explain" saves the last reply as bad-N and
                       adds its flagged and quoted/bold terms to WORDS
  score() ............ the saved examples: bad-* must fail, good-* must pass (kittest plain_words_every_message)

    python3 source/plainwords.py check FILE|-     print the faults in a message (exit 1 if any)
    python3 source/plainwords.py score            run the saved examples
    python3 source/plainwords.py hook | gate | learn     (hooks; read the hook's JSON on stdin)
"""
import glob
import json
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EX = os.path.join(ROOT, 'notes', 'learn', 'plain-words')
WORDS = os.path.join(EX, 'words.json')
LET_LOG = os.path.join(ROOT, 'notes', 'logs', 'plainwords.log')
STATE = os.path.join(ROOT, 'notes', 'logs', 'plainwords-blocks.jsonl')

FILE_RE = re.compile(r'(?<![\w@])(?:source|notes|guides|animations|story|story|assets|\.claude|~)/[\w./-]*'
                     r'|(?<![\w@])[\w.-]+/[\w.-]+/[\w./-]+'
                     r'|\b[\w-]+\.(?:py|md|json|jsonl|tsv|csv|sh|log|txt|html|yaml|yml)\b')
CODE_RE = re.compile(r'`[^`\n]+`|\b[a-z]+(?:_[a-z0-9]+)+\b|\b[a-z]+[A-Z][a-zA-Z]+\b|\b[A-Z][a-z]+[A-Z][a-zA-Z]*\b')
LABEL_RE = re.compile(r'\b[A-Z]{1,2}\d{1,3}[a-z]?\b')
URL_RE = re.compile(r'https?://\S+')
# labels Sam uses himself, or that are everyday: TikTok, YouTube, iPhone, MP4, 3D ...
LABEL_OK = {'MP4', 'MP3', 'GIF', 'PNG', 'JPG', 'UK', 'US', 'TV', 'PM', 'AM', 'OK', '3D', '2D', 'MB', 'GB', 'KB', 'A4'}
CODE_OK = {'TikTok', 'YouTube', 'iPhone', 'iPad', 'GitHub', 'CranbriJoos', 'iOS', 'macOS', 'ChatGPT', 'OpenAI',
           'PowerPoint', 'WhatsApp', 'LinkedIn', 'McDonald', 'McDonalds', 'MacBook'}
EXPLAIN_RE = re.compile(r'\s*(?:\(|[-–—:]\s|,?\s*(?:which|that|meaning|means|is a|is an|are|is the|, a|, an|, the|i\.e\.))',
                        re.I)
CONFUSED_RE = re.compile(r"\b(?:i\s+don'?t\s+(?:really\s+)?understand|i\s+do\s+not\s+understand|don'?t\s+follow|"
                         r"i'?m\s+lost|what\s+do(?:es)?\s+(?:you|that|this|it)\s+mean|what\s+does\s+.{1,40}\s+mean|"
                         r"in\s+(?:simple|plain)\s+(?:language|words|english)|plain\s+(?:words|english|language)|simpler|"
                         r"explain\s+(?:it|them|this|that)?\s*(?:very\s+)?clearly|because\s+you\s+don'?t\s+have)\b", re.I)
# tool-health-fix 4 (Sam, 7 Dec): "Explain why this is fine", "Explain current activity", "Explain 1 in detail" ask for
# MORE (reasons, detail), not for plainer words; they were saved as plain-words failures the checker could never catch
# (13 of 16 saved examples). A request for more is logged as such, never taught as a word.
MORE_RE = re.compile(r"\bexplain\b|\bin\s+more\s+detail\b|\btell\s+me\s+more\b", re.I)
# The everyday wording for the words that slipped most (let through 48 times: "main line").
SAY_INSTEAD = {'main line': 'the main copy of the project on GitHub', 'hook': 'an automatic step the app runs',
               'handover': 'the notes passed to the next chat', 'kit': 'the parts already built',
               'kit test': 'a test of the drawing tools', 'chain': 'the run of chats, each opening the next',
               'finder': 'the code search', 'watcher': 'the tool that checks the other tools ran',
               'pre-flight': 'the checks before a full render', 'drawing tools': 'the parts already built',
               'body check': 'the check on bodies in the finished film', 'guard': 'the automatic stop'}


def words():
    try:
        d = json.load(open(WORDS, encoding='utf-8'))
    except (OSError, ValueError):
        d = {'words': [], 'learned': []}
    return d


def _sentences(text):
    """Sentences, one per line piece; markdown marks dropped, so '**kit tests**' reads as 'kit tests'."""
    out = []
    for line in text.splitlines():
        if skip_line(line):
            continue
        line = re.sub(r'[*_]{2}', '', line)
        line = re.sub(r'^\s*(?:[-*•]|\d+[.)])\s+', '', line)   # a list bullet is not a gloss dash
        line = URL_RE.sub('', line)
        out += [s.strip() for s in re.split(r'(?<=[.!?])\s+', line) if s.strip()]
    return out


def skip_line(line):
    s = line.strip().lower()
    return s.startswith(('for claude', '>', 'checks:'))


# Sam, 2 Dec: the check blocked everyday words ("eyes") and well-explained sentences (108 blocks, each one a second
# message Sam saw). EVERYDAY words are never listed or learned; a sentence that carries a gloss anywhere (a bracket,
# a dash, a colon, "meaning", "means", "that is", "i.e.", "so ...") counts as explaining its project words.
EVERYDAY = {'eyes', 'eye', 'mouth', 'mouths', 'hands', 'hand', 'face', 'faces', 'head', 'voice', 'voices', 'hair',
            'room', 'light', 'shot', 'shots', 'film', 'films', 'line', 'lines', 'note', 'notes', 'text', 'frame',
            'frames', 'picture', 'pictures', 'chat', 'chats', 'week', 'cost', 'time'}
GLOSS_RE = re.compile(r'\(|[-–—:]\s|\b(?:meaning|means|that\s+is|i\.e\.|in\s+other\s+words|which\s+(?:is|are|means)|'
                      r'the\s+\w+(?:\s+\w+){0,4}\s+(?:that|which)\b)', re.I)


def explained(sent, w):
    """True when the sentence explains the word: right after it, or with a gloss anywhere in the sentence."""
    m = re.search(r'\b' + re.escape(w) + r's?\b', sent, re.I)
    if not m:
        return True
    if w.lower() in EVERYDAY:
        return True
    return bool(EXPLAIN_RE.match(sent[m.end():])) or bool(GLOSS_RE.search(sent))


def faults(text, wordlist=None):
    wl = words()['words'] if wordlist is None else wordlist
    out, seen = [], set()

    def add(kind, what, sent):
        if (kind, what.lower()) not in seen:
            seen.add((kind, what.lower()))
            out.append((kind, what, sent))
    for sent in _sentences(text):
        for m in FILE_RE.finditer(sent):
            add('file', m.group(0), sent)
        for m in CODE_RE.finditer(sent):
            if m.group(0) not in CODE_OK and not FILE_RE.search(m.group(0)):
                add('code', m.group(0), sent)
        for m in LABEL_RE.finditer(sent):
            if m.group(0) not in LABEL_OK:
                add('label', m.group(0), sent)
        for w in wl:
            if re.search(r'\b' + re.escape(w) + r's?\b', sent, re.I) and not explained(sent, w):
                add('word', w, sent)
        m = CHAT_LONG_RE.search(re.sub(r'"[^"]*"|\u201c[^\u201d]*\u201d', '', sent))   # Sam's own words quoted are not a claim
        if m and not OWN_TOOL_RE.search(sent):
            add('chatlong', m.group(0), sent)
        if hook_suggested(sent):
            add('hooksuggest', 'a suggested opening caption', sent)
        for old_name, title in old_titles():
            if re.search(r'(?<![\w-])' + re.escape(old_name).replace(r'\ ', r'[\s-]+') + r'(?![\w-])', sent, re.I):
                add('oldtitle', f'{old_name} (call it {title})', sent)
    return out


def old_titles():
    """[(old name, title)] from source/data/titles.json: a film called by its old name in a message to Sam is
    stopped (Sam, 3 Dec, the third time: "that film is named 'Open Wounds'")."""
    try:
        d = json.load(open(os.path.join(ROOT, 'source', 'data', 'titles.json'), encoding='utf-8'))
    except (OSError, ValueError):
        return []
    return [(o, v['title']) for k, v in d.items() if isinstance(v, dict) for o in v.get('old', [])]


# Sam, 27 Nov (The Patriot 5, plan chat): "You never need to suggest hook texts to me. Leave that blank until I provide
# it." (Sam's Y to the rule, 27 Nov.) A sentence about the Hook Text / opening caption that offers a wording in quotes
# is stopped; asking Sam for his, or quoting the rule ("never suggest one"), passes.
HOOK_RE = re.compile(r"\b(hook\s*text|hook|(opening|white)\s+caption|caption\s+box|caption)\b", re.I)
SUGGEST_RE = re.compile(r"\b(my\s+pick|i\s+suggest|suggest(ed|ion)?|how\s+about|what\s+about|could\s+(be|say|read)|"
                        r"e\.g\.|for\s+example|such\s+as|type\s+your\s+own|or\s+your\s+own|idea)\b", re.I)
NO_SUGGEST_RE = re.compile(r"\b(never|not|n't|won'?t|don'?t|no\s+longer)\s+(to\s+)?suggest", re.I)
QUOTED_RE = re.compile(r'"[^"]{3,}"|\u201c[^\u201d]{3,}\u201d')


def hook_suggested(sent):
    """True when the sentence offers Sam a wording for the Hook Text (opening caption)."""
    bare = QUOTED_RE.sub('', sent)
    return bool(HOOK_RE.search(bare) and SUGGEST_RE.search(bare) and QUOTED_RE.search(sent)
                and not NO_SUGGEST_RE.search(bare))


# Sam, 26 Nov (Open Wounds chat 39, after "Long chats and heavy reading look like a big cause"): "If you tell me my
# chats are long one more time, Claude, I will slap you. ... You built a chat handover tool to save usage. You
# confirmed today that it is working as intended. Stop telling me chats are long unless you are admitting that your
# own tool is broken." A reply that puts cost on long chats or a growing history is stopped, unless the same sentence
# owns it as the handover tool's failure.
CHAT_LONG_RE = re.compile(r"\b(long|longer|lengthy)\s+(chats?|histor(y|ies)|conversations?)\b|"
                          r"\b(chats?|histor(y|ies)|conversations?)\s+(is|are|was|were|ran|runs?|gets?|got|grows?|grew|"
                          r"getting|growing)\s+(too\s+|so\s+|very\s+|quite\s+)?long\b|"
                          r"\bhistory\s+(is\s+|has\s+)?(long|grown|growing)\b|"
                          # Sam, 8 Dec: any wording of chat size as a cost or a fix (shorter/smaller/big chats, chat size,
                          # chats ending at 300k, past the 200k limit, restarts costing)
                          r"\b(shorter|smaller|big|bigger|large|larger|heavy|heavier)\s+(chats?|histor(y|ies)|conversations?)\b|"
                          r"\b(chat|conversation|history)\s+(size|length)\b|"
                          r"\bchats?\b.{0,40}\b\d{2,3}\s?k\b|"
                          r"\b\d{2,3}\s?k\b.{0,25}\blimit\b|"
                          r"\b(starting|restarting)\s+(each\s+|every\s+)?(new\s+)?chats?\b.{0,30}\bcosts?\b|"
                          r"\bnew\s+chats?\b.{0,40}\bre-?(reads?|learns?|learning)\b", re.I)
OWN_TOOL_RE = re.compile(r"\b(my|our|the)\s+(own\s+)?(handover|hand-over|chat[- ]handover)\s+tool\b.{0,60}"
                         r"\b(broken|failed|failing|not working|didn't work)\b", re.I)


def say(fs, limit=12):
    kinds = {'file': 'a file or folder name', 'code': 'a code name', 'label': 'a label or code',
             'word': 'a project word with no everyday explanation in the same sentence',
             'chatlong': 'chat length given as a cause (Sam, 26 Nov: never, unless admitting the handover tool is broken)',
             'hooksuggest': 'a Hook Text offered to Sam (Sam, 27 Nov: never suggest one; leave it blank until he gives it)',
             'oldtitle': "a film called by an old name (Sam, 3 Dec: call every film by its title; source/data/titles.json)"}
    return '\n'.join(f'- "{w}" ({kinds[k]}' + (f'; say instead: "{SAY_INSTEAD[w.lower()]}"' if k == 'word' and
                      w.lower() in SAY_INSTEAD else '') + f'): "{s[:140]}"' for k, w, s in fs[:limit])


def block_reason(fs):
    return ('Plain-words check (Sam, 26 Nov: every message to him in everyday words, written for someone who has never '
            'seen the project). This reply holds:\n' + say(fs) +
            '\nRewrite only those sentences in everyday words: say what each thing is and what it does for the film, '
            'or leave it out. Code names may stay only on a "For Claude:" line. Send only the rewritten message, once '
            '(Sam must not get it twice).')


def _log(rec):
    os.makedirs(os.path.dirname(LET_LOG), exist_ok=True)
    rec = dict(rec, t=time.strftime('%Y-%m-%d %H:%M'))
    with open(LET_LOG, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')


def _last_reply(path):
    """The chat's last reply text (all text blocks of the last assistant turn, after Sam's last real message)."""
    if not path or not os.path.exists(path):
        return ''
    texts = []
    for line in open(path, encoding='utf-8', errors='replace'):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        msg = e.get('message') or {}
        if e.get('type') == 'user' and isinstance(msg.get('content'), str) and \
                not msg['content'].lstrip().startswith(('<', '[')):      # a notice or another chat's message is not Sam
            texts = []
        elif e.get('type') == 'assistant':
            for c in msg.get('content') or []:
                if isinstance(c, dict) and c.get('type') == 'text':
                    texts.append(c['text'])
    # tool-health-fix 4 (7 Dec): was texts[-1], the LAST text block only ("Saved: the records ... are on GitHub."),
    # so 4 of 5 messages Sam did not follow were saved as their closing line and taught nothing. The whole reply now.
    return '\n\n'.join(texts) if texts else ''


def blocked_lately(chat, minutes=20, log=None):
    """This checker itself sent a reply of this chat back in the last `minutes` (so this is its second try)."""
    try:
        lines = open(log or LET_LOG, encoding='utf-8').read().splitlines()[-200:]
    except OSError:
        return False
    since = time.strftime('%Y-%m-%d %H:%M', time.localtime(time.time() - minutes * 60))
    for ln in reversed(lines):
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if r.get('chat') == chat and r.get('t', '') >= since:
            return r.get('event') == 'block'
    return False


def sam_terms(text):
    """The words Sam himself asked about (tool-health-fix 4): a quoted phrase ('a film isn't set up for them'), what
    he does not understand "about X", what "doing X" or "X" means, "explain the X"."""
    out = []
    for m in re.finditer(r"(?:(?<=\s)|^)['\"‘“]([^\"”\n]{3,50}?)['\"’”](?=\s|[.,;:?!)]|$)", text, re.M):
        out.append(m.group(1))
    for pat in (r"(?:understand|follow)\s+(?:anything\s+)?about\s+([\w -]{3,40}?)(?:\s+or\b|[.,;?!]|$)",
                r"what\s+do(?:es)?\s+you\s+mean\s+(?!by\b)((?:doing\s+)?[\w -]{3,40}?)(?:\?|[.,;!]|\s+because\b|$)",
                r"what\s+do(?:es)?\s+you\s+mean\s+by\s+([\w -]{3,40}?)(?:\?|[.,;!]|$)",
                r"what\s+does\s+([\w -]{3,40}?)\s+mean", r"what\s+(?:is|are)\s+(?:a|an|the)\s+([\w -]{3,30}?)(?:\?|$)",
                r"explain\s+(?:a\s+bit\s+more\s+about\s+)?the\s+([\w -]{3,30}?)\s+(?:that|you|which)\b"):
        out += [m.group(1) for m in re.finditer(pat, text, re.I | re.M)]
    clean = []
    for t in out:
        t = re.sub(r'^(?:(?:doing|the|a|an|it|this|that)\s+)+', '', t.strip().lower()).strip(' .')
        if t and t not in clean and t not in EVERYDAY and len(t.split()) <= 6:
            clean.append(t)
    return clean


def hook(stdin=None):
    try:
        data = json.loads(stdin if stdin is not None else sys.stdin.read() or '{}')
    except ValueError:
        return 0
    reply = data.get('last_assistant_message') or _last_reply(data.get('transcript_path'))
    fs = faults(reply)
    chat = os.path.basename(data.get('transcript_path') or 'unknown')[:8]
    if not fs:
        return 0
    if data.get('stop_hook_active') and blocked_lately(chat):   # its own second try: never loop; leave a trace
        _log({'chat': chat, 'event': 'let-through', 'faults': [list(f[:2]) for f in fs], 'reply': reply[:3000]})
        return 0
    # tool-health-fix 4 (7 Dec): stop_hook_active is also set when ANOTHER check (the plan gate, the handover check)
    # sent the reply back first; that waved 71 replies through unread by this one. Now it sends back once itself.
    try:
        sys.path.insert(0, os.path.join(ROOT, 'source'))
        if __import__('override').skip('plain-words check: ' + ', '.join(f[1] for f in fs), data.get('transcript_path'),
                                       sys.stderr):
            return 0
    except Exception:
        pass
    _log({'chat': chat, 'event': 'block', 'faults': [list(f[:2]) for f in fs]})
    print(json.dumps({'decision': 'block', 'reason': block_reason(fs)}))
    return 0


def texts_of(tool, ti):
    """The words Sam reads from a tool call: a sent file's caption, a push notification, a question box."""
    ti = ti or {}
    if tool == 'SendUserFile':
        return [ti.get('caption') or '']
    if tool == 'PushNotification':
        return [ti.get(k) or '' for k in ('title', 'message', 'body', 'text') if isinstance(ti.get(k), str)]
    if tool == 'AskUserQuestion':
        out = []
        for q in ti.get('questions') or []:
            out.append(q.get('question') or '')
            out += [f"{o.get('label') or ''}: {o.get('description') or ''}" for o in q.get('options') or []]
        return out
    return []


def gate(stdin=None):
    """PreToolUse hook: refuse (exit 2) a caption, notification or question box Sam could not follow."""
    try:
        data = json.loads(stdin if stdin is not None else sys.stdin.read() or '{}')
    except ValueError:
        return 0
    tool = data.get('tool_name') or ''
    fs = [f for t in texts_of(tool, data.get('tool_input')) for f in faults(t)]
    if not fs:
        return 0
    chat = os.path.basename(data.get('transcript_path') or 'unknown')[:8]
    try:
        sys.path.insert(0, os.path.join(ROOT, 'source'))
        if __import__('override').skip('plain-words check (' + tool + '): ' + ', '.join(f[1] for f in fs),
                                       data.get('transcript_path'), sys.stderr):
            return 0
    except Exception:
        pass
    _log({'chat': chat, 'event': 'gate-block', 'tool': tool, 'faults': [list(f[:2]) for f in fs]})
    what = {'SendUserFile': 'The caption on this file', 'PushNotification': 'This notification',
            'AskUserQuestion': 'This question box'}.get(tool, 'This text')
    print(f'Plain-words check (Sam, 5 Dec: captions and question boxes too). {what} holds:\n' + say(fs) +
          '\nRewrite those words in everyday language (what each thing is and does for the film), or leave them '
          'out, then make the call again. Sam has seen nothing yet.', file=sys.stderr)
    return 2


def _terms(text):
    """Terms a confusing message leaned on: its flagged project words and labels, and quoted or bold phrases."""
    out = [w for k, w, _ in faults(text) if k in ('word',)]
    for m in re.finditer(r'\*\*([^*\n]{3,40})\*\*|"([^"\n]{3,30})"|“([^”\n]{3,30})”', text):
        t = (m.group(1) or m.group(2) or m.group(3)).strip().strip('.:').lower()
        if 1 <= len(t.split()) <= 3 and not re.search(r'\d|[?!]', t):
            out.append(t)
    return out


def learn(stdin=None, sam_text=None, reply=None):
    """Sam's "I don't understand" / "explain": save the message he replied to, and add its terms to the list."""
    if sam_text is None:
        try:
            data = json.loads(stdin if stdin is not None else sys.stdin.read() or '{}')
        except ValueError:
            return 0
        sam_text = data.get('prompt') or ''
        reply = _last_reply(data.get('transcript_path'))
    if not CONFUSED_RE.search(sam_text or '') or not (reply or '').strip():
        if MORE_RE.search(sam_text or ''):      # a request for more detail or reasons: logged, never taught as words
            _log({'event': 'asked-more', 'sam': (sam_text or '')[:300]})
        return 0
    n = 1 + max([int(m.group(1)) for f in glob.glob(os.path.join(EX, 'bad-*.md'))
                 for m in [re.match(r'bad-(\d+)', os.path.basename(f))] if m] or [0])
    path = os.path.join(EX, f'bad-{n}-auto-{time.strftime("%d%b").lower()}.md')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(f'# Saved example (auto, {time.strftime("%d %b %H:%M")})\nSam\'s reply: "{sam_text.strip()[:300]}"\n\n'
                f'## The message as sent\n\n{reply.strip()}\n')
    d = words()
    for t in sam_terms(sam_text) + _terms(reply):
        if t not in EVERYDAY and t not in [w.lower() for w in d['words']]:
            d['words'].append(t)
            d['learned'].append({'word': t, 'from': os.path.basename(path), 't': time.strftime('%Y-%m-%d %H:%M')})
    json.dump(d, open(WORDS, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(f'plainwords: saved the message Sam did not follow as {os.path.relpath(path, ROOT)}; its words are on the list')
    return 0


def example_text(path):
    t = open(path, encoding='utf-8').read()
    return t.split('## The message as sent', 1)[-1]


def score():
    """{name: (expected, faults)} over the saved examples: bad-* must fail, good-* must pass."""
    res = {}
    for f in sorted(glob.glob(os.path.join(EX, '*.md'))):
        b = os.path.basename(f)
        if b.startswith(('bad-', 'good-')):
            res[b] = ('fail' if b.startswith('bad-') else 'pass', faults(example_text(f)))
    return res


def main(argv):
    cmd = argv[0] if argv else '-h'
    if cmd in ('hook', 'learn', 'gate'):
        try:
            sys.path.insert(0, os.path.join(ROOT, 'source'))
            __import__('hookran').ran('plainwords.py ' + cmd)     # the watcher's "seen running" mark
        except Exception:
            pass
        return {'hook': hook, 'gate': gate, 'learn': learn}[cmd]()
    if cmd == 'check':
        text = sys.stdin.read() if len(argv) < 2 or argv[1] == '-' else open(argv[1], encoding='utf-8').read()
        fs = faults(text)
        print(say(fs, 99) or 'plain: no faults')
        return 1 if fs else 0
    if cmd == 'draft':
        # Sam, 8 Dec: "you've identified a problem and left it existing". The Stop hook only speaks after Sam has seen a
        # reply, so this runs BEFORE sending: the word check plus the message rules the hook cannot judge safely (they
        # would false-alarm and make Sam read twice). Prints the text to send, byte for byte, only when it passes.
        text = sys.stdin.read() if len(argv) < 2 or argv[1] == '-' else open(argv[1], encoding='utf-8').read()
        fs = faults(text)
        adv = []
        lines = [l for l in text.splitlines() if l.strip()]
        qs = [l for l in lines if '?' in l]
        if qs and not any(re.match(r'\s*(\*\*)?Need', l) for l in lines):
            adv.append('a question but no "Need:" line saying what is needed and Y/N or a number (CLAUDE.md, Messages to me)')
        if len(qs) > 1 and not any(re.match(r'\s*\d+[.)]', l) for l in qs):
            adv.append('several questions not numbered, my pick first')
        if len(lines) > 30:
            adv.append(f'{len(lines)} lines; about 10 unless Sam asked for more')
        out = say(fs, 99) if fs else ''
        if adv:
            out += ('\n' if out else '') + 'rules: ' + '; '.join(adv)
        if out:
            print(out)
            return 1
        print('draft passes. Send this exactly, unchanged:\n---\n' + text.rstrip())
        return 0
    if cmd == 'score':
        bad = 0
        for b, (want, fs) in score().items():
            ok = bool(fs) == (want == 'fail')
            bad += not ok
            print(f"{'ok ' if ok else 'BAD'} {b}: must {want}; {len(fs)} faults "
                  + ', '.join(f'"{w}"' for _, w, _ in fs[:8]))
        return 1 if bad else 0
    print(__doc__)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
