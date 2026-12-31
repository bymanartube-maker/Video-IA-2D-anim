# L'Hadja ép. 04 : le dernier métro. Musique originale façon anime, calée sur le montage (temps en secondes de la vidéo finale).
# python3 musique.py sons.wav bus.npy sortie.wav   (sons.wav, bus.npy : sorties de son.py)
# Il faut : fluidsynth + fluid-soundfont-gm (FluidR3, licence MIT), pip install mido
from montage import vers as VERS, FIN
import sys, json, subprocess, tempfile, wave, numpy as np, mido
R = 44100; SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'; rng = np.random.default_rng(4)
INS = dict(bois=(115, 72), vibra=(11, 56), harpe=(46, 50), cuatro=(24, 80), piano=(0, 60), koto=(107, 40), shami=(106, 88), flute=(77, 64), trem=(44, 50), cordes=(48, 76), celli=(42, 40), pizz=(45, 80), choeur=(52, 64), cor=(60, 50), cuivre=(61, 74), gtrG=(30, 14), gtrD=(30, 114), lead=(29, 64), basse=(34, 64), hit=(55, 64), taiko=(116, 64), rhodes=(4, 58), sub=(38, 64), zorna=(111, 70), qanun=(15, 52))   # programme, panoramique
G = dict(bois=.8, vibra=.95, harpe=1., cuatro=1.05, piano=1.05, koto=1., shami=1.05, flute=1., trem=.8, cordes=.8, celli=1., pizz=.9, choeur=.75, cor=.9, cuivre=.95, gtrG=.62, gtrD=.62, lead=.72, basse=.95, hit=.75, taiko=1.1, rhodes=.9, sub=.8, zorna=.8, qanun=1.1, bat=1.0, orch=.9)
E = {k: [] for k in [*INS, 'bat', 'orch']}
vers = VERS; BRUT = 0
def N(i, at, d, notes, v=90):
    if not BRUT: d = min(max(d, vers(at + d) - vers(at)), d * 1.8); at = vers(at)
    for m in (notes if hasattr(notes, '__iter__') else [notes]): E[i].append((max(0, at + (0 if d < .03 else rng.uniform(-.004, .004))), d, int(m), int(np.clip(v + rng.integers(-5, 6), 1, 127))))
def B(at, notes, v=100, k='bat'): N(k, at, .12, notes, v)
KICK, SN, HH, HO, CR, RI, T1, T2, T3, RIM = 36, 38, 42, 46, 49, 51, 48, 45, 41, 37
BB, C_, AM, DM = (46, 53, 58, 62), (48, 55, 60, 64), (45, 52, 57, 60), (50, 57, 62, 65)      # la « royal road » : Si♭, Do, La m, Ré m
MEL = [(0, 69), (.75, 67), (1.5, 65), (2, 67), (2.75, 69), (3.5, 72), (4, 74), (5, 72), (5.5, 69), (6.5, 67), (7, 65), (8, 64), (8.75, 65), (9.5, 67), (10, 69), (11, 72), (12, 69), (13, 65), (13.5, 64), (14, 62)]
def pose_(a, b, bt, v=1., mel=1):
    acc = [((46, 50), (57, 62, 65), 34), ((48, 52), (55, 62, 64), 36), ((45, 52), (55, 60, 64), 33), ((50, 53), (57, 60, 65), 38)]; k = 0
    while a + k * bt < b - .05:
        x = a + k * bt; q = k % 4; bas, ac, su = acc[k // 4 % 4]
        if q in (0, 2): B(x, KICK, 104 * v)
        if q == 2: B(x + bt * .75, KICK, 78 * v)
        if q in (1, 3): B(x, (SN, 39), 88 * v)
        for h in (0, .56): B(x + h * bt, HH, (62 if h == 0 else 44) * v)
        if q in (0, 1, 3): [N('cuatro', x + bt * h, .12, m2, 58 * v) for h, m2 in ((.5, ac[0]), (.66, ac[1]), (.83, ac[2]))]
        if q == 0: N('rhodes', x, bt * 3.6, ac, 74 * v); N('basse', x, bt * 1.4, su, 100 * v)
        if q == 2: N('basse', x + bt * .56, bt * .5, su + 12, 84 * v); N('basse', x + bt, bt * .8, su + 7, 90 * v)
        k += 1
    if mel:
        for q, m in MEL:
            if a + q * bt < b - .1: N('cuatro', a + q * bt, bt * .9, m, 100 * v)
# mode hijaz (ré mi♭ fa# sol la si♭ do) ; la danse bat à .46 s
bt = .46
AIR = [(0, 74, .5), (.5, 75, .5), (1, 78, 1), (2, 79, .5), (2.5, 78, .5), (3, 75, 1), (4, 78, .5), (4.5, 79, .5), (5, 81, 1), (6, 82, .5), (6.5, 81, .5), (7, 79, 1), (8, 81, .5), (8.5, 82, .5), (9, 84, .5), (9.5, 82, .5), (10, 81, .5), (10.5, 79, .5), (11, 78, 1), (12, 79, .5), (12.5, 78, .5), (13, 75, .5), (13.5, 78, .5), (14, 74, 1.8)]
def fete(a, b, inst, v=92, oct=0, basse=1, perc=1, z=0):
    k = z; a0 = a - z * bt
    while a0 + k * bt < b - .05:
        x = a0 + k * bt; q = k % 16; f = (38, 38, 43, 38)[q // 4]
        for m0, m, d in AIR:
            if int(m0) == q and x + (m0 - q) * bt < b - .08:
                for i, g in inst: N(i, x + (m0 - q) * bt, d * bt * .92, m + oct, v * g)
        if basse: N('basse', x, bt * .8, f if k % 2 == 0 else f + 7, 92 * basse); N('cuatro', x + bt / 2, .14, (f + 24, f + 28, f + 31), 54)
        if perc: B(x, KICK, 92 * perc) if k % 2 == 0 else B(x, 39, 70 * perc); B(x + bt / 2, 54, 52 * perc)
        k += 1
# peur : drones graves, grappes de violons, boîte à musique
def boite(a, L, v=66, e=.42): [N('vibra', a + e * k, 1.2, m, v) or N('harpe', a + e * k, 1.0, m + 12, v - 14) for k, m in enumerate(L) if m]
def drone(a, d, v=84): N('celli', a, d, (26, 33), v); N('choeur', a, d, (38, 39), v - 14)
def grappe(a, d, v=112): N('trem', a, d, (74, 75, 76, 80, 81), v); N('cordes', a, d, (86, 87, 88, 92), v); N('hit', a, .8, (26, 38, 50), 127); N('cuivre', a, d * .8, (38, 39, 44), v); B(a, (KICK, CR), 122)
# valse de salon 1912 (sol mineur), jouée de travers : le thème du steward
VAL = [(0, 74, 1.5), (1.5, 73, .5), (2, 74, 1), (3, 79, 2), (5, 77, 1), (6, 75, 1.5), (7.5, 74, .5), (8, 72, 1), (9, 74, 3), (12, 70, 1.5), (13.5, 69, .5), (14, 70, 1), (15, 75, 2), (17, 74, 1), (18, 72, 1), (19, 70, 1), (20, 69, 1), (21, 67, 3)]
def valse(a, b, bt=.30, v=78, faux=0, i='piano'):
    for q, n0, d in VAL:
        if a + q * bt < b - .1: N(i, a + q * bt, d * bt * .95, n0 + (1 if faux and rng.random() < .22 * faux else 0), v); N('vibra', a + q * bt, .3, n0 + 12, v - 22)
    for k, x in enumerate(np.arange(a, b - .1, bt)):
        c0 = ((43, 58, 62), (43, 58, 62), (48, 60, 63), (43, 58, 62), (39, 58, 63), (39, 58, 63), (50, 60, 66), (43, 58, 62))[k // 3 % 8]
        N('pizz', x, .2, c0[0] if k % 3 == 0 else c0[1:], v - (6 if k % 3 == 0 else 18))
def tribu(a, b, e=.34, v=88):
    for k, x in enumerate(np.arange(a, b - .05, e)): N('taiko', x, .3, (38, 45, 41, 45)[k % 4], v if k % 4 == 0 else v - 24); k % 2 and N('bois', x, .1, 60 + 5 * (k % 3), v - 30)
def voleur(a, v=62): [N('flute', a + .36 * k, .34, m, v) for k, m in enumerate((74, 75, 78, 75, 74, 69))]
def tic(a, b, e=.5, v=88):
    for k, x in enumerate(np.arange(a, b, e)): B(x, RIM, v if k % 2 == 0 else v - 20)
# la course
DH, EB, GM, CMI = (50, 57, 62, 66), (51, 58, 63, 67), (43, 55, 58, 62), (48, 55, 60, 63); br_ = .345
TH = [(0, 81, 1), (1, 79, .5), (1.5, 78, .5), (2, 75, 1), (3, 78, .5), (3.5, 79, .5), (4, 82, 1.5), (5.5, 81, .5), (6, 79, .5), (6.5, 78, .5), (7, 75, 1), (8, 79, .5), (8.5, 81, .5), (9, 82, 1), (10, 86, 1), (11, 84, .5), (11.5, 82, .5), (12, 81, 1), (13, 78, .5), (13.5, 75, .5), (14, 74, 1.8)]
def rock(T0, n0, n1, v=1., lead=1):
    for q, m, d in TH:
        for c in range(n0 // 16, n1 // 16 + 1):
            p = q + 16 * c
            if n0 <= p < n1 and lead: a = T0 + (p - n0) * br_; d2 = min(d, n1 - p); N('zorna', a, d2 * br_, m, 100 * v); N('lead', a, d2 * br_, m, 100 * v); N('cordes', a, d2 * br_, (m, m + 12), 98 * v)
    for q in range(n0, n1):
        c = (DH, EB, GM, DH)[q // 4 % 4]; a = T0 + (q - n0) * br_
        if q % 4 == 0: N('choeur', a, min(4, n1 - q) * br_, [m + 12 for m in c[1:]], 92 * v); B(a, CR, 108)
        for h in (0, .5): [N(g, a + h * br_, br_ * .47, (c[0] - 12, c[0] - 5, c[0]), 106 * v) for g in ('gtrG', 'gtrD')]; N('basse', a + h * br_, br_ * .45, c[0] - 12, 110); B(a + h * br_, 54, 74)
        B(a, KICK, 112); (q % 2) and B(a, SN, 116); (q % 4 == 2) and B(a + .75 * br_, KICK, 100); (q % 4 == 3) and [B(a + h * br_, T1, 80) for h in (.5, .75)]
def dehors(a, b, e=.21, v=92):      # la démarche de L'Hadja : derbouka, oud (guitare nylon), clarinette/zorna moqueuse
    air = (62, 63, 66, 67, 69, 67, 66, 63, 62, None, 62, 66, 63, None, 62, None)
    for k, x in enumerate(np.arange(a, b - .05, e)):
        q = k % 16; m = air[q]; m and N('cuatro', x, e * .9, m, v); q % 4 == 0 and N('pizz', x, .3, (38, 45), v - 6) ; q % 4 == 2 and N('pizz', x, .2, (54, 57), v - 22); q % 8 in (0, 3) and N('taiko', x, .3, 45, v - 18); q % 2 and B(x, 54, 50); q % 8 in (2, 6) and B(x, 39, 58)
        q == 0 and N('basse', x, e * 3, 38, v)
MAR = [('zorna', 1.), ('qanun', .8)]
# salle d'attente : bossa d'ascenseur un peu fausse (vibraphone, rhodes, contrebasse)
def attente(a, b, v=66, e=.36):
    ch = ((50, 60, 65, 69), (55, 59, 65, 69), (48, 59, 64, 67), (45, 58, 61, 67)); air = (76, None, 74, 72, None, 71, 72, None, 74, None, 71, None, 69, 67, None, None)
    for k, x in enumerate(np.arange(a, b - .05, e)):
        c = ch[k // 4 % 4]; m = air[k % 16]; m and N('vibra', x, e * 1.6, m + (1 if k % 16 == 9 else 0), v + 8); k % 4 in (0, 3) and N('rhodes', x, e * 1.2, c[1:], v - 10); k % 4 in (0, 2, 3) and N('pizz', x, .3, c[0] - 12 + (7 if k % 4 == 2 else 0), v + 6); B(x, 54, 34); k % 4 == 2 and B(x, RIM, 48)
# bureau : marche administrative absurde (basson = celli, xylophone = vibra, machine à écrire)
def bureau(a, b, v=70, e=.24, faux=0):
    air = (62, None, 65, 62, 69, None, 68, 69, 70, None, 69, 65, 61, None, 62, None); bs = (38, 45, 38, 45, 43, 38, 37, 45)
    for k, x in enumerate(np.arange(a, b - .05, e)):
        q = k % 16; m0 = air[q]; m0 and (N('vibra', x, .2, m0 + 12 + (1 if faux and q == 9 else 0), v + 6), N('pizz', x, .16, m0, v)); k % 2 == 0 and N('celli', x, e * .8, bs[k // 2 % 8], v + 8); k % 2 and N('pizz', x, .12, (57, 62, 65), v - 20); B(x, RIM, 40 if k % 4 else 62)
# montée vers le chaos : ostinato de cordes, tambours, cuivres (ré mineur, .172 s la croche)
def assaut(a, b, v=100, e=.172, mel=1):
    ch = ((38, 50, 57, 62, 65), (34, 46, 58, 62, 65), (41, 53, 57, 60, 65), (36, 48, 55, 60, 64)); th = ((0, 74, 3), (3, 77, 3), (6, 76, 2), (8, 74, 3), (11, 70, 3), (14, 72, 2), (16, 81, 4), (20, 79, 2), (22, 77, 2), (24, 76, 5), (29, 72, 3))
    for k, x in enumerate(np.arange(a, b - .05, e)):
        c = ch[k // 8 % 4]; N('cordes', x, e * .85, c[2 + (0, 1, 2, 1)[k % 4]] + 12, v - 8); k % 2 == 0 and N('basse', x, e * 1.8, c[0], v); k % 4 == 0 and B(x, KICK, v + 8); k % 8 == 4 and B(x, (SN, 39), v + 6); B(x, HH, 58 if k % 2 else 76); k % 8 == 6 and B(x, KICK, v - 8); k % 8 in (0, 3, 6) and N('taiko', x, .2, 38 + 7 * (k % 2), v)
        if k % 8 == 0: N('choeur', x, e * 7.6, c[1:4], v - 6); [N(g, x, e * 7.2, (c[0], c[0] + 7, c[0] + 12), v) for g in ('gtrG', 'gtrD')]; k % 32 == 0 and B(x, CR, 112)
        for q, m0, d0 in th:
            if mel and q == k % 32: N('cuivre', x, d0 * e * .95, (m0 - 12, m0), v); N('zorna', x, d0 * e * .95, m0, v - 4); N('lead', x, d0 * e * .95, m0, v - 8)
def coup(a, v=124): N('hit', a, 1., (26, 38, 50), v); N('cuivre', a, .7, (38, 44, 50), v - 10); B(a, (KICK, CR), v)
metro = lambda a, b, v=78, e=.155: [(N('celli', x, e * .9, (38, 38, 45, 38, 41, 38, 44, 45)[k % 8], v), k % 2 == 0 and N('pizz', x, .12, (50, 57, 53, 56)[k // 2 % 4], v - 6), k % 4 == 0 and B(x, KICK, v), k % 4 == 2 and B(x, RIM, v - 14), B(x, 54, 46 if k % 2 else 60)) for k, x in enumerate(np.arange(a, b - .05, e))]      # ostinato de train
coup(.03, 110); N('trem', .1, 1.35, (74, 75, 81), 92); N('celli', 0, 1.45, (26, 27), 92); N('celli', 1.5, 1.0, (26, 33), 80); grappe(2.84, .98, 126); [N('pizz', 4.0 + .28 * q, .2, m0, 88) for q, m0 in enumerate((62, 57, 58, 54, 57, 50))]
N('choeur', 5.7, 1.85, (50, 57, 62, 65), 104); N('cor', 5.7, 1.85, (38, 50, 57), 104); metro(5.7, 9.4, 86); coup(6.92, 112); N('trem', 7.6, 1.7, (62, 68, 69), 74); boite(9.45, (74, 73, 69, 68), 66, .36); drone(9.4, 1.45, 72); dehors(10.95, 13.9, .21, 84); N('vibra', 13.12, .8, (81, 86), 84); coup(14.32, 122); N('trem', 14.3, 1.2, (74, 75, 80), 108)
drone(15.6, 2.2, 98); metro(15.6, 17.8, 96); N('cuivre', 15.7, 1.9, (38, 39, 45), 100); [N('pizz', 17.95 + .28 * q, .2, m0, 88) for q, m0 in enumerate((62, 57, 58, 54, 57, 50, 54))]; coup(20.98, 127); N('choeur', 20.98, 1.1, (62, 66, 69, 74), 116); assaut(21.3, 27.88, 108, .172); [coup(x, 104) for x in (22.3, 22.7)]
[N('hit', 28.70 + .13 * q, .25, (38 - q, 50 - q), 112) for q in range(5)]; attente(30.2, 33.7, 64); N('celli', 33.75, .4, (26, 27), 104); coup(34.18, 124); N('trem', 34.2, .9, (74, 75, 81), 108)
coup(35.72, 127); drone(35.2, 1.8, 108); N('choeur', 35.7, 1.3, (50, 51, 57), 114); [N('taiko', 35.2 + .29 * q, .3, (38, 45), 104) for q in range(6)]; assaut(37.0, 41.15, 106, .172); coup(41.22, 120); N('celli', 41.95, 1.4, (26, 33, 38), 98); N('trem', 41.95, .62, (69, 70, 75), 92); coup(42.62, 118)
[N('piano', 43.45 + .34 * q, .9, m0, 72) for q, m0 in enumerate((74, 72, 69))]; [N('piano', 44.6 + .42 * q, .9, m0, 62) for q, m0 in enumerate((70, 69, 65, 62))]; N('celli', 45.6, 1.85, (26, 33), 100); N('trem', 46.1, 1.36, (74, 75, 80), 96); coup(47.5, 127); N('choeur', 47.5, 1.5, (50, 57, 62, 65), 122); N('cuivre', 47.5, 1.4, (38, 50, 57), 116); [N('taiko', 47.5 + .172 * q, .2, (38, 45)[q % 2], 96) for q in range(9)]; assaut(49.0, 50.85, 114)
coup(50.92, 118); drone(51.0, 2.0, 110); coup(51.85, 127); N('cuivre', 51.85, 1.1, (38, 39, 45, 50), 118); N('choeur', 53.0, 1.8, (50, 57, 62), 110); metro(53.0, 56.25, 106, .13); N('cuivre', 54.8, 1.4, (38, 44, 50, 51), 118); N('choeur', 56.45, 1.1, (62, 65, 69), 96)
coup(57.62, 127); N('choeur', 57.62, 1.8, (62, 66, 69, 74), 124); assaut(57.9, 61.15, 104, .172, 1); [N('pizz', 61.3 + .2 * q, .2, m0, 88) for q, m0 in enumerate((74, 69, 66, 62, 57, 50))]
fete(62.6, 64.35, [('zorna', 1.), ('cordes', .9), ('cuivre', .7)], 100); [N('pizz', 64.6 + .30 * q, .2, m0, 78) for q, m0 in enumerate((62, 57, 58, 54, 57, 50))]; dehors(66.35, 67.65, .21, 86); boite(67.8, (74, 73, 69, 68, 65), 60, .40); dehors(70.05, 72.0, .21, 84); [N('pizz', 72.15 + .30 * q, .2, m0, 80) for q, m0 in enumerate((50, 57, 51, 56))]; N('celli', 74.1, 1.25, (26, 27, 38), 110); N('trem', 74.1, 1.25, (74, 75, 80, 81), 108); [N('taiko', 74.12 + .15 * q, .2, (38, 45)[q % 2], 80 + 5 * q) for q in range(8)]; coup(75.34, 124)
SIL = [(2.74, 2.83), (5.62, 5.69), (10.86, 10.95), (15.5, 15.6), (20.86, 20.97), (27.86, 28.68), (30.0, 30.2), (33.62, 33.75), (41.14, 41.21), (43.30, 43.42), (47.38, 47.49), (56.26, 56.44), (57.50, 57.61), (62.5, 62.6), (67.6, 67.75), (73.95, 74.1)]
NIV = [(0, .16), (1.6, .10), (2.84, .20), (3.9, .10), (5.7, .15), (7.6, .13), (9.4, .10), (11, .09), (14.3, .18), (15.6, .16), (17.9, .10), (20.9, .19), (27.8, .19), (28.7, .16), (30.2, .09), (33.6, .10), (34.2, .19), (41.2, .20), (42, .13), (43.5, .10), (45.5, .10), (47.5, .21), (50.9, .20), (56.2, .20), (56.5, .10), (57.6, .22), (61, .17), (62.6, .17), (64.4, .09), (67.7, .08), (70, .10), (72, .09), (74.1, .17), (75.6, .16)]
NIV.sort(key=lambda e: vers(e[0]))
# ---- rendu piste par piste
d = tempfile.mkdtemp(); n = int(FIN * R)
def rend(k):
    if not E[k]: return np.zeros((n, 2))
    ch = 9 if k in ('bat', 'orch') else 0; pr, pan = INS.get(k, (16 if k == 'bat' else 48, 64)); ev = []
    for a, du, m, v in E[k]: ev += [(a, 1, m, v), (a + du, 0, m, 0)]
    mf = mido.MidiFile(ticks_per_beat=1000); tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=1000000)); tr.append(mido.Message('program_change', channel=ch, program=pr)); tr.append(mido.Message('control_change', channel=ch, control=10, value=pan)); T = 0
    for a, on, m, v in sorted(ev, key=lambda e: (e[0], e[1])): x = round(a * 1000); tr.append(mido.Message('note_on', channel=ch, note=m, velocity=v, time=x - T)); T = x
    mf.save(f'{d}/{k}.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.5', '-o', 'synth.reverb.room-size=.55', '-o', 'synth.reverb.level=.35', '-r', str(R), '-F', f'{d}/{k}.wav', SF, f'{d}/{k}.mid'], check=True, capture_output=True)
    w = wave.open(f'{d}/{k}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2) / 32768; o = np.zeros((n, 2)); m = min(n, len(x)); o[:m] = x[:m]; return o
from concurrent.futures import ThreadPoolExecutor
P = dict(zip(E, ThreadPoolExecutor(4).map(rend, E))); X = np.zeros((n, 2))
for k, x in P.items(): a = np.abs(x).max(1); X += x * (G[k] * .16 / (np.sqrt(np.mean(x[a > .02] ** 2)) + 1e-9) * .35 if (a > .02).any() else 0)
t = np.arange(n) / R
for a, b in SIL: a, b = vers(a), vers(a) + b - a; X *= np.where((t > a) & (t < b), .06, 1)[:, None]      # silences nets
# niveau : régulier d'une scène à l'autre, puis baissé sous les voix
niv = np.interp(t, [vers(a) for a, _ in NIV], [b for _, b in NIV])
def rms(x, s): m = int(s * R); c = np.cumsum(np.r_[0, (x ** 2).mean(1)]); i = np.arange(n); a, b = np.maximum(0, i - m // 2), np.minimum(n, i + m // 2); return np.sqrt((c[b] - c[a]) / (b - a) + 1e-10)
X *= (niv / np.maximum(rms(X, 2.4), .012))[:, None]; X = np.tanh(X * 1.6) / 1.6
Q = np.load(sys.argv[2]); K = np.repeat(Q[2], 4)[:n]; K = np.pad(K, (0, n - len(K)), constant_values=99); par = K < 90; cib = .17 * 10 ** (-np.where(K < 10, 12, 17) / 20); g = np.where(par, np.minimum(1, cib / np.maximum(rms(X, .25), 1e-4)), 1.); q = 441; g = g[::q]; w = 10; pd = np.r_[np.ones(w), g, np.ones(w)]; g = np.array([pd[i:i + 2 * w + 1].min() for i in range(len(g))]); y = 1.; o = []
for v in g: y += (v - y) * (.4 if v < y else .06); o.append(y)
X *= np.interp(np.arange(n), np.arange(len(o)) * q, o)[:, None]
w = wave.open(sys.argv[1]); s = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; s = np.pad(s, (0, max(0, n - len(s))))[:n]; Y = s[:, None] * .97 + X; Y[-4000:] *= np.linspace(1, 0, 4000)[:, None]
def ecrit(f, y): w = wave.open(f, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y / max(1, np.abs(y).max()), -1, 1) * 32767).astype(np.int16).tobytes())
ecrit(sys.argv[3], Y)
if len(sys.argv) > 4: ecrit(sys.argv[4], X)
v = np.repeat(Q[1], 4)[:n]; v = np.pad(v, (0, n - len(v))); r0, r1 = rms(np.stack([v, v], 1), .3), rms(X, .3)
for a in range(0, int(FIN), 5): z = (t >= a) & (t < a + 5); p = z & par & (r0 > .05); print(a, 'musique %.3f' % np.sqrt(np.mean(X[z] ** 2)), 'écart voix/musique %.1f dB' % np.median(20 * np.log10(r0[p] / r1[p])) if p.any() else '')
