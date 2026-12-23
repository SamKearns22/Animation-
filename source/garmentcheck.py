#!/usr/bin/env python3
"""Rule 104 (Sam, 17 Dec, after the aide's tie: "If the tie isn't good, why did you deliver it?", then "Phenomenal
work ... codify that into rule"): every real-world thing a person wears (a tie, a collar, a jacket, a hat, glasses),
when it is new or its drawing changes, is put beside real photos at FULL size and the same scale, and EVERY
difference is fixed (not only the ones Sam named) before any picture of it goes to Sam. Props have the same through
propsheet (rule 100); this is its twin for clothes.

The kit's garments are listed in GARMENTS: the drawing code that makes each one and its photos. A garment's look is
tied to its code: change the code and the send step advises (rule 93: it never blocks) until the garment is put
beside its photos again and the look recorded.

    python3 source/garmentcheck.py status
    python3 source/garmentcheck.py compare "real tie" OURS.jpg [PHOTO.jpg] [--ref-crop x0,y0,x1,y1] [--ours-crop ...]
        -> notes/garments/NAME.jpg (photo and drawing side by side, guide lines across both); open it at full size
    python3 source/garmentcheck.py looked "real tie" "what the photo shows and what was fixed (eight words or more)"

A new garment: add its row to GARMENTS (its functions, its photos in references/garments/NAME/) in the chat that
builds it; kittest `garment_photo_rule` holds the record.
"""
import datetime
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RECORD = os.path.join(ROOT, 'notes', 'garments', 'record.json')

# name: (the functions that draw it, as FILE.FUNCTION in source/; its photos' folder)
GARMENTS = {
    'real tie': (('body.real_tie', 'body.tie_sizes', 'body._real_tie_front', 'views_c._real_tie_three',
                  'views_c._real_tie_side'), 'references/garments/tie'),
    'doom costume': (('dumbsday_doom.mask', 'dumbsday_doom.hood_back', 'dumbsday_doom.doom_torso',
                      'dumbsday_doom.brooches', 'dumbsday_doom.mantle', 'dumbsday_doom.gauntlets',
                      'dumbsday_doom.cloak_back'), 'references/garments/doom'),   # Dumbsday build chat 1, 18 Dec
    'santa suit': (('people_christmas.santa_suit', 'people_christmas._santa_belt_hem', 'people_christmas.santa_back', 'people_christmas.fur_cuffs',
                    'people_christmas.santa_cap', 'people_christmas.santa_boot'), 'references/patriot-christmas/santa'),   # 23 Dec
    'elf costume': (('people_christmas.elf_tunic', 'people_christmas._elf_halves', 'people_christmas._points', 'people_christmas.elf_back',
                     'people_christmas.elf_sleeves', 'people_christmas.elf_hat', 'people_christmas.elf_shoe'), 'references/patriot-christmas/elf'),
    'winter coats': (('people_christmas.puffer', 'people_christmas.parka', 'people_christmas.overcoat', 'people_christmas.winter_scarf',
                      'people_christmas.bobble_hat', 'people_christmas.puffer_sleeve', 'people_christmas.coat_cuff'), 'references/garments/winter-coats'),
}


def _func_text(ref):
    mod, _, fn = ref.partition('.')
    text = open(os.path.join(HERE, mod + '.py')).read()
    m = re.search(rf'^def {re.escape(fn)}\(.*?(?=^\S)', text + '\n#end\n', re.S | re.M)
    if not m:
        raise SystemExit(f'garmentcheck: {ref} not found in source/{mod}.py')
    return m.group(0)


def code_key(name):
    """The garment's drawing code as one short key (changes when any of its functions changes)."""
    h = hashlib.sha1()
    for ref in GARMENTS[name][0]:
        h.update(_func_text(ref).encode())
    return h.hexdigest()[:12]


def photos(name):
    d = os.path.join(ROOT, GARMENTS[name][1])
    return sorted(os.path.join(d, f) for f in os.listdir(d) if f.lower().endswith(('.jpg', '.jpeg', '.png'))) \
        if os.path.isdir(d) else []


def _record():
    return json.load(open(RECORD)) if os.path.exists(RECORD) else {}


def _save(rec):
    os.makedirs(os.path.dirname(RECORD), exist_ok=True)
    json.dump(rec, open(RECORD, 'w'), indent=1, sort_keys=True)


def faults():
    """Each garment whose drawing is not (or no longer) looked at beside its photos, in plain words."""
    rec, out = _record(), []
    for name in GARMENTS:
        if not photos(name):
            out.append(f'{name}: no real photos in {GARMENTS[name][1]}/ (rule 104)')
            continue
        r = rec.get(name, {})
        if r.get('looked_code') != code_key(name):
            why = 'never put beside its real photos' if not r else 'its drawing changed since it was last put beside its real photos'
            out.append(f'{name}: {why} (rule 104): python3 source/garmentcheck.py compare "{name}" OURS.jpg, '
                       f'then looked "{name}" "..."')
    return out


def send_faults(path):
    """humancheck.sendgate: advice under a picture of a film (rule 93: the file is sent)."""
    if os.path.abspath(path).startswith(os.path.join(ROOT, 'notes', 'garments')):
        return []
    return [f + ' (clothes beside a real photo, rule 104)' for f in faults()]


def main(a):
    if not a or a[0] == 'status':
        rec = _record()
        for name in GARMENTS:
            r = rec.get(name, {})
            state = 'looked' if r.get('looked_code') == code_key(name) else 'NOT looked since its code changed'
            print(f'{name}: {state}; photos {len(photos(name))}; last look: {r.get("looked", "-")}')
        return 0
    if a[0] == 'compare' and len(a) >= 3:
        import compare
        name, ours = a[1], a[2]
        if name not in GARMENTS:
            raise SystemExit(f'garmentcheck: no garment "{name}" (GARMENTS: {", ".join(GARMENTS)})')
        opts, rest = {}, a[3:]
        for flag in ('--ref-crop', '--ours-crop'):
            if flag in rest:
                i = rest.index(flag)
                opts[flag] = tuple(int(v) for v in rest[i + 1].split(','))
                del rest[i:i + 2]
        ref = rest[0] if rest else (photos(name) or [None])[0]
        if not ref:
            raise SystemExit(f'garmentcheck: put real photos in {GARMENTS[name][1]}/ first')
        out = os.path.join(ROOT, 'notes', 'garments', name.replace(' ', '-') + '.jpg')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        compare.sheet(ref, ours, out, opts.get('--ref-crop'), opts.get('--ours-crop'))
        rec = _record()
        rec.setdefault(name, {}).update(sheet_code=code_key(name), sheet=os.path.relpath(out, ROOT))
        _save(rec)
        print(out)
        print('Open it at full size; list every difference from the photo; fix each; compare again; then: '
              f'python3 source/garmentcheck.py looked "{name}" "..."')
        return 0
    if a[0] == 'looked' and len(a) == 3:
        name, words = a[1], a[2]
        rec = _record()
        if rec.get(name, {}).get('sheet_code') != code_key(name):
            raise SystemExit(f'garmentcheck: compare "{name}" with its photo from the current code first')
        if len(words.split()) < 8:
            raise SystemExit('garmentcheck: say what the photo shows and what was fixed (eight words or more)')
        rec[name].update(looked=words, looked_code=code_key(name), date=str(datetime.date.today()))
        _save(rec)
        print(f'garmentcheck: {name}: look recorded')
        return 0
    print(__doc__)
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
