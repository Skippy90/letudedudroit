"""Miniature de l'épisode 05 dans le gabarit de la miniature au Palais fédéral de l'épisode 03 (demande du 13 décembre 2026 :
« elle n'est pas consistante avec les autres »). Même feuille de style (commun.css, 1280 x 720), même voile rouge venu de la gauche,
même croix suisse en haut à droite, photo à sa lumière naturelle ; la table-rouage et les sept bonhommes posés sur le dallage."""
import re
from faire_test import bons, TABLE
E = 0.43; X, Y = 892, 548          # échelle et centre de la table, en pixels de la page 1280 x 720
scene = (f'<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:855px 1010px;transform:translate({X - 855}px,{Y - 1010}px) scale({E})">'
         + bons() + "\n" + TABLE + '</div>')
tags = "".join(f'<div class="tag" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{m}</div>'
               for m, x, y, r in (("Rôle", 44, 520, -2), ("Départements", 182, 518, 1.2), ("Répartition", 44, 612, 1.2), ("Décision", 318, 610, -1.5)))
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="commun.css"><style>
.ph{{position:absolute;inset:0;background:url(vestibule.jpg) no-repeat;background-size:1280px 800px;background-position:{X - 570}px -62px;filter:saturate(1.06) contrast(1.04)}}
.v{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(150,14,10,.97) 0%,rgba(200,30,20,.95) 30%,rgba(218,41,28,.9) 41%,rgba(218,41,28,.3) 52%,rgba(218,41,28,0) 60%),linear-gradient(0deg,rgba(60,6,6,.45) 0%,rgba(60,6,6,0) 22%)}}
.tag{{position:absolute;background:#FBF4E4;color:#DA291C;font-weight:900;font-size:42px;letter-spacing:-1px;padding:3px 18px 7px;border-radius:13px;white-space:nowrap;box-shadow:0 5px 0 rgba(90,8,8,.6)}}
</style>
<div class="ph"></div><div class="v"></div>
{scene}
<div class="s" style="left:40px;top:22px;font-size:132px;letter-spacing:-5px;line-height:.98">Conseil<br>fédéral</div>
<div class="q" style="left:44px;top:300px;font-size:84px">Comment<br>ça marche&nbsp;?</div>
{tags}
<div class="ch" style="right:40px;top:40px"><i class="h"></i><i class="v"></i></div>'''
open("serie.html", "w", encoding="utf-8").write(html)
