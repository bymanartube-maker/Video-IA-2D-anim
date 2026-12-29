# Khalti ép. 01 : la poupée à 2 euros. Musique originale façon anime, calée sur le montage (temps en secondes de la vidéo finale).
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
# accroche : sous le lit
N('trem', 100, 2.7, (62, 63), 78); N('celli', 100, 3.4, (26, 38), 96); boite(100.05, (74, 81, 80, 77, 76, 74), 60, .42); N('trem', 101.35, 2.1, (74, 75), 74); N('trem', 102.2, 1.25, (80, 81), 84); N('hit', 102.2, .4, (26, 38), 96)
grappe(103.55, .68, 126)
[N('pizz', 106.85 + .30 * k0, .2, m, 96) for k0, m in enumerate((62, 57, 58, 54, 57, 50, 54, 50))]; N('hit', 109.1, .4, (38, 50, 62), 100)
def dehors(a, b, e=.21, v=92):      # la démarche de Khalti : derbouka, oud (guitare nylon), clarinette/zorna moqueuse
    air = (62, 63, 66, 67, 69, 67, 66, 63, 62, None, 62, 66, 63, None, 62, None)
    for k, x in enumerate(np.arange(a, b - .05, e)):
        q = k % 16; m = air[q]; m and N('cuatro', x, e * .9, m, v); q % 4 == 0 and N('pizz', x, .3, (38, 45), v - 6) ; q % 4 == 2 and N('pizz', x, .2, (54, 57), v - 22); q % 8 in (0, 3) and N('taiko', x, .3, 45, v - 18); q % 2 and B(x, 54, 50); q % 8 in (2, 6) and B(x, 39, 58)
        q == 0 and N('basse', x, e * 3, 38, v)
from montage import ACC
if not ACC:
    dehors(7.25, 17.95); [N('zorna', 10.0 + .21 * k0, .19, m, 60) for k0, m in enumerate((74, 75, 78, 75, 74, 72, 70, 69))]; N('vibra', 18.12, 1.2, (74, 78, 81), 90)
    N('trem', 18.9, 3.0, (62, 63), 70); N('celli', 18.9, 3.0, (26, 38), 92); boite(19.0, (74, 81, 80, 77, 76, 74, 73), 62, .42); N('hit', 19.5, .6, (26, 38), 90); [N('pizz', 22.0 + .34 * k0, .2, m, 92) for k0, m in enumerate((62, 57, 58, 54, 57, 50, 54, 50))]; N('pizz', 25.18, .3, (38, 50), 96)
    drone(25.7, 7.2, 82); boite(25.75, (74, None, 81, 80, None, 77, 76, None, 74, 73, None, 69), 52, .60); N('trem', 28.8, 4.0, (74, 75), 66); [N('taiko', x, .4, (38, 45), 104) for x in (28.8, 29.55, 30.2)]; N('trem', 31.4, 1.55, (80, 81), 80)
    grappe(33.80, .85, 122); [N('pizz', 35.0 + .30 * k0, .2, m, 94) for k0, m in enumerate((62, 57, 58, 54, 57, 50, 54, 50))]
    N('celli', 37.5, 3.1, (26, 33, 38), 108); N('choeur', 37.5, 3.1, (50, 51, 57), 100); N('cuivre', 38.62, 1.9, (38, 45, 50), 104); [N('taiko', 37.55 + .17 * k0, .2, (38, 45)[k0 % 2], 84 + k0) for k0 in range(18)]; [N('trem', 37.5 + .27 * k0, .27, 62 + k0 * 2, 96) for k0 in range(4)]; N('hit', 38.62, .8, (26, 38), 118)
    dehors(40.66, 43.1, .19, 98); [N('trem', 43.2 + .1 * k0, .12, 62 + k0 * 3, 100) for k0 in range(9)]; N('cuivre', 43.2, .85, (38, 45), 100)
    N('trem', 47.0, 2.0, (62, 63), 78); N('celli', 47.0, 2.0, (26, 38), 104); [N('taiko', x, .4, (38, 45), 96 + 4 * k0) for k0, x in enumerate((47.95, 48.45, 48.75))]
    N('celli', 49.0, 3.2, (26, 38), 108); N('choeur', 49.0, 3.2, (50, 57, 62), 92); [N('taiko', 49.0 + .42 * k0, .4, (38, 45), 108) for k0 in range(8)]; [N('shami', 49.1 + .21 * k0, .2, m, 98) for k0, m in enumerate((50, 50, 57, 56, 57, 62, 63, 62, 57, 56, 54, 51, 50))]; [N('pizz', 52.45 + .33 * k0, .2, m, 88) for k0, m in enumerate((69, 66, 63, 62))]
    rock(53.86, 0, 14, 1.); N('hit', 58.72, 1.0, (26, 38, 50), 127); B(58.72, (KICK, CR), 124)
    pose_(59.5, 63.15, .30, .9); dehors(64.76, 67.0, .19, 96); boite(63.25, (74, 81, 80, 77), 56, .36); N('hit', 67.02, .4, (38, 50, 62), 112); N('pizz', 67.02, .3, (38, 50), 116)
SIL = [(103.42, 103.54), (104.22, 105.15), (105.3, 105.7)]; NIV = [(100, .11), (102.5, .10), (102.8, .035), (103.45, .035), (103.55, .22), (104.2, .18), (104.4, .07), (106.8, .09), (109.5, .09)]
if not ACC: SIL += [(18.0, 18.10), (24.75, 25.16), (32.9, 33.79), (44.15, 46.95), (58.40, 58.71), (59.1, 59.48), (64.5, 64.74)]; NIV += [(7.2, .11), (18.5, .10), (18.9, .09), (25.7, .09), (33.7, .10), (33.8, .20), (34.6, .16), (34.9, .09), (37.5, .15), (40.5, .15), (40.7, .11), (43.2, .13), (47, .10), (49, .14), (53.7, .13), (53.9, .17), (58.7, .20), (59.5, .11), (63.2, .08), (64.8, .11), (67.4, .11)]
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
