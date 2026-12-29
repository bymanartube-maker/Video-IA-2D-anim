# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('n', 100.10, 101.10, 300, 'Ne laisse *jamais* ta main…'), ('n', 101.12, 102.30, 300, '…dépasser du *lit*.'), ('p', 105.72, 106.78, 1640, '*AÏE !* Aïe aïe aïe !'), ('p', 106.85, 108.10, 1640, 'Oh… va te couper'), ('p', 108.12, 109.40, 1640, 'les *ongles*, toi !'),
 ('n', 7.28, 8.42, BAS, '*Six heures* du matin.'), ('n', 8.44, 9.86, BAS, 'Khalti est déjà/à la *brocante*.'), ('n', 9.92, 12.18, BAS, 'Même les vendeurs,/ils *dorment* !'),
 ('p', 12.24, 13.68, BAS, '*Trois euros*…'), ('p', 13.75, 15.62, 1640, 'Mais attention, madame,/elle *tue* les gens !'), ('p', 15.78, 16.86, BAS, 'Elle *tue* les gens ?'), ('p', 16.88, 17.98, BAS, 'Alors *deux* euros.'),
 ('p', 20.05, 21.84, BAS, 'À trois heures…/tu *meurs*…'), ('p', 21.95, 23.24, BAS, 'À trois heures,/je *dors*.'), ('p', 23.26, 24.84, BAS, 'Viens à midi,/tu *manges*.'),
 ('p', 27.36, 28.74, BAS, 'Inès ?/Va te *coucher* !'), ('p', 28.82, 30.02, BAS, 'Demain, y’a *école* !'), ('n', 30.06, 31.40, BAS, 'Khalti…/C’est *pas* Inès !'), ('p', 31.46, 32.74, BAS, 'Attends,/mes *lunettes*.'),
 ('p', 35.10, 36.42, 1640, 'Oh… t’es toute *pâle*, toi.'), ('p', 36.44, 37.38, 1640, 'Tu *manges* pas ?'), ('p', 38.62, 40.52, BAS, 'JE SUIS TON PIRE/*CAUCHEMAR* !!'), ('p', 40.68, 41.72, BAS, '*Mahboula*, va !'), ('p', 41.74, 43.12, 1640, 'Bouge pas !/Taille *quarante-deux* !'),
 ('n', 44.66, 46.80, BAS, 'Non… pas le salon/des *invités* !'), ('n', 46.88, 48.94, BAS, 'Même son *mari*, il a/pas le droit de s’asseoir !'), ('p', 50.66, 52.28, BAS, 'Ya l’*hmara*…/*Cours* !'), ('p', 52.34, 53.76, BAS, 'Euh… *pardon*, madame ?'),
 ('n', 54.95, 56.60, BAS, 'Elle a *jamais* raté/personne !'), ('n', 56.74, 58.50, BAS, 'Demande à ses *neveux* !'), ('p', 59.55, 61.34, BAS, 'Mange,/t’as *rien* mangé !'), ('p', 61.50, 63.10, BAS, 'C’est ma *quatrième*/assiette…'),
 ('p', 64.78, 66.02, 1640, 'À donner ? *Mahboula* !'), ('p', 66.04, 67.18, 1640, 'Mets *trois euros* !')]
CARTES = [(7.24, 9.70, 330, 'LE MATIN MÊME', '6 H 00'), (18.94, 19.88, 330, 'LA NUIT SUIVANTE', '')]
CPT = []
from montage import ACC
if ACC: T, CARTES = [q for q in T if q[1] >= 100], []
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])] + [f'Dialogue: 1,{h(a)},{h(b)},P,,0,0,0,,{{\\pos(540,{1270 if c == "2" else 1590})\\fs430\\bord16\\c&H4B2DFF&\\fscx170\\fscy170\\t(0,110,\\fscx100\\fscy100)}}{c}' for a, b, c in CPT] + [f'Dialogue: 2,{h(vers(a))},{h(vers(b))},P,,0,0,0,,{{\\pos(540,{y + 90 * i})\\fs{(78, 120)[i]}\\bord7\\c&H{("FFFFFF", "3CD6FF")[i]}&\\fad(80,120)}}{c}' for a, b, y, *L in CARTES for i, c in enumerate(L) if c]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
