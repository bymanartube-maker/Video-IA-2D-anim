# Temps interne -> temps vidéo : l'accroche « Sous le lit » vit à 100…100 + HK, la suite garde ses temps d'origine (7.2…67.4) et est décalée.
HK = 9.5
ACC = 1      # 1 : maquette de l'accroche seule
FIN = HK if ACC else HK + 67.4 - 7.2
vers = lambda t: t - 100 if t >= 100 else t - 7.2 + HK
