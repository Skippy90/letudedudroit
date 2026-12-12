"""Assemble la voix du reel « Qui élit ? » : accroche (nouvel enregistrement), extrait de la vidéo validée, chute et appel (nouvel enregistrement).
Seul traitement des nouvelles prises : coupe-bas à 70 Hz, mise à niveau sur la voix de la vidéo, porte légère dans les pauses, limiteur de sécurité.
Écrit /tmp/reel/out/voix-<v>.wav, sous-titres-<v>.srt et reperes-<v>.json. Usage : python3 monter.py b|g"""
import json, re, subprocess, sys
V = sys.argv[1]
BRUT, VIDEO, SRT = "/tmp/reel/brut.wav", "/tmp/shorts/cf-source-v2.mp4", "/tmp/shorts/cf.srt"
CIBLE = -18.7          # niveau efficace de la voix dans l'extrait de la vidéo (mesuré sur 0,1 à 7,9 s)
VOIX = 36.75
LUFS_VIDEO = -15.5     # niveau perçu de l'extrait de la vidéo

def rms(src, a, d):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", str(a), "-t", str(d), "-i", src, "-af", "astats=metadata=0:reset=0", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"RMS level dB: (-?[\d.]+)", o)[-1])

def prise(nom, a, b, ref=None, BRUT=BRUT):
    """Découpe une prise de l'enregistrement brut et la met au niveau de la vidéo. ref : zone de voix servant à mesurer le niveau."""
    ra, rb = ref or (a, b)
    g = CIBLE - rms(BRUT, ra, rb - ra)
    f = f"/tmp/reel/out/{V}-{nom}.wav"; d = b - a
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", BRUT, "-af",
                    f"highpass=f=70,volume={g:.2f}dB,agate=threshold=0.008:ratio=2:range=0.35:attack=4:release=140,alimiter=limit=0.89:level=false:attack=3:release=60,"
                    f"afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.04,aformat=sample_rates=48000:channel_layouts=stereo", f], check=True)
    # Second passage : le niveau perçu (LUFS) de la prise est ramené à celui de l'extrait de la vidéo.
    o = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    lu = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]); g2 = LUFS_VIDEO - lu
    f2 = f.replace(".wav", "-n.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-af", f"volume={g2:.2f}dB,alimiter=limit=0.89:level=false:attack=3:release=60", f2], check=True)
    print(f"{nom}: {a:.2f}-{b:.2f} gain {g:+.1f} dB, puis {g2:+.1f} dB (de {lu:.1f} LUFS à {LUFS_VIDEO})"); return f2, d

def silence(nom, d):
    f = f"/tmp/reel/out/{V}-{nom}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-t", f"{d:.3f}", "-i", "anullsrc=r=48000:cl=stereo", f], check=True); return f, d

P, reperes, sous = [], {}, []
t = 0.0
def ajoute(fd): 
    global t; P.append(fd[0]); t += fd[1]
if V in ("b", "c"):      # c : comme b, sans la chute (l'extrait finit sur « même sans avoir fait campagne », puis l'appel)
    pass
if V in ("b", "c"):      # « Ce matin, en Suisse, un fauteuil très convoité a trouvé preneur. Le peuple, lui, n'a pas voté. » ; pause allongée de 0,40 s après « preneur »
    a0 = 583.22
    ajoute(prise("accroche1", a0, 587.92, (583.32, 587.79))); ajoute(silence("pause", 0.40)); ajoute(prise("accroche2", 587.92, 590.55, (588.04, 590.39)))
    L = lambda r: r - a0 + (0.40 if r > 587.92 else 0)
    reperes.update(fauteuil=L(585.13), preneur=L(586.86), peuple=L(588.04), vote=L(589.79))
    sous += [(L(583.32), L(584.95), "Ce matin, en Suisse,"), (L(585.10), L(586.60), "un fauteuil très convoité"), (L(586.83), L(587.85), "a trouvé preneur."), (L(588.02), L(590.45), "Le peuple, lui, n'a pas voté.")]
elif V == "e":
    # Greffe demandée par l'autrice le 9 décembre 2026 : dans la prise datée, « un fauteuil très convoité » est mal dit (« couvoité »).
    # On garde « Ce matin 9 décembre 2026, » et « a trouvé preneur. Le peuple, lui, n'a pas voté. » de cette prise, et on y greffe
    # « un fauteuil très convoité » de la prise précédente. Les trois coupes tombent au milieu d'un silence de l'enregistrement brut.
    m = [(642.17, 644.38, 0.0), (585.11, 586.69, 1.2), (645.82, 649.75, 0.0)]      # (début, fin, gain) ; la prise précédente est 1,2 dB plus faible
    fs = []
    for k, (a, b, g) in enumerate(m):
        f = f"/tmp/reel/out/e-greffe{k}.wav"; d = b - a
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", BRUT, "-af", f"volume={g}dB,afade=t=in:d=0.012,afade=t=out:st={d - 0.012:.3f}:d=0.012", f], check=True); fs.append(f)
    open("/tmp/reel/out/e-greffe.txt", "w").write("".join(f"file '{f}'\n" for f in fs))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "/tmp/reel/out/e-greffe.txt", "-c:a", "pcm_s16le", "/tmp/reel/out/e-greffe.wav"], check=True)
    d1, d2 = m[0][1] - m[0][0], m[1][1] - m[1][0]; tot = sum(b - a for a, b, _ in m)
    ajoute(prise("accroche", 0.0, tot, (0.12, d1 + d2 - 0.16), BRUT="/tmp/reel/out/e-greffe.wav"))
    p3 = lambda r: r - 645.82 + d1 + d2
    reperes.update(fauteuil=d1 + 0.15, preneur=p3(645.98), peuple=p3(647.52), vote=p3(648.90))
    sous += [(0.12, d1 - 0.10, "Ce matin 9 décembre 2026,"), (d1 + 0.12, d1 + d2 - 0.12, "un fauteuil très convoité"), (p3(645.96), p3(646.72), "a trouvé preneur."), (p3(647.50), p3(649.65), "Le peuple, lui, n'a pas voté.")]
else:             # « Ce matin 9 décembre 2026, un fauteuil très convoité a trouvé preneur. Le peuple, lui, n'a pas voté. »
    a0 = 642.17
    ajoute(prise("accroche", a0, 649.75, (642.29, 646.77)))
    L = lambda r: r - a0
    reperes.update(fauteuil=L(644.30), preneur=L(645.90), peuple=L(647.52), vote=L(648.90))
    sous += [(L(642.29), L(644.10), "Ce matin 9 décembre 2026,"), (L(644.15), L(645.70), "un fauteuil très convoité"), (L(645.88), L(646.85), "a trouvé preneur."), (L(647.50), L(649.65), "Le peuple, lui, n'a pas voté.")]
reperes["H"] = t
ajoute(silence("g1", 0.35)); reperes["X0"] = t
f = f"/tmp/reel/out/{V}-extrait.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0", "-t", f"{VOIX}", "-i", VIDEO, "-vn", "-af", f"afade=t=in:d=0.03,afade=t=out:st={VOIX - 0.05}:d=0.05,aformat=sample_rates=48000:channel_layouts=stereo", f], check=True)
# sous-titres de l'extrait : ceux de la vidéo, décalés
h = lambda x: sum(float(v) * k for v, k in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
for bloc in open(SRT, encoding="utf-8").read().strip().split("\n\n"):
    l = bloc.split("\n"); a, b = [h(x) for x in l[1].split(" --> ")]
    if a < VOIX - 0.2: sous.append((t + a, t + min(b, VOIX), " ".join(l[2:])))
ajoute((f, VOIX))
if V in ("c", "d", "e"):      # d : comme g (accroche datée), sans la chute ; e : accroche datée greffée, sans la chute
    reperes["C0"] = None; ajoute(silence("g3", 0.45)); reperes["A0"] = t
else:
    ajoute(silence("g2", 0.30)); reperes["C0"] = t
    c0 = 592.33; ajoute(prise("chute", c0, 595.60, (592.45, 595.43)))
    sous += [(reperes["C0"] + 0.10, reperes["C0"] + 1.38, "Le prochain siège vacant"), (reperes["C0"] + 1.38, reperes["C0"] + 3.20, "se jouera exactement de la même façon.")]
    ajoute(silence("g3", 0.35)); reperes["A0"] = t
ajoute(prise("appel", 596.38, 598.62, (596.50, 598.46)))
sous += [(reperes["A0"] + 0.10, reperes["A0"] + 0.80, "Vous le saviez ?"), (reperes["A0"] + 1.18, reperes["A0"] + 2.16, "Dites-le en commentaire.")]
reperes["D"] = t
open(f"/tmp/reel/out/liste-{V}.txt", "w").write("".join(f"file '{p}'\n" for p in P))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"/tmp/reel/out/liste-{V}.txt", "-c:a", "pcm_s16le", f"/tmp/reel/out/voix-{V}.wav"], check=True)
fm = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{x % 60:06.3f}".replace(".", ",")
open(f"/tmp/reel/out/sous-titres-{V}.srt", "w", encoding="utf-8").write("\n\n".join(f"{k + 1}\n{fm(a)} --> {fm(b)}\n{tx}" for k, (a, b, tx) in enumerate(sous)) + "\n")
json.dump(reperes, open(f"/tmp/reel/out/reperes-{V}.json", "w"), indent=1)
print({k: (round(v, 2) if v is not None else None) for k, v in reperes.items()})
