# Invented: the dancer in red from Huang-derful (Sam's "Chinese spy", 31 Dec), drawn new and nobody real: a Chinese woman of about 30, long straight black hair parted in the middle, narrow dark eyes with
# a small fold, soft straight brows, a small nose, red lips. Built on the kit's own invented woman (blocks_folk), so she turns and speaks like everybody.
import blocks_face as BF
import blocks_folk as FO
P = dict(BF.load(FO.head('woman', 'long', 'plain', 'small', None, None, 0, 'black')))
P['col'] = dict(P['col'], skin=(238, 204, 176), ear=(238, 204, 176), shade=(214, 172, 144), neck=(214, 172, 144), hair=(40, 34, 36), hair_in=(28, 24, 26), strand=(84, 72, 74), brow=(52, 42, 42), lip=(190, 62, 70), line=(160, 114, 90), iris=(56, 40, 34))
P['eyes'] = both(dict(P['eyes']['L'], up=[(28, 5), (39, -6), (54, -10), (70, -8), (85, 0)], lo=[(28, 5), (44, 8), (62, 7), (85, 0)], iris=(55, -1, 10), lash=4.0, low=1.3, crease=[dict(p=[(36, -11), (54, -16), (72, -14), (87, -5)], w=1.3)]))
P['brows'] = both(dict(p=[(24, -30), (26, -36), (52, -40), (78, -38), (100, -27), (100, -27), (77, -33), (52, -34), (30, -30)]))
P['looks'] = dict(loving=dict(smile=1.0, lids=.86, brow=.35, worry=.30, squint=.15))
