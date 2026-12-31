# Invented: Musk's AI girlfriend from Halo No-No, drawn new and nobody real: a woman of about 30, all in blues, a short bob with a straight fringe line, large eyes, brows a little up in the middle:
# polite, and longing to be anywhere else. Built on the kit's own invented woman (blocks_folk), so she turns and speaks like everybody.
import blocks_face as BF
import blocks_folk as FO
P = dict(BF.load(FO.head('woman', 'bob', 'plain', 'plain', None, None, 0, list(FO.HAIRS)[0])))
_big = lambda p, k=1.36, m=1.62: [(54 + (x - 54) * k, y * m) for x, y in p]
_eye = P['eyes']['L']
P['col'] = dict(P['col'], skin=(142, 204, 242), ear=(142, 204, 242), shade=(108, 172, 222), neck=(108, 172, 222), hair=(42, 74, 168), hair_in=(30, 54, 130), strand=(96, 140, 226), brow=(44, 78, 160), lip=(84, 132, 206), line=(64, 116, 186), iris=(34, 84, 190), white=(226, 244, 255), own_white=(222, 242, 255), nostril=(54, 100, 172), teeth=(226, 244, 255), tongue=(96, 128, 214))
P['eyes'] = both(dict(_eye, up=_big(_eye['up']), lo=_big(_eye['lo']), iris=(*_eye['iris'][:2], 17), crease=[dict(p=[(24, -18), (44, -30), (68, -29), (94, -9)], w=1.3)]))
P['rest'] = dict(lids=1.0, worry=.30)
P['looks'] = dict(polite=dict(smile=.45, worry=.35, lids=.98), longing=dict(worry=.75, lids=.92, smile=-.10),
    laughing=dict(smile=1.5, jaw=1.06, squint=.95, brow=.85, lids=.60), amused=dict(smile=1.05, squint=.35, brow=.45, lids=.94))      # Auld Lang Syne (Sam, 31 Dec): she laughs at Musk's jokes, breath by breath: mouth open, then shut in a smile
