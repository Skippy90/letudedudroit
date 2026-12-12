"""Voix du short « Comment Marco Chiesa a été élu » (enregistrement 43 de l'autrice, 10 décembre 2026).
Texte : scripts/shorts/03-election-marco-chiesa (10 passages). Pour chaque phrase, la dernière bonne prise ; chaque coupe est posée dans un silence
de l'enregistrement brut. Passage 04 : la première phrase n'a été dite qu'une fois, la suite vient de la dernière prise (« le Zougois Thomas Aeschi… »,
mot ajouté par l'autrice). Aucun traitement de la voix au-delà du coupe-bas (80 Hz : un grondement sous 70 Hz s'entend dans les silences) et de la mise à niveau (standards, section 10) : ni nettoyage, ni égalisation.
Sorties : voix.wav, sous-titres.srt, reperes.json (début de chaque morceau et instants des mots dans le montage).
Usage : python3 monter.py [dossier de sortie]"""
import json, re, subprocess, sys, wave
import numpy as np
BRUT, TR = "/tmp/r43/brut.wav", "/tmp/r43/transcription.json"
O = sys.argv[1] if len(sys.argv) > 1 else "/tmp/chiesa/out"; subprocess.run(["mkdir", "-p", O])
# Sous-titres : cartons de deux lignes au plus (« | » = retour à la ligne), coupes choisies à la main ; un carton qui n'ouvre pas le morceau commence au mot indiqué.
ST = {'01a': [("Le dimanche, il n'est pas|sur le ticket.", None)], '01b': [('Le mercredi, il est élu|au Conseil fédéral.', None)], '01c': [('Comment Marco Chiesa|a-t-il obtenu ce fauteuil ?', None)], '02a': [("Le 9 décembre 2026,|l'Assemblée fédérale", None), ('remplace Guy Parmelin,', 'remplace'), ("de l'Union démocratique|du centre.", 'union')], '02b': [('Son parti conserve le siège.', None)], '02c': [('Pourquoi ?', None)], '03a': [("C'est la formule magique.", None)], '03b': [('Depuis 1959,|les principaux partis', None), ('se répartissent les 7 sièges|du gouvernement.', 'se')], '03c': [('Mais attention :', None)], '03d': [("ce n'est pas|une règle de droit.", None)], '03e': [("C'est une pratique politique,", None), ("et aucun article|ne l'impose.", 'et')], '04a': [('Le groupe parlementaire|de ce parti propose 2 noms :', None)], '04b': [('le Zougois Thomas Aeschi', None), ('et le Valaisan|Michael Graber.', 'et')], '04c': [('On appelle cela un ticket.', None)], '05a': [("Mais 3 jours|avant l'élection,", None), ('Michael Graber se retire.', 'michael')], '05b': [('Le lundi, Marco Chiesa|prend sa place.', None)], '06a': [('Ces 2 noms|ne lient personne :', None)], '06b': [('aux 2 premiers tours,|chaque parlementaire', None), ('peut voter pour|toute personne éligible.', 'peut')], '07a': [('Premier tour :', None)], '07b': [('82 voix pour Marco Chiesa,', None), ('79 pour Thomas Aeschi.', '79')], '07c': [('2 autres personnes|en reçoivent 35 et 34.', None)], '07d': [('Il en faut 123 :', None)], '07e': [('plus de la moitié|des 244 bulletins valables.', None)], '08a': [('Deuxième tour :|il monte à 114.', None)], '08b': [('Toujours pas assez.', None)], '09a': [('Troisième tour :|il ne reste que 3 noms.', None)], '09b': [('Marco Chiesa|réunit 132 voix.', None)], '09c': [('La majorité absolue|est franchie :', None)], '09d': [('il est élu.', None)], '10a': [('À votre avis :', None)], '10b': [("l'Assemblée fédérale|aurait-elle pu élire", None), ("quelqu'un|d'un autre parti ?", 'quelqu')], '10c': [('Écrivez votre réponse|en commentaire.', None)]}
# (identifiant, début et fin de la zone retranscrite, silence après, texte du script pour les sous-titres)
P = [("01a", 18.76, 20.79, .38, "Le dimanche, il n'est pas sur le ticket."), ("01b", 21.19, 23.99, .42, "Le mercredi, il est élu au Conseil fédéral."),
     ("01c", 24.49, 27.09, .65, "Comment Marco Chiesa a-t-il obtenu ce fauteuil ?"),
     ("02a", 28.43, 34.33, .38, "Le 9 décembre 2026, l'Assemblée fédérale remplace Guy Parmelin, de l'Union démocratique du centre."),
     ("02b", 37.07, 38.52, .42, "Son parti conserve le siège."), ("02c", 38.86, 39.51, .60, "Pourquoi ?"),
     ("03a", 75.05, 76.41, .32, "C'est la formule magique."), ("03b", 76.65, 81.94, .60, "Depuis 1959, les principaux partis se répartissent les 7 sièges du gouvernement."),
     ("03c", 82.57, 83.57, .30, "Mais attention :"), ("03d", 83.91, 85.33, .32, "ce n'est pas une règle de droit."),
     ("03e", 85.67, 89.01, .60, "C'est une pratique politique, et aucun article ne l'impose."),
     ("04a", 90.38, 92.98, .30, "Le groupe parlementaire de ce parti propose 2 noms :"), ("04b", 112.11, 116.47, .42, "le Zougois Thomas Aeschi et le Valaisan Michael Graber."),
     ("04c", 117.10, 118.77, .55, "On appelle cela un ticket."),
     ("05a", 129.10, 132.37, .48, "Mais 3 jours avant l'élection, Michael Graber se retire."), ("05b", 137.00, 139.48, .60, "Le lundi, Marco Chiesa prend sa place."),
     ("06a", 164.62, 166.36, .30, "Ces 2 noms ne lient personne :"), ("06b", 166.70, 171.09, .65, "aux 2 premiers tours, chaque parlementaire peut voter pour toute personne éligible."),
     ("07a", 183.02, 183.70, .30, "Premier tour :"), ("07b", 184.17, 188.09, .38, "82 voix pour Marco Chiesa, 79 pour Thomas Aeschi."),
     ("07c", 189.10, 191.64, .48, "2 autres personnes en reçoivent 35 et 34."), ("07d", 201.48, 202.74, .30, "Il en faut 123 :"),
     ("07e", 203.15, 206.01, .60, "plus de la moitié des 244 bulletins valables."),
     ("08a", 207.05, 209.59, .42, "Deuxième tour : il monte à 114."), ("08b", 210.12, 211.03, .65, "Toujours pas assez."),
     ("09a", 223.91, 226.10, .38, "Troisième tour : il ne reste que 3 noms."), ("09b", 229.80, 231.89, .42, "Marco Chiesa réunit 132 voix."),
     ("09c", 232.46, 234.81, .40, "La majorité absolue est franchie :"), ("09d", 235.21, 235.96, .75, "il est élu."),
     ("10a", 280.49, 281.33, .25, "À votre avis :"), ("10b", 281.55, 285.11, .48, "l'Assemblée fédérale aurait-elle pu élire quelqu'un d'un autre parti ?"),
     ("10c", 286.06, 288.12, 0.0, "Écrivez votre réponse en commentaire.")]
w = wave.open(BRUT); sr, nc = w.getframerate(), w.getnchannels()
x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64).reshape(-1, nc) / 32768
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
mots = json.load(open(TR)); mots = mots["reponse"]["words"] if "reponse" in mots else mots["words"]
segs, rep, sous, t = [], {}, [], 0.0
for k, (i, a, b, pause, texte) in enumerate(P):
    (a2, sa), (b2, sb) = bord(a + 0.05, -1), bord(b - 0.05, +1)
    if sa < 0.08 or sb < 0.08: print(f"ATTENTION {i} : silence court au bord ({sa:.2f} s avant, {sb:.2f} s après)")
    s = x[int(a2 * sr):int(b2 * sr)].copy(); f = int(0.015 * sr); r = np.linspace(0, 1, f)[:, None]; s[:f] *= r; s[-f:] *= r[::-1]
    v = niv[int(a2 * 100):int(b2 * 100)]; rms = np.sqrt(np.mean(10 ** (v[v > -45] / 10)))
    segs.append([s, rms, i[:2]]); d = len(s) / sr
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
