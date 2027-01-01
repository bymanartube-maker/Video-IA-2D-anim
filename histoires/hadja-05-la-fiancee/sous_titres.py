# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', .15, 2.05, 1690, 'Ma fille,/y’a un *os*, là.'), ('p', 3.05, 3.76, 1690, '…Y’*avait*.'), ('p', 3.88, 5.28, 1690, 'Elle est *parfaite*,/maman !'),
 ('n', 5.50, 6.42, 1690, '*PAS DE REFLET !*'), ('n', 6.44, 7.38, 1690, 'Le *jnoun*, c’est *ELLE* !'), ('p', 7.45, 7.98, 1690, '*Skout*.'), ('p', 8.0, 9.35, 1690, 'Elle est *sale*,/la cuillère.'),
 ('p', 9.80, 11.62, 1690, 'Bouge pas maman,/j’*débarrasse*.'), ('p', 11.75, 12.75, 1690, 'Mon fils…'), ('p', 12.77, 14.42, 1690, 'il a *JAMAIS*/*débarrassé*.'), ('p', 15.55, 17.25, 1690, '*MAMAAAN !!!*'),
 ('p', 18.55, 19.85, 260, 'Il est *où*,/mon *fils* ?!'), ('n', 21.45, 23.02, 1690, 'Attends… elle a pris/la *NAPPE* ?!'), ('p', 23.10, 23.72, 1690, 'Bah oui.'), ('p', 23.74, 24.72, 1690, 'C’est *moi*/qui l’ai *repassée*.'),
 ('p', 26.05, 28.18, 1690, 'Mais je fais/la *vaisselle* AUSSI !'), ('p', 28.30, 29.45, 1690, '*MENTEUR !!!*'), ('p', 33.10, 34.80, 1690, 'Maman…/il reste à *manger* ?'), ('p', 34.95, 35.45, 1690, 'Ah.'), ('p', 35.47, 36.58, 1690, 'Lui, c’est *l’vrai*.'), ('p', 37.75, 39.15, 1690, 'Bah quoi ?/J’ai *faim* !')]
CARTES = []
TR = [(7.45, 7.98, 1762, 'tais-toi')]
CPT = []
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])] + [f'Dialogue: 1,{h(a)},{h(b)},P,,0,0,0,,{{\\pos(540,{1270 if c == "2" else 1590})\\fs430\\bord16\\c&H4B2DFF&\\fscx170\\fscy170\\t(0,110,\\fscx100\\fscy100)}}{c}' for a, b, c in CPT] + [f'Dialogue: 2,{h(vers(a))},{h(vers(b))},P,,0,0,0,,{{\\pos(540,{y + 90 * i})\\fs{(78, 120)[i]}\\bord7\\c&H{("FFFFFF", "3CD6FF")[i]}&\\fad(80,120)}}{c}' for a, b, y, *L in CARTES for i, c in enumerate(L) if c] + [f'Dialogue: 2,{h(a)},{h(b)},N,,0,0,0,,{{\\pos(540,{y})\\fs50\\bord4\\c&HE8E0FF&}}({x})' for a, b, y, x in TR]
out += [f'Dialogue: 3,{h(a)},{h(b)},P,,0,0,0,,{{\\pos(540,198)\\fs102\\bord8}}' + x for a, b, x in [(0, 2.9, 'La fiancée est un {\\c&H4B2DFF&}JNOUN{\\c&HFFFFFF&}\\h?!')]]   # accroche : lisible dès la première image
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
