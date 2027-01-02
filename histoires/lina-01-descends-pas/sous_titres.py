# Sous-titres (ASS) : python3 sous_titres.py sortie.ass
# Style : Montserrat 800, minuscules, blanc à fin contour noir, un mot clé en rouge, narrateur en italique, personnages en droit, phrase fixe sans animation.
import sys, re
from montage import vers
BAS = 1560
# (n = narrateur, p = personnage ; début ; fin ; hauteur ; texte, *mot* = rouge, / = retour à la ligne)
# TikTok cache le haut (y < 260) et le bas (y > 1500) : tout le texte reste entre les deux
T = [('p', .1, 1.98, 1440, 'Linaaa !/Viens *manger* !'), ('p', 2.15, 3.3, 1440, 'J’arrive, *mamie* !'), ('p', 4.4, 5.2, 1440, 'Ne descends *pas* !'), ('p', 5.25, 6.15, 1440, 'Mais… t’es/*en bas* ?'), ('p', 6.3, 7.85, 1440, 'Moi aussi…/je l’ai *entendue*.'), ('p', 7.95, 10.25, 1440, 'Lina…/viens voir *mamie*…'), ('p', 10.95, 11.88, 1440, '*Trouvée…*'), ('p', 13.1, 14.9, 1440, 'Eh ! C’est *MON*/foulard, ça !'), ('p', 15.1, 16.5, 1440, 'Rends-moi ça./*Tout de suite*.'), ('p', 18.9, 19.5, 1440, '*Mamie*… ?'), ('p', 19.55, 20.25, 1440, 'Oui ?'), ('p', 20.35, 21.95, 1440, 'C’est elle,/la *FAUSSE* !'), ('p', 22.05, 24.15, 1440, 'Combien de *sucres*/dans ton thé ?'), ('p', 24.3, 25.85, 1440, '*Sans sucre*,/ma chérie !'), ('p', 26.05, 27.35, 1440, 'SANS *SUCRE* ?!'), ('p', 27.5, 28.45, 1440, 'C’est *ELLE* !'), ('p', 32.7, 34.05, 1440, 'Lina./Ma *claquette*.'), ('p', 34.2, 34.85, 1440, '*Laquelle* ?'), ('p', 35.0, 36.4, 1440, 'La *GROSSE*.'), ('p', 38.25, 39.75, 1440, 'ON TOUCHE PAS/À MON *FOULARD* !'), ('p', 42.6, 44.4, 1440, 'Il fait *froid*,/sans foulard…'), ('p', 44.7, 45.45, 1440, 'Et *mange* un peu !'), ('p', 45.45, 46.85, 1440, 'T’as que la *peau*/sur les os !'), ('p', 47.3, 48.8, 1440, 'Mamie…/c’est *fini* ?'), ('p', 49.1, 51.1, 1440, 'Mais oui, c’est fini./Allez, *dors*.'), ('p', 52.5, 53.15, 1440, 'Allô ?'), ('p', 53.25, 54.5, 1440, 'Allô Lina ?/C’est *mamie* !'), ('p', 54.5, 56.45, 1440, 'Je suis encore/chez la *voisine* !'), ('p', 58.75, 61.4, 1440, '*Raccroche*,/ma chérie.')]
CARTES = []
TR = []
CPT = []
h = lambda s: f'{int(s // 3600)}:{int(s // 60) % 60:02d}:{s % 60:05.2f}'
FS, PAS = 84, 68   # taille, écart entre les deux lignes (serré)
def ev(p, a, b, y, x):
    L = x.split('/'); r = lambda v: re.sub(r'\*(.+?)\*', r'{\\c&H4B2DFF&}\1{\\c&HFFFFFF&}', v).replace(' !', '\\h!').replace(' ?', '\\h?')
    return [f'Dialogue: 0,{h(a)},{h(b)},{"N" if p == "n" else "P"},,0,0,0,,{{\\pos(540,{y + (i - (len(L) - 1) / 2) * PAS:.0f})}}' + r(v) for i, v in enumerate(L)]
out = [e for q in sorted(T, key=lambda q: q[1]) for e in ev(q[0], vers(q[1]), vers(q[1]) + q[2] - q[1], *q[3:])] + [f'Dialogue: 1,{h(a)},{h(b)},P,,0,0,0,,{{\\pos(540,{1270 if c == "2" else 1590})\\fs430\\bord16\\c&H4B2DFF&\\fscx170\\fscy170\\t(0,110,\\fscx100\\fscy100)}}{c}' for a, b, c in CPT] + [f'Dialogue: 2,{h(vers(a))},{h(vers(b))},P,,0,0,0,,{{\\pos(540,{y + 90 * i})\\fs{(78, 120)[i]}\\bord7\\c&H{("FFFFFF", "3CD6FF")[i]}&\\fad(80,120)}}{c}' for a, b, y, *L in CARTES for i, c in enumerate(L) if c] + [f'Dialogue: 2,{h(a)},{h(b)},N,,0,0,0,,{{\\pos(540,{y})\\fs50\\bord4\\c&HE8E0FF&}}({x})' for a, b, y, x in TR]
st = lambda n, f: f'Style: {n},{f},{FS},&H00FFFFFF,&H00FFFFFF,&H000A0508,&H000A0508,0,0,0,0,100,100,-1,0,1,5,3,5,40,60,0,1'
open(sys.argv[1], 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + st('N', 'SousTitreItal') + '\n' + st('P', 'SousTitre') + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(out) + '\n')
