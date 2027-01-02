#!/usr/bin/env python3
"""Real sizes (Sam, 18 Oct: the paper, pens, lift and doorway came out at the wrong size, out of proportion with
everything round them). Every prop and set piece is drawn at its real size in metres, through the same camera as the
people, never by eye in pixels. This holds the sizes and checks what a film draws against them.

A film lists what it draws in PROP_SIZES = [(name, kind, width, height, px_per_m)]: width and height in metres
(px_per_m None), or in pixels with the scale of that spot (px_per_m = pixels per metre there, e.g. a person's
s / views.M_PER_UNIT), or in pixels with px_per_m 0 when the depth is unknown (then only the shape is judged: a lift
door twice as tall as wide, not stick-thin). Sizes within TOL pass. preflight.py runs it.

    python3 source/sizes.py FILM           check a film's PROP_SIZES
    python3 source/sizes.py list           print the table
"""
import importlib
import sys

TOL = 0.30                       # 30% either way: real things vary; anything further out looks wrong
SIZES = {   # kind: (width m, height m), the face we usually see (UK where it matters). Length for long thin things.
    'balaclava held open': (0.35, 0.40), 'santa throne': (1.2, 2.0), 'small present': (0.14, 0.12),   # The Patriot Christmas Special, 23 Dec
    'arceus': (2.4, 3.2), 'hauling rope': (1.0, 0.034),   # Christmas Preach, 25 Dec: 3.2 m tall in the games; a hauling (tug of war) rope 3 to 4 cm thick, any length
    'person': (0.45, 1.75), 'child': (0.3, 1.2),
    'cat': (0.46, 0.25),   # Keyboard Karen, 29 Dec: a grown short-haired cat, nose to rump without the tail (about 0.25 to 0.30 m more), and its height at the shoulder
    # weapons and kit (Prepper Minister, 25 Oct): a pistol crossbow with stock out ~72 cm long, limbs ~30 cm across
    # folded; an M134-style minigun ~80-90 cm; a Glock 17 18.6 x 13.8 cm; a 24-inch machete ~60 cm; a 2-litre bottle
    # ~10.5 x 33 cm; an Echo Dot 10 x 9 cm; the film's robots 2.1 m tall
    'mg42': (1.22, 0.3), 'ammo box': (0.27, 0.19), 'crossbow': (0.72, 0.3), 'minigun': (0.9, 0.25), 'pistol': (0.186, 0.138), 'machete': (0.6, 0.06),
    '2L bottle': (0.105, 0.33), 'cut 2L bottle': (0.105, 0.17), 'smart speaker': (0.1, 0.09), 'robot': (0.6, 2.1),
    'rare card': (0.063, 0.088), 'graded card': (0.08, 0.135), 'card binder': (0.26, 0.35),        # 26 Dec: a trading card; its grading case 80 x 135 x 6 mm; a nine-pocket zip binder shut, 26 x 35 x 4 cm (its maker's page)
    'A4 paper': (0.21, 0.297), 'biro': (0.145, 0.01), 'pencil': (0.175, 0.008), 'mug': (0.085, 0.095), 'champagne': (0.065, 0.25),
    'pint glass': (0.088, 0.15), 'open paperback': (0.22, 0.178), 'clipboard': (0.23, 0.32), 'mjolnir': (0.24, 0.50), 'round shield': (0.76, 0.76),        # what the flat people hold (physical.REAL, 24 Dec)
    'toy missile': (0.17, 0.08), 'toy drone': (0.15, 0.15), 'toy jet': (0.29, 0.15),        # First Strike's toys, our own designs, a chunky toy's real size (toys.py; the drone 30 cm across, drawn from a little above)
    'card medal': (0.27, 0.43),      # Trump's hand-made Nobel medal (Auld Lang Syne): a disc cut from a cardboard box, 27 cm, on 15 cm of doubled ribbon
    'takeaway cup': (0.09, 0.15), 'can': (0.066, 0.115), 'pen pot': (0.08, 0.1), 'desk plant': (0.15, 0.25),
    'oppose': (0.42, 0.55), 'free': (0.74, 0.30), 'flag': (0.66, 1.08),      # the protest's hand-made signs (A2 card; half an A1 board) and a hand flag of 60 by 40 cm on its stick (Auld Lang Syne)
    'phone': (0.072, 0.15), 'laptop open': (0.33, 0.23), 'monitor': (0.55, 0.36), 'keyboard': (0.44, 0.03),
    'lanyard card': (0.054, 0.086), 'playing card': (0.063, 0.088), 'poker chip': (0.039, 0.0033), 'small handbag': (0.25, 0.18), 'briefcase': (0.42, 0.32), 'briefcase, end on': (0.11, 0.32),
    # The Patriots 2 again (24 Dec): a UK 440 ml can 6.6 x 15 cm; a no. 6 foil tray 20 x 14.5 x 5 cm; a UK single bed 0.92 x 1.9 m; an emergency trolley 2.05 x 0.7 m, mattress at 80 cm
    'curry tub': (0.2, 0.05), 'sauce pot': (0.07, 0.035), 'lager can': (0.066, 0.15), 'single bed': (0.96, 0.86), 'cardboard box': (0.45, 0.32), 'hospital trolley': (0.7, 1.12), 'patient monitor': (0.34, 0.28),
    'drip stand': (0.5, 1.95), 'lifeboat': (13.6, 6.2), 'dinghy': (7.6, 0.9), 'hospital double doors': (1.8, 2.12),
    'desk': (1.4, 0.74), 'desk depth': (0.75, 0.74), 'office chair': (0.6, 1.0), 'wooden armchair': (0.63, 0.76), 'news desk': (5.4, 0.8), 'meeting table': (2.4, 0.74),
    'door': (0.84, 2.04), 'double doorway': (1.6, 2.1), 'lift door opening': (1.0, 2.1), 'lift surround': (1.4, 2.4),
    'window pane': (1.2, 1.5), 'ceiling height office': (3.0, 2.7), 'light switch': (0.086, 0.086), 'exit sign': (0.36, 0.13),
    'moped': (0.7, 1.15), 'moped side': (1.85, 1.15), 'motorbike side': (2.1, 1.2), 'e-scooter side': (1.1, 1.2),
    'bicycle side': (1.75, 1.05), 'car side': (4.3, 1.5), 'car front': (1.8, 1.5), 'bus side': (10.5, 4.4),
    'lectern': (0.6, 1.2), 'podium flag': (0.9, 1.5), 'tv camera': (0.25, 0.3), 'microphone': (0.05, 0.2),
    # Power Crime Action (20 Oct): Met TSG carrier = Mercedes Sprinter high roof (5.93 x 2.02 x 2.7 m); SIG MCX
    # carbine about 0.75 m with the stock out; a protest placard of the Defend Our Juries kind about 45 x 60 cm (Sam's photos);
    # a hand-waved flag 0.9 x 0.6 m on a 1.2 m pole; Nelson's Column 51.6 m to the top of the statue.
    'police van side': (5.93, 2.7), 'police van back': (2.02, 2.7), 'carbine': (0.75, 0.2),
    # Newsdesk (26 Oct): Maul's double-bladed lightsaber, measured on Sam's ref 2 against a 1.75 m man: hilt about
    # 56 cm, each blade about 65 cm (long thin things: length first)
    'saberstaff hilt': (0.56, 0.04), 'saber blade': (0.65, 0.04),
    # Flying Whales (1 Nov): a humpback 14 m long, about 3.3 m deep at the chest (source/whale.py), flukes 5 m across
    'humpback whale': (14.0, 3.3),
    # the Jackdaw-style rig (source/flying_whales_rig.py): deck block 50 x 35 m, three storeys 24 m in all, jacket legs
    # 1.8 m across and 25 m from the sea to the deck; an enclosed lifeboat 8.5 x 3 m; a helideck about 22 m across
    'rig deck block': (50.0, 24.0), 'rig jacket leg': (1.8, 25.0), 'enclosed lifeboat': (8.5, 3.0), 'helideck': (22.0, 1.2),
    'protest placard': (0.45, 0.6), 'pavement a-board': (0.6, 1.0), 'hand flag': (0.9, 0.6), "Nelson's Column": (5.0, 51.6),
    # Ad-Vanced Notice (8 Nov): a partners' pedestal desk ~1.8 x 0.78 m; a cut-crystal tumbler ~8.5 x 10 cm; a 2 x 3 ft
    # desk flag; a stone fireplace surround ~1.3 m; library bookcases floor to cornice ~3.3 m, bays ~0.8 m; a VLCC
    # 330 m long, ~9 m freeboard laden plus ~27 m of bridge and funnel; a full-size crew-cab pickup 5.9 x 1.95 m; a US
    # dispenser ~1.17 x 2.2 m; a pylon price board ~2.6 x 2.6 m; a canopy clearance 4.9 m (16 ft); an acacia ~2.5 m
    'pedestal desk': (1.8, 0.78), 'tumbler': (0.085, 0.1), 'desk flag': (0.915, 0.61), 'fireplace': (1.3, 1.3),
    'bookcase': (0.8, 3.3), 'oil tanker': (330.0, 36.0), 'pickup truck': (5.9, 1.95), 'fuel pump': (1.17, 2.2),
    # First Strike (28 Dec): the Cuban drone, judged against the bench scale it stands on (references/first-strike/havana); a Giron school bus 8.2 x 3.1 m (its photo's proportions); a trestle bench
    'c-ram gun trailer': (8.9, 6.1),     # the Centurion C-RAM on its trailer, long and high, measured off a side-on photo by its wheels (1 m) and its radar drum (1.2 m)
    'shahed': (3.5, 2.5),                # the Shahed-136, long and across (Janes, CSIS)
    'cuban drone': (2.4, 0.37), 'giron school bus': (8.2, 3.1), 'trestle bench': (2.3, 0.8),
    'price sign': (2.6, 2.6), 'gas canopy': (8.5, 4.9), 'thorn tree': (2.5, 2.4),
}


def check(name, kind, w, h, px_per_m=None):
    """A fault, or None, for one thing drawn w x h (metres, or pixels with px_per_m)."""
    if kind not in SIZES:
        return f'{name}: no real size for "{kind}" in sizes.SIZES: add it (look it up) before drawing'
    rw, rh = SIZES[kind]
    if px_per_m == 0:                                    # depth unknown: judge the shape only
        got, want = w / h, rw / rh
        if not (1 - TOL) <= got / want <= 1 + TOL:
            return (f'{name}: drawn {w:.0f} x {h:.0f} px, {got:.2f} wide per tall; a real {kind} is {want:.2f} '
                    f'({rw} x {rh} m): too {"wide" if got > want else "thin"}')
        return None
    if px_per_m:
        w, h = w / px_per_m, h / px_per_m
    for got, want, what in ((w, rw, 'wide'), (h, rh, 'tall')):
        if want and not (1 - TOL) <= got / want <= 1 + TOL:
            return f'{name}: {got:.2f} m {what}; a real {kind} is about {want} m ({got / want:.0%} of it)'
    return None


def faults(film):
    out = []
    for name, kind, w, h, ppm in getattr(film, 'PROP_SIZES', ()):
        f = check(name, kind, w, h, ppm)
        if f:
            out.append(f)
    return out


def scale_ref(d, x, y_floor, px_per_m, colour=(150, 150, 160)):
    """A plain 1.75 m person and a 1 m ruler standing on the floor at x, for a scale sheet: draw any new prop beside
    it at the same px_per_m, so its size is seen against a person before it goes in a shot."""
    h = 1.75 * px_per_m
    hw = 0.22 * px_per_m
    d.ellipse([x - 0.1 * px_per_m, y_floor - h, x + 0.1 * px_per_m, y_floor - h + 0.23 * px_per_m], fill=colour)
    d.rounded_rectangle([x - hw, y_floor - h + 0.25 * px_per_m, x + hw, y_floor], radius=int(0.08 * px_per_m), fill=colour)
    rx = x + hw + 0.15 * px_per_m
    d.line([(rx, y_floor), (rx, y_floor - px_per_m)], fill=(200, 40, 40), width=3)
    for i in range(11):
        yy = y_floor - i * px_per_m / 10
        d.line([(rx - (8 if i % 5 else 16), yy), (rx, yy)], fill=(200, 40, 40), width=2)


if __name__ == '__main__':
    if sys.argv[1] == 'list':
        for k, (w, h) in SIZES.items():
            print(f'{k:24s} {w:6.3f} x {h:6.3f} m')
    else:
        f = faults(importlib.import_module(sys.argv[1]))
        print('\n'.join(f) if f else 'sizes: everything at its real size')
