"""Voix du reel « Qui élit ? », version du 9 décembre 2026 après-midi (enregistrements 40 et 41 de l'autrice).
Accroche « Le matin du 9 décembre 2026… », puis ses deux premières phrases redites (« Sept personnes… », « Mais voici une particularité : le peuple suisse
n'a élu aucune d'entre elles. », faux départ retiré), puis la voix de la vidéo validée à partir de « Ce sont 246 parlementaires… », puis
« Le nouvel élu s'appelle Marco Chiesa. » et l'appel. Une seule bascule entre le nouvel enregistrement et la voix de la vidéo, à une fin de phrase.
Traitement des nouvelles prises : coupe-bas, mise à niveau sur la vidéo, porte légère, limiteur de sécurité ; avec « net », une réduction légère du bruit de fond.
Avec « propre », les pauses de l'enregistrement 40 où une voix de fond s'entend sont remplacées par le bruit de la pièce (nettoyer_pauses.py) ; les mots ne sont pas touchés.
Usage : python3 monter2.py brut|net|propre"""
import json, re, subprocess, sys
V = sys.argv[1]; O = "/tmp/reel/out2"
R40, R41, R38, VIDEO, SRT = ("/tmp/reel2/propre.wav" if V == "propre" else "/tmp/reel2/brut.wav"), "/tmp/reel3/brut.wav", "/tmp/reel/brut.wav", "/tmp/shorts/cf-source-v2.mp4", "/tmp/shorts/cf.srt"
CIBLE, LUFS_VIDEO, COUPE, FIN = -18.7, -15.5, 8.30, 36.75
NET = "afftdn=nr=10:nf=-42:tn=0," if V == "net" else ""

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
# 1. Accroche (enregistrement 40)
f, d, g = prise("accroche", R40, 4.64, 11.47, (4.76, 8.89)); f = niveler("accroche", [f]); L = lambda r: r - 4.64
rep.update(fauteuil=L(7.06), preneur=L(8.05), peuple=L(9.60), vote=L(10.86))
sous += [(L(4.74), L(6.72), "Le matin du 9 décembre 2026,"), (L(7.04), L(8.95), "un fauteuil très convoité a trouvé preneur."), (L(9.58), L(11.40), "Le peuple, lui, n'a pas voté.")]
pose(f, d); rep["H"] = t; pose(silence(0.35), 0.35); rep["X0"] = t
# 2. Les deux premières phrases, redites (enregistrement 40) ; le faux départ (16,97 à 18,42) est retiré, coupes au milieu des silences
a1, d1, _ = prise("p1", R40, 12.40, 16.28, (12.52, 16.13)); a2, d2, _ = prise("p3", R40, 19.07, 21.30, (19.22, 21.14))
PAUSE = 0.25
open(f"{O}/{V}-debut.txt", "w")
f = niveler("debut", [a1, silence(PAUSE), a2])
p3 = t + d1 + PAUSE
rep.update(dirige=t + 0.65, s12=t + 2.51, particularite=t + 3.03, elu=p3 + 1.10, aucune=p3 + 1.44)
sous += [(t + 0.10, t + 1.80, "Sept personnes dirigent"), (t + 0.10, t + 1.80, None), (t + 2.49, t + 3.78, "Mais voici une particularité :"), (p3 + 0.13, p3 + 2.12, "le peuple suisse n'a élu aucune d'entre elles.")]
sous = [s for s in sous if s[2]]; sous[-3] = (rep["X0"] + 0.10, rep["X0"] + 1.80, "Sept personnes dirigent le gouvernement suisse.")
pose(f, d1 + PAUSE + d2); pose(silence(0.35), 0.35); rep["V0"] = t; rep["COUPE"] = COUPE
# 3. La voix de la vidéo validée, à partir de « Ce sont 246 parlementaires… »
f = f"{O}/{V}-video.wav"; dv = FIN - COUPE
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{COUPE}", "-t", f"{dv}", "-i", VIDEO, "-vn", "-af", f"afade=t=in:d=0.03,afade=t=out:st={dv - 0.05}:d=0.05,aformat=sample_rates=48000:channel_layouts=stereo", f], check=True)
h = lambda x: sum(float(v) * k for v, k in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
for bloc in open(SRT, encoding="utf-8").read().strip().split("\n\n"):
    l = bloc.split("\n"); a, b = [h(x) for x in l[1].split(" --> ")]
    if COUPE - 0.05 <= a < FIN - 0.2: sous.append((t + a - COUPE, t + min(b, FIN) - COUPE, " ".join(l[2:])))
pose(f, dv); pose(silence(0.35), 0.35); rep["C0"] = t
# 4. « Le nouvel élu s'appelle Marco Chiesa. » (enregistrement 41, dernière prise)
f, d, _ = prise("chute", R41, 12.81, 14.92, (12.93, 14.76)); f = niveler("chute", [f])
rep["nom"] = t + 1.05
sous.append((t + 0.10, t + 2.02, "Le nouvel élu s'appelle Marco Chiesa."))
pose(f, d); pose(silence(0.40), 0.40); rep["A0"] = t
# 5. L'appel (enregistrement 38, déjà validé)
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
