# Son de Saber 03 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (3.5, 6.0, 20.1, 22.3, 28.15, 31.0, 36.1, 37.3, 40.4, 42.2, 49.4, 51.2, 54.9, 58.2, 61.1): fouet(c, .26)
# --- ACCROCHE
ambiance(0, 1.9, neon); ambiance(0, 2.4, machine); N_(1, .0, 1.3); grave(0, 2.4, .12); clac(1.5, 1.2); gresil(1.52); souffle(1.5, .35); gresil(1.86, .3, .3)
cris(2.45, [('c2', 1., 1.), ('c3', .72, .8), ('c1', 1.22, .6)], 1.0, .85)
# --- LA RUE, LA LAVERIE
ambiance(3.5, 6.0, vent); ambiance(3.5, 6.0, lambda d: neon(d, .035)); gresil(3.7, .3, .12); N_(2, 3.55, 1.25); pas(3.6, 6.0, .5, .26); ding(5.95, .10); ambiance(6.0, 10.35, neon); ambiance(6.0, 10.6, machine); H(1, 6.15, 1.28); pose(br(.2, 400, 4000) * np.sin(np.pi * u(.2) / .2) ** 2, 6.6, .3); N_(3, 8.35, 1.25)
for k0, a in enumerate((8.85, 9.25, 9.65, 10.0, 10.3, 10.6)): clac(a, .9 + .14 * k0); gresil(a + .02, .22, .16)
# --- LE NOIR
grave(8.6, 18.2, .15); H(2, 10.72, 1.32); goutter(10.8, 18.1, .16, .8); clac(12.4, .8); ambiance(12.4, 13.15, lambda d: neon(d, .06)); clac(13.15, 1.0); grince(13.3, 1.1, .08); clac(13.55, .9); ambiance(13.55, 14.25, lambda d: neon(d, .06)); cogne(13.56, 40, .9); clac(14.25, 1.); souffle(14.2, .55); clac(14.65, 1.); ambiance(14.65, 15.35, lambda d: neon(d, .06)); cogne(14.66, 36, 1.4); pose(sum(gong(m, .9) for m in (86, 87, 93)), 14.66, .08); clac(15.35, 1.1); [pose(boum(120, .1, 30) + .4 * br(.1, 300, 3000) * np.exp(-u(.1) * 40), a, .5) for a in (15.42, 15.52, 15.62, 15.72)]; clac(15.75, .7); [battement(a, .8) for a in (12.6, 13.4, 14.3, 15.4, 16.0, 16.7, 17.3, 17.8)]
N_(4, 16.25, 1.28); souffle(16.3, .30); grince(17.0, 1.1, .07); battement(18.3, .35)
cris(18.9, [('c3', 1., 1.), ('c1', .8, .9), ('c4', 1.3, .6)], 1.15, 1.15)
# --- « vous puez la lessive »
ambiance(20.1, 22.3, neon); H(3, 20.18, 1.32); souffle(20.2, .22); [pose(br(.12, 300, 2000) * np.sin(np.pi * u(.12) / .12) ** 2, a, .16) for a in np.arange(20.3, 22.1, .21)]
grave(22.3, 28.1, .15); N_(5, 22.4, 1.28); murmure(22.4, 26.3, .13); tape(24.3, 26.35, .55); ambiance(24.4, 26.4, lambda d: machine(d, .12, 2.6)); [pose(rev(vit(voix('c4', .2, 1.2, .3), .7), 1.4, .5), a, .10) for a in (24.6, 25.5)]
cogne(26.4, 40, .8); dire(rev(np.tanh(1.6 * (voix('b1') + .28 * np.pad(vit(voix('b1'), .84), (0, 0))[:len(voix('b1'))])), 1.0, .22), 26.6, 1.35, 14); [battement(a, .7) for a in (26.5, 27.4)]
ambiance(28.15, 31.0, neon); H(4, 28.22, 1.32, 15)
# --- LE PLAFOND
clac(31.0, 1.5); gresil(31.02, .3, .2); grave(31.0, 34.2, .14); tek_ = br(.03, 2500, 9000) * np.exp(-u(.03) * 120); pose(tek_, 31.12, .8); N_(6, 31.15, 1.2); [goutte(a, .28) for a in (32.0, 32.9, 33.7, 34.15, 34.45)]; grince(33.5, .9, .07); souffle(33.2, .22); [battement(a, .7 + .1 * k0) for k0, a in enumerate((31.6, 32.5, 33.3, 33.9))]
cris(35.0, [('c1', 1.12, 1.), ('c2', .78, .9), ('c3', 1.3, .6)], 1.15, 1.1)
pose(rev(voix('c4', 0, 1.15, .1), .6, .15), 36.12, .75); pose(br(1.1, 200, 5000) * np.minimum(1, u(1.1) / .05) * np.minimum(1, (1.1 - u(1.1)) / .08), 36.12, .28)
ambiance(37.3, 38.7, neon); H(5, 37.4, 1.32); [goutte(a, .22) for a in np.arange(37.4, 38.6, .23)]
montee(38.3, .55, .30, 90, 700); H(6, 38.95, 1.65, 11); cogne(38.92, 38, 1.5); pose(sum(gong(m, .9) for m in (74, 75, 81)), 38.93, .10)
N_(7, 40.5, 1.3); [os_(a, .25) for a in np.arange(40.5, 41.9, .13)]; pose(rev(vit(voix('c4', .1, .8, .2), 1.5), .7, .2), 41.25, .10)
# --- COMBAT
pose(rev(voix('c3', 0, 1.3, .2), .8, .2), 42.22, .45); N_(8, 42.25, 1.32); galop(42.3, 43.6); H(7, 43.65, 1.35); cogne(43.68, 44, 1.1); aura_(43.7, 47.2, .11); montee(44.4, 1.0, .45, 70, 1100)
bullet(45.4, 1.6, .8); coule(45.4, 47.0, .30); [fouet(a, .5, .26) for a in np.arange(45.5, 46.85, .20)]; pose(rev(vit(voix('c1', .1, 1.5, .3), 1.15), .8, .2), 45.45, .26); frappe(46.88, 40, 2.2); debris(46.92, 14, .7); [pose(boum(210, .3, 9), 46.9 + .09 * k0, .5) for k0 in range(3)]
N_(9, 47.4, 1.3); [fouet(a, .55, .4) for a in np.arange(47.5, 49.3, .17)]; grince(47.5, 1.6, .06); [pose(boum(150, .12, 26) + .5 * br(.12, 400, 4000) * np.exp(-u(.12) * 40), a, .7) for a in np.arange(47.55, 48.9, .14)]
[fouet(a, .6, .3) for a in np.arange(49.45, 50.3, .13)]; sable(49.5, .8, .3); plouf(50.35, 1.4); pose(vit(voix('g1'), 1.3), 50.5, .22); goutter(50.6, 51.3, .3, .18)
H(8, 51.4, 1.38, 15); aura_(52.1, 54.9, .13); montee(51.9, 1.0, .5, 50, 700); cogne(52.12, 36, 1.6); eclairs(52.1, 53.0, 8, .2)
dire(rev(voix('h9'), 1.0, .18), 53.1, 1.5, 11); montee(53.0, 2.55, .65, 70, 2600); [cogne(53.1 + .3 * k0, 44 - 2 * k0, .9) for k0 in range(6)]; eclairs(53.0, 55.4, 22, .22); ambiance(53.0, 55.5, lambda d: machine(d, .22, 9)); fouet(55.45, 1.1, .5)
pose(br(.03, 1500, 9000), 55.70, 1.3); pose(br(.10, 900, 9000) * np.exp(-u(.10) * 34), 55.71, 2.2); frappe(55.71, 32, 3.0); pose(boum(26, 1.4, 2.6), 55.71, 2.); pose(gong(38, .9), 55.72, .6)
cogne(56.2, 32, 2.4); pose(rev(voix('c2', 0, 1.1, .3), 1., .3), 56.22, .5); debris(56.4, 16, .6); frappe(56.86, 46, 2.6); pose(gong(50, .9), 56.87, .45); [pose(boum(230, .4, 8), 56.88, .8)]; ambiance(56.95, 61.1, lambda d: machine(d, .20, 3.2)); montee(57.0, 1.1, .22, 60, 420)
# --- LA NOTE
[pose(boum(rng.uniform(80, 110), .18, 18) + .3 * br(.18, 150, 1500) * np.exp(-u(.18) * 26), a, .6) for a in np.arange(58.2, 61.05, .70)]; pose(vit(voix('c4', .1, 1.8, .4), 1.4) * .5, 59.0, .10); H(10, 58.4, 1.35, 15)
N_(10, 61.15, 1.3); pas(61.2, 63.6, .5, .28); ambiance(61.1, 63.3, neon); [clac(a, .7 + .1 * k0) for k0, a in enumerate((61.45, 62.05, 62.65, 63.3))]
grave(62.6, 65.7, .16); souffle(63.7, .30); dire(rev(np.tanh(1.6 * (voix('b2') + .28 * vit(voix('b2'), .86)[:len(voix('b2'))])), 1., .2), 63.95, 1.35, 14)
cris(66.0, [('c1', 1., 1.), ('c2', .8, .9), ('c3', 1.25, .7)], 1.2, 1.08); cogne(67.1, 30, 1.0)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
