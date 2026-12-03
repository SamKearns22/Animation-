"""testpeople: the plain test people the shared tools draw on their own sheets (shared kit, tool audit stage 2,
3 Dec 2026). Plain descriptions only (skin, head, hair, clothes), copied value for value from three finished films'
casts, so the tools load no old film:
  P1, LADY, MAGNATE (Poker Mon's players: lying.py's three test people, lying_c);
  VANCE (Ad-Vanced Notice's JD Vance: lying_flat.sheet, the flat rig lying down);
  ZACK (Bingo Bingo's Zack, polanski.py: mounts.py's rider).
Not a film's cast: a new film's people come from the people kit (people.py). The kit test testpeople_same_as_the_films
compares each with the film's own dict.
"""

P1 = {'name': 'P1', 'skin': (226, 184, 150), 'hw': 70, 'hh': 92, 'jaw': 'square', 'hair': 'side',
      'hair_c': (196, 196, 200), 'beard': 'trim', 'beard_c': (190, 188, 186), 'brow_c': (150, 148, 146), 'brow_w': 4.0,
      'outfit': 'suit', 'jacket': (24, 24, 30), 'shirt': (244, 244, 240), 'trousers': (24, 24, 30), 'shoulders': 156,
      'bow': (20, 20, 26), 'creases': 2, 'mouth': 'line', 'seed': 11}
LADY = {'name': 'LADY', 'skin': (240, 196, 178), 'hw': 62, 'hh': 86, 'jaw': 'soft', 'hair': 'blonde',
        'hair_c': (232, 196, 110), 'lashes': True, 'outfit': 'dress', 'dress': (176, 22, 40), 'jacket': (176, 22, 40),
        'trousers': (150, 18, 34), 'lip_c': (186, 30, 44), 'earring': True, 'shoulders': 128, 'mouth': 'line',
        'seed': 13}
MAGNATE = {'name': 'MAGNATE', 'skin': (120, 78, 56), 'hw': 76, 'hh': 92, 'jaw': 'square', 'hair': 'bald',
           'beard': 'full', 'beard_c': (74, 54, 42), 'brow_c': (60, 44, 36), 'outfit': 'suit', 'jacket': (96, 96, 104),
           'shirt': (244, 244, 240), 'tie': (110, 20, 34), 'trousers': (88, 88, 96), 'shoulders': 170, 'mouth': 'line',
           'seed': 25}
PEOPLE = {'P1': P1, 'LADY': LADY, 'MAGNATE': MAGNATE}

VANCE = {'who': 'vance', 'name': 'JD Vance', 'skin': (232, 178, 152), 'hw': 72, 'hh': 94, 'head_dy': 10,
         'hair': 'slick', 'hair_c': (82, 60, 44), 'brow_c': (82, 60, 44), 'brow_w': 4.4, 'beard': 'stubble',
         'beard_turned': 'short', 'beard_c': (136, 100, 72), 'outfit': 'suit', 'jacket': (30, 38, 62),
         'sleeve': (30, 38, 62), 'trousers': (30, 38, 62), 'shirt': (246, 246, 248), 'tie': (150, 26, 38),
         'shoe': (20, 16, 14), 'shoulders': 158, 'full': True, 'pose': 'custom', 'height': 1.88, 'seed': 81}
CAST = {'vance': VANCE}

ZACK = {'name': 'Zack', 'skin': (240, 202, 176), 'hw': 76, 'hh': 92, 'jaw': 'round', 'hair': 'fade',
        'hair_c': (78, 62, 50), 'brow_c': (84, 66, 54), 'brow_w': 4.0, 'beard': 'short', 'beard_c': (112, 96, 86),
        'nose': 'line', 'outfit': 'suit', 'jacket': (36, 38, 48), 'trousers': (36, 38, 48), 'shirt': (246, 246, 244),
        'rosette': True, 'creases': 1, 'full': True, 'pose': 'custom'}
