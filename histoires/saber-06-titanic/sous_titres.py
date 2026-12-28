# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .05, 1.72, 1660, 'Il a *soixante secondes*/pour sortir du *Titanic*.'), ('n', 1.74, 2.98, 1660, 'Sinon… il *coule* avec.'),
 ('n', 3.95, 4.80, 1660, 'Dans cet ascenseur,'), ('n', 4.82, 6.22, 1660, 'chaque bouton…/c’est *une époque*.'),
 ('p', 6.30, 7.85, BAS, 'Il… il est où,/*le rez-de-chaussée* ?'), ('p', 10.25, 11.80, BAS, 'C’est… c’est pas/*mon étage*, ça.'),
 ('n', 11.97, 13.75, 1660, 'Les portes se rouvrent/dans *soixante secondes*.'), ('n', 13.77, 15.05, 1660, 'Il doit juste *survivre*.'),
 ('p', 15.30, 16.55, 1660, 'Tout va bien, monsieur.'), ('p', 16.57, 18.15, 1660, 'Le Titanic/est *insubmersible*.'),
 ('p', 18.25, 20.32, BAS, 'Insubmersible ? Frère…/y a de *l’eau* partout !'),
 ('n', 20.45, 21.85, 1660, 'À chaque fois que/*la lumière saute*…'), ('n', 21.87, 23.05, 1660, 'il se *rapproche*.'),
 ('p', 23.25, 24.15, 1660, 'Tout va bien, monsieur.'), ('p', 24.17, 25.12, 1660, '*Suivez-moi*.'),
 ('p', 25.25, 26.85, BAS, '*Cligne des yeux*, là./C’est malpoli.'),
 ('n', 27.97, 28.88, BAS, 'Regarde bien *ses pieds*.'), ('n', 28.90, 29.98, BAS, 'Ils touchent *pas le sol*.'),
 ('n', 30.05, 30.95, 1660, 'C’est pas *un homme*.'), ('n', 30.97, 31.92, 1660, 'C’est *un appât* !'),
 ('p', 33.45, 34.95, BAS, 'Ah. D’accord. C’est/de *la pêche*, en fait.'),
 ('n', 35.05, 35.90, BAS, '*Vingt secondes* !'), ('n', 35.92, 37.08, BAS, 'Cours, Saber, *cours* !'),
 ('p', 37.15, 38.95, BAS, 'Je cours pas, moi./Je… je *marche vite*.'), ('p', 40.70, 42.10, BAS, 'Il est passé où,/*le gros* ?'),
 ('p', 43.55, 45.35, 1660, '*Tiens*, gros poisson !/*Mange ça* !'),
 ('n', 46.95, 47.36, BAS, '{\\fs130}*Trois !*'), ('n', 47.38, 47.78, BAS, '{\\fs130}*Deux !*'), ('n', 47.80, 48.25, BAS, '{\\fs130}*Un !*'),
 ('n', 53.05, 53.95, 1660, '*Prochaine époque* ?'), ('n', 53.97, 55.18, 1660, 'C’est *toi* qui choisis,/en commentaire.'),
 ('p', 55.30, 57.15, BAS, 'La prochaine fois…/je prends *les escaliers*.'), ('p', 58.30, 59.95, BAS, '*Quel étage*… monsieur ?')]
# chrono : (temps scène, secondes restantes) ; il saute quand la lumière saute
CH = [(12.42, 60.95), (21.20, 51.2), (21.21, 47), (22.18, 46), (22.19, 42), (31.92, 32.2), (31.93, 23.9), (34.9, 20.99), (39.0, 16.9), (39.22, 9.9), (46.94, 3.99), (47.38, 2.99), (47.80, 1.99), (48.22, .99), (48.30, 0)]
def reste(t):
    for (a, x), (b, y) in zip(CH, CH[1:]):
        if t < b: return x + (y - x) * (t - a) / (b - a)
    return 0
def chrono():
    o = []; pas = 1 / 30; t = CH[0][0]; a = t; v = 60; noir = [(21.20, 21.38), (22.18, 22.38), (31.92, 32.0), (33.26, 33.4), (39.0, 39.22), (43.24, 43.5)]
    while t < 49.3:
        t += pas; w = int(reste(t)) if t < 60 else 0
        if w != v or t >= 49.3: o.append((a, t, v)); a, v = t, w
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
