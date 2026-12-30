# Son de L'Hadja ép. 03 : il manque un papier (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
# --- ACCROCHE
hall(0, 6.65); grave(0, 1.5, .18); cogne(0, 44, 1.2); monstre('e1', .10, 1.75, .82); tampon(.02, .7); fouet(.72, .8, .25); cogne(.76, 36, 1.8); gresil(.78, .3, .25); aura_(.72, 1.55, .15)
KH('c1', 1.58, 1.62); [papier(x, .16, .14) for x in (1.8, 2.3, 2.9)]; couic(3.05, .06, .25)
pli_(3.48, 1.1); pli_(3.72, 1.2); pli_(3.96, 1.3); hurle('c4', 3.50, .20, .35); [papier(x, .4, .15) for x in (3.6, 3.84, 4.05)]
fouet(4.28, .6, .2); clac(4.46, 1.5); cogne(4.46, 48, 1.3); klic(4.60, .7); KH('h1', 4.92, 1.65); [tch(x, .35) for x in (5.0, 5.3)]
# --- UNE HEURE AVANT
fouet(6.62, .7, .4); ambiance(6.6, 8.5, lambda d: vent(d) * 1.1); tonnerre(7.58, .7, 1.6); KH('n1', 6.75, 1.42); [tch(x, .4) for x in (6.95, 7.45, 7.95)]; fouet(8.46, .5, .3); hall(8.5, 12.9); porte_(8.5, .25, .35); [tch(x, .5) for x in (8.8, 9.3, 9.8)]; grince(9.2, 1., .07)
pose(rev(br(.2, 300, 5000) * np.exp(-u(.2) * 16), 1., .3), 10.13, .8); crisse(10.13, .25, .13); KH('h2', 10.2, 1.62); aura_(10.2, 11.3, .10)
# --- LE COULOIR
fouet(12.88, .6, .35); arch(12.85, 24.1); feuilles(12.9, 14.1, .05); [tch(x, .5) for x in (13.0, 13.5)]; klic(12.95, .5); klic(13.35, .4); gresil(13.36, .25, .15); KH('p1', 13.2, 1.55); tiroir_(14.08, .22, .7); papier(14.2, .35); grave(13.9, 15.75, .10)
goutte(15.1, .10); goutte(15.5, .10); fouet(15.74, .5, .2); KH('h3', 15.85, 1.62); fouet(18.1, .6, .2); tiroir_(18.12, .15, 1.1); cogne(18.29, 52, 1.7); hurle('c3', 18.12, .08, .3); [papier(18.35 + .1 * k0, .2) for k0 in range(3)]
grave(18.7, 19.84, .20); [tch(x, .4) for x in (18.95, 19.4)]; grince(18.9, .9, .10); battement(19.1, .7); battement(19.55, .9)
cris(19.86, (('x1', 1.0, .8), ('c4', 1.1, .7)), .95, .55); monstre('i1', 19.90, 1.85, .82); [agrafe(19.90 + .05 * k0, .5) for k0 in range(4)]; feuilles(19.9, 22, .10); aura_(19.9, 22, .15); rale(21.6, .4, .2)
arch(22, 24.1); fouet(22.0, .4, .2); KH('h4', 22.05, 1.72); fouet(23.50, .9, .2); frappe(23.52, 60, 1.9); hurle('c4', 23.54, .22, .4); debris(23.75, 5, .4)
# --- L'ARMÉE DE PAPIER
fouet(24.08, .7, .35); grave(24.1, 28.3, .18); feuilles(24.1, 28.3, .10); aura_(24.1, 26, .13); [pose(boum(70 + 8 * (k0 % 3), .2, 18), 24.15 + .16 * k0, .55) for k0 in range(24)]; KH('n2', 24.2, 1.5); [rale(x, .4, .16, 60) for x in (24.5, 25.3, 27.2)]; murmure(24.2, 26, .12)
KH('h5', 26.15, 1.62); papier(26.9, .3); lame(27.05, .16, .6); carillon(27.05, .10)
for x, g0 in ((28.72, 1.), (29.97, 1.)): fouet(x - .22, .9, .22); [fouet(x - .2 + .08 * k0, .25, .1) for k0 in range(3)]; frappe(x, 60, 1.6 * g0); lame(x, .16, .4); [papier(x + .06 * k0, .3) for k0 in range(6)]; debris(x + .1, 5, .35)
KH('h6', 28.40, 1.68); x = u(.7); pose(np.sin(2 * np.pi * np.cumsum(1400 - 1000 * x / .7) / R) * np.minimum(1, x / .1), 30.93, .10); cogne(31.65, 30, 2.4); frappe(31.65, 40, 2.0); debris(31.68, 12, .6); tonnerre(31.66, .6, 1.2); clac(31.66, 1.)
fouet(32.38, .9, .4); feuilles(32.4, 36.4, .30); aura_(32.4, 34.7, .17); ambiance(32.4, 34.7, lambda d: vent(d) * 1.2); KH('n3', 32.5, 1.6); [(frappe(x, 66, .8), papier(x, .4)) for x in (32.95, 33.25, 33.55, 33.85, 34.2)]; montee(34.1, .55, .28, 80, 700)
for x in (34.82, 35.24, 35.66, 36.08): griffe_(x, .7); lame(x + .03, .28, .5); papier(x + .04, .6, .3); cogne(x + .05, 66, .9)
[agrafe(x, 1.2) for x in (36.58, 36.76, 36.94)]; cogne(36.94, 60, 1.0); KH('h7', 37.05, 1.7); [rale(x, .4, .14) for x in (37.6, 38.1)]
# --- LE GOÛTER
fouet(38.52, .5, .3); arch(38.55, 44.9); feuilles(38.6, 42.1, .06); [(pose(boum(90, .16, 22), x, .4), papier(x, .16)) for x in np.arange(38.7, 40.4, .31)]; KH('n4', 38.7, 1.5)
croque = lambda a, g=.5: [(crac(a + .06 * k0, g * (1 - .2 * k0)), pose(br(.05, 1500, 8000) * np.exp(-u(.05) * 50), a + .06 * k0, g * .7)) for k0 in range(3)]
croque(39.50, .55); [croque(x, .16) for x in (39.9, 40.2)]; KH('h8', 40.5, 1.65); fouet(41.62, .8, .2); frappe(41.67, 62, 1.8); hurle('c3', 41.69, .16, .35); fouet(42.08, .4, .2); KH('n5', 42.3, 1.58); croque(42.72, .5); croque(43.3, .2)
grave(43.8, 45, .26); [pied(x, .9) for x in (44.10, 44.58, 44.86)]; [gresil(x, .2, .22) for x in (44.1, 44.6)]; feuilles(43.85, 45, .16)
# --- LE DIRECTEUR
ambiance(44.95, 60.7, lambda d: .35 * vent(d)); fouet(45.0, .8, .4); frappe(45.37, 36, 2.4); cogne(45.38, 30, 2.1); tonnerre(45.39, .8, 1.8); debris(45.42, 12, .6); aura_(45.4, 49.6, .14); grave(45.4, 49.6, .18); rugit(45.55, .75, .30); [tampon(x, .5) for x in (45.6, 45.75, 45.95)]
monstre('d1', 46.4, 1.75, .74); rale(47.9, .35, .2); [(fouet(48.25 + x, .6, .2), tampon(48.25 + x, 1.2), cogne(48.25 + x, 50, 1.1)) for x in (.12, .42, .72, 1.02)]; [tch(x, .45) for x in (48.5, 48.95, 49.4)]
klic(49.75, .8); ding(49.80, .22); carillon(49.9, .10); monstre('d2', 49.75, 1.6, .80); KH('h9', 51.65, 1.62); trompe(52.6, .07); papier(53.0, .25); papier(53.6, .25)
montee(53.9, .4, .3, 80, 800); cogne(54.32, 34, 2.0); gong_(54.33, .14); aura_(54.3, 55.9, .18); feuilles(54.3, 57.3, .34); [gresil(x, .14, .22) for x in (54.5, 54.9, 55.4)]; KH('n6', 55.0, 1.72)
fouet(55.88, .9, .35)
for k0 in range(6): x = 55.92 + .24 * k0; griffe_(x, .5); frappe(x + .03, 66, .8); papier(x + .03, .5)
rugit(56.0, .9, .30); fouet(57.3, .4, .3); papier(57.45, .3, .35); monstre('d3', 57.75, 1.65, .76); fouet(58.0, .7, .2); tampon(58.02, 2.2); frappe(58.02, 44, 2.0); cogne(58.03, 32, 1.8)
battement(59.3, .8); battement(60.0, 1.0)
# --- COLÈRE
battement(60.75, 1.1); KH('h10', 60.95, 1.66); montee(61.6, .88, .40, 50, 700); aura_(61.4, 62.5, .10); cogne(62.5, 28, 2.4); tonnerre(62.5, .9, 2.0); aura_(62.5, 67.4, .20); ambiance(62.5, 64.1, lambda d: feu(d) * 1.3 + .8 * vent(d)); [gresil(x, .16, .32) for x in (62.7, 63.0, 63.35, 63.75)]; feuilles(62.5, 67.4, .14); debris(62.6, 6, .4)
for k0 in range(6): x = 64.1 + .30 * k0; fouet(x + .1, .9, .22); griffe_(x + .16, .45); (frappe(x + .22, 62, 1.0), klic(x + .22, .8)) if k0 % 2 else tampon(x + .2, 1.1)
rugit(64.6, .8, .25)
for k0 in range(13): x = 65.98 + .11 * k0; (frappe(x, 74 - 2 * (k0 % 4), .95), pose(br(.05, 1200, 9000) * np.exp(-u(.05) * 60), x, .8))
hurle('c2', 66.3, .18, .8)
# --- CLASSÉ
pose(br(.18, 900, 8000) * np.exp(-u(.18) * 12), 67.40, .6); battement(67.75, .7); KH('h11', 68.2, 1.66); fouet(68.55, .9, .25); cogne(68.57, 34, 1.8); lame(68.58, .30, 1.0); montee(68.75, .5, .35, 60, 700)
aura_(69.2, 71.1, .20); feuilles(69.2, 73.3, .16); KH('h12', 69.6, 1.80); montee(70.2, .92, .5, 50, 900); hurle('c5', 70.5, .12, .5)
frappe(71.2, 30, 2.9); cogne(71.21, 26, 2.6); tampon(71.2, 2.4); tonnerre(71.25, 1.0, 2.0); debris(71.3, 16, .7); pose(br(.12, 1200, 12000) * np.exp(-u(.12) * 30), 71.2, 1.8); monstre('d4', 71.3, 1.35, .84); x = u(1.4); pose(np.sin(2 * np.pi * np.cumsum(1300 - 1000 * x / 1.4) / R) * np.minimum(1, x / .1) * (1 - x / 1.4), 71.8, .10)
[papier(x, .28, .3) for x in (73.4, 73.75, 74.1)]; papier(74.42, .5, .2); goutte(74.6, .15)
# --- CHUTE
hall(75.0, 87.9); ding(75.0, .24); KH('m1', 75.0, 1.6); KH('h13', 76.9, 1.62); tampon(78.4, .25); KH('m2', 79.05, 1.6); papier(79.95, .5, .22); ding(80.05, .12); trompe(81.45, .08); fouet(81.8, .4, .2); KH('h14', 81.9, 1.75); cogne(82.85, 34, 2.0); tonnerre(82.85, .6, 1.5); aura_(82.8, 87.9, .17); [gresil(x, .18, .3) for x in (82.9, 83.4, 84.0)]; feuilles(84.7, 86.9, .10)
KH('n7', 84.75, 1.5); crisse(86.80, .15, .08); KH('h15', 86.92, 1.85); klic(87.95, 1.2)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
