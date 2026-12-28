# 60 secondes : Préhistoire. Musique originale façon anime, calée sur le montage (temps en secondes de la vidéo finale).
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
drone(0, 3.2, 94); N('trem', .3, 1.2, (62, 63), 84); N('trem', 1.5, 1.6, (74, 75, 80), 100); [N('taiko', a0, .4, 38, 92 + 6 * k) for k, a0 in enumerate((.35, 1.1, 1.9, 2.5, 2.8, 3.0))]; grappe(3.22, .68)
[N('pizz', 4.0 + k * .28, .2, m, 98) for k, m in enumerate((62, 57, 58, 54))]; N('hit', 4.32, .5, (38, 50), 100)
N('cor', 5.25, 1.5, (50, 57, 62), 104); N('choeur', 5.25, 3.2, (62, 66, 69), 92); N('cordes', 5.25, 3.2, (62, 69, 74), 88); [N('harpe', 5.3 + .10 * k, .8, m, 84) for k, m in enumerate((50, 57, 62, 66, 69, 74, 78, 81))]
def tribu(a, b, e=.34, v=88):
    for k, x in enumerate(np.arange(a, b - .05, e)): N('taiko', x, .3, (38, 45, 41, 45)[k % 4], v if k % 4 == 0 else v - 24); k % 2 and N('bois', x, .1, 60 + 5 * (k % 3), v - 30)
def voleur(a, v=62): [N('flute', a + .36 * k, .34, m, v) for k, m in enumerate((74, 75, 78, 75, 74, 69))]
def tic(a, b, e=.5, v=88):
    for k, x in enumerate(np.arange(a, b, e)): B(x, RIM, v if k % 2 == 0 else v - 20)
tribu(9.3, 10.7); [N('hit', a0, .5, (26, 38), 104 + 4 * k) for k, a0 in enumerate((10.82, 11.32, 11.82))]; drone(10.9, 8.0, 96); N('cor', 12.4, 1.9, (38, 44, 50), 112); N('trem', 14.7, 2.2, (62, 63, 69), 88); [N('pizz', 17.1 + k * .30, .2, m, 88) for k, m in enumerate((50, 57, 51, 58, 50, 54))]; [N('pizz', 19.1 + k * .28, .2, m, 92) for k, m in enumerate((62, 57, 58, 54, 57))]
drone(20.6, 6.0, 92); voleur(20.7, 58); N('trem', 22.0, 4.4, (74, 75), 80); [N('hit', a0, .5, (26, 38, 50), 108) for a0 in (24.3, 25.1, 25.9)]; tic(24.3, 26.6, .4, 80); N('cuivre', 26.65, 1.4, (38, 39, 44), 110); N('choeur', 26.65, 3.0, (50, 51, 57), 100); voleur(28.55, 70)
tribu(29.85, 32.4, .30, 104); N('basse', 29.85, 2.4, 38, 96); boite(32.6, (74, 81, 80, 77), 58, .36)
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
grappe(34.22, .72); tribu(35.1, 40.2, .27, 112); N('celli', 35.1, 5.0, (38, 45), 104); N('trem', 35.1, 1.5, (69, 70, 75), 100); [N('cuivre', a0, .3, (50, 51), 100) for a0 in (35.1, 35.9, 36.7, 37.5, 38.3)]
N('hit', 41.72, 1.2, (26, 38, 50), 127); N('cor', 41.72, 1.4, (38, 45, 50, 57), 120); N('choeur', 41.72, 1.4, (62, 66, 69, 74), 112); rock(43.0, 0, 13, 1.08); [N('hit', a0, .5, (26, 38, 50), 122) for a0 in (43.34, 43.84)]; N('hit', 48.25, 1.0, (26, 38, 50), 127); N('choeur', 47.4, .9, (62, 69, 74), 108)
[N('pizz', 51.4 + k * .28, .2, m, 98) for k, m in enumerate((62, 57, 58, 54, 57, 50, 57, 62))]; [N('pizz', 49.9 + k * .3, .2, m, 80) for k, m in enumerate((62, 57, 58, 54))]; drone(54.0, 6.0, 94); voleur(54.1, 60); N('trem', 57.6, 2.4, (62, 63, 69), 94); boite(56.1, (74, 81, 80, 77, 76, 73), 56, .45); grappe(60.12, 1.2)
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
for a, b in ((3.1, 3.22), (34.05, 34.22), (40.3, 41.7), (48.55, 49.1), (59.9, 60.12)): a, b = vers(a), vers(a) + b - a; X *= np.where((t > a) & (t < b), .06, 1)[:, None]      # silences nets
# niveau : régulier d'une scène à l'autre, puis baissé sous les voix
NIV = [(0, .11), (3.1, .13), (3.25, .18), (3.95, .10), (4.1, .08), (5.2, .13), (6.8, .10), (8.6, .09), (10.7, .12), (14.5, .11), (15.0, .08), (19.0, .09), (20.6, .09), (24.2, .11), (26.6, .13), (28.5, .09), (29.8, .13), (32.4, .09), (34.0, .10), (34.25, .18), (35.0, .13), (36.7, .11), (40.2, .10), (41.7, .17), (43.0, .15), (48.2, .15), (48.6, .10), (49.3, .06), (51.4, .08), (53.6, .08), (54.2, .08), (57.5, .10), (59.8, .11), (60.15, .18), (62.0, .16)]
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
