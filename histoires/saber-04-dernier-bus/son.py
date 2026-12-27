# Son de Saber 04 (synthèse + voix) : python3 son.py sortie.wav bus.npy
import sys
from montage import vers, FIN
D9 = FIN; src = open('../_test-baston/son.py').read(); exec(src[:src.index('# musique')].replace('D = 31.2', f'D = {D9}')); exec(src[src.index('def crac('):src.index('crac(.13')]); rz = np.random.default_rng(3); exec(src[src.index('def eclairs('):src.index('eclairs(14.0')])
POSE, DIRE = pose, dire   # à partir d'ici, tous les temps sont en « temps scène » (voir montage.py)
def pose(s, at, g=1.): POSE(s, vers(at), g)
def dire(s, at, g=1., e=13.): DIRE(s, vers(at), g, e)
BASE = voix; voix = lambda f, a=0, b=99, fin=.04: BASE('voix/' + f + '.wav', a, b, fin)
def rev(s, d=1.6, g=.35, lo=300, hi=6000): x = u(d); h = bp(rng.standard_normal(len(x)), lo, hi) * np.exp(-x * 4.2 / d); L = len(s) + len(h); w = np.fft.irfft(np.fft.rfft(s, 2 * L) * np.fft.rfft(h, 2 * L))[:L]; w *= g * np.abs(s).max() / np.abs(w).max(); w[:len(s)] += s; return w
def nappe(a, b, notes, g): d = b - a; x = u(d); e = np.minimum(1, x / .5) * np.minimum(1, (d - x) / .15); pose(sum(np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * x + .8 * np.sin(2 * np.pi * (.21 + .07 * i) * x)) for i, m in enumerate(notes)) * e, a, g)
def tonnerre(a, g=.8, d=1.8): x = u(d); pose(br(d, 25, 260) * np.minimum(1, x / .03) * np.exp(-x * 2.2), a, g); pose(br(.25, 400, 6000) * np.exp(-u(.25) * 18), a, g * .4)
def goutte(a, g=.5): x = u(.30); pose(np.sin(2 * np.pi * np.cumsum(700 + 900 * (x / .30) ** 2) / R) * np.sin(np.pi * x / .30) ** 2, a, g)
def verre_(a, g=1., n0=22):
    pose(br(.35, 2500, 13000) * np.exp(-u(.35) * 14), a, g)
    for i in range(n0): f = rng.uniform(2600, 7800); x = u(.22); pose(np.sin(2 * np.pi * f * x) * np.exp(-x * rng.uniform(18, 45)), a + rng.exponential(.14), g * rng.uniform(.08, .28))
verre_note = lambda: sum(np.sin(2 * np.pi * f * u(1.2)) * np.exp(-u(1.2) * q) for f, q in ((2093, 3), (2637, 4), (3136, 4), (4186, 6), (5274, 7)))
def montee(a, d, g, f0=90, f1=900): x = u(d); m = x / d; pose(np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * m ** 2) / R) * m * .35 + br(d, 300, 7000) * m ** 3 * .5, a, g)
def ambiance(a, b, f):      # f(durée) : son continu, fondu aux deux bouts
    d = b - a; x = u(d); s = f(d); e = np.minimum(1, x / .04) * np.minimum(1, (d - x) / .04); pose(s[:len(x)] * e, a)
def moteur(d, f=34, g=.10): x = u(d); w = 2 * np.pi * np.cumsum(f * (1 + .04 * np.sin(2 * np.pi * .7 * x) + .02 * np.sin(2 * np.pi * 3.1 * x))) / R; return g * (np.sin(w) + .6 * np.sin(2 * w + .4) + .5 * np.sin(3 * w) + .3 * np.sin(5 * w)) * (.85 + .15 * np.sin(w / 2)) + g * .30 * br(d, 60, 500)[:len(x)]
def pluie(d, g=.05, hi=7000): x = u(d); return g * br(d, 900, hi)[:len(x)]
def essuie(a, b): [pose(br(.30, 500, 2400) * np.sin(np.pi * u(.30) / .30) ** 2, k, .10) for k in np.arange(a, b, .604)]
dedans = lambda d: moteur(d) + pluie(d, .035, 3200)
def fouet(a, g=.38, d=.32): x = u(d); m = x / d; pose(br(d, 350, 6500)[:len(x)] * np.sin(np.pi * m ** 1.4) ** 2, a - d * .55, g)
def os_(a, g=.7): crac(a, g); crac(a + .05, g * .6); pose(boum(120, .12, 30), a, g * .7)
def cogne(a, f=42, g=1.4): pose(boum(f, 1., 4), a, g); pose(br(.4, 60, 5000) * np.exp(-u(.4) * 12), a, g * .7)
def battement(a, g=.8): pose(boum(48, .25, 14), a, g); pose(boum(44, .25, 14), a + .22, g * .7)
def tele_(a, g=.8): x = u(.16); pose(np.sin(2 * np.pi * np.cumsum(2600 - 2200 * x / .16) / R) * np.exp(-x * 16) * .45 + br(.16, 1500, 9000)[:len(x)] * np.exp(-x * 30), a, g); pose(boum(70, .2, 18), a, g * .8)
def hurle(n, a, g, d=.8, r=.2): pose(rev(voix(n), d, r), a, g)
def griffe_(a, g=.5): fouet(a, g * 1.3, .26); x = u(.22); pose(sum(np.sin(2 * np.pi * f * x * (1 - .25 * x / .22)) for f in (3100, 4270, 5530)) * np.sin(np.pi * x / .22) ** 2, a - .08, g * .10); pose(br(.18, 2500, 11000) * np.sin(np.pi * u(.18) / .18) ** 2, a - .07, g * .5)
def frappe(a, f=52, g=1.7): pose(br(.02, 1500, 9000), a, g * .5); pose(boum(f, .7, 6) + .9 * br(.7, 90, 6000) * np.exp(-u(.7) * 14), a, g); crac(a + .01, g * .4)
def galop(a, b): [(pose(boum(rng.uniform(80, 120), .12, 28), k, .6), pose(br(.09, 400, 3500) * np.exp(-u(.09) * 40), k, .35)) for k in np.arange(a, b, .118)]
def laser(a, g=.4, f0=3200, f1=300, d=.22): x = u(d); m = x / d; w = 2 * np.pi * np.cumsum(f1 + (f0 - f1) * (1 - m) ** 2) / R; pose((np.sin(w) + .4 * np.sin(2.01 * w)) * np.sin(np.pi * m ** .6) ** 2 * .5 + br(d, 2500, 12000)[:len(x)] * np.exp(-x * 20) * .4, a, g)
def bullet(a, d, g=.5): x = u(d); m = x / d; pose(np.sin(2 * np.pi * np.cumsum(170 - 120 * np.sin(np.pi * m)) / R) * np.sin(np.pi * m) * .9 + br(d, 80, 600)[:len(x)] * np.sin(np.pi * m) ** 2 * .7, a, g)
# --- instruments de la fête : derbouka, youyous, foule
doum = lambda g=1.: g * (boum(82, .34, 11))
def tek(f=640): x = u(.12); return .5 * np.sin(2 * np.pi * f * x) * np.exp(-x * 55) + .8 * br(.12, 1500, 9000)[:len(x)] * np.exp(-x * 60)
def derb(a, b, bt=.23, g=.5, plus=0):      # maqsum ; plus : roulements
    k = 0
    while a + k * bt < b - .02:
        q = k % 8; x = a + k * bt
        if q in (0, 4): pose(doum(), x, g)
        elif q in (1, 3, 6): pose(tek(), x, g * .8)
        else: pose(tek(820), x, g * .28)
        if plus: pose(tek(900), x + bt / 2, g * .35 * plus)
        k += 1
def youyou(a, d=1.3, f=1050, g=.2): x = u(d); w = f * (1 + .10 * np.sign(np.sin(2 * np.pi * 11.5 * x)) * .8 + .04 * x / d); p = 2 * np.pi * np.cumsum(w) / R; pose(rev((np.sin(p) + .45 * np.sin(2 * p) + .22 * np.sin(3 * p)) * (.65 + .35 * np.sin(2 * np.pi * 23 * x)) * np.minimum(1, x / .06) * np.minimum(1, (d - x) / .2), 1.2, .30), a, g)
foule_ = lambda d: br(d, 250, 1800)[:int(d * R)] * (.7 + .3 * np.sin(2 * np.pi * 3.1 * u(d)[:int(d * R)])) * .10
vent = lambda d: br(d, 120, 700)[:int(d * R)] * .16 * (.6 + .4 * np.sin(2 * np.pi * .35 * u(d)[:int(d * R)]))
feu = lambda d: br(d, 60, 900)[:int(d * R)] * .16
def pas(a, b, e=.5, g=.22): [pose(br(.12, 400, 3000) * np.sin(np.pi * u(.12) / .12) ** 2, x, g) for x in np.arange(a, b, e)]
def sable(a, d, g=.6): x = u(d); pose(br(d, 700, 8000)[:len(x)] * np.sin(np.pi * x / d) ** 1.5, a, g)
def debris(a, n=9, g=.5): [pose(boum(rng.uniform(60, 130), .2, 20) + .7 * br(.2, 150, 2500) * np.exp(-u(.2) * 24), a + rng.exponential(.18), g) for _ in range(n)]
def murmure(a, b, g=.16): [pose(voix('g1', .1 + .4 * rng.random(), 2.0, .3) * (.5 + .5 * rng.random()), x, g) for x in np.arange(a, b, .9)]
H = lambda n, at, g=1.2, e=14: dire(voix('h%d' % n), at, g, e)
def tch(a, g=.6): pose(br(.10, 1200, 9000) * np.exp(-u(.10) * 30), a, g); pose(boum(170, .10, 30), a, g * .8)          # canne qui cogne le sol
def pouf_(a, g=.5): pose(br(.30, 200, 3500) * np.exp(-u(.30) * 14), a, g); pose(boum(110, .14, 24), a, g * .8)
def aura_(a, b, g=.13): ambiance(a, b, lambda d: (br(d, 90, 900)[:int(d * R)] + .5 * br(d, 1500, 6000)[:int(d * R)]) * g * (.75 + .25 * np.sin(2 * np.pi * 9 * u(d)[:int(d * R)])))
# --- eau, vapeur, savon
def coule(a, b, g=.16, lo=500, hi=7000): ambiance(a, b, lambda d: (br(d, lo, hi)[:int(d * R)] + .8 * br(d, 150, 900)[:int(d * R)]) * g * (.8 + .2 * np.sin(2 * np.pi * 7 * u(d)[:int(d * R)])))
def plouf(a, g=1.): pose(br(.9, 200, 6000) * np.exp(-u(.9) * 5) * np.minimum(1, u(.9) / .015), a, g); pose(boum(70, .4, 9), a, g); [goutte(a + .1 + rng.exponential(.22), g * .25) for _ in range(10)]
def pschit(a, d=1., g=.4): x = u(d); pose(br(d, 2500, 13000)[:len(x)] * np.minimum(1, x / .03) * np.exp(-x * 3 / d), a, g)
def frotte(a, b, e=.137, g=.5): [pose(br(.11, 900 if k % 2 else 1400, 8000) * np.sin(np.pi * u(.11) / .11) ** 1.5, x, g) for k, x in enumerate(np.arange(a, b, e))]
def glisse(a, g=.3): x = u(.38); pose(np.sin(2 * np.pi * np.cumsum(500 + 1500 * (x / .38) ** 1.5) / R) * np.sin(np.pi * x / .38) ** 1.3 + .15 * br(.38, 1500, 7000)[:len(x)], a, g); pose(boum(95, .16, 20) + .5 * br(.16, 200, 2500) * np.exp(-u(.16) * 26), a + .42, g * 2.2)
def ding(a, g=.2): x = u(1.); pose(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * q) for f, q in ((2217, 4), (4434, 6), (6100, 9))), a, g)
def goutter(a, b, g=.14, e=.6):
    t0 = a
    while t0 < b: goutte(t0, g * rng.uniform(.5, 1.2)); t0 += rng.exponential(e) + .12
def sonne(a, d=.42, g=.3): x = u(d); pose((np.sin(2 * np.pi * 988 * x) * (x % .09 < .045) + np.sin(2 * np.pi * 1319 * x) * (x % .09 >= .045)) * np.minimum(1, x / .01) * np.minimum(1, (d - x) / .03), a, g)      # sonnerie de téléphone
def grille(a, d=.3, g=.25): x = u(d); pose(np.sign(np.sin(2 * np.pi * 110 * x)) * (rng.standard_normal(len(x)) > .2) * np.exp(-x * 5), a, g)      # téléphone qui grille
salle = lambda d: br(d, 80, 700)[:int(d * R)] * .06
N_ = lambda n, at, g=1.18, e=14: dire(voix('n%d' % n), at, g, e)
# --- laverie : néons, machines, souffle, cris
def vit(x, q): L = int(len(x) / q); return np.interp(np.arange(L) * q, np.arange(len(x)), x)
def neon(d, g=.030): x = u(d); return g * (np.sin(2 * np.pi * 100 * x) + .6 * np.sin(2 * np.pi * 200 * x + .5) + .35 * np.sign(np.sin(2 * np.pi * 100 * x)) + .4 * br(d, 3000, 9000)[:len(x)] * (np.sin(2 * np.pi * 100 * x) > .6))
def machine(d, g=.10, f=1.9): x = u(d); return g * (br(d, 40, 260)[:len(x)] * (.55 + .45 * np.sin(2 * np.pi * f * x)) * 1.6 + .5 * np.sin(2 * np.pi * 52 * x + .6 * np.sin(2 * np.pi * f * x)) + .25 * br(d, 500, 2600)[:len(x)] * np.maximum(0, np.sin(2 * np.pi * f * x + 1)) ** 2)
def clac(a, g=1.): pose(br(.05, 900, 9000) * np.exp(-u(.05) * 70), a, g * .9); pose(boum(95, .5, 7), a, g); pose(rev(br(.06, 200, 2500) * np.exp(-u(.06) * 40), 1.4, .5), a, g * .7)
def gresil(a, d=.35, g=.25): x = u(d); pose(br(d, 1800, 9000)[:len(x)] * (np.sin(2 * np.pi * 47 * x) > .2) * np.exp(-x * 5), a, g)
def souffle(a, g=.35): pose(rev(voix('g1', 0, 2.0, .3), 1.2, .25), a, g)
def grince(a, d=1.2, g=.10): x = u(d); w = 2 * np.pi * np.cumsum(620 + 260 * np.sin(2 * np.pi * .8 * x) + 60 * np.sin(2 * np.pi * 13 * x)) / R; pose(rev((np.sin(w) + .6 * np.sin(2.7 * w) + .4 * np.sin(5.1 * w)) * np.sin(np.pi * x / d) ** 1.5, 1.4, .4), a, g)
def grave(a, b, g=.16): ambiance(a, b, lambda d: g * (np.sin(2 * np.pi * 36 * u(d)) + .7 * np.sin(2 * np.pi * 38.3 * u(d)) + .4 * np.sin(2 * np.pi * 72.8 * u(d))))
def cris(a, noms, g=1., d=1.1):      # screamer : plusieurs cris superposés, violons stridents, coup sourd
    for n0, q0, g0 in noms: c0 = vit(voix(n0), q0)[:int(d * R)]; c0 = c0 / (np.abs(c0).max() + 1e-6); c0[-2500:] *= np.linspace(1, 0, 2500); pose(np.tanh(c0 * 2.6) * .55, a, g * g0)
    x = u(d); e = np.minimum(1, x / .004) * np.exp(-x * 1.6) * np.minimum(1, (d - x) / .06)
    pose(sum(np.sign(np.sin(2 * np.pi * f * (1 + .012 * np.sin(2 * np.pi * (7 + i) * x)) * x)) for i, f in enumerate((1245, 1319, 1397, 1865, 1976, 2637))) * e, a, g * .040); pose(br(d, 1500, 9000)[:len(x)] * e, a, g * .30); cogne(a, 34, 2.0 * g); cogne(a + .04, 52, 1.1 * g); pose(br(.03, 1500, 9000), a, g * .8)
def tape(a, b, g=.5): [(pose(boum(rng.uniform(130, 190), .14, 26) + .5 * br(.14, 300, 3500) * np.exp(-u(.14) * 45), k + rng.uniform(-.04, .04), g * rng.uniform(.6, 1))) for k in np.arange(a, b, .19)]
# --- le bus : moteur, freins, portes, poinçonneuse
def bus_(d): return moteur(d, 31, .10) + .5 * machine(d, .05, 1.3)
def klic(a, g=1.): pose(br(.035, 1800, 10000) * np.exp(-u(.035) * 90), a, g); pose(boum(210, .10, 34), a, g * .7); pose(br(.05, 900, 7000) * np.exp(-u(.05) * 60), a + .055, g * .6)
def crisse(a, d=.9, g=.22): x = u(d); w = 2 * np.pi * np.cumsum(1750 - 500 * x / d + 40 * np.sin(2 * np.pi * 27 * x)) / R; pose(rev((np.sin(w) + .6 * np.sin(1.51 * w) + .4 * np.sin(2.02 * w) + .7 * br(d, 900, 6000)[:len(x)]) * np.minimum(1, x / .04) * (1 - x / d) ** .7, .8, .25), a, g)
def monstre(n, a, g=1.35, q=.84, e=14): b0 = voix(n); dire(rev(np.tanh(1.6 * (b0 + .28 * vit(b0, q)[:len(b0)])), 1., .20), a, g, e)
for c in (4.0, 11.1, 13.1, 20.4, 23.5, 25.2, 29.8, 32.6, 33.9, 38.5, 39.8, 46.4, 49.0, 52.5, 59.8): fouet(c, .26)
# --- ACCROCHE
ambiance(0, 3.05, bus_); ambiance(0, 3.05, neon); N_(1, .0, 1.3); grave(0, 3.0, .12); grince(1.9, 1.0, .07); gresil(2.62, .3, .2); pose(vit(voix('g1'), 1.6), .3, .10)
cris(3.12, [('c5', 1., 1.), ('c2', .8, .7), ('c3', 1.25, .5)], 1.05, .80)
# --- L'ARRÊT, LE SIÈGE
ambiance(4.0, 6.0, vent); ambiance(4.0, 6.0, lambda d: moteur(d, 27, .09)); N_(2, 4.05, 1.25); pas(4.1, 6.0, .5, .26); pschit(5.55, .5, .18); ding(5.9, .08); ambiance(6.0, 13.1, bus_); ambiance(6.0, 10.0, neon); pouf_(6.62, .25); H(1, 7.15, 1.32)
# --- LES TÊTES
N_(3, 8.5, 1.28); grave(8.6, 13.0, .13); gresil(9.95, .3, .25); [os_(10.05 + .045 * k0, .55) for k0 in range(9)]; cogne(10.12, 38, 1.5); pose(sum(gong(m, .9) for m in (86, 87, 93)), 10.14, .07); ambiance(10.3, 13.1, lambda d: neon(d, .045)); H(2, 11.15, 1.34); [battement(a, .6) for a in (11.6, 12.5)]
# --- LA VOISINE
grave(13.1, 17.5, .14); ambiance(13.1, 17.6, lambda d: .7 * bus_(d)); N_(10, 13.15, 1.28); souffle(13.3, .25); grince(14.6, 1.0, .08); [os_(a, .35) for a in (14.75, 14.95, 15.12, 15.3)]; cogne(15.35, 42, .7); H(10, 15.85, 1.34); souffle(16.2, .16)
# --- LUMIÈRE, NOIR, LUMIÈRE
grave(17.6, 23.3, .15); N_(4, 17.65, 1.28); ambiance(17.6, 18.22, neon)
for k0, a in enumerate((18.22, 18.94, 19.66)): clac(a, 1.0); gresil(a + .24, .18, .16); clac(a + .24, 1.1); cogne(a + .25, 40 - 2 * k0, .7 + .4 * k0); ambiance(a + .24, (18.94, 19.66, 20.4)[k0], lambda d: neon(d, .055)); battement(a + .05, .8)
H(3, 20.45, 1.36); murmure(20.5, 21.6, .13); [os_(a, .22) for a in (20.7, 21.2)]; clac(21.7, 1.1); battement(21.8, .9); battement(22.12, 1.0)
cris(22.42, [('c5', 1.05, 1.), ('c1', .8, .9), ('c4', 1.3, .6)], 1.15, 1.05)
# --- LE CONTRÔLEUR
grave(23.5, 29.8, .15); ambiance(23.5, 29.8, bus_); N_(5, 23.55, 1.28); [(cogne(a, 40, .55), pouf_(a, .3)) for a in (23.86, 24.57, 25.28)]; [klic(a, .75) for a in (25.35, 25.92, 26.49)]; grince(23.6, 1.3, .06); monstre('b1', 26.9, 1.4); cogne(26.88, 40, .9); [battement(a, .7) for a in (27.9, 28.9)]
ambiance(29.8, 31.4, bus_); H(4, 29.9, 1.34)
cris(31.42, [('c5', .85, 1.), ('c2', 1.1, .8), ('c3', .75, .7)], 1.05, 1.15)
ambiance(32.6, 38.5, bus_); pose(vit(voix('c5', .3, 1.6, .5), .9), 32.55, .22); H(5, 32.75, 1.42); [goutte(a, .16) for a in (32.8, 32.95, 33.2)]
# --- LE TICKET
H(11, 33.95, 1.36); sable(34.42, .26, .9); pose(br(.12, 1500, 9000) * np.sin(np.pi * u(.12) / .12), 34.55, .6); glisse(34.95, .10)
klic(36.24, 1.3); ding(36.30, .16); klic(36.55, .6); monstre('b3', 36.1, 1.45, .86, 12); cogne(37.83, 36, 1.7); pose(sum(gong(m, .9) for m in (74, 75, 81)), 37.84, .08)
# --- BAGARRE
N_(6, 38.5, 1.32); [pouf_(38.62 + .06 * k0, .4) for k0 in range(9)]; murmure(38.6, 41.5, .15); pose(rev(vit(voix('c3', 0, 1.2, .3), .9), .8, .2), 39.1, .22); grince(38.7, .8, .05)
fouet(40.36, 1.0, .4); frappe(40.42, 42, 2.4); [frappe(40.47 + .05 * k0, 52 + 6 * k0, 1.0) for k0 in range(2)]; debris(40.75, 14, .6); [pose(boum(210, .3, 9), 40.95 + .1 * k0, .5) for k0 in range(3)]; pose(rev(vit(voix('c4', .1, 1.0, .3), 1.35), .7, .2), 40.5, .20)
H(6, 41.6, 1.42); ambiance(41.55, 47.9, bus_); [pose(sum(gong(m, .9) for m in (74, 81)), 43.66, .05)]
b0 = voix('b4'); dire(rev(b0 + .55 * vit(b0, .86)[:len(b0)] + .4 * np.pad(vit(b0, 1.14), (900, len(b0)))[:len(b0)], .9, .25), 43.6, 1.5, 13); pas(44.2, 46.4, .5, .3); sable(43.75, .4, .25)
N_(7, 45.35, 1.32); fouet(46.6, .7, .4); [klic(a, 1.0) for a in (47.08, 47.30, 47.52)]; cogne(46.45, 38, 1.2)
# --- LE TÉLÉPHONE
fouet(48.25, 1.0, .34); klic(48.32, 1.8); verre_(48.33, .7, 26); frappe(48.33, 60, 1.3); grille(48.55, .35, .10); H(7, 49.15, 1.38, 15); grille(49.6, .25, .05); os_(50.75, .3); battement(50.2, .7); battement(50.8, .8)
# --- STOP
ambiance(49.0, 55.3, lambda d: moteur(d, 33, .13)); N_(8, 51.25, 1.32); tch(51.5, .8); klic(52.15, 1.0); ding(52.19, .42); ding(52.42, .30); grave(52.4, 55.2, .14)
dire(rev(voix('h8'), 1.0, .18), 53.35, 1.55, 11); montee(53.6, 1.6, .28, 70, 800)
crisse(55.27, 1.35, .34); pose(br(1.2, 60, 900) * np.exp(-u(1.2) * 2.5), 55.28, .5); murmure(55.3, 56.2, .16); fouet(55.66, 1.1, .4); pose(br(.03, 1500, 9000), 55.72, 1.3); frappe(55.72, 32, 3.0); pose(boum(26, 1.2, 2.8), 55.72, 1.9); os_(55.74, .8)
pose(rev(voix('c5', .1, 1.3, .3), 1., .3), 55.85, .40); verre_(56.74, 1.3, 40); frappe(56.74, 44, 2.4); cogne(56.75, 34, 1.6); bullet(57.2, 1.1, .55); verre_(57.22, .7, 30); pose(vit(voix('c5', .1, 2.0, .4), .55), 57.2, .28)
frappe(58.62, 38, 2.6); debris(58.66, 16, .7); sable(58.65, .8, .5); [pose(boum(230, .4, 8), 58.7, .7)]
# --- L'AMENDE
ambiance(59.8, 64.7, vent); ambiance(59.8, 64.7, lambda d: moteur(d, 24, .05)); H(9, 59.95, 1.42, 15); pose(br(.09, 900, 8000) * np.exp(-u(.09) * 40), 59.86, .7); pschit(61.7, .6, .12); N_(9, 61.85, 1.3); pas(61.9, 64.6, .5, .28); [gresil(a, .16, .10) for a in (63.4, 63.75)]; clac(63.8, .7)
# --- « CHEZ TOI »
grave(64.4, 67.4, .17); ambiance(64.7, 67.4, lambda d: .8 * bus_(d)); ding(65.25, .26); gresil(65.26, .2, .10); [os_(a, .4) for a in (65.8, 66.0, 66.2, 66.42)]; grince(65.7, 1.0, .06); monstre('b2', 65.5, 1.42)
cris(67.52, [('c5', 1., 1.), ('c1', 1.1, .8), ('c2', .78, .8)], 1.2, 1.08); cogne(68.62, 30, 1.0)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
