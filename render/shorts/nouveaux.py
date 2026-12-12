"""Deuxième série de shorts : passages pris à l'intérieur des vidéos. Les points de coupe partent des sous-titres,
puis sont posés au creux de silence le plus proche (fenêtre de 100 ms la plus calme)."""
import json, subprocess, sys
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from phrases import lire, phrases
O = "/mnt/user-data/outputs/"
V = {"emmen": (O + "arret-15-emmen-v7.mp4", O + "arret-15-sous-titres.srt", 0.91), "ainees": (O + "arret-25-ainees-v7.mp4", O + "arret-25-sous-titres.srt", None),
     "init": (O + "Initiative_populaire_v13.mp4", O + "Initiative_populaire_sous-titres.srt", None), "ref": (O + "Referendum_v12.mp4", O + "Referendum_sous-titres.srt", None),
     "a36": ("/tmp/a36v/a36-v2.mp4", "/tmp/a36v/a36.srt", None), "cf": ("/tmp/shorts/cf-source.mp4", "/tmp/shorts/cf.srt", None),
     "mv": (O + "atf-121-i-367-minimum-vital-v7.mp4", O + "minimum-vital-sous-titres.srt", None), "zurich": (O + "zurich-atf-129-i-232-v5.mp4", O + "zurich-sous-titres.srt", None)}
def son(video, a, b):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", video, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)
def creux(video, t, avant, apres):
    """Instant (centre de la fenêtre de 100 ms la plus calme) dans [t - avant, t + apres], et son niveau en dB."""
    a = max(0, t - avant); x = son(video, a, t + apres); n = 1600
    if len(x) < n: return t, 0.0
    e = np.sqrt(np.convolve(x ** 2, np.ones(n) / n, "valid")); k = int(np.argmin(e))
    return a + (k + n / 2) / 16000, 20 * np.log10(e[k] + 1e-9)
def borne(cle, a, b):
    video, srt, _ = V[cle]; P = [p for p in phrases(srt) if p[0] >= a - 0.3 and p[1] <= b + 0.3]; d, f = P[0][0], P[-1][1]
    L = lire(srt); avant = max([x[1] for x in L if x[1] <= d + 0.01] or [0]); apres = min([x[0] for x in L if x[0] >= f - 0.01] or [f + 5])
    if d < 0.5: s0, n0 = 0.0, -99
    else: s0, n0 = creux(video, d, min(0.45, max(0.12, d - avant + 0.1)), 0.03)
    s1, n1 = creux(video, f, 0.02, min(0.6, max(0.15, apres - f + 0.12)))
    return [round(s0, 2), round(s1, 2)], " ".join(p[2] for p in P), (round(n0), round(n1))
N = [
 ("13-emmen-le-peuple-souverain", "emmen", [(605.8, 634.5), (648.4, 652.8)], ["Le peuple est souverain.", "Sa décision doit-elle", "être justifiée ?"]),
 ("14-ainees-le-piege", "ainees", [(592.7, 616.8)], ["Le Tribunal fédéral a-t-il", "validé la politique", "climatique suisse ?"]),
 ("15-initiative-double-majorite", "init", [(521.3, 564.6)], ["Une initiative peut gagner", "le vote du peuple", "et être rejetée"]),
 ("16-cas-pratique-initiative", "init", [(750.7, 779.5)], ["Cas pratique :", "120 000 signatures", "suffisent-elles ?"]),
 ("17-referendum-50000-signatures", "ref", [(277.0, 316.6)], ["Référendum : 50 000 signatures.", "Initiative : 100 000.", "Pourquoi ?"]),
 ("18-cas-pratique-referendum", "ref", [(751.7, 787.5)], ["Cas pratique :", "ces deux projets", "iront-ils au vote ?"]),
 ("19-article-36-tour-de-france", "a36", [(10.9, 21.6), (45.9, 52.6), (307.0, 344.2)], ["Manifester sur l'autoroute :", "fallait-il tout refuser ?"]),
 ("20-cas-pratique-article-36", "a36", [(538.1, 554.5)], ["Cas pratique :", "manifestations interdites", "pendant six mois"]),
 ("21-conseil-federal-perdre-son-siege", "cf", [(579.3, 620.0)], ["Un conseiller fédéral", "peut-il perdre son siège ?"]),
 ("22-conseil-federal-qui-est-eligible", "cf", [(150.7, 189.8)], ["Qui peut être élu", "au Conseil fédéral ?"]),
 ("23-cas-pratique-conseil-federal", "cf", [(830.0, 864.5)], ["Cas pratique :", "116 voix sur 230.", "Élue ?"]),
 ("24-minimum-vital-qui-peut-l-invoquer", "mv", [(329.3, 351.3)], ["Droit au minimum vital :", "qui peut l'invoquer ?"]),
 ("25-zurich-initiative-invalide", "zurich", [(0.1, 22.8)], ["Une initiative populaire", "déclarée invalide", "avant le vote"]),
]
if __name__ == "__main__":
    p = Path(__file__).resolve().parent / "liste.json"; l = [e for e in json.loads(p.read_text(encoding="utf-8")) if int(e["id"][:2]) < 13]
    for ident, cle, segs, acc in N:
        S = []; print("\n" + ident)
        for a, b in segs:
            s, t, n = borne(cle, a, b); S.append(s); print(f"  {s} niveaux aux coupes {n} dB : {t}")
        e = {"id": ident, "video": V[cle][0], "srt": V[cle][1], "segments": S, "accroche": acc}
        if V[cle][2]: e["haut"] = V[cle][2]
        print("  durée", round(sum(y - x for x, y in S), 1)); l.append(e)
    p.write_text(json.dumps(l, ensure_ascii=False, indent=1), encoding="utf-8")
