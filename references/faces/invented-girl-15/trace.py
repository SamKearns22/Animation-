# Invented: the same girl at 15 (the body kit's stand-in, 23 Dec): the child's drawing with a longer lower face, a smaller skull, bigger nose, smaller eyes.
exec(open(os.path.join(REFS, 'invented-girl', 'trace.py'), encoding='utf-8').read())
_gy = lambda y: y * 1.21 if y > 0 else y * .90
_xy = lambda q: [(x * .92, _gy(y)) for x, y in q]
_yz = lambda q: [(_gy(y), z * k if z > 0 else z * .97) for y, z in q for k in (1.12,)]
_zy = lambda q: [(x * .97, _gy(y)) for x, y in q]
P.update(skull_to=100, mouth_y=_gy(P['mouth_y']), jaw_drop=24, head=[(_gy(y), w * .92) for y, w in P['head']], profile=_yz(P['profile']), back=[(_gy(y) if y < 200 else y, z * .97) for y, z in P['back']], edge=[(_gy(y), z) for y, z in P['edge']],
         neck=dict(P['neck'], w=52, front=-28, back=-156, top=72, foot=244), hair=[{k: _xy(v) if k in ('front', 'outer') else _zy(v) if k == 'side' else v for k, v in h.items()} for h in P['hair']],
         strands=[dict(h, p=_zy(h['p']) if h.get('side') else _xy(h['p'])) for h in P['strands']], brows={k: dict(b, p=_xy(b['p'])) for k, b in P['brows'].items()}, lines=[dict(q, p=_xy(q['p'])) for q in P['lines']],
         nose=dict(P['nose'], lines=[dict(q, p=[(x * 1.12, _gy(y)) for x, y in q['p']]) for q in P['nose']['lines']], fill=[[(x * 1.12, _gy(y)) for x, y in q] for q in P['nose']['fill']]),
         mouth=dict(P['mouth'], corner=[[(x * 1.12, _gy(y)) for x, y in q] for q in P['mouth']['corner']], **{k: [(x * 1.12, _gy(y)) for x, y in P['mouth'][k]] for k in ('ot', 'it', 'ib', 'ob')}))
P['eyes'] = {k: dict(e, up=[(x, y * .84) for x, y in e['up']], lo=[(x, y * .84) for x, y in e['lo']], iris=(e['iris'][0], e['iris'][1], 10.5), crease=[dict(c, p=[(x, y * .86) for x, y in c['p']]) for c in e.get('crease', [])]) for k, e in P['eyes'].items()}
