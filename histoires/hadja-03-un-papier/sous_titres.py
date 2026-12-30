# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', .10, .78, 1640, 'Il *manque*…'), ('p', .80, 1.52, 1640, '*UN PAPIER !*'), ('p', 1.58, 2.40, 1640, 'Non non non, *attendez* !'), ('p', 2.42, 3.38, 1640, 'J’ai la *photocopie* !'), ('p', 4.92, 5.82, 1640, '*Pauvre* monsieur !'), ('p', 5.84, 6.62, 1640, 'Bon, à *moi* !'),
 ('n', 6.75, 7.50, BAS, 'Une heure *avant* !'), ('n', 7.52, 9.0, BAS, 'La *CAF* la plus hantée/de *FRANCE* !'), ('n', 9.02, 10.12, BAS, 'Personne n’en est/*jamais* ressorti…'), ('p', 10.20, 11.05, 1640, '*Skout*, toi !'), ('p', 11.07, 12.82, 1640, 'C’est normal,/ça ferme à *midi* !'),
 ('p', 13.20, 14.15, 1640, '*Aidez-moi*…'), ('p', 14.17, 15.68, 1640, 'Je suis là depuis/*1998*…'), ('p', 15.85, 17.25, 1640, 'T’avais qu’à faire/des *photocopies*,'), ('p', 17.27, 18.10, 1640, 'ya l’*hmar* !'), ('p', 19.90, 21.90, 1660, '*JUSTIFICATIF*/*DE DOMICILE !!!*'), ('p', 22.05, 22.90, 1690, '*Bla3 fommek* !'), ('p', 22.92, 23.95, 1690, 'J’suis pas *sourde* !'),
 ('n', 24.20, 25.15, 1640, 'Oh là là,/ils *arrivent* !'), ('n', 25.17, 26.05, 1640, 'Par *centaines* !'), ('p', 26.15, 27.05, 1690, 'Attends, mon *fils*.'), ('p', 27.07, 28.25, 1690, 'J’ai tout dans/le *cabas*.'), ('p', 28.40, 29.50, 1690, 'Facture *EDF* !'), ('p', 29.52, 30.70, 1690, 'Livret de *famille* !'), ('p', 30.72, 32.15, 1690, 'La garantie/du *frigo* !'),
 ('n', 32.50, 34.65, 1690, 'Elle les découpe avec/des *PHOTOCOPIES* !'), ('p', 37.05, 38.25, 1690, 'Toi, tu *restes* là.'), ('n', 38.70, 40.42, 1690, 'Attends… elle mange/un *MAKROUT* ?!'), ('p', 40.50, 41.60, 1690, 'Bah quoi ?/J’ai *faim* !'), ('n', 42.30, 43.75, 1690, 'Et une/*corne de gazelle* !!'),
 ('p', 46.40, 47.10, 1690, '*Dossier*…'), ('p', 47.12, 48.20, 1690, '*INCOMPLET !*'), ('p', 49.75, 51.50, 1690, 'Oh… des *gâteaux* !'), ('p', 51.65, 52.45, 1690, 'Eh *non* !'), ('p', 52.47, 54.25, 1690, 'Mes *papiers*,/depuis 1974.'), ('n', 55.0, 56.35, 1690, 'La boîte à/*GÂTEAUX !!!*'), ('p', 57.75, 59.05, 1690, 'C’est *REFUSÉ* !'),
 ('p', 60.95, 62.35, 1690, 'T’as tamponné/mon *neveu* ?!'), ('p', 68.20, 69.10, 1690, 'Ton *dossier*…'), ('p', 69.60, 70.35, 1690, '*CLASSÉ !*'), ('p', 70.37, 71.18, 1690, 'Allez, *dehors* !'), ('p', 71.35, 73.2, 260, '*AAAAAAH !!!*'),
 ('p', 75.0, 76.82, 1690, 'Votre dossier est/*complet*, madame !'), ('p', 76.90, 77.45, 1690, '*Ah* !'), ('p', 77.47, 78.95, 1690, 'Et je touche/*combien* ?'), ('p', 79.05, 79.70, 1690, '*Rien*.'), ('p', 79.72, 81.75, 1690, 'C’est vous qui nous/devez *843 euros*.'), ('p', 81.90, 82.85, 1690, '*Chawala ?!*'), ('p', 82.87, 84.60, 1690, '*843 euros ?!*'),
 ('n', 84.75, 86.12, 1690, 'Et toi, il te manquait/*quel papier* ?'), ('n', 86.14, 86.90, 1690, 'Dis-le en *comm*…'), ('p', 86.92, 88.2, 1690, '*SKOUT !*')]
CARTES = [(6.75, 8.45, 330, '', 'UNE HEURE AVANT')]
# petites traductions sous les mots arabes
TR = [(10.20, 11.05, 1712, 'tais-toi'), (17.27, 18.10, 1712, 'espèce d’âne'), (22.05, 22.90, 1762, 'ferme ta bouche'), (81.90, 82.85, 1762, 'quoi ?!')]
CPT = []
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])] + [f'Dialogue: 1,{h(a)},{h(b)},P,,0,0,0,,{{\\pos(540,{1270 if c == "2" else 1590})\\fs430\\bord16\\c&H4B2DFF&\\fscx170\\fscy170\\t(0,110,\\fscx100\\fscy100)}}{c}' for a, b, c in CPT] + [f'Dialogue: 2,{h(vers(a))},{h(vers(b))},P,,0,0,0,,{{\\pos(540,{y + 90 * i})\\fs{(78, 120)[i]}\\bord7\\c&H{("FFFFFF", "3CD6FF")[i]}&\\fad(80,120)}}{c}' for a, b, y, *L in CARTES for i, c in enumerate(L) if c] + [f'Dialogue: 2,{h(a)},{h(b)},N,,0,0,0,,{{\\pos(540,{y})\\fs50\\bord4\\c&HE8E0FF&}}({x})' for a, b, y, x in TR]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
