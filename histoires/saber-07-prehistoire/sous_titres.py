# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .06, 1.50, BAS, 'S’il bouge…/il est *mort*.'), ('p', 1.55, 3.05, BAS, 'Ça tombe bien,/j’ai *pas envie de bouger*.'),
 ('n', 4.05, 5.20, 1660, 'L’ascenseur l’a lâché'), ('n', 5.22, 6.85, 1660, '*soixante-six millions*/d’années en arrière.'),
 ('p', 6.95, 8.45, BAS, 'Y a… y a *personne*, ici ?'), ('n', 8.75, 10.65, 1660, 'Les portes se rouvrent/dans *soixante secondes*.'),
 ('n', 12.25, 13.25, 1660, 'Règle numéro un :'), ('n', 13.27, 14.58, 1660, 'face au *T-Rex*…/*bouge pas*.'),
 ('p', 17.10, 18.45, BAS, 'Tu… tu *pues de la bouche*,/frère.'), ('p', 21.00, 22.55, BAS, '« Y a… y a *personne*, ici ? »'),
 ('p', 23.00, 24.15, BAS, 'Qui… *qui a parlé*, là ?'), ('n', 24.62, 26.50, 1660, 'Cette voix…/c’est *la sienne*.'),
 ('n', 26.68, 27.55, 1660, 'C’est *un raptor*…'), ('n', 27.57, 28.48, 1660, 'et il *copie sa voix* !'), ('p', 28.60, 29.78, 1660, '« Y a *personne*, ici ? »'),
 ('n', 29.85, 30.95, BAS, '*Vingt secondes* !'), ('p', 31.15, 32.40, BAS, 'Ah. *Mon ascenseur*.'),
 ('n', 35.15, 36.65, 1660, 'C’était pas *l’ascenseur* !'), ('p', 36.80, 38.25, BAS, 'Moi aussi,/je sais *imiter*.'), ('p', 38.45, 40.20, 1660, '{\\fs120}*RAAAH !*'),
 ('p', 44.52, 45.75, BAS, 'Ah oui, *quand même* !'),
 ('n', 45.85, 46.26, BAS, '{\\fs130}*Trois !*'), ('n', 46.28, 46.68, BAS, '{\\fs130}*Deux !*'), ('n', 46.70, 47.20, BAS, '{\\fs130}*Un !*'),
 ('p', 49.80, 51.20, BAS, 'Moi, j’aime pas/*les animaux*.'), ('n', 51.45, 52.30, 190, '*Prochaine époque* ?'), ('n', 52.32, 53.65, 190, 'C’est *toi* qui choisis,/en commentaire.'),
 ('p', 54.10, 55.55, BAS, '« Moi, j’aime pas/*les animaux*. »'), ('p', 56.00, 57.45, BAS, 'J’ai… j’ai *rien dit*, moi.')]
# chrono : (temps scène, secondes restantes) ; il saute à chaque éclair
CH = [(9.26, 60.95), (20.70, 49.4), (20.71, 45.9), (24.30, 42.2), (24.31, 36.9), (25.10, 36.1), (25.11, 31.9), (25.90, 31.1), (25.91, 24.7), (29.84, 20.99), (34.10, 16.7), (35.10, 15.9), (41.72, 9.2), (45.84, 3.99), (46.28, 2.99), (46.70, 1.99), (47.12, .99), (47.38, 0)]
def reste(t):
    for (a, x), (b, y) in zip(CH, CH[1:]):
        if t < b: return x + (y - x) * (t - a) / (b - a)
    return 0
def chrono():
    o = []; pas = 1 / 30; t = CH[0][0]; a = t; v = 60; noir = [(33.96, 34.1), (34.96, 35.1)]
    while t < 48.3:
        t += pas; w = int(reste(t)) if t < 60 else 0
        if w != v or t >= 48.3: o.append((a, t, v)); a, v = t, w
    r = []
    for a, b, v in o:
        c = '4B2DFF' if v <= 20 else 'FFFFFF'; z = 172 if v > 20 else 200
        r.append(f'Dialogue: 1,{h(a)},{h(b)},P,,0,0,0,,{{\\pos(540,330)\\fs{z}\\bord7\\c&H{c}&\\t(0,90,\\fscx{100}\\fscy{100})\\fscx112\\fscy112}}0:{v:02d}')
    return r
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])] + chrono()
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
