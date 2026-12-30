# Son de L'Hadja ép. 02 : ticket 48 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
# --- ACCROCHE
amb(0, 6.6); grave(0, 2.6, .10); moni(.55, 6.4); KH('h1', .10, 1.56); [klic(x, .55) or pose(boum(180, .09, 34), x, .5) for x in (.02, .56, 1.18, 1.80)]; couic(2.55, .10, .3); os_(2.68, .9); fouet(2.90, .35, .3); tete_(3.01, .9); tete_(3.43, 1.2); tete_(3.67, .6); roule(3.67, 4.0, .12)
grave(3.9, 4.9, .16); couic(3.98, .05, .2); KH('p1', 4.10, 1.45); KH('h2', 5.0, 1.6); fouet(5.62, .35, .3); fouet(6.02, 1.0, .28); frappe(6.03, 62, 1.8); clac(6.03, .9); fouet(6.12, .6, .5); trompe(6.36, .08)
# --- UNE HEURE AVANT
fouet(6.62, .6, .4); amb(6.6, 10.4, 1.3); gresil(7.1, .3, .2); gresil(7.9, .25, .2); moni(6.9, 10.3); KH('n1', 6.65, 1.42); porte_(8.5, .3, .4); vent_ = ambiance(8.5, 10.4, lambda d: .5 * vent(d)); [tch(x, .5) for x in (8.9, 9.4, 9.9)]; aura_(8.8, 10.4, .11)
# --- « CHUCHOTE »
pose(rev(br(.2, 300, 5000) * np.exp(-u(.2) * 16), 1., .3), 10.38, .8); crisse(10.38, .30, .16); KH('h3', 10.42, 1.6); chutN('n2', 13.40, 1.35); [tch(x, .5) for x in (13.6, 14.05)]
# --- LA SALLE
amb(14.3, 23.4); moni(14.5, 23.2, 1.0); goutter(14.3, 21.8, .08); chutN('n3', 14.35, 1.45); klic(14.5, .3); fouet(15.98, .6, .25); gong_(16.55, .16); grince(17.35, 1.2, .10); [os_(x, .22) for x in (17.6, 17.95, 18.3)]; KH('p2', 17.32, 1.5); KH('h4', 19.76, 1.6); trompe(21.55, .09)
# --- L'INFIRMIÈRE
[ding(x, .34) for x in (22.24, 22.58, 22.92)]; grave(22.2, 23.7, .20); os_(23.50, 1.1); [os_(23.50 + .04 * k0, .8) for k0 in range(4)]; montee(23.3, .4, .30, 90, 900)
cris(23.70, (('c1', 1.0, .8), ('c4', 1.1, .7)), .95, .55); monstre('i1', 23.55, 1.75, .80); machoire(23.71, .8); gresil(24.4, .3, .3); amb(25.2, 26.7); KH('h5', 25.28, 1.6); trompe(26.45, .07)
# --- 46, 47… 49
amb(26.7, 31.5); gong_(26.72, .18); gong_(27.56, .20); chutN('n4', 26.78, 1.5); gong_(28.68, .30); cogne(28.70, 40, 1.8); tele_(28.70, .7); KH('n5', 28.72, 1.55); cogne(29.92, 46, 1.4); aura_(29.9, 31.5, .16); KH('h6', 29.98, 1.68)
crisse(31.58, .3, .12); cogne(31.62, 36, 1.8); tonnerre(31.62, .6, 1.2); [os_(31.64 + .07 * k0, .7) for k0 in range(6)]; [rale(x, .5, .2, 58) for x in (31.8, 32.2)]; murmure(31.7, 32.9, .14); grave(31.6, 32.9, .22)
# --- DRIFT
clac(32.95, 1.0); pneu(32.95, 1.2, .24); roule(32.9, 37.3, .28); KH('n6', 33.0, 1.5); [(frappe(x, 62, .9), pouf_(x, .5)) for x in (33.35, 33.75, 34.1, 34.42)]; pneu(34.5, .5, .20); [(frappe(x, 66, .75), pouf_(x + .02, .5)) for x in np.arange(34.85, 36.35, .30)]; KH('h7', 34.76, 1.68); [hurle(c0, x, .16, .6) for c0, x in (('c4', 35.9), ('c3', 36.1))]
pneu(36.4, .9, .30); fouet(36.45, .8, .4); [(frappe(x, 58, 1.1), clac(x, .5)) for x in (36.52, 36.62, 36.72, 36.82, 36.92, 37.02)]; debris(37.1, 6, .4)
# --- LES RADIOS
grave(37.5, 41.0, .12)
for x in (37.96, 38.77): fouet(x - .05, .7, .22); frappe(x, 50, 1.8); os_(x + .02, 1.5); [crac(x + .05 * k0, .9) for k0 in range(3)]; ding(x + .06, .10)
KH('h8', 37.55, 1.62); klic(39.93, 1.4); pose(boum(150, .2, 16), 39.93, 1.2); trompe(40.72, .10)
# --- MON SALON
bullet(41.0, 1.5, .3); battement(41.15, .8); battement(41.75, .9); aura_(41.3, 42.8, .10); KH('h9', 41.1, 1.62); montee(41.9, .9, .35, 60, 600); clac(42.80, 1.4); cogne(42.80, 32, 2.0); tonnerre(42.82, .7, 1.4); KH('h10', 42.98, 1.75); [pouf_(43.75 + .045 * k0, .45) for k0 in range(12)]; [couic(43.8 + .12 * k0, .05, .2) for k0 in range(5)]; youyou(43.6, 1.2, 1050, .10)
KH('h11', 45.05, 1.62); [(fouet(x, .5, .2), ding(x + .05, .14)) for x in (45.18, 46.58, 47.18)]; [couic(x, .05, .3) for x in (46.2, 47.5)]
[couic(48.0 + .19 * k0, .07, .22) for k0 in range(8)]; KH('p3', 48.0, 1.62); [hurle(c0, x, .10, .7) for c0, x in (('c3', 48.3), ('c4', 48.9))]; verre_(49.40, 1.3, 30); frappe(49.40, 52, 1.2)
# --- LE DOCTEUR
grave(49.7, 55.1, .24); [pied(x, .8) for x in (49.80, 50.12)]; frappe(50.42, 40, 2.3); cogne(50.43, 32, 2.0); clac(50.43, 1.0); tonnerre(50.44, .8, 1.8); debris(50.5, 10, .5); rugit(50.5, .9, .35); aura_(50.4, 55.0, .15); [lame(x, .14, .5) for x in (50.8, 51.0)]
pose(br(.18, 900, 8000) * np.exp(-u(.18) * 12), 51.52, .7); monstre('d1', 51.52, 1.65, .72); rale(53.2, .5, .2)
pose(br(.42, 1400, 9000) * (np.sin(2 * np.pi * 31 * u(.42)) > -.3), 54.10, .75); fouet(54.12, .5, .3); chutN('n7', 53.95, 1.6)
ambiance(55.1, 56.5, lambda d: .3 * vent(d)); KH('h12', 55.25, 1.62); battement(56.3, .9); battement(56.85, 1.0); montee(57.15, .5, .35, 60, 500)
cogne(57.72, 30, 2.3); tonnerre(57.72, .9, 2.0); aura_(57.7, 64.6, .19); ambiance(57.75, 60.2, lambda d: feu(d) * 1.3 + .8 * vent(d)); [gresil(x, .16, .3) for x in (58.2, 58.7, 59.2, 59.7)]; debris(57.9, 8, .4); rugit(59.1, .8, .3)
# --- COMBAT
[fouet(x, .35, .12) for x in np.arange(60.2, 61.55, .11)]; [(klic(x, 1.5), lame(x, .30, .5), cogne(x, 74, .7)) for x in (60.27, 60.57, 60.87, 61.17, 61.47)]
for k0 in range(5): x = 61.6 + .27 * k0; laser(x, .20, 3000, 500, .16); fouet(x + .08, .9, .2); griffe_(x + .10, .5); cogne(x + .12, 70, .6); verre_(x + .12, .45, 9)
lame(62.75, .6, .8)
KH('h17', 63.18, 1.6); klic(63.5, .4); pschit(63.8, .3, .2); fouet(64.24, .5, .15); pose(rev(boum(300, .2, 14), .6, .3), 64.30, 1.2); couic(64.31, .30, .5); hurle('c4', 64.32, .55, .45); trompe(64.5, .08)
# --- CHARGEZ… ON DÉGAGE
[tape(64.66 + .13 * k0, 64.70 + .13 * k0, .5) or pose(br(.08, 1500, 7000) * np.exp(-u(.08) * 30), 64.66 + .13 * k0, .4) for k0 in range(9)]; defib(64.8, 1.4, .26); [gresil(x, .2, .5) for x in (64.7, 65.0, 65.3, 65.6, 65.9)]; KH('h13', 64.98, 1.72); bip(65.95, .16, 1760, .22)
fouet(66.22, .9, .4)
KH('h14', 67.05, 1.85); frappe(67.30, 34, 2.7); cogne(67.31, 28, 2.4); clac(67.31, 1.6); pose(br(.12, 1200, 12000) * np.exp(-u(.12) * 30), 67.30, 1.8); [gresil(67.32 + .13 * k0, .2, .7) for k0 in range(8)]; tonnerre(67.35, .8, 1.4)
frappe(68.5, 40, 2.2); debris(68.52, 14, .6); tonnerre(68.5, .7, 1.4); monstre('d2', 68.55, 1.5, .86); x = u(1.7); pose(np.sin(2 * np.pi * np.cumsum(1500 - 1150 * x / 1.7) / R) * np.minimum(1, x / .1) * (1 - x / 1.7), 68.6, .12); carillon(70.28, .5)
# --- CHUTE
amb(71.0, 81.1); moni(71.2, 75.8, 1.0); gong_(71.0, .14); KH('m1', 71.0, 1.55); KH('h15', 73.18, 1.62); KH('m2', 74.45, 1.6); battement(76.0, .8); battement(76.5, 1.0); aura_(76.4, 77.1, .18); cogne(76.45, 40, 1.4); gresil(76.5, .3, .3)
chutN('n8', 77.12, 1.5); goutte(78.9, .12); crisse(79.66, .15, .08); KH('h16', 79.8, 1.75); klic(81.05, 1.2)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
