# L'Hadja ép. 02 : ticket 48. Musique originale façon anime, calée sur le montage (temps en secondes de la vidéo finale).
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
N('trem', 0, 2.5, (62, 63), 64); [N('pizz', .1 + .31 * q, .2, m, 92) for q, m in enumerate((50, 57, 54, 51, 50, 57, 54, 51))]; N('hit', 2.68, .6, (38, 50), 100); N('trem', 3.9, .95, (74, 75, 80), 86); [N('pizz', 5.0 + .30 * q, .2, m, 90) for q, m in enumerate((62, 57, 58))]; N('hit', 6.03, .6, (26, 38, 50), 122)
N('choeur', 6.65, 1.8, (50, 57, 62), 100); [N('taiko', 6.65 + .23 * q, .2, (38, 45)[q % 2], 88) for q in range(8)]; dehors(8.5, 10.35, .21, 104); N('cuivre', 8.5, 1.8, (38, 45, 50), 96)
[N('pizz', 11.0 + .42 * q, .2, m, 70) for q, m in enumerate((62, 57, 58, 54, 57, 50))]; attente(14.3, 21.85, 66)
N('celli', 21.9, 1.5, (26, 33), 90); N('trem', 22.4, 1.25, (74, 75), 92); grappe(23.70, 1.35, 124); [N('pizz', 25.3 + .30 * q, .2, m, 90) for q, m in enumerate((62, 57, 58, 54))]
tic(26.75, 28.55, .30, 84); N('trem', 26.75, 1.9, (62, 63), 84); N('hit', 28.70, .9, (26, 38, 50), 124); N('cuivre', 28.70, .9, (38, 44, 50), 112); N('trem', 29.9, 1.5, (74, 75, 81), 100); [N('taiko', 29.95 + .19 * q, .2, (38, 45)[q % 2], 88 + 3 * q) for q in range(8)]
N('hit', 31.62, 1.1, (26, 38, 50), 127); N('choeur', 31.6, 1.3, (50, 51, 57), 110); rock(32.9, 0, 13, 1.); N('hit', 37.96, .5, (26, 38), 118); N('hit', 38.77, .5, (26, 38), 118); N('celli', 38.0, 1.9, (26, 38), 88); [N('pizz', 39.4 + .22 * q, .2, m, 84) for q, m in enumerate((62, 57, 58, 54, 57, 50))]
N('celli', 41.0, 1.75, (26, 33, 38), 106); N('choeur', 41.0, 1.75, (50, 57, 62), 98); [N('taiko', 41.2 + .19 * q, .2, (38, 45)[q % 2], 82 + 4 * q) for q in range(8)]; N('hit', 42.8, 1.1, (26, 38, 50), 127); N('choeur', 42.8, 1.6, (62, 66, 69, 74), 112); fete(42.95, 49.35, [('qanun', 1.), ('zorna', .55)], 92)
[N('taiko', 49.75 + .16 * q, .2, (38, 45)[q % 2], 92) for q in range(4)]; N('hit', 50.42, 1.1, (26, 38, 50), 127); drone(50.45, 4.6, 108); N('cuivre', 50.45, 2.6, (38, 39, 45, 50), 114); N('choeur', 51.4, 2.2, (50, 51, 57), 104); [N('taiko', 50.5 + .42 * q, .4, (38, 45), 108) for q in range(8)]; N('hit', 54.12, .6, (38, 50), 112)
N('trem', 55.1, 2.0, (86, 87), 62); N('celli', 55.1, 2.4, (26,), 88)
N('hit', 57.72, 1.2, (26, 38, 50), 127); N('choeur', 57.72, 2.4, (50, 57, 62, 66), 118); rock(57.72, 0, 7, 1., 0); [N('cuivre', 57.72 + .62 * q, .6, c, 112) for q, c in enumerate(((50, 57, 62), (51, 58, 63), (54, 58, 66), (55, 62, 67)))]; rock(60.2, 0, 8, 1.); N('hit', 62.75, .6, (26, 38), 120)
[N('pizz', 63.15 + .19 * q, .2, m, 90) for q, m in enumerate((62, 61, 62, 63, 62, 61))]
rock(64.6, 0, 4, 1., 0); N('choeur', 64.6, 1.6, (62, 66, 69, 74), 120); N('trem', 64.6, 1.6, (74, 78, 81), 110); [N('taiko', 64.65 + .115 * q, .1, (38, 45)[q % 2], 74 + 3 * q) for q in range(13)]; N('hit', 67.30, 1.4, (26, 38, 50, 62), 127); B(67.30, (KICK, CR), 127); N('choeur', 67.3, 1.1, (62, 66, 69, 74), 122); N('cuivre', 67.3, 1.1, (50, 57, 62), 120)
fete(68.55, 70.9, [('zorna', 1.), ('cordes', .9), ('cuivre', .7)], 108)
attente(71.0, 75.85, 62); N('trem', 75.95, 1.1, (74, 75, 80), 104); N('celli', 75.95, 1.1, (26, 38), 104); attente(77.1, 79.62, 64)
SIL = [(2.50, 2.67), (3.78, 3.9), (5.9, 6.02), (10.38, 11.0), (21.80, 21.9), (23.52, 23.69), (25.05, 25.3), (28.55, 28.69), (31.45, 31.61), (37.42, 37.5), (42.68, 42.79), (49.42, 49.7), (54.6, 55.1), (57.58, 57.71), (62.98, 63.15), (64.20, 64.60), (66.20, 67.29), (70.92, 71.0), (75.8, 75.95), (77.0, 77.1), (79.62, 81.3)]
NIV = [(0, .11), (2.6, .13), (3.9, .10), (6.0, .15), (6.6, .14), (10.3, .15), (11, .07), (14.3, .10), (21.9, .12), (23.6, .14), (23.7, .22), (25.0, .14), (25.3, .09), (26.7, .11), (28.7, .16), (31.5, .16), (32.9, .19), (37.4, .18), (38, .13), (41, .14), (42.8, .18), (49.5, .16), (50.4, .20), (53.7, .15), (55.1, .08), (57.6, .10), (57.7, .20), (62.9, .19), (63.2, .10), (64.6, .19), (67.3, .22), (68.5, .20), (70.9, .16), (71, .09), (75.9, .14), (77.1, .08), (81.3, .08)]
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
