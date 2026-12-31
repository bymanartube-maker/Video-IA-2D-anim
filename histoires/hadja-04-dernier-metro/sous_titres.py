# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', .35, 1.48, 1640, '*Ti… cket…*'), ('p', 1.55, 2.45, 1690, 'J’*dors*.'), ('p', 2.85, 3.86, 1690, '*TICKET !!!*'), ('p', 4.0, 5.6, 1690, 'Oh ! Tu *postillonnes* !'),
 ('n', 5.80, 6.55, 1690, '*Minuit et quart* !'), ('n', 6.57, 7.45, 1690, 'Le *dernier métro* !'), ('n', 7.47, 9.36, 1690, 'Tous ceux qui fraudent/finissent *DANS LES MURS* !'), ('p', 9.45, 10.86, 1690, 'On avait *sauté*/le portique…'), ('p', 10.95, 11.85, 1690, 'Moi, j’*saute* plus rien.'), ('p', 11.87, 12.86, 1690, 'J’ai mal au *genou*.'), ('p', 12.95, 14.05, 1690, 'Tiens, ma *carte*.'), ('p', 14.30, 15.50, 1690, '*PÉRIMÉE !!!*'),
 ('n', 15.65, 17.75, 1690, 'Oh là là ! Toute la rame/*se lève* !'), ('p', 17.85, 18.72, 1690, 'Ah bah, *enfin* !'), ('p', 18.74, 20.12, 1690, 'Quelqu’un qui m’laisse/la *place* !'), ('p', 20.40, 21.95, 300, '*PLACE*/*PRIORITAIRE !!!*'), ('n', 24.30, 25.75, 1690, 'À *SOIXANTE-DIX-HUIT*/ans ?!'),
 ('n', 30.25, 32.05, 1690, 'Attends… elle mange/une *CLÉMENTINE* ?!'), ('p', 32.15, 32.72, 1690, '*Skout* !'), ('p', 32.74, 33.7, 1690, 'T’en veux *une* ?'),
 ('p', 44.60, 46.35, 1690, 'C’était ma seule/*belle photo*…'), ('p', 46.37, 47.42, 1690, 'ya l’*hmar* !'), ('p', 57.90, 59.10, 1690, '*TERMINUS !!!*'), ('p', 59.50, 60.70, 1690, 'Tout l’monde *descend* !'),
 ('p', 64.50, 66.20, 1690, 'Mais… c’est *où*, ici ?'), ('p', 66.35, 67.66, 1690, 'J’me suis trompée/de *sens*.'), ('p', 67.90, 69.95, 1690, 'Oh non !/*Encore elle !*'), ('n', 70.10, 71.10, 1690, 'Et toi, t’as déjà/*fraudé* ?'), ('n', 71.12, 71.98, 1690, 'Dis-le en *comm*…'), ('p', 72.10, 72.85, 1690, 'Et toi, l’*micro*…'), ('p', 72.87, 74.05, 1690, 'Il est où, ton *ticket* ?'), ('n', 74.20, 75.2, 1690, '*Euh…*')]
CARTES = [(5.80, 7.5, 300, '', 'LIGNE 13 ½')]
TR = [(32.15, 32.72, 1762, 'tais-toi'), (46.37, 47.42, 1762, 'espèce d’âne')]
CPT = []
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])] + [f'Dialogue: 1,{h(a)},{h(b)},P,,0,0,0,,{{\\pos(540,{1270 if c == "2" else 1590})\\fs430\\bord16\\c&H4B2DFF&\\fscx170\\fscy170\\t(0,110,\\fscx100\\fscy100)}}{c}' for a, b, c in CPT] + [f'Dialogue: 2,{h(vers(a))},{h(vers(b))},P,,0,0,0,,{{\\pos(540,{y + 90 * i})\\fs{(78, 120)[i]}\\bord7\\c&H{("FFFFFF", "3CD6FF")[i]}&\\fad(80,120)}}{c}' for a, b, y, *L in CARTES for i, c in enumerate(L) if c] + [f'Dialogue: 2,{h(a)},{h(b)},N,,0,0,0,,{{\\pos(540,{y})\\fs50\\bord4\\c&HE8E0FF&}}({x})' for a, b, y, x in TR]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
