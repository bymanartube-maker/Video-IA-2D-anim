# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .02, 1.55, 1660, '*Tous* les passagers/de ce bus sont *morts*…'), ('n', 1.57, 3.02, 1660, 'en *1998*.'),
 ('n', 4.05, 5.75, BAS, '*Minuit* passé. Lui, il prend/*le dernier bus*…'), ('n', 5.77, 6.98, BAS, 'et il *s’endort*.'),
 ('p', 7.15, 8.42, BAS, 'Hein ? C’est quel…/c’est *quel arrêt* ?'),
 ('n', 8.52, 9.45, BAS, 'Y a *plus d’arrêt*.'), ('n', 9.47, 11.02, BAS, 'Et d’un coup… ils tournent/*tous la tête*.'),
 ('p', 11.15, 13.07, BAS, 'Wesh… vous, vous voulez/*une photo* ?'),
 ('n', 13.15, 15.72, BAS, 'Et regarde bien… qui est/assis *à côté de lui*.'),
 ('p', 15.85, 17.52, BAS, 'Madame…/vous êtes *sur ma veste*.'),
 ('n', 17.65, 19.05, BAS, 'À chaque fois que/la lumière *s’éteint*…'), ('n', 19.07, 20.32, BAS, 'ils *se rapprochent*.'),
 ('p', 20.45, 21.65, BAS, 'Oh, ça… ça colle, là./*Reculez*.'),
 ('n', 23.55, 24.75, 1660, 'Et lui, c’est/*le Contrôleur*.'), ('n', 24.77, 26.65, 1660, 'Pas de ticket ? Tu restes/assis ici… *pour toujours*.'),
 ('p', 26.90, 28.25, 1660, 'Donne *ton ticket* !'), ('p', 28.27, 29.72, 1660, 'Ou donne *ta tête* !'),
 ('p', 29.90, 31.32, BAS, 'J’ai… j’ai *pas de ticket*,/frère.'),
 ('p', 32.75, 33.80, BAS, 'Crie pas. Y a des gens/*qui dorment*.'),
 ('p', 33.95, 36.00, BAS, 'Ah bah… si. J’en ai *un*,/finalement.'),
 ('p', 36.10, 37.40, 1660, '*Merci*, bon voyage…'), ('p', 37.42, 37.80, 1660, 'Attends…'), ('p', 37.82, 38.45, 1660, '{\\fs140}*QUOI ?!*'),
 ('n', 38.52, 39.75, BAS, 'Tous les passagers/*se lèvent* !'),
 ('p', 41.60, 43.60, BAS, 'Oh ! On laisse *descendre*/avant de *monter* !'),
 ('p', 43.62, 45.32, 1660, 'Ah, *pardon*…/désolé, monsieur.'),
 ('n', 45.36, 46.40, BAS, 'Ils *s’excusent* !'), ('n', 46.42, 48.45, 1660, 'Mais le Contrôleur, lui,/il sort *sa pince* !'),
 ('p', 49.15, 51.12, BAS, 'T’as fait un trou…/dans mon *téléphone* ?'),
 ('n', 51.25, 53.30, BAS, 'Il attrape la barre…/et il appuie sur *STOP*.'),
 ('p', 53.35, 55.15, BAS, '{\\fs128}*TERMINUS !!!*'),
 ('p', 59.95, 60.75, 1660, '*Cinquante euros*/d’amende.'), ('p', 60.77, 61.70, 1660, 'Et je prends *pas la carte*.'),
 ('n', 61.85, 63.45, 1660, 'Et toi, tu montes dans/*le dernier bus* ?'), ('n', 63.47, 64.55, 1660, 'Dis-le *en commentaire*.'),
 ('p', 65.50, 67.22, 1660, 'Prochain arrêt…/*chez toi*.')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
