"""Miniatures de test de l'épisode 05 (demande du 13 décembre 2026 : « comme un as du marketing »).
Trois idées différentes pour le test A/B de YouTube, même décor : les sept bonhommes autour de la table-rouage, photo réelle du vestibule.
  d : le paradoxe  (« NON ! » dans une bulle, « Elle devra défendre le OUI. »)
  e : le chiffre   (« 7 membres. 1 seule décision. »)
  c : le témoin    (« Comment ça marche ? », la miniature C sans le petit rouage)
Règles appliquées : le texte dit ce que le titre ne dit pas ; un seul point de tension ; rien dans le coin bas droit (durée de la vidéo) ;
fond assombri et flouté pour détacher les personnages ; cinq mots au plus."""
import math, sys
CX, CY, R, RF, TROU, K, EP, N = 855, 1010, 620, 540, 290, 0.5, 50, 14
ANGLES = [158, 135, 112, 90, 68, 45, 22]


def chemin(dy=0):
    pts = []; pas = 2 * math.pi / N
    for k in range(N):
        a = k * pas + pas / 2
        for da, rad in ((-0.30, RF), (-0.17, R), (0.17, R), (0.30, RF)):
            pts.append((CX + rad * math.cos(a + da * pas), CY + dy + K * rad * math.sin(a + da * pas)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
    return d + f" M{CX + TROU},{CY + dy} A{TROU},{TROU * K:.1f} 0 1,0 {CX - TROU},{CY + dy} A{TROU},{TROU * K:.1f} 0 1,0 {CX + TROU},{CY + dy} Z"


TABLE = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;overflow:visible">
<defs><filter id="fl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="22"/></filter></defs>
<path d="{chemin(118)}" fill="rgba(12,2,2,.6)" fill-rule="evenodd" filter="url(#fl)"/>
<path d="{chemin(EP)}" fill="#B77A12" fill-rule="evenodd" stroke="#1B1B1F" stroke-width="13" stroke-linejoin="round"/>
<path d="{chemin(0)}" fill="#FFC94A" fill-rule="evenodd" stroke="#1B1B1F" stroke-width="13" stroke-linejoin="round"/>
</svg>'''


def pieds(th):
    t = math.radians(th)
    return CX + R * 1.05 * math.cos(t), CY - K * R * 1.05 * math.sin(t) + EP + 8, 380 + 90 * (1 - math.sin(t))


def bons(contre=None, voile=0.0):
    """Les sept, les plus lointains d'abord. contre : le siège de celle qui a voté non (dessin à part, plus grand, les autres un peu éteints)."""
    l = []
    for k, th in enumerate(ANGLES):
        x, y, h = pieds(th); src = f"bons/b{k}.png"; f = "drop-shadow(0 10px 10px rgba(12,2,2,.5))"
        if contre == k: src = "bons/contre.png"; h *= 1.2; f = "drop-shadow(0 0 26px rgba(255,255,255,.55)) " + f
        elif contre is not None: f += f" brightness({1 - voile}) saturate({1 - voile})"
        l.append((math.sin(math.radians(th)), f'<img src="{src}" style="position:absolute;height:{h:.0f}px;left:{x:.0f}px;top:{y - h:.0f}px;transform:translateX(-50%);filter:{f}">'))
    return "\n".join(b[1] for b in sorted(l, key=lambda b: -b[0]))


CSS = '''<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;font-family:Inter,sans-serif;background:#1c0404}
.ph{position:absolute;left:-20px;top:-80px;width:1960px;height:1225px;background:url(vestibule.jpg) no-repeat;background-size:1960px 1225px;filter:blur(3px) saturate(1.1) contrast(1.08) brightness(.8)}
.v{position:absolute;inset:0;background:linear-gradient(180deg,rgba(96,8,6,.98) 0%,rgba(120,10,8,.94) 24%,rgba(150,16,12,.5) 36%,rgba(160,20,14,0) 47%),linear-gradient(0deg,rgba(20,3,3,.45) 0%,rgba(20,3,3,0) 26%),rgba(150,14,10,.22)}
.t{position:absolute;left:64px;top:30px;color:#FBF4E4;font-weight:900;font-size:138px;line-height:1.08;letter-spacing:-5px;white-space:nowrap;text-shadow:0 8px 0 rgba(40,4,4,.85),0 0 50px rgba(20,2,2,.8)}
.t b{color:#FFC94A}
.t i{font-style:normal;display:inline-block;padding:0 26px 6px;border-radius:22px;line-height:1.0;text-shadow:none;box-shadow:0 8px 0 rgba(30,3,3,.85)}
.oui{background:#2E9E5B;color:#fff}.non{background:#DA291C;color:#fff}
.pill{position:absolute;left:70px;top:40px;background:#FBF4E4;color:#DA291C;font-weight:900;font-size:62px;padding:6px 28px 10px;border-radius:18px;white-space:nowrap;box-shadow:0 7px 0 rgba(40,4,4,.85)}
.tag{position:absolute;left:70px;background:#FBF4E4;color:#DA291C;font-weight:900;font-size:66px;letter-spacing:-2px;padding:5px 28px 11px;border-radius:19px;white-space:nowrap;box-shadow:0 8px 0 rgba(30,3,3,.85)}
.ch{position:absolute;width:156px;height:156px;background:#DA291C;border:10px solid #FBF4E4;border-radius:5px;box-shadow:0 9px 0 rgba(30,3,3,.7)}
.ch i{position:absolute;background:#fff;left:50%;top:50%;transform:translate(-50%,-50%)}.ch i.h{width:98px;height:29px}.ch i.v{width:29px;height:98px}
.ref{position:absolute;left:64px;bottom:34px;color:#FBF4E4;font-weight:700;font-size:34px;letter-spacing:2px;background:rgba(30,4,4,.85);padding:8px 20px;border-radius:12px}
</style><div class="ph"></div><div class="v"></div>
'''
REF = '<div class="ref">Droit suisse</div>'


def bulle(x, y, mot, taille=150):
    """Bulle de parole rouge, queue vers le bas à gauche (vers la tête de celle qui parle)."""
    l, h = 0.66 * taille * len(mot) + 110, taille * 1.3
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" style="position:absolute;left:0;top:0">
<path d="M{x + 60},{y + h - 4} L{x - 34},{y + h + 84} L{x + 150},{y + h - 4} Z" fill="#DA291C" stroke="#1B1B1F" stroke-width="12" stroke-linejoin="round"/>
<rect x="{x}" y="{y}" width="{l}" height="{h}" rx="46" fill="#DA291C" stroke="#1B1B1F" stroke-width="12"/>
<path d="M{x + 66},{y + h - 8} L{x - 18},{y + h + 68} L{x + 144},{y + h - 8} Z" fill="#DA291C"/>
<text x="{x + l / 2}" y="{y + h * 0.77}" text-anchor="middle" font-family="Inter,sans-serif" font-weight="900" font-size="{taille}" letter-spacing="-3" fill="#fff">{mot}</text></svg>'''


def page(v):
    if v == "d":
        x, y, h = pieds(ANGLES[5]); h *= 1.2
        return (CSS + bons(contre=5, voile=0.1) + "\n" + TABLE + bulle(1392, y - h - 205, "NON !", 112)
                + '<div class="t">Elle devra<br>défendre le <i class="oui">OUI.</i></div>' + REF)
    if v == "e":
        return (CSS + bons() + "\n" + TABLE
                + f'<img src="bons/feuille.png" style="position:absolute;height:250px;left:{CX}px;top:{CY - 215}px;transform:translateX(-50%) rotate(-4deg);filter:drop-shadow(0 16px 14px rgba(12,2,2,.55))">'
                + '<div class="t"><b>7</b> membres.<br><b>1</b> seule décision.</div>' + REF)
    if v == "f":
        # demande du 13 décembre 2026 : « Conseil fédéral doit être en grand », les conseillers et la table-rouage plus petits, « Comment ça marche ? » gardé
        return (CSS.replace("36%,rgba(160,20,14,0) 47%", "40%,rgba(160,20,14,0) 52%")
                + '<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:960px 1080px;transform:translate(150px,-212px) scale(.6)">'
                + bons() + "\n" + TABLE + '</div>'
                + '<div class="t" style="top:18px;font-size:206px;letter-spacing:-8px">Conseil fédéral</div>'
                + '<div class="t" style="top:252px;font-size:118px;letter-spacing:-4px;color:#FFC94A">Comment ça marche ?</div>'
                # demande du 13 décembre 2026 : « mettre 1 2 3 en tag » : les points de la vidéo en étiquettes ; puis « rôle, départements, répartition, décision, c'est mieux » : quatre étiquettes
                + "".join(f'<div class="tag" style="top:{440 + 120 * i}px;transform:rotate({r}deg)">{m}</div>' for i, (m, r) in enumerate((("Rôle", -2), ("Départements", 1.5), ("Répartition", -1.5), ("Décision", 1.5))))
                # repère de série, comme sur la miniature en ligne de l'épisode 03 : la croix suisse en haut à droite
                + '<div class="ch" style="right:54px;top:54px"><i class="h"></i><i class="v"></i></div>'
                + REF)
    return (CSS + bons() + "\n" + TABLE + '<div class="pill">Conseil fédéral</div><div class="t" style="top:132px;font-size:150px">Comment ça <b>marche ?</b></div>' + REF)


for v in sys.argv[1:] or ["d", "e", "c"]:
    open(f"test-{v}.html", "w", encoding="utf-8").write(page(v))
