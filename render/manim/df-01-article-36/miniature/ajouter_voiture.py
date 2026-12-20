"""Pose la voiture au conducteur fâché (voiture_fachee.py) sur la miniature de l'article 36.
Usage : python3 ajouter_voiture.py miniature-d-origine.png voiture.png sortie.png
Le fond dessiné de la miniature d'origine (fond.png de m.html) n'est pas dans le dépôt : la voiture est donc posée sur l'image finale.
Elle se place sur la route, entre le dernier manifestant et le panneau, tournée vers les manifestants, au-dessus de la mention du bas."""
import sys
from PIL import Image
base = Image.open(sys.argv[1]).convert("RGBA"); v = Image.open(sys.argv[2]).convert("RGBA")
L = 545; v = v.resize((L, round(v.height * L / v.width)), Image.LANCZOS)
x, bas = 1012, 972                      # bord gauche (arcs du klaxon) et bas des roues, en pixels de l'image 1920 x 1080
assert x + L <= 1570 and bas <= 980, "la voiture toucherait le panneau ou la mention du bas"
base.alpha_composite(v, (x, bas - v.height)); base.convert("RGB").save(sys.argv[3])
