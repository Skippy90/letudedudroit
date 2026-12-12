"""Voix du reel « Qui élit ? », version du 9 décembre 2026, 15 h (enregistrement 42 de l'autrice, refait au calme : une voix de fond s'entendait dans le 40).
Ordre demandé par l'autrice : « Le nouvel élu s'appelle Marco Chiesa » va au début, là où l'on parle du nouvel élu.
  accroche (42) : « Le matin du 9 décembre 2026, un fauteuil très convoité a trouvé preneur. »
  nom (41)      : « Le nouvel élu s'appelle Marco Chiesa. »
  accroche (42) : « Le peuple, lui, n'a pas voté. »
  début (42)    : « Sept personnes dirigent le gouvernement suisse. Mais voici une particularité : » (dernière prise)
                  « les citoyens suisses n'ont directement élu aucune d'entre elles. » (dernière prise ; formule de l'autrice)
  vidéo validée : de « Ce sont 246 parlementaires… » à « même sans avoir fait campagne pour cette fonction »
  appel (38)    : « Vous le saviez ? Dites-le en commentaire. »
Traitement des prises : coupe-bas, mise à niveau sur la vidéo, porte légère, limiteur de sécurité. Aucune réduction de bruit.
Avec « net », le bruit de pièce est atténué sur la seule phrase « les citoyens suisses… » (attenuer_bruit.py), à faire juger par l'autrice.
Usage : python3 monter3.py brut|net"""
import json, re, subprocess, sys
V = sys.argv[1]; O = "/tmp/reel/out3"
R40, R41, R38, VIDEO, SRT = "/tmp/reel4/brut.wav", "/tmp/reel3/brut.wav", "/tmp/reel/brut.wav", "/tmp/shorts/cf-source-v2.mp4", "/tmp/shorts/cf.srt"
CIBLE, LUFS_VIDEO, COUPE, FIN = -18.7, -15.5, 8.30, 36.75
NET = ""

def mes(f, filtre, motif, a=None, d=None):
    c = ["ffmpeg", "-hide_banner", "-nostats"] + (["-ss", str(a), "-t", str(d)] if a is not None else []) + ["-i", f, "-af", filtre, "-f", "null", "-"]
    return float(re.findall(motif, subprocess.run(c, capture_output=True, text=True).stderr)[-1])

def prise(nom, src, a, b, ref):
    g = CIBLE - mes(src, "astats=metadata=0:reset=0", r"RMS level dB: (-?[\d.]+)", ref[0], ref[1] - ref[0]); d = b - a
    f = f"{O}/{V}-{nom}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", src, "-af",
                    f"highpass=f=70,{NET}volume={g:.2f}dB,agate=threshold=0.008:ratio=2:range=0.35:attack=4:release=140,alimiter=limit=0.89:level=false:attack=3:release=60,"
                    f"afade=t=in:d=0.02,afade=t=out:st={d - 0.03:.3f}:d=0.03,aformat=sample_rates=48000:channel_layouts=stereo", f], check=True)
    return f, d, g

def niveler(nom, fichiers):
    """Les morceaux d'un même passage sont collés puis ramenés ensemble au niveau perçu de la vidéo (un morceau de deux secondes se mesure mal seul)."""
    open(f"{O}/{V}-{nom}.txt", "w").write("".join(f"file '{f}'\n" for f in fichiers))
    brut = f"{O}/{V}-{nom}-colle.wav"; f2 = f"{O}/{V}-{nom}-n.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{O}/{V}-{nom}.txt", "-c:a", "pcm_s16le", brut], check=True)
    g2 = LUFS_VIDEO - mes(brut, "ebur128", r"I:\s+(-?[\d.]+) LUFS")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", brut, "-af", f"volume={g2:.2f}dB,alimiter=limit=0.89:level=false:attack=3:release=60", f2], check=True)
    print(f"{nom}: second gain {g2:+.1f} dB"); return f2

def silence(d):
    f = f"{O}/sil-{int(d * 1000)}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-t", f"{d:.3f}", "-i", "anullsrc=r=48000:cl=stereo", f], check=True); return f


P, rep, sous, t = [], {}, [], 0.0
def pose(f, d):
    global t; P.append(f); t += d
# 1. Accroche : première phrase (42), le nom (41), « Le peuple, lui, n'a pas voté » (42) ; nivelés ensemble
A1, A2 = (30.86, 35.46), (35.92, 38.20); NM = (12.81, 14.92); P1, P2 = 0.30, 0.38
f1, d1, _ = prise("a1", R40, *A1, (30.98, 35.30)); fn, dn, _ = prise("nom", R41, *NM, (12.93, 14.76)); f2, d2, _ = prise("a2", R40, *A2, (36.08, 38.06))
f = niveler("accroche", [f1, silence(P1), fn, silence(P2), f2])
rep.update(fauteuil=33.14 - A1[0], preneur=34.28 - A1[0])
sous += [(31.00 - A1[0], 32.82 - A1[0], "Le matin du 9 décembre 2026,"), (33.12 - A1[0], 35.34 - A1[0], "un fauteuil très convoité a trouvé preneur.")]
n0 = d1 + P1; rep.update(N0=n0, nom=n0 + 1.05); sous.append((n0 + 0.10, n0 + 2.02, "Le nouvel élu s'appelle Marco Chiesa."))
p0 = n0 + dn + P2; rep.update(peuple=p0 + 36.08 - A2[0], vote=p0 + 37.50 - A2[0]); sous.append((p0 + 36.06 - A2[0], p0 + 38.10 - A2[0], "Le peuple, lui, n'a pas voté."))
pose(f, p0 + d2); rep["H"] = t; pose(silence(0.35), 0.35); rep["X0"] = t
# 2. Les deux premières phrases, redites (42, dernières prises) ; coupes au milieu des silences
B1, B2 = (53.92, 58.16), (87.94, 91.28); PAUSE = 0.25
a1, e1, _ = prise("p1", R40, *B1, (54.06, 58.04)); a2, e2, _ = prise("p3", "/tmp/reel4/b2-net.wav" if V == "net" else R40, *B2, (88.06, 91.16))
f = niveler("debut", [a1, silence(PAUSE), a2]); p3 = t + e1 + PAUSE
rep.update(dirige=t + 54.66 - B1[0], s12=t + 56.70 - B1[0], particularite=t + 57.36 - B1[0], citoyens=p3 + 88.06 - B2[0], elu=p3 + 89.96 - B2[0], aucune=p3 + 90.08 - B2[0])
sous += [(t + 54.04 - B1[0], t + 56.02 - B1[0], "Sept personnes dirigent le gouvernement suisse."), (t + 56.68 - B1[0], t + 58.08 - B1[0], "Mais voici une particularité :"),
         (p3 + 88.04 - B2[0], p3 + 90.06 - B2[0], "les citoyens suisses n'ont directement élu"), (p3 + 90.08 - B2[0], p3 + 91.20 - B2[0], "aucune d'entre elles.")]
pose(f, e1 + PAUSE + e2); pose(silence(0.35), 0.35); rep["V0"] = t; rep["COUPE"] = COUPE
# 3. La voix de la vidéo validée, à partir de « Ce sont 246 parlementaires… »
f = f"{O}/{V}-video.wav"; dv = FIN - COUPE
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{COUPE}", "-t", f"{dv}", "-i", VIDEO, "-vn", "-af", f"afade=t=in:d=0.03,afade=t=out:st={dv - 0.05}:d=0.05,aformat=sample_rates=48000:channel_layouts=stereo", f], check=True)
h = lambda x: sum(float(v) * k for v, k in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
for bloc in open(SRT, encoding="utf-8").read().strip().split("\n\n"):
    l = bloc.split("\n"); a, b = [h(x) for x in l[1].split(" --> ")]
    if COUPE - 0.05 <= a < FIN - 0.2: sous.append((t + a - COUPE, t + min(b, FIN) - COUPE, " ".join(l[2:])))
pose(f, dv); pose(silence(0.40), 0.40); rep["A0"] = t
# 4. L'appel (enregistrement 38, déjà validé)
f, d, _ = prise("appel", R38, 596.38, 598.62, (596.50, 598.46)); f = niveler("appel", [f])
sous += [(t + 0.10, t + 0.80, "Vous le saviez ?"), (t + 1.18, t + 2.16, "Dites-le en commentaire.")]
pose(f, d); rep["D"] = t
open(f"{O}/liste-{V}.txt", "w").write("".join(f"file '{p}'\n" for p in P))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{O}/liste-{V}.txt", "-c:a", "pcm_s16le", f"{O}/voix-{V}.wav"], check=True)
fm = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{x % 60:06.3f}".replace(".", ",")
sous.sort()
open(f"{O}/sous-titres-{V}.srt", "w", encoding="utf-8").write("\n\n".join(f"{k + 1}\n{fm(a)} --> {fm(b)}\n{tx}" for k, (a, b, tx) in enumerate(sous)) + "\n")
json.dump(rep, open(f"{O}/reperes-{V}.json", "w"), indent=1)
print({k: round(v, 2) for k, v in rep.items()})
