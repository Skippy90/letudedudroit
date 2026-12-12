"""Voix du reel « Les langues au Conseil fédéral » (enregistrements 47 et 48 de l'autrice, 10 décembre 2026).
Texte : scripts/shorts/04-repartition-linguistique (8 passages ; le passage 03, facultatif, a été enregistré et il est monté).
Pour chaque phrase, la dernière bonne prise ; chaque coupe est posée dans un silence de l'enregistrement brut.
Aucun traitement de la voix au-delà du coupe-bas (80 Hz) et de la mise à niveau : ni nettoyage, ni égalisation.
Sorties : voix.wav, sous-titres.srt, sous-titres-a-livrer.srt, reperes.json.
Passage 07 : la zone retranscrite commençait par un raclement de gorge (179,76 à 179,95 s), séparé des mots par un silence ; la prise commence après lui.
Passage 08 : « la répartition actuelle » était inexact avant le 1er janvier 2027. L'autrice a redit la question dans l'enregistrement 48 (« la nouvelle répartition du gouvernement ») ; sa dernière prise complète est montée. « Dites-le en commentaire. » reste celui de l'enregistrement 47.
Les deux enregistrements sont mis bout à bout : les temps du 48 sont décalés de la durée du 47 (DEC). Le niveau du morceau venu du 48 est réglé à part.
Usage : python3 monter_langues.py [dossier de sortie]"""
import json, re, subprocess, sys, wave
import numpy as np
BRUTS, TRS = ["/tmp/r47/brut.wav", "/tmp/r48/brut.wav"], ["/tmp/r47/transcription.json", "/tmp/r48/transcription.json"]
O = sys.argv[1] if len(sys.argv) > 1 else "/tmp/langues/out"; subprocess.run(["mkdir", "-p", O])
# Sous-titres : cartons de deux lignes au plus (« | » = retour à la ligne), coupes choisies à la main ; un carton qui n'ouvre pas le morceau commence au mot indiqué.
ST = {
 "01a": [("Deux Tessinois|au Conseil fédéral", None), ("en même temps :", "en")], "01b": [("du jamais-vu depuis 1848.", None)], "01c": [("Est-ce conforme|à la Constitution ?", None)],
 "02a": [("Avec l'élection|de Marco Chiesa,", None), ("le gouvernement comptera", "gouvernement"), ("4 Alémaniques, 2 Tessinois", "4"), ("et une seule Romande.", "et")],
 "03a": [("Pour comparer : le français", None), ("est la langue principale|de 23 % de la population,", "est"), ("l'italien de 8 %.", "italien")],
 "04a": [("Le texte ne donne|aucun chiffre.", None)], "04b": [("L'article 175, alinéa 4,|dit ceci :", None)],
 "04c": [("les diverses régions", None), ("et les communautés|linguistiques", "et"), ("doivent être équitablement", "doivent"), ("représentées|au Conseil fédéral.", "representees")],
 "05a": [("Équitablement.", None)], "05b": [("Pas de quota :", None)], "05c": [("aucun siège n'est garanti", None), ("à une langue,|ni à un canton.", "une")],
 "06a": [("Et deux élus|du même canton ?", None)], "06b": [("C'est permis.", None)], "06c": [("Mais jusqu'en 1999,", None), ("la Constitution|l'interdisait.", "constitution")],
 "06d": [("Le peuple et les cantons|ont supprimé cette règle,", None), ("pour la remplacer|par l'équilibre", "pour"), ("des régions et des langues.", "regions")],
 "07a": [("Qui y veille ?", None)], "07b": [("L'Assemblée fédérale,|à chaque élection.", None)],
 "08a": [("Et vous : que pensez-vous|de ce critère d'équité,", None), ("et de la nouvelle|répartition du gouvernement ?", "et")], "08c": [("Dites-le en commentaire.", None)]}
# (identifiant, début et fin de la zone retranscrite, silence après, texte)
P = [("01a", 11.27, 13.49, .30, ""), ("01b", 13.83, 16.12, .45, ""), ("01c", 25.80, 27.99, .60, ""),
     ("02a", 29.10, 35.35, .50, ""), ("03a", 36.49, 42.55, .60, ""),
     ("04a", 46.99, 48.50, .40, ""), ("04b", 49.00, 51.83, .35, ""), ("04c", 52.46, 58.68, .60, ""),
     ("05a", 65.74, 66.65, .35, ""), ("05b", 67.05, 67.96, .30, ""), ("05c", 68.39, 71.32, .60, ""),
     ("06a", 77.55, 79.09, .35, ""), ("06b", 79.56, 80.18, .45, ""), ("06c", 82.95, 86.61, .50, ""), ("06d", 167.91, 173.01, .60, ""),
     ("07a", 180.28, 180.98, .35, ""), ("07b", 181.55, 183.61, .65, ""),
     ("08a", 70.03, 74.23, .40, ""), ("08c", 194.67, 195.77, 0.0, "")]
def lire(f):
    w = wave.open(f); return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64).reshape(-1, w.getnchannels()) / 32768, w.getframerate(), w.getnchannels()
(x47, sr, nc), (x48, sr8, nc8) = lire(BRUTS[0]), lire(BRUTS[1]); assert (sr, nc) == (sr8, nc8), "les deux enregistrements doivent avoir le même format"
DEC = len(x47) / sr; x = np.concatenate([x47, x48]); BRUT = f"{O}/_brut.wav"
o = wave.open(BRUT, "w"); o.setnchannels(nc); o.setsampwidth(2); o.setframerate(sr); o.writeframes(np.clip(x * 32768, -32768, 32767).astype(np.int16).tobytes()); o.close()
P = [(i, a + DEC, b + DEC, p, tx) if i == "08a" else (i, a, b, p, tx) for i, a, b, p, tx in P]        # 08a : temps lus dans l'enregistrement 48
# Niveau par tranche de 10 ms, mesuré au-dessus de 250 Hz : en dessous de 70 Hz, l'enregistrement porte un grondement (-55 dB) qui masquerait les silences.
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", BRUT, "-af", "highpass=f=250", "-ac", "1", "-c:a", "pcm_s16le", f"{O}/_bande.wav"], check=True)
wb = wave.open(f"{O}/_bande.wav"); mono = np.frombuffer(wb.readframes(wb.getnframes()), dtype=np.int16).astype(np.float64) / 32768
N = int(0.01 * sr); K = len(mono) // N
niv = 20 * np.log10(np.sqrt((mono[:K * N].reshape(K, N) ** 2).mean(1)) + 1e-9)
voix = niv > -60                                                                        # bruit de la pièce : -80 ; voix : -22
def bord(t, sens):
    """Coupe posée dans le silence qui borde la prise : on part de l'intérieur de la zone, on rejoint le bord de la voix (0,4 s au plus),
    puis on mesure le silence au-delà. Marge de 90 ms avant et 120 ms après, jamais au-delà du milieu du silence. Rend la coupe et la durée du silence."""
    i = int(round(t * 100)); n = 0
    if sens < 0:
        while not voix[i]: i += 1
        while i > 0 and voix[i - 1] and n < 40: i -= 1; n += 1
        j = i
        while j > 0 and not voix[j - 1]: j -= 1
        return (i - min(9, (i - j) // 2)) / 100, (i - j) / 100
    while not voix[i]: i -= 1
    while i < K - 1 and voix[i + 1] and n < 40: i += 1; n += 1
    i += 1; j = i
    while j < K and not voix[j]: j += 1
    return (i + min(12, (j - i) // 2)) / 100, (j - i) / 100
mots = []
for q, f in enumerate(TRS):
    m = json.load(open(f)); m = m["reponse"]["words"] if "reponse" in m else m["words"]
    mots += [dict(w, start=w["start"] + q * DEC, end=w["end"] + q * DEC) for w in m]
segs, rep, sous, t = [], {}, [], 0.0
for k, (i, a, b, pause, texte) in enumerate(P):
    (a2, sa), (b2, sb) = bord(a + 0.05, -1), bord(b - 0.05, +1)
    if sa < 0.08 or sb < 0.08: print(f"ATTENTION {i} : silence court au bord ({sa:.2f} s avant, {sb:.2f} s après)")
    s = x[int(a2 * sr):int(b2 * sr)].copy(); f = int(0.015 * sr); r = np.linspace(0, 1, f)[:, None]; s[:f] *= r; s[-f:] *= r[::-1]
    v = niv[int(a2 * 100):int(b2 * 100)]; rms = np.sqrt(np.mean(10 ** (v[v > -45] / 10)))
    segs.append([s, rms, i[:2] + (" (48)" if a >= DEC else "")]); d = len(s) / sr
    rep[i] = {"t": round(t, 3), "fin": round(t + d, 3), "mots": [[m["text"], round(t + m["start"] - a2, 3)] for m in mots if a - 0.05 <= m["start"] < b + 0.05]}
    d0, d1 = max(t + (a - a2) - 0.03, 0.0), t + d - (b2 - b) + 0.05
    import unicodedata as _u
    nz = lambda z: "".join(c for c in _u.normalize("NFD", z.lower()) if c.isalnum())
    deb = [d0] + [next((tt - 0.05 for m, tt in rep[i]["mots"][1:] if nz(m).startswith(nz(mot)) or nz(m.split("'")[-1]).startswith(nz(mot))), None) for _, mot in ST[i][1:]]
    assert None not in deb, (i, deb)
    deb = [deb[0]] + [x - 0.15 for x in deb[1:]]          # le carton arrive un peu avant son mot repère (article ou préposition qui le précède)
    assert all(y > x + 0.4 for x, y in zip(deb, deb[1:])), (i, deb)
    for q, (tx, _) in enumerate(ST[i]): sous.append((deb[q], (deb[q + 1] - 0.02) if q + 1 < len(deb) else d1, tx))
    assert all(len(l) <= 30 for tx, _ in ST[i] for l in tx.split("|")), i
    t += d
    if pause: segs.append([np.zeros((int(pause * sr), nc)), None, None]); t += pause
rep["D"] = round(t, 3)
# mise à niveau : chaque passage ramené vers le niveau médian (3 dB au plus), puis l'ensemble
par = {}
for s, rms, p in segs:
    if rms: par.setdefault(p, []).append((rms ** 2, len(s)))
moy = {p: np.sqrt(sum(a * n for a, n in v) / sum(n for _, n in v)) for p, v in par.items()}; med = np.median(list(moy.values()))
print("niveau par passage (dB, écart à la médiane) :", {p: round(20 * np.log10(m / med), 1) for p, m in moy.items()})
y = np.concatenate([s * (np.clip(med / moy[p], 10 ** (-3 / 20), 10 ** (3 / 20)) if p else 1) for s, _, p in segs])
o = wave.open(f"{O}/pre.wav", "w"); o.setnchannels(nc); o.setsampwidth(2); o.setframerate(sr); o.writeframes(np.clip(y * 32768, -32768, 32767).astype(np.int16).tobytes()); o.close()
def lufs(f, af="anull"):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", af + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
g = -15.5 - lufs(f"{O}/pre.wav", "highpass=f=80,highpass=f=80")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{O}/pre.wav", "-af", f"highpass=f=80,highpass=f=80,volume={g:.2f}dB,alimiter=limit=0.89:attack=3:release=60:level=false", "-c:a", "pcm_s16le", f"{O}/voix.wav"], check=True)
print(f"gain {g:+.1f} dB, niveau final {lufs(O + '/voix.wav'):.1f} LUFS, durée {t:.2f} s")
fm = lambda v: f"{int(v // 3600):02d}:{int(v % 3600 // 60):02d}:{v % 60:06.3f}".replace(".", ",")
for nomf, sep in (("sous-titres.srt", "\\N"), ("sous-titres-a-livrer.srt", "\n")):     # le premier pour l'assemblage (retour à la ligne forcé), le second pour YouTube
    open(f"{O}/{nomf}", "w", encoding="utf-8").write("\n\n".join(f"{k + 1}\n{fm(a)} --> {fm(b)}\n{tx.replace('|', sep)}" for k, (a, b, tx) in enumerate(sous)) + "\n")
json.dump(rep, open(f"{O}/reperes.json", "w"), ensure_ascii=False, indent=1)
for i in rep:
    if i != "D": print(i, rep[i]["t"], rep[i]["fin"], " ".join(f"{m}@{tt:.2f}" for m, tt in rep[i]["mots"]))
