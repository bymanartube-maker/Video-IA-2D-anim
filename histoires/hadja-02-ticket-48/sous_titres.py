# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', .10, 1.22, 1640, 'Mon *fils*…'), ('p', 1.24, 2.50, 1640, 't’es *avant*/ou *après* moi ?'), ('p', 4.10, 4.80, 1640, '*Avant*…'), ('p', 5.0, 5.75, 1640, 'Plus *maintenant*.'),
 ('n', 6.70, 7.36, BAS, 'Une heure *avant* !'), ('n', 7.38, 8.28, BAS, '*Trois heures*/du matin !'), ('n', 8.30, 9.60, BAS, 'Les *urgences*/les plus hantées…'), ('n', 9.62, 10.36, BAS, 'de *FRANCE* !'),
 ('p', 10.42, 11.48, 1640, 'Eh, le *micro* !'), ('p', 11.50, 12.62, 1640, 'C’est un *hôpital*, ici.'), ('p', 12.64, 13.34, 1640, '*Chuchote*.'), ('n', 13.40, 14.25, 1640, 'Pardon, l’*Hadja*.'),
 ('n', 14.35, 15.90, 1640, 'Elle avait le/ticket *quarante-huit*.'), ('n', 15.95, 17.20, BAS, 'Et l’écran/affichait… *trois*.'), ('p', 17.32, 18.60, 1640, 'Moi, j’attends *depuis*…'), ('p', 18.62, 19.68, 1640, 'mille neuf cent/*soixante-quatorze*.'), ('p', 19.76, 20.44, 1640, 'Ah *ouais*.'), ('p', 20.46, 21.85, 1640, 'Vous êtes vraiment/des *PATIENTS*.'),
 ('p', 23.60, 25.18, 1640, 'Votre/*CARTE VITALE !!!*'), ('p', 25.28, 26.05, 1640, 'Elle est *périmée*.'), ('p', 26.07, 26.68, 1640, 'Comme *toi*.'), ('n', 26.78, 27.54, BAS, 'Quarante-*six*…'), ('n', 27.56, 28.55, BAS, 'Quarante-*sept*…'), ('n', 28.72, 29.85, BAS, 'Quarante-*NEUF* ?!'), ('p', 29.98, 31.42, 1640, 'Et le *quarante-huit*,/il est où ?!'),
 ('n', 33.0, 34.68, 1640, 'Elle *drifte*…/en fauteuil roulant !'), ('p', 34.76, 35.42, 1640, '*Poussez-vous* !'), ('p', 35.44, 36.38, 1640, 'J’ai pas le *permis* !'), ('p', 37.60, 38.56, 1640, 'Ça, c’est *cassé*.'), ('p', 38.60, 39.38, 1640, 'Ça *aussi*.'), ('p', 39.42, 40.90, 1640, 'Et ça… c’était/*déjà* cassé.'),
 ('p', 41.10, 42.78, 1640, 'Extension du/*territoire*…'), ('p', 42.96, 44.20, BAS, '*MON SALON !*'), ('p', 45.20, 46.35, 1660, 'Et ça, c’est/mon *neveu*.'), ('p', 46.37, 47.85, 1660, 'Et ça… c’est *ENCORE*/mon neveu.'), ('p', 48.0, 49.65, 1640, 'Pitié !/Laissez-nous *SORTIR* !'),
 ('p', 51.55, 52.62, 1640, 'On va vous *garder*…'), ('p', 52.64, 53.62, 1640, '*POUR TOUJOURS !*'), ('n', 53.95, 54.55, 1640, 'Oh *non*.'), ('n', 54.57, 55.10, 1640, 'Pas le *ticket*.'), ('p', 55.30, 56.60, 1640, '*Trois heures*/que j’attends…'), ('p', 56.62, 57.60, 1640, 'ya l’*hmar*.'), ('p', 63.18, 64.24, 1640, 'Ça va *piquer* un peu.'),
 ('p', 64.98, 66.14, 1640, '*Chargez*…'), ('p', 67.05, 68.40, 1640, '*ON DÉGAGE !!!*'), ('p', 68.55, 70.60, 1640, '*AAAAAAH !!!*'), ('p', 71.10, 72.30, 1640, 'Numéro *quarante-huit* ?'), ('p', 72.32, 73.05, 1640, 'C’est pour *quoi* ?'), ('p', 73.18, 74.36, 1640, 'J’ai mal au *genou*.'), ('p', 74.45, 75.85, 1640, 'Prenez un *Doliprane*.'),
 ('n', 77.14, 78.40, 1640, 'Et toi, t’as attendu/*combien de temps*…'), ('n', 78.42, 79.12, 1640, 'aux *urgences* ?'), ('n', 79.14, 79.72, 1640, 'Dis-le en *comm*…'), ('p', 79.80, 81.0, 1640, '*CHUT !*')]
CARTES = [(6.70, 8.45, 330, '', 'UNE HEURE AVANT')]
CPT = []
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])] + [f'Dialogue: 1,{h(a)},{h(b)},P,,0,0,0,,{{\\pos(540,{1270 if c == "2" else 1590})\\fs430\\bord16\\c&H4B2DFF&\\fscx170\\fscy170\\t(0,110,\\fscx100\\fscy100)}}{c}' for a, b, c in CPT] + [f'Dialogue: 2,{h(vers(a))},{h(vers(b))},P,,0,0,0,,{{\\pos(540,{y + 90 * i})\\fs{(78, 120)[i]}\\bord7\\c&H{("FFFFFF", "3CD6FF")[i]}&\\fad(80,120)}}{c}' for a, b, y, *L in CARTES for i, c in enumerate(L) if c]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
