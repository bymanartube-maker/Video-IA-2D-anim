# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .02, 1.05, 1660, 'Personne *ne sort*'), ('n', 1.07, 2.40, 1660, 'de cette laverie/*vivant*.'),
 ('n', 3.55, 4.50, BAS, '*Trois heures* du mat’.'), ('n', 4.52, 5.98, BAS, 'Lui, il vient laver/*son jogging*.'),
 ('p', 6.15, 8.25, BAS, 'C’est… c’est tranquille,/*y a personne*.'),
 ('n', 8.35, 9.45, BAS, 'Et là, les lumières/*s’éteignent*…'), ('n', 9.47, 10.65, BAS, '*une par une*.'),
 ('p', 10.72, 11.10, BAS, '*Wesh* !'), ('p', 11.12, 12.38, BAS, 'Qui a… qui a/*éteint la lumière* ?'),
 ('n', 16.25, 18.05, BAS, 'Frérot…/elle est *derrière toi* !'),
 ('p', 20.18, 22.20, BAS, 'Ma… madame…/vous *puez la lessive*.'),
 ('n', 22.40, 23.35, BAS, 'C’est *la Lavandière*.'), ('n', 23.37, 24.85, BAS, 'Elle lave les vêtements/*des morts*…'), ('n', 24.87, 26.35, BAS, 'et les morts sont/*encore dedans*.'),
 ('p', 26.60, 27.95, 1660, 'Donne-moi… *ta peau*.'),
 ('p', 28.22, 29.55, BAS, 'À *trente degrés*, alors.'), ('p', 29.57, 30.95, BAS, 'Sinon ça *ré-rétrécit*.'),
 ('n', 31.15, 32.30, BAS, '*Lève pas* la tête…'), ('n', 32.32, 33.55, BAS, 'Lève *surtout pas*/la tête.'),
 ('p', 37.40, 38.60, BAS, 'C’est bon, t’as fini ?/*À moi*.'), ('p', 38.95, 40.35, 1600, '{\\fs140}*BOUUUH !!!*'),
 ('n', 40.50, 42.15, BAS, 'Il a fait peur…/*au monstre* !'), ('n', 42.25, 43.55, BAS, 'Elle lui *saute dessus* !'),
 ('p', 43.65, 44.55, BAS, 'Technique du *quartier*…'), ('p', 44.57, 45.38, BAS, '*Essorage* !'),
 ('n', 47.40, 49.35, BAS, 'Ses *cheveux* sortent/de *toutes les machines* !'),
 ('p', 51.40, 52.95, BAS, 'T’as taché… mon…/*mon jogging* ?'), ('p', 53.10, 54.75, BAS, '{\\fs108}*MILLE DEUX CENTS*/{\\fs108}*TOURS !!!*'),
 ('p', 58.40, 59.35, 1660, '*Deux euros* la machine,'), ('p', 59.37, 61.05, 1660, 'et y a même pas/*d’adoucissant*.'),
 ('n', 61.15, 62.60, BAS, 'Et toi, tu irais,/à *trois heures du mat’* ?'), ('n', 62.62, 63.65, BAS, 'Dis-le *en commentaire*.'),
 ('p', 63.95, 65.70, 1660, 'Tu as oublié/*ta chaussette*.')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
