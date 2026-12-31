# Son de L'Hadja ép. 04 : le dernier métro (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
def couic(a, g=.3, d=.5): x = u(d); w = 2 * np.pi * np.cumsum(420 + 900 * (x / d) ** 2 + 70 * np.sin(2 * np.pi * 19 * x)) / R; pose((np.sin(w) + .5 * np.sin(2 * w) + .4 * br(d, 1200, 5000)[:len(x)]) * np.sin(np.pi * x / d) ** 1.2, a, g)      # peau qui s'étire
def agrafe(a, g=1.): klic(a, 1.2 * g); pose(boum(120, .18, 22), a, .9 * g); pose(br(.12, 500, 7000) * np.exp(-u(.12) * 34), a, .8 * g)
def trompe(a, g=.3): x = u(.34); w = 2 * np.pi * np.cumsum(np.where(x < .17, 392, 311) * (1 + .02 * np.sin(2 * np.pi * 7 * x))) / R; pose((np.sign(np.sin(w)) * .5 + np.sin(w)) * np.minimum(1, x / .01) * np.minimum(1, (.34 - x) / .05), a, g)      # nez de clown
def grillon(a, b, g=.07):
    for k0 in np.arange(a, b, .30): x = u(.16); pose(np.sin(2 * np.pi * 4300 * x) * (np.sin(2 * np.pi * 34 * x) > 0) * np.sin(np.pi * x / .16), k0, g)
def roule(a, b, g=.3): ambiance(a, b, lambda d: g * br(d, 90, 1400)[:int(d * R)] * (.6 + .4 * np.sign(np.sin(2 * np.pi * 17 * u(d)[:int(d * R)]))))
nuit = lambda d: vent(d) * .55
# --- le Titanic : coque qui gémit, eau, ascenseur, gueule
def coque(a, d=2.2, g=.10, f=70): x = u(d); w = 2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(2 * np.pi * .4 * x) + .03 * np.sin(2 * np.pi * 9 * x))) / R; pose(rev((np.sin(w) + .7 * np.sin(2.02 * w) + .5 * np.sin(3.4 * w) + .3 * np.sin(5.3 * w)) * np.sin(np.pi * x / d) ** 1.3, 2.2, .5), a, g)
def bip(a, g=.10, f=1320, d=.07): x = u(d); pose(np.sin(2 * np.pi * f * x) * np.minimum(1, x / .004) * np.minimum(1, (d - x) / .02), a, g)
def machoire(a, g=1.): cogne(a, 38, 1.5 * g); pose(br(.06, 900, 8000) * np.exp(-u(.06) * 50), a, .9 * g); [klic(a + .012 * k0, .35 * g) for k0 in range(4)]; pose(boum(90, .3, 12), a, g)
def rugit(a, d=1.2, g=.5, q=.55): c0 = vit(voix('c2'), q)[:int(d * R)]; c0 = c0 / (np.abs(c0).max() + 1e-6); c0 = c0 * np.minimum(1, np.arange(len(c0)) / 2000) * np.minimum(1, (len(c0) - np.arange(len(c0))) / 4000); pose(rev(np.tanh(c0 * 2.2), 1.4, .3), a, g); x = u(d); pose(br(d, 40, 300)[:len(x)] * np.sin(np.pi * x / d), a, g * 1.4)
def porte_(a, d=.45, g=.4): roule(a, a + d, g); pose(boum(85, .25, 14), a + d, g * 2.4); klic(a + d, g * 1.6)
def bulles(a, b, g=.2): [goutte(k0 + rng.uniform(0, .05), g * rng.uniform(.4, 1.1)) for k0 in np.arange(a, b, .09)]
def carillon(a, g=.22): ding(a, g); x = u(1.4); pose(np.sin(2 * np.pi * 1661 * x) * np.exp(-x * 3) + .5 * np.sin(2 * np.pi * 3322 * x) * np.exp(-x * 5), a + .16, g)
def marche_eau(a, b, e=.42, g=.45): [(pose(br(.34, 300, 4500) * np.sin(np.pi * u(.34) / .34) ** 1.4, k0, g), goutte(k0 + .2, g * .3)) for k0 in np.arange(a, b, e)]
eau_ = lambda d: br(d, 180, 1300)[:int(d * R)] * .055 * (.7 + .3 * np.sin(2 * np.pi * .8 * u(d)[:int(d * R)]))
cabine = lambda d: neon(d, .018) + .4 * machine(d, .05, .9)
# --- la jungle : pluie, tonnerre, pas du T-Rex, raptors
pl_ = lambda d: pluie(d, .075, 6500) + .5 * vent(d)
def foudre(a, g=.7): pose(br(.12, 900, 12000) * np.exp(-u(.12) * 26), a, g * .8); tonnerre(a + .10, g, 2.0)
def pied(a, g=1.): pose(boum(33, .8, 5), a, 1.7 * g); pose(boum(58, .35, 12), a, 1.0 * g); pose(br(.4, 60, 900) * np.exp(-u(.4) * 11), a, .6 * g); goutte(a + .12, .2 * g)
def rex_(a, d=1.6, g=.8):      # rugissement : trois cris ralentis + souffle grave qui vibre
    for n0, q0, g0 in (('c2', .42, 1.), ('c5', .50, .8), ('c3', .36, .7)): c0 = vit(voix(n0), q0); c0 = np.pad(c0, (0, max(0, int(d * R) - len(c0))))[:int(d * R)]; c0 = c0 / (np.abs(c0).max() + 1e-6) * np.minimum(1, np.arange(len(c0)) / 1500) * np.minimum(1, (len(c0) - np.arange(len(c0))) / 9000); pose(rev(np.tanh(c0 * 2.6), 1.6, .35), a, g * g0 * .55)
    x = u(d); pose((br(d, 35, 420)[:len(x)] * (.6 + .4 * np.sin(2 * np.pi * 27 * x))) * np.sin(np.pi * np.minimum(1, x / d) ** .6), a, g * 1.8)
def rale(a, d=.7, g=.3, f=62): x = u(d); w = np.sin(2 * np.pi * f * x + 2 * np.sin(2 * np.pi * 7 * x)); pose(rev(np.maximum(0, w) ** 6 * br(d, 300, 3200)[:len(x)] * np.sin(np.pi * x / d) ** .6, .8, .25), a, g * 2.2)      # claquements de gorge
def piaille(a, d=.32, g=.3, f=900): x = u(d); w = 2 * np.pi * np.cumsum(f + 1100 * np.sin(np.pi * x / d) + 90 * np.sin(2 * np.pi * 31 * x)) / R; pose(rev((np.sin(w) + .5 * np.sin(1.5 * w) + .5 * br(d, 1500, 7000)[:len(x)]) * np.sin(np.pi * x / d) ** .8, 1., .25), a, g)
def souf(a, d=.6, g=.5): x = u(d); pose(br(d, 90, 1500)[:len(x)] * np.sin(np.pi * x / d) ** 1.3, a, g)
def herbes(a, d=.6, g=.4): x = u(d); pose(br(d, 1800, 9000)[:len(x)] * np.sin(np.pi * x / d) ** 1.2 * (.6 + .4 * np.sin(2 * np.pi * 13 * x)), a, g)
def boue_(a, b, e=.42, g=.4): [(pose(br(.16, 250, 2600) * np.sin(np.pi * u(.16) / .16) ** 1.2, k0, g), goutte(k0 + .1, g * .2)) for k0 in np.arange(a, b, e)]
def copie(n, a, g=1.4, q=.93): b0 = vit(voix(n), q); b0 = b0 / np.abs(b0).max() * .8; x = np.arange(len(b0)) / R; dire(rev(np.tanh(1.5 * (b0 * (1 + .22 * np.sign(np.sin(2 * np.pi * 34 * x))) + .22 * vit(b0, .8)[:len(b0)])), 1.3, .28), a, g, 14)      # la voix volée par le raptor
KH = lambda n, at, g=1.46, e=14: dire(voix(n), at, g, e)
def lame(a, g=.3, d=.7): x = u(d); pose(rev(sum(np.sin(2 * np.pi * f * x * (1 + .02 * x)) * np.exp(-x * q) for f, q in ((3520, 5), (5274, 7), (7030, 9))) * .4 + br(d, 4000, 14000)[:len(x)] * np.exp(-x * 16) * .5, 1.0, .25), a, g)
def ronfle(a, g=.34): x = u(.95); w = np.sin(2 * np.pi * 46 * x + 3 * np.sin(2 * np.pi * 23 * x)); pose((np.maximum(0, w) ** 3 * br(.95, 120, 1500)[:len(x)] * 1.6 + .3 * np.sin(2 * np.pi * 88 * x)) * np.sin(np.pi * x / .95) ** 1.3, a, g); y = u(.45); pose(np.sin(2 * np.pi * np.cumsum(900 + 500 * y / .45) / R) * np.sin(np.pi * y / .45) ** 2, a + 1.0, g * .22)
def J(n, at, g=1.5, q=.80, e=14): monstre(n, at, g, q, e)
def zik(a, b, g=.42, y=1): derb(a, b, .23, g, .6); ambiance(a, b, foule_)
# --- hôpital : bip de moniteur, haut-parleur, pneus, ressort, défibrillateur
def moni(a, b, e=.9, g=.045): [bip(x, g, 980, .10) for x in np.arange(a, b, e)]
def chutN(n0, at, g=1.35): dire(voix(n0), at, g)          # le narrateur chuchote
def gong_(a, g=.22): [ding(a + .22 * k0, g) or pose(np.sin(2 * np.pi * f * u(.9)) * np.exp(-u(.9) * 4), a + .22 * k0, g) for k0, f in enumerate((784, 659))]
def pneu(a, d=1.0, g=.22): crisse(a, d, g); roule(a, a + d, g * .6)
def defib(a, d, g=.30): x = u(d); m = x / d; pose((np.sin(2 * np.pi * np.cumsum(300 + 2600 * m ** 1.5) / R) * .6 + .5 * np.sign(np.sin(2 * np.pi * 120 * x)) * m) * np.minimum(1, x / .1), a, g)
def tete_(a, g=1.): pose(boum(140, .22, 16), a, 1.1 * g); pose(br(.10, 300, 3000) * np.exp(-u(.10) * 40), a, .6 * g); klic(a, .3 * g)
amb = lambda a, b, g=1.: ambiance(a, b, lambda d: g * (neon(d, .022) + .5 * salle(d)))
# --- papier, tampons, tiroirs
def papier(a, g=.4, d=.22): x = u(d); pose(br(d, 1800, 11000)[:len(x)] * np.sin(np.pi * x / d) ** .7 * (.5 + .5 * np.abs(np.sin(2 * np.pi * 23 * x + 3 * np.sin(2 * np.pi * 5 * x)))), a, g)
def pli_(a, g=1.): fouet(a, .5 * g, .16); pose(br(.10, 900, 10000) * np.exp(-u(.10) * 34), a, 1.2 * g); pose(boum(150, .16, 22), a, 1.1 * g); os_(a + .01, .5 * g)
def tampon(a, g=1.): pose(boum(62, .5, 9), a, 1.6 * g); klic(a, .9 * g); pose(br(.12, 300, 5000) * np.exp(-u(.12) * 30), a, 1.0 * g); klic(a + .07, .35 * g)
def tiroir_(a, d=.3, g=.5): roule(a, a + d, g * .7); pose(br(d, 900, 5000) * np.sin(np.pi * u(d) / d) ** 1.2, a, g * .4); clac(a + d, g * .7)
def feuilles(a, b, g=.10): ambiance(a, b, lambda d: g * br(d, 1500, 9000)[:int(d * R)] * (.45 + .55 * np.abs(np.sin(2 * np.pi * 6.3 * u(d)[:int(d * R)] + 2 * np.sin(2 * np.pi * 1.7 * u(d)[:int(d * R)])))))
hall = lambda a, b, g=1.: ambiance(a, b, lambda d: g * (neon(d, .020) + .6 * salle(d)))
arch = lambda a, b, g=1.: ambiance(a, b, lambda d: g * (.5 * vent(d) + neon(d, .010)))
# --- métro : roulement, joints de rail, portes, freins, faïence
def rame(a, b, g=1., e=.62): ambiance(a, b, lambda d: g * (moteur(d, 41, .055) + .7 * machine(d, .05, 1.6) + .05 * br(d, 60, 500)[:int(d * R)])); [(pose(boum(74, .12, 26) + .35 * br(.12, 400, 3000) * np.exp(-u(.12) * 40), x + dx_, .42 * g)) for x in np.arange(a + .1, b - .15, e) for dx_ in (0, .11)]
tunnel = lambda a, b, g=1.: (ambiance(a, b, lambda d: g * (1.2 * vent(d) + .8 * moteur(d, 52, .07))), [(fouet(x, .22 * g, .3)) for x in np.arange(a + .15, b - .1, .30)], [pose(boum(80, .1, 28), x + q, .4 * g) for x in np.arange(a, b - .15, .5) for q in (0, .09)])
def portes(a, g=1., d=.22): pschit(a, d, .5 * g); roule(a, a + d, .4 * g); clac(a + d, 1.1 * g)
def faience(a, g=1.): verre_(a, .7 * g, 16); [pose(br(.05, 1500, 9000) * np.exp(-u(.05) * 60) + .4 * boum(rng.uniform(300, 700), .05, 50), a + rng.exponential(.16), .5 * g * rng.uniform(.4, 1)) for _ in range(22)]; os_(a, .8 * g)
def sonnerie(a, d, g=.16): x = u(d); w = (x * 24 % 1) < .5; pose((np.sin(2 * np.pi * 1870 * x) + .7 * np.sin(2 * np.pi * 2490 * x) + .4 * np.sin(2 * np.pi * 3910 * x)) * (.35 + .65 * w) * np.minimum(1, x / .01) * np.minimum(1, (d - x) / .08), a, g)
def cloche(a, g=.6): x = u(1.6); pose(rev(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * q) * k for f, q, k in ((196, 2, 1), (393, 2.6, .8), (587, 3.4, .6), (990, 5, .5), (1630, 8, .3))), 1.4, .3), a, g)
def corne(a, d=1., g=.28): x = u(d); pose(rev(np.tanh(1.5 * sum(np.sin(2 * np.pi * f * x + .3 * np.sin(2 * np.pi * 6 * x)) for f in (233, 277, 349))) * np.minimum(1, x / .05) * np.minimum(1, (d - x) / .15), 1.6, .4), a, g)
# --- ACCROCHE
rame(0, 5.7, .75); grave(0, 2.8, .20); cogne(0, 46, 1.2); ronfle(.02, .30); rale(.15, .5, .2); monstre('c1', .35, 1.7, .80); os_(.45, .5); os_(.62, .5); klic(.30, .5); gresil(1.0, .3, .16)
fouet(1.5, .5, .2); KH('h1', 1.55, 1.66); rale(2.2, .32, .24); couic(1.75, .06, .4)
portes(2.60, 1.4, .18); cris(2.84, (('x1', 1.0, .8), ('c2', 1.15, .7)), 1.0, .95); monstre('c2', 2.85, 1.9, .82); aura_(2.55, 3.9, .16); rugit(3.35, .5, .3); feuilles(2.9, 3.9, .08)
KH('h2', 4.0, 1.70); [goutte(x, .34) for x in (3.98, 4.2, 4.5, 4.62, 5.05, 5.2)]; rale(5.2, .42, .2)
# --- LA LIGNE 13 ET DEMI
fouet(5.68, .7, .35); tunnel(5.7, 7.6, .9); corne(6.55, .85, .10); fouet(6.95, 1.1, .5); cogne(6.92, 40, 1.2); KH('n1', 5.80, 1.52); rame(7.6, 15.6, .55); grave(7.6, 10.9, .13); [couic(x, .05, .4) for x in (7.8, 8.4, 8.95)]; tape(7.7, 9.35, .28)
couic(9.38, .07, .3); KH('p1', 9.45, 1.62); tape(9.5, 10.8, .18); fouet(10.88, .5, .2); KH('h3', 10.95, 1.66); KH('h4', 12.95, 1.66); papier(12.92, .4); ding(13.12, .22); carillon(13.14, .08)
clac(14.30, .9); gresil(14.12, .2, .2); sonnerie(14.28, .25, .08); monstre('c3', 14.30, 1.9, .82); cogne(14.32, 36, 1.8); aura_(14.1, 15.6, .16); machoire(15.15, .5)
# --- TOUTE LA RAME
fouet(15.58, .6, .3); rame(15.6, 27.9, .7, .5); grave(15.6, 20.2, .17); aura_(15.7, 20.2, .13); [(pose(br(.08, 1200, 7000) * np.exp(-u(.08) * 40), x, .6), klic(x + .03, .5)) for x in np.arange(15.75, 17.6, .16)]; KH('n2', 15.65, 1.55); [rale(x, .5, .2, 58) for x in (16.4, 17.1, 18.4, 19.3)]
KH('h5', 17.85, 1.68); fouet(17.95, .4, .25); [klic(x, .35) for x in (18.6, 19.0, 19.5, 19.9)]
fouet(20.30, .7, .3); KH('h6', 20.40, 1.90); frappe(20.98, 34, 2.7); cogne(20.98, 28, 2.4); tonnerre(21.0, .8, 1.5); montee(20.45, .5, .3, 70, 600); aura_(20.2, 22.2, .17); [faience(21.15 + .13 * k0, .5) for k0 in range(3)]
for x in (22.30, 22.50, 22.70, 22.90): frappe(x, 60, 1.3); faience(x, 1.0)
debris(23.0, 8, .35)
[fouet(23.46 + .27 * k0, .9, .3) for k0 in range(4)]; bullet(24.4, .85, .5); [(frappe(x, 62, 1.4), faience(x + .02, .9)) for x in (23.58, 23.72, 24.62, 25.32, 25.62, 25.9)]; [fouet(25.2 + .17 * k0, .9, .22) for k0 in range(6)]; KH('n6', 24.30, 1.70); lame(23.45, .15, .5)
crisse(26.22, 1.1, .16); [(frappe(x, 66, 1.4), faience(x + .01, .9)) for x in (26.58, 26.78, 26.96, 27.16)]; fouet(26.3, .8, .3)
fouet(27.62, .6, .3); clac(27.92, 1.6); sonnerie(27.94, 1.3, .20); crisse(27.98, 1.6, .30); pschit(28.0, 1.2, .35); tonnerre(28.1, .4, 1.2)
for k0 in range(5): x = 28.70 + .13 * k0; frappe(x, 58 - 3 * k0, 1.5); faience(x, .6); klic(x, .6)
hurle('c5', 28.85, .20, .5); couic(29.45, .09, .6)
# --- LA CLÉMENTINE
salle_ = lambda a, b: ambiance(a, b, lambda d: 1.4 * salle(d) + .6 * vent(d)); salle_(30.2, 35.2); goutter(30.3, 33.6, .10, .7); [papier(x, .22, .2) for x in (30.35, 30.8, 31.2, 31.6)]; KH('n3', 30.25, 1.55); [(goutte(x, .15)) for x in (31.0, 31.75)]; KH('h7', 32.15, 1.70); fouet(32.08, .35, .2); goutte(32.8, .2)
# --- LE CONTRÔLEUR
grave(33.6, 35.2, .24); [pied(x, .7) for x in (33.82, 34.02)]; frappe(34.18, 36, 2.6); cogne(34.18, 30, 2.2); debris(34.2, 12, .7); lame(34.20, .2, .6); rugit(34.25, .6, .28); os_(34.62, .7); os_(34.78, .7); fouet(34.95, 1.1, .35)
tunnel(35.2, 43.4, .8); aura_(35.2, 43.4, .13); cogne(35.72, 34, 2.0); tonnerre(35.72, .5, 1.4); rale(36.1, .6, .24); lame(36.5, .12, .5); battement(36.45, .8)
[klic(37.32 + .035 * k0, .5) for k0 in range(9)]; couic(37.3, .14, .4); fouet(37.52, 1.3, .3); machoire(37.62, 1.0); rugit(37.4, .7, .32); fouet(38.35, .6, .4); [klic(38.2 + .05 * k0, .35) for k0 in range(8)]
for k0 in range(11): x = 38.98 + .15 * k0; klic(x, .9); lame(x, .15, .25); fouet(x, .5, .14); pose(boum(120, .1, 26), x, .7)
rugit(39.6, .8, .2); fouet(40.75, .8, .35); fouet(41.15, .9, .5); cloche(41.22, .75); frappe(41.22, 40, 2.6); os_(41.25, 1.); debris(41.25, 6, .4); hurle('c5', 41.35, .16, .4)
rale(42.0, .5, .25); papier(42.05, .3); pose(br(.30, 1500, 11000) * np.sin(np.pi * u(.30) / .30) ** .5, 42.56, 1.3); papier(42.62, .8, .3); cogne(42.62, 40, 1.5); machoire(43.0, .4)
# --- LA PHOTO
bullet(43.4, 1.1, .5); battement(43.55, .9); battement(44.05, 1.); [papier(x, .16, .3) for x in (43.6, 43.95, 44.25)]; ambiance(43.4, 47.5, lambda d: .5 * vent(d)); KH('h8', 44.60, 1.72); aura_(45.0, 47.5, .12); montee(46.4, 1.05, .42, 50, 750); battement(45.9, .8)
cogne(47.5, 28, 2.5); tonnerre(47.5, .9, 1.8); aura_(47.5, 50.9, .22); ambiance(47.5, 49, lambda d: feu(d) * 1.3 + .8 * vent(d)); [gresil(x, .16, .34) for x in (47.65, 47.95, 48.3, 48.65)]; tunnel(47.5, 50.9, .7)
for k0 in range(5): x = 49.0 + .32 * k0; fouet(x + .02, .9, .2); griffe_(x + .06, .5); frappe(x + .08, 58, 1.7); klic(x + .08, .8)
hurle('c5', 49.4, .20, .5); frappe(50.62, 34, 2.4); fouet(50.72, 1.0, .3); hurle('c5', 50.62, .22, .6)
# --- LA RAME VIVANTE
frappe(50.92, 40, 2.2); cogne(50.92, 34, 1.8); [gresil(x, .2, .3) for x in (51.15, 51.4, 51.65)]; montee(51.25, .6, .4, 60, 500); portes(51.62, 1.6, .2); rugit(51.85, 1.1, .55); rex_(51.88, 1.1, .55); crisse(51.9, .8, .14); [cogne(x, 44, 1.4) for x in (52.10, 52.32)]; aura_(51.85, 57.6, .16); grave(51.8, 57.6, .22)
[tch(x, .5) for x in (53.15, 53.75, 54.35)]; [pied(x, .55) for x in (53.3, 53.7, 54.1, 54.5)]; rame(53, 56.3, 1.1, .34); corne(53.9, .8, .14)
corne(54.8, 1.4, .26); rex_(54.9, 1.4, .75); rugit(55.2, 1.0, .45); montee(55.3, .95, .45, 70, 900); crisse(55.4, .8, .16)
pose(br(.18, 900, 8000) * np.exp(-u(.18) * 12), 56.30, .6); battement(56.60, .9); montee(56.9, .62, .4, 50, 900)
frappe(57.62, 28, 3.0); cogne(57.62, 25, 2.6); tonnerre(57.65, 1.0, 1.9); KH('h9', 57.90, 1.95); crisse(57.7, 1.7, .32); aura_(57.6, 61.2, .18); [gresil(x, .2, .3) for x in (57.9, 58.3, 58.7)]; debris(57.7, 12, .6); pschit(58.4, .9, .3)
KH('h10', 59.50, 1.80); [(frappe(x, 40, 2.0), roule(x, x + .15, .5), os_(x, .9)) for x in (59.46, 59.62, 59.78)]; [portes(60.12 + .05 * k0, .8, .1) for k0 in range(3)]; faience(60.18, .8); crisse(59.6, .5, .15)
grince(61.25, 1.2, .16); hurle('c5', 61.3, .20, .6); pose(np.sin(2 * np.pi * np.cumsum(520 - 440 * u(1.1) / 1.1) / R) * (1 - u(1.1) / 1.1), 61.3, .14); pschit(61.7, .8, .3); [goutte(x, .3) for x in (61.7, 61.95, 62.2)]; clac(62.2, .6)
# --- TERMINUS
salle_(62.6, 67.7); faience(62.6, 1.1); faience(62.68, .7); ding(62.62, .24); carillon(62.7, .14); ambiance(62.65, 64.4, lambda d: 1.1 * foule_(d)); [tape_ for tape_ in [tape(62.9, 64.3, .25)]]
KH('h11', 64.50, 1.66); [tch(x, .4) for x in (64.6, 65.3)]; KH('h12', 66.35, 1.68); couic(66.3, .04, .3); trompe(67.35, .07)
fouet(67.68, .5, .3); rame(67.7, 74.1, .55); KH('c4', 67.90, 1.55); [tch(x, .55) for x in (67.8, 68.5, 69.2)]; couic(69.75, .05, .25); pouf_(70.05, .4); KH('n4', 70.10, 1.52); [klic(x, .15) for x in np.arange(70.1, 71.8, .13)]
KH('h13', 72.10, 1.72); tch(72.75, .4); lame(72.75, .12, .5); aura_(72.8, 75.4, .17); cogne(73.2, 40, .8)
gresil(74.12, .3, .3); grave(74.1, 75.4, .22); KH('n5', 74.20, 1.55); [tch(x, .7) for x in (74.3, 74.75)]; battement(74.55, 1.); montee(74.6, .72, .38, 50, 800); clac(75.34, 1.6); cogne(75.34, 40, 1.5)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
