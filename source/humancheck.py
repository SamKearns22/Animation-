#!/usr/bin/env python3
"""MAP  humancheck: the send step (PreToolUse hook on SendUserFile). What it has to say goes under the file as advice; the file is always sent
(rule 93).

  sendgate ........ for each file: the paper look (paper_faults), the clipping check's lines (clipstamp), the pop finder's line (popcheck),
                    flat 2D (flat2d), and each of Sam's notes whose own detector still finds the fault (fixcheck)
  is_final ........ a finished film for posting, not an animatic or a clip

The body check that lived here went on 24 Dec (Sam: "take out every single check that ... is not functional"): it had not been switched on for
any film since 26 Nov and read only the old kit's drawings, while each render still printed "clean, every person". In git before 24 Dec.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def is_final(video):
    """A finished film for posting: in animations/ (not drafts), not an animatic or clip. Only these are held at the
    send without a body check and critique; every clip, animatic and practice video goes to Sam as it is (Sam, 26 Nov).
    SENDGATE_ALL=1 treats every video as final (kit tests of the gate itself)."""
    if os.environ.get('SENDGATE_ALL') == '1':
        return True
    p = os.path.realpath(video)
    an = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'animations'))
    b = os.path.basename(p).lower()
    # tool-health-fix 17 Dec, 3: the acting library's practice videos are saved as animations/acting-*.mp4 (the
    # talking strip, the re-timed startle) and read as finished films with no body check
    return p.startswith(an + os.sep) and os.sep + 'drafts' + os.sep not in p and not b.startswith('acting-') and not any(
        w in b for w in ('animatic', 'clip', 'draft', 'practice', 'test'))


# Patriot Christmas's own renderer, the handover's start and finished films' files still call these; they check nothing. Out with the last
# file that names them.
_BUSY = [False]


def send_faults(video):
    return []


def frame_begin():
    pass


def frame_end(t):
    return []


def aim(*a, **k):
    pass


class Writer:
    def __init__(self, label=''):
        pass

    def frame(self, t, faults):
        pass

    def finish(self, out, **k):
        pass


PLAIN_OK = ('diagram', 'chart', 'plain-ok')     # a file name holding one of these is not a film picture


def paper_faults(path):
    """Rule S7 while building (Sam, 3 Dec, permanent: "make sure that the paper filter that we use on our movies is
    present when you're building"): a still, crop or board for Sam must carry the paper look (house_look.for_sam on
    the whole frame, then crop; a film's still()). Measured on the picture itself (paperlook.grain_of: laid paper
    about 4 on a whole frame, 1.8 on a 2x crop; a clean drawing 0). [] or the one line saying why it is refused."""
    if os.path.splitext(path)[1].lower() not in ('.png', '.jpg', '.jpeg', '.webp'):
        return []
    if any(w in os.path.basename(path).lower() for w in PLAIN_OK) or not os.path.exists(path):
        return []
    import paperlook
    from PIL import Image
    g = paperlook.grain_of(Image.open(path).convert('RGB'))
    if g >= paperlook.MIN_GRAIN:
        return []
    return [f'{os.path.basename(path)}: no paper look (grain {g:.1f}, needs {paperlook.MIN_GRAIN}; rule S7, Sam 3 Dec): '
            'make it with house_look.for_sam on the whole frame (a film\'s still()), then crop']


def sendgate():
    """PreToolUse hook (SendUserFile): exit 2 with the reasons when a video may not go to Sam yet."""
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return 0
    files = (data.get('tool_input') or {}).get('files') or []
    root = data.get('cwd') or os.getcwd()
    why = []
    for f in files:
        why += paper_faults(f if os.path.isabs(f) else os.path.join(root, f))
        why += __import__('clipstamp').send_faults(f if os.path.isabs(f) else os.path.join(root, f))   # rule 99
        try:                                     # Vetoed lessons fix 1 (Sam's Y, 18 Dec): the pop finder's line
            why += __import__('popcheck').send_faults(f if os.path.isabs(f) else os.path.join(root, f))
        except Exception as e:
            why.append(f'pop record unreadable ({type(e).__name__}): python3 source/popcheck.py stamp CLEAN.mp4 VIDEO.mp4 1.1')
        try:                                     # Statement Three (Sam's Y, 23 Dec): flat 2D, circle hands
            why += __import__('flat2d').send_faults(f if os.path.isabs(f) else os.path.join(root, f))
        except Exception as e:
            why.append(f'house style record unreadable ({type(e).__name__}): python3 source/flat2d.py FILE')
    for f in files:                              # Sam, 21 Dec: every note's fix checked by its own detector before
        try:                                     # it goes to him; a FAIL is never sent as fixed
            why += __import__('fixcheck').send_faults(f if os.path.isabs(f) else os.path.join(root, f))
        except Exception as e:
            why.append(f'fix check unreadable ({type(e).__name__}): python3 source/fixcheck.py status FILM')
    if why:                                      # rule 93 (Sam, 26 Nov; 9 Dec): the send always goes; concerns are listed
        print('Concerns under this send (advice only, rule 93; the file is sent):\n' + '\n'.join(why), file=sys.stderr)
        print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'additionalContext':
              'ADVICE sent with the file (rule 93: nothing blocks a send). Put each concern in your message to Sam in plain words, '
              'on a "Checks:" line:\n' + '\n'.join(why)}}))
    return 0


if __name__ == '__main__':
    if sys.argv[1:2] == ['sendgate']:
        __import__('hookran').ran('humancheck.py sendgate')
        sys.exit(sendgate())
    print(__doc__)
