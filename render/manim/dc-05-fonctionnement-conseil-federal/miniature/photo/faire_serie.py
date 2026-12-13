"""Miniature de l'épisode 05 dans le gabarit de la miniature mise en ligne pour l'épisode 03 (capture de l'autrice, 13 décembre 2026 :
panneau rouge à gauche coupé en biais par un filet crème, photo à droite, croix suisse en haut à droite). Même feuille de style
(commun.css, page 1280 x 720 exportée en 1920 x 1080). La table-rouage et les sept bonhommes sont posés sur le dallage de la photo,
la croix du sol dans le moyeu ; le coin bas droit reste libre pour la durée affichée par YouTube."""
from faire_test import bons, TABLE
E = 0.37; X, Y = 884, 506          # échelle et centre de la table, en pixels de la page 1280 x 720
scene = (f'<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:855px 1010px;transform:translate({X - 855}px,{Y - 1010}px) scale({E})">'
         + bons() + "\n" + TABLE + '</div>')
tags = "".join(f'<div class="tag" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{m}</div>'
               for m, x, y, r in (("Rôle", 44, 520, -2), ("Départements", 180, 518, 1.2), ("Répartition", 44, 612, 1.2), ("Décision", 312, 610, -1.5)))
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="commun.css"><style>
.ph{{position:absolute;left:560px;top:0;width:720px;height:720px;background:url(vestibule.jpg) no-repeat;background-size:1600px 1000px;background-position:{X - 560 - 712}px {Y - 762}px;clip-path:polygon(90px 0,100% 0,100% 100%,0 100%);filter:saturate(1.06) contrast(1.04) brightness(1.08)}}
.tr{{position:absolute;left:560px;top:0;width:720px;height:720px;background:#FBF4E4;clip-path:polygon(78px 0,90px 0,0 100%,-12px 100%)}}
.om{{position:absolute;inset:0;background:radial-gradient(circle at 18% 30%,rgba(255,120,90,.20),rgba(218,41,28,0) 46%)}}
.tag{{position:absolute;background:#FBF4E4;color:#DA291C;font-weight:900;font-size:41px;letter-spacing:-1px;padding:3px 17px 7px;border-radius:13px;white-space:nowrap;box-shadow:0 5px 0 rgba(90,8,8,.6)}}
</style>
<div class="om"></div>
<div class="ph"></div><div class="tr"></div>
{scene}
<div class="s" style="left:40px;top:22px;font-size:132px;letter-spacing:-5px;line-height:.98">Conseil<br>fédéral</div>
<div class="q" style="left:44px;top:300px;font-size:84px">Comment<br>ça marche&nbsp;?</div>
{tags}
<div class="ch" style="right:36px;top:36px"><i class="h"></i><i class="v"></i></div>'''
open("serie.html", "w", encoding="utf-8").write(html)
