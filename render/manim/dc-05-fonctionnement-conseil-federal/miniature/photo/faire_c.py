"""Miniature C : les sept bonhommes de la série autour d'une table en forme de rouage, dans le vestibule du Conseil fédéral.
La croix suisse du dallage se voit par le moyeu. Produit c.html (photographié ensuite en 1920 x 1080)."""
import math
CX, CY, R, RF, TROU, K, EP = 855, 948, 600, 520, 290, 0.58, 46      # centre, rayons, aplatissement, épaisseur de la table
N = 14


def chemin(dy=0, cx=CX, cy=CY, n=N, r=R, rf=RF, trou=TROU, phase=None):
    pts = []; pas = 2 * math.pi / n; phase = pas / 2 if phase is None else phase
    for k in range(n):
        a = k * pas + phase
        for da, rad in ((-0.30, rf), (-0.17, r), (0.17, r), (0.30, rf)):
            pts.append((cx + rad * math.cos(a + da * pas), cy + dy + K * rad * math.sin(a + da * pas)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
    d += f" M{cx + trou},{cy + dy} A{trou},{trou * K:.1f} 0 1,0 {cx - trou},{cy + dy} A{trou},{trou * K:.1f} 0 1,0 {cx + trou},{cy + dy} Z"
    return d


# Le petit rouage, qui engrène avec la table, en bas à droite
R2, RF2, A2 = 250, 195, math.radians(7)
D2 = (R + RF) / 2 + (R2 + RF2) / 2 + 4
X2, Y2 = CX + D2 * math.cos(A2), CY + K * D2 * math.sin(A2)
petit = dict(cx=X2, cy=Y2, n=8, r=R2, rf=RF2, trou=80, phase=A2 + math.pi + math.pi / 8)


table = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
<defs><filter id="fl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="22"/></filter></defs>
<path d="{chemin(112)}" fill="rgba(20,4,4,.50)" fill-rule="evenodd" filter="url(#fl)"/>
<path d="{chemin(112, **petit)}" fill="rgba(20,4,4,.50)" fill-rule="evenodd" filter="url(#fl)"/>
<path d="{chemin(EP, **petit)}" fill="#B9B09A" fill-rule="evenodd" stroke="#1B1B1F" stroke-width="13" stroke-linejoin="round"/>
<path d="{chemin(0, **petit)}" fill="#FBF4E4" fill-rule="evenodd" stroke="#1B1B1F" stroke-width="13" stroke-linejoin="round"/>
<path d="{chemin(EP)}" fill="#B77A12" fill-rule="evenodd" stroke="#1B1B1F" stroke-width="13" stroke-linejoin="round"/>
<path d="{chemin(0)}" fill="#FFC94A" fill-rule="evenodd" stroke="#1B1B1F" stroke-width="13" stroke-linejoin="round"/>
</svg>'''

bons = []
angles = [158, 135, 112, 90, 68, 45, 22]
for k, th in enumerate(angles):
    t = math.radians(th); h = 318 + 78 * (1 - math.sin(t))
    x = CX + R * 1.05 * math.cos(t); y = CY - K * R * 1.05 * math.sin(t) + EP + 8      # les pieds, au sol, juste derrière la table
    bons.append((math.sin(t), f'<img src="bons/b{k}.png" style="position:absolute;height:{h:.0f}px;left:{x:.0f}px;top:{y - h:.0f}px;transform:translateX(-50%);filter:drop-shadow(0 10px 10px rgba(20,4,4,.45))">'))
bons.sort(key=lambda b: -b[0])      # les plus lointains d'abord

html = '''<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;font-family:Inter,sans-serif;background:#2a0705}
.ph{position:absolute;left:0;top:-120px;width:1920px;height:1200px;background:url(vestibule.jpg) no-repeat;background-size:1920px 1200px;filter:saturate(1.08) contrast(1.05)}
.v{position:absolute;inset:0;background:linear-gradient(180deg,rgba(135,12,8,.97) 0%,rgba(160,18,12,.92) 22%,rgba(190,26,18,.45) 32%,rgba(200,30,20,0) 42%),linear-gradient(0deg,rgba(30,4,4,.30) 0%,rgba(30,4,4,0) 22%)}
.pill{position:absolute;left:70px;top:40px;background:#FBF4E4;color:#DA291C;font-weight:900;font-size:62px;padding:6px 28px 10px;border-radius:18px;white-space:nowrap;box-shadow:0 7px 0 rgba(70,8,6,.8)}
.t{position:absolute;left:66px;top:132px;color:#FBF4E4;font-weight:900;font-size:150px;line-height:1.0;letter-spacing:-5px;white-space:nowrap;text-shadow:0 8px 0 rgba(70,8,6,.8),0 0 46px rgba(40,4,4,.7)}
.t b{color:#FFC94A}
.ref{position:absolute;left:70px;bottom:36px;color:#FBF4E4;font-weight:700;font-size:34px;letter-spacing:2px;background:rgba(40,6,6,.8);padding:8px 20px;border-radius:12px}
</style><div class="ph"></div><div class="v"></div>
''' + "\n".join(b[1] for b in bons) + "\n" + table + '''
<div class="pill">Conseil fédéral</div><div class="t">Comment ça <b>marche ?</b></div><div class="ref">Droit suisse</div>'''
open("c.html", "w", encoding="utf-8").write(html)
