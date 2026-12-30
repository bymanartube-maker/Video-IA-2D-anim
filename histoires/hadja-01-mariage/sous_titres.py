# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
T = [('p', .10, 1.40, 1640, 'Dis-moi, mon *fils*…'), ('p', 1.45, 2.70, BAS, 'tu chausses/du *combien* ?'), ('p', 2.75, 3.94, 1640, 'Du… *quarante-deux* ?'), ('p', 3.98, 4.86, 1640, 'Quarante-deux de *quoi* ?'), ('p', 4.88, 5.70, 1640, 'De *CHÈVRE* ?!'),
 ('n', 5.80, 6.70, BAS, 'Une heure *avant* !'), ('n', 6.72, 8.30, BAS, 'Le plus beau *mariage*/de l’année !'), ('n', 8.32, 9.22, BAS, '*Trois cents* invités !'), ('n', 9.24, 10.25, BAS, 'Et elle… la *LÉGENDE* !'), ('n', 10.27, 11.16, BAS, 'La terreur/des *JNOUNS* !'),
 ('p', 11.30, 12.75, 1640, 'Eh, le *micro* !/Ferme un peu.'), ('p', 12.77, 14.46, 1640, 'J’suis venue pour/les *gâteaux*.'), ('n', 14.50, 15.48, 1640, 'Pardon, l’*Hadja*.'), ('p', 15.62, 16.80, 1660, 'Mamie, *souris* !'), ('p', 17.05, 18.30, 1330, 'C’est quoi/c’*filtre* ?'), ('p', 19.52, 20.78, 1640, 'Ah. C’est *pas* un filtre.'),
 ('n', 20.90, 22.32, BAS, 'Dans la salle, il n’y avait/qu’une *seule* famille…'), ('n', 22.34, 23.78, BAS, '…d’*humains*. La sienne.'), ('p', 23.92, 26.06, 1640, 'Ah bah c’est pour ça,/*personne* m’a dit bonjour.'), ('p', 26.15, 28.80, BAS, 'Goûte à ma *COLÈRE*,/la vieille !'),
 ('n', 28.88, 29.80, 1640, 'Elle esquive *TOUT* !'), ('n', 29.82, 30.92, 1640, 'Et sans lâcher sa *canne* !'), ('p', 31.05, 33.28, 1640, 'Doucement mon fils,/j’ai mal au *dos*.'), ('p', 35.85, 37.98, 1640, '*YOUYOUYOUYOU !*'), ('p', 38.05, 39.45, 1640, 'Tiens !/Espèce d’*hmar* !'),
 ('p', 41.35, 42.95, 1640, 'Extension du/*territoire*…'), ('p', 42.97, 44.34, BAS, '*MA CUISINE !*'), ('p', 44.45, 45.98, 1640, 'Personne sort tant/qu’c’est pas *cuit*.'),
 ('p', 47.68, 49.20, 1640, 'Ta petite-fille…'), ('p', 49.22, 50.46, 1640, 'n’est pas assez bien/pour *MON FILS* !'), ('p', 50.55, 52.38, 1640, 'Y’avait les gâteaux à la/*pistache*, là-dedans.'), ('n', 52.50, 53.62, 1640, 'OH NON !/Son *AURA* !'), ('n', 53.64, 55.72, 1640, 'La plus grande *puissance*/de toute l’histoire de…'), ('p', 55.80, 56.90, 1640, '*ENCORE TOI ?!*'),
 ('p', 58.55, 59.22, 1640, 'C’est *tout* ?'), ('p', 60.86, 62.18, 1640, 'MON *BRUSHING* !!!'), ('p', 62.42, 63.50, 1640, 'Méga… coup de…'), ('p', 63.52, 64.60, 1640, '*BELLE-DOCHE !!!*'), ('p', 65.52, 67.60, 1640, '*AAAAAAH !!!*'),
 ('p', 67.98, 69.98, 1640, 'Mamie ! T’as *frappé*/toute ma belle-famille !'), ('p', 70.06, 70.92, 1640, 'Garde la *bague*.'), ('p', 70.94, 71.90, 1640, 'Et *rends* le mari.'), ('n', 72.10, 73.55, 1640, 'Et toi, ta *mamie*,/elle l’aurait validé ?'), ('n', 73.57, 74.46, 1640, 'Dis-le en *comm*…'), ('p', 74.50, 75.25, 1640, '*Chut !*')]
CARTES = [(5.78, 7.50, 330, '', 'UNE HEURE AVANT')]
CPT = []
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])] + [f'Dialogue: 1,{h(a)},{h(b)},P,,0,0,0,,{{\\pos(540,{1270 if c == "2" else 1590})\\fs430\\bord16\\c&H4B2DFF&\\fscx170\\fscy170\\t(0,110,\\fscx100\\fscy100)}}{c}' for a, b, c in CPT] + [f'Dialogue: 2,{h(vers(a))},{h(vers(b))},P,,0,0,0,,{{\\pos(540,{y + 90 * i})\\fs{(78, 120)[i]}\\bord7\\c&H{("FFFFFF", "3CD6FF")[i]}&\\fad(80,120)}}{c}' for a, b, y, *L in CARTES for i, c in enumerate(L) if c]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
