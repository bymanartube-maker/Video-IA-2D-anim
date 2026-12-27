# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', .05, 1.80, 1660, 'Si tu *souris* avant la fin/de cette vidéo…'), ('n', 1.82, 3.02, 1660, '{\\fs120}t’es *mort*.'),
 ('n', 4.05, 4.85, BAS, 'Lui, *ça va*.'), ('n', 4.87, 6.48, BAS, 'Il a *jamais souri*/de sa vie.'),
 ('p', 6.62, 7.45, BAS, 'Ça… ça va, madame ?'), ('p', 7.47, 8.58, BAS, 'Vous avez *une crampe* ?'),
 ('n', 8.65, 10.05, 1660, 'Et si tu lui rends/*son sourire*…'), ('n', 10.07, 11.40, 1660, 'il te vole *ton visage*.'),
 ('n', 12.75, 13.55, 1660, 'Et *ce soir*…'), ('n', 13.57, 14.85, 1660, 'c’est *tout le quartier*/qui sourit.'),
 ('p', 16.77, 18.75, BAS, 'C’est quoi, y a une promo/chez *le dentiste* ?'),
 ('n', 19.45, 20.75, 1660, 'Et lui, c’est/*le Sourire*.'), ('n', 20.77, 22.48, 1660, 'Tous ces sourires,/il les a *volés*.'),
 ('p', 22.65, 23.95, 1660, '*Souris*-moi.'), ('p', 24.32, 25.05, BAS, '{\\fs120}*Non.*'),
 ('n', 25.15, 27.62, 1660, 'Alors il essaie/de *le faire rire* !'), ('p', 27.75, 29.05, BAS, '*Toc, toc, toc* !'), ('p', 29.22, 30.52, BAS, 'Y a *personne*.'),
 ('p', 30.70, 33.42, 1660, 'C’est *un jnoun* qui rentre/dans *un kebab* !'), ('p', 33.70, 34.60, BAS, 'T’es *pas drôle*.'),
 ('p', 34.80, 36.72, 1660, 'Allez… juste/*un petit sourire* ?'),
 ('n', 36.85, 37.62, BAS, 'Il *craque* !'), ('n', 37.64, 38.93, BAS, 'Il lui tire *les joues*/de force !'),
 ('n', 40.22, 40.78, 1660, 'Oh non !'), ('n', 40.80, 41.95, 1660, 'Il a touché/aux *lunettes* !'),
 ('p', 41.97, 43.45, BAS, 'T’as cassé…/*mes lunettes* ?'), ('p', 49.50, 50.83, 1660, '{\\fs122}*FERME TA BOUCHE !!!*'),
 ('p', 54.32, 56.05, BAS, 'Voilà. Là,/t’es *présentable*.'),
 ('n', 57.68, 59.02, BAS, 'Et toi, t’as tenu/*sans sourire* ?'), ('n', 59.04, 60.35, BAS, 'Dis-le *en commentaire*.'),
 ('p', 64.25, 65.80, 1660, 'Toi aussi…/tu as *souri*.')]
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
