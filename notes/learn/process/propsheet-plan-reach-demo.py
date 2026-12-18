"""Read-only demo: the plan's NEW-prop rows, and what the widened prop sheet rule would say. Changes nothing."""
import os, re, sys
ROOT = '/home/user/Animation-'
sys.path.insert(0, os.path.join(ROOT, 'source'))
import propsheet as PS

def plan_rows(film):
    """(table found?, header cells, rows) of the plan table holding a 'KNOWN ... NEW' column."""
    lines = open(os.path.join(ROOT, 'notes', film + '.md'), encoding='utf-8').read().splitlines()
    for i, ln in enumerate(lines):
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if ln.startswith('|') and any(re.search(r'KNOWN.*NEW', c) for c in cells):
            col = next(k for k, c in enumerate(cells) if re.search(r'KNOWN.*NEW', c))
            rows = []
            for r in lines[i + 2:]:
                if not r.startswith('|'):
                    break
                rc = [c.strip() for c in r.strip().strip('|').split('|')]
                rows.append((rc[0], rc[col] if col < len(rc) else ''))
            return cells, rows
    return None, []

def new_props(rows):
    return [t for t, kn in rows if re.match(r'NEW\b', kn) and re.search(r'\bprop\b', kn, re.I)]

for film in ('vetoed', 'coplifting', 'huangderful', 'dwpd'):
    head, rows = plan_rows(film)
    new = [t for t, kn in rows if re.match(r'NEW\b', kn)]
    print(f'{film}: table {"read" if head else "NOT FOUND"}, {len(rows)} rows, {len(new)} NEW, '
          f'{len(new_props(rows))} marked prop: {new_props(rows)}')

pic = os.path.join(ROOT, 'animations', 'vetoed-animatic.mp4')
print('\nTODAY send gate (propsheet.send_faults) on the Vetoed animatic:', PS.send_faults(pic) or 'nothing: it passes')
print('  why: film_of finds', PS.film_of(pic), '(Vetoed has no places-kit file, so the rule never looks)')
rec = PS._record('vetoed')
print('\nWIDENED reach, Vetoed:')
for name in new_props(plan_rows('vetoed')[1]):
    lack = []
    if not PS.photos(name):
        lack.append('a reference photo line')
    if name not in rec:
        lack.append('its sheet')
    elif not rec[name].get('looked'):
        lack.append('a look')
    print(f'  REFUSED: prop "{name}" (vetoed) lacks: ' + '; '.join(lack or ['nothing']))
