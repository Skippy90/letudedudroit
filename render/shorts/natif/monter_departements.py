"""Voix du reel « Qui reçoit quel département ? » (13 décembre 2026 ; version 1 : « Sept départements : qui reçoit lequel ? »).
La voix est celle de la vidéo validée « Comment fonctionne le Conseil fédéral ? » (épisode 05, version 5), sans les bruitages de la vidéo :
piste render/manim/dc-05-…/son/voix_p.wav, déjà montée et contrôlée. Rien n'est réenregistré, rien n'est synthétisé.
Passages gardés, dans l'ordre de la vidéo : 1 (l'actualité : le nouvel élu et son département), 18 à 20 (qui décide),
22 (l'ordre d'ancienneté), 24 phrase 1 (un ordre de parole, pas un droit), 25 (l'obligation d'accepter).
Version 2, à la demande de l'autrice : la liste des sept départements (passage 12), jugée lente, est retirée ; le reel s'ouvre sur l'actualité
(passage 1).
Version 3, à la demande de l'autrice (« la question devrait être comment et pas qui », « une question à la fin pour ne pas finir de manière si
abrupte ») : le passage 18 (« qui reçoit quel département ? ») est retiré, l'actualité enchaîne sur le passage 19 ; la question du reel est
« comment » (couverture, puis « Comment ? » au passage 22). Après le dernier mot, quelques secondes sans voix (3,6 s) portent une question écrite à
l'écran, avant le logo : la voix de l'autrice n'est ni prolongée ni imitée. Chaque raccord tombe entre deux phrases, dans un silence de la piste ;
la pause qui suit chaque bloc est le vrai silence de la pièce, pris à la suite du bloc.
Sorties : voix.wav, sous-titres.srt, sous-titres-a-livrer.srt, reperes.json.
Usage : python3 monter_departements.py [dossier de sortie]"""
import json, os, re, subprocess, sys, unicodedata, wave
import numpy as np
CF5 = "/home/claude/cf5"
os.environ.setdefault("D296_TIMINGS", "/home/claude/letudedudroit/voice/droit-constitutionnel/05-fonctionnement-conseil-federal/timings.json")
sys.path.insert(0, CF5)
import temps as _t
SRC = os.environ.get("DEP_VOIX", CF5 + "/son/voix_p.wav")
O = sys.argv[1] if len(sys.argv) > 1 else "/tmp/dep/out"; subprocess.run(["mkdir", "-p", O])
TIM = {l["ligne"]: l for l in json.load(open(os.environ["D296_TIMINGS"]))["lignes"]}
# Blocs : (ligne, première phrase, dernière phrase, pause après en secondes)
QUESTION_FIN = 3.6          # secondes sans voix après le dernier bloc, pour la question écrite à l'écran
BLOCS = [(1, 1, 2, 0.55), (19, 1, 3, None), (20, 1, 2, 0.60), (22, 1, 4, 0.60), (24, 1, 1, 0.50), (25, 1, 3, 0.35)]
# None : le bloc suivant est la suite immédiate dans la vidéo, on garde le silence d'origine
# Sous-titres : cartons de deux lignes au plus, 30 caractères par ligne (« | » = retour à la ligne) ; un carton qui n'ouvre pas la phrase commence au mot indiqué.
ST = {
 (1, 1): [("Marco Chiesa vient d'être élu|au Conseil fédéral.", None)],
 (1, 2): [("Dès le lendemain,|on sait déjà quel département", None), ("il dirigera en 2027 :", "il"), ("l'économie, la formation|et la recherche.", "economie")],
 (18, 1): [("Reste une question :", None), ("qui reçoit|quel département ?", "qui")],
 (19, 1): [("Ce n'est pas le Parlement|qui décide.", None)], (19, 2): [("Le Parlement élit les membres|du gouvernement.", None)],
 (19, 3): [("Il n'élit pas|un chef des finances,", None), ("ni une cheffe de la justice.", "ni")],
 (20, 1): [("Ce ne sont pas non plus|les partis politiques.", None)],
 (20, 2): [("L'article 35 de la loi|sur l'organisation", None), ("du gouvernement est clair :", "du"), ("le Conseil fédéral répartit|lui-même les départements", "conseil"), ("entre ses membres.", "entre")],
 (22, 1): [("Comment ?", None)], (22, 2): [("Les membres s'expriment|par ordre d'ancienneté.", None)],
 (22, 3): [("Celui qui siège|depuis le plus longtemps", None), ("dit en premier|ce qu'il souhaite :", "dit"), ("garder son département,|ou en changer.", "garder")],
 (22, 4): [("Le nouvel élu|s'exprime en dernier.", None)],
 (24, 1): [("Attention : l'ancienneté|donne un ordre de parole,", None), ("pas un droit.", "pas")],
 (25, 1): [("Autre règle,|plus surprenante.", None)], (25, 2): [("Chaque membre est tenu|d'accepter le département", None), ("qui lui est attribué.", "qui")],
 (25, 3): [("Il ne peut pas le refuser.", None)]}
nz = lambda z: "".join(c for c in unicodedata.normalize("NFD", z.lower()) if c.isalnum())
w = wave.open(SRC); sr, nc = w.getframerate(), w.getnchannels(); assert w.getsampwidth() == 2
x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64).reshape(-1, nc) / 32768
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-af", "highpass=f=250", "-ac", "1", "-c:a", "pcm_s16le", f"{O}/_bande.wav"], check=True)
wb = wave.open(f"{O}/_bande.wav"); mono = np.frombuffer(wb.readframes(wb.getnframes()), dtype=np.int16).astype(np.float64) / 32768
N = int(0.01 * sr); KK = len(mono) // N
niv = 20 * np.log10(np.sqrt((mono[:KK * N].reshape(KK, N) ** 2).mean(1)) + 1e-9)
plancher = float(np.percentile(niv, 8)); voix = niv > plancher + 25      # une inspiration avant un mot (vers -51 dB) reste du côté du silence
# un clic de bouche isolé (une ou deux tranches de 10 ms juste au seuil) n'est pas de la voix : il reste dans le silence, comme dans la vidéo
_i = 0
while _i < KK:
    if voix[_i]:
        _j = _i
        while _j < KK and voix[_j]: _j += 1
        if _j - _i <= 2 and niv[_i:_j].max() < plancher + 30: voix[_i:_j] = False
        _i = _j
    else: _i += 1
print(f"source {SRC} : {len(x) / sr:.2f} s, {sr} Hz, {nc} canal ; bruit de la pièce {plancher:.0f} dB")
def bord(t, sens):
    """Bord de la voix autour de l'instant t (0,4 s au plus), et durée du silence au-delà."""
    i = int(round(t * 100)); n = 0
    if sens < 0:
        while not voix[i]: i += 1
        while i > 0 and voix[i - 1] and n < 40: i -= 1; n += 1
        j = i
        while j > 0 and not voix[j - 1]: j -= 1
        return i / 100, (i - j) / 100
    while not voix[i]: i -= 1
    while i < KK - 1 and voix[i + 1] and n < 40: i += 1; n += 1
    i += 1; j = i
    while j < KK and not voix[j]: j += 1
    return i / 100, (j - i) / 100
segs, rep, sous, t = [], {}, [], 0.0
k = 0
while k < len(BLOCS):
    # un bloc sonore : des lignes qui se suivent dans la vidéo
    j = k
    while BLOCS[j][3] is None: j += 1
    l0, p0 = BLOCS[k][0], BLOCS[k][1]; l1, p1, pause = BLOCS[j][0], BLOCS[j][2], BLOCS[j][3]
    a, b = _t.M(TIM[l0]["phrases"][p0 - 1]["debut"]), _t.M(TIM[l1]["phrases"][p1 - 1]["fin"])
    (a1, sa), (b1, sb) = bord(a + 0.05, -1), bord(b - 0.05, +1)
    assert sa >= 0.18 and sb >= 0.18, f"silence trop court au bord du bloc {l0}-{l1} : {sa:.2f} s avant, {sb:.2f} s après"
    a2 = a1 - min(0.10, sa / 2); b2 = b1 + min(pause, sb - 0.12)
    if b2 - b1 < pause - 0.01: print(f"ATTENTION bloc {l0}-{l1} : pause de {b2 - b1:.2f} s au lieu de {pause:.2f} s (silence d'origine {sb:.2f} s)")
    s = x[int(a2 * sr):int(b2 * sr)].copy(); f = int(0.02 * sr); r = np.linspace(0, 1, f)[:, None]; s[:f] *= r; s[-f:] *= r[::-1]
    segs.append(s); d = len(s) / sr
    print(f"bloc {l0}.{p0} à {l1}.{p1} : vidéo {a2:.2f} à {b2:.2f} s, silence avant {sa:.2f} s, après {sb:.2f} s, durée {d:.2f} s")
    for q in range(k, j + 1):
        l, pa, pb, _ = BLOCS[q]
        for p in range(pa, pb + 1):
            ph = TIM[l]["phrases"][p - 1]; i = f"{l}{'abcdefgh'[p - 1]}"
            mots = [[m["mot"], round(t + _t.M(m["debut"]) - a2, 3)] for m in ph["mots"]]
            rep[i] = {"t": round(t + _t.M(ph["debut"]) - a2, 3), "fin": round(t + _t.M(ph["fin"]) - a2, 3), "mots": mots, "texte": ph["texte"]}
            deb = [rep[i]["t"] - 0.03] + [next((tt - 0.20 for m, tt in mots[1:] if nz(m).startswith(nz(mot))), None) for _, mot in ST[(l, p)][1:]]
            assert None not in deb, (i, deb, mots)
            assert all(y > x_ + 0.4 for x_, y in zip(deb, deb[1:])), (i, deb)
            for c, (tx, _) in enumerate(ST[(l, p)]):
                assert all(len(z) <= 30 for z in tx.split("|")), tx
                sous.append([max(deb[c], 0.0), (deb[c + 1] - 0.02) if c + 1 < len(deb) else rep[i]["fin"] + 0.12, tx])
    t += d; k = j + 1
for u, v in zip(sous, sous[1:]):
    if u[1] > v[0] - 0.02: u[1] = v[0] - 0.02
assert all(b_ - a_ >= 0.45 for a_, b_, _ in sous), [(a_, b_, tx) for a_, b_, tx in sous if b_ - a_ < 0.45]
rep["Dv"] = round(t, 3)                                       # fin de la voix
segs.append(np.zeros((int(QUESTION_FIN * sr), nc))); t += QUESTION_FIN
rep["D"] = round(t, 3)                                        # fin de la question écrite : le logo commence ici
y = np.concatenate(segs)
o = wave.open(f"{O}/pre.wav", "w"); o.setnchannels(nc); o.setsampwidth(2); o.setframerate(sr); o.writeframes(np.clip(y * 32768, -32768, 32767).astype(np.int16).tobytes()); o.close()
def lufs(f, af="anull"):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", af + ",ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
# Même fin de chaîne que la vidéo validée (tout.sh) : la voix sur les deux canaux, +1,2 dB, limiteur à 0,89. Aucun autre traitement :
# la voix du reel est celle de la vidéo, au même niveau (un gain plus fort ferait travailler le limiteur, que la vidéo touche à peine).
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{O}/pre.wav", "-af", "pan=stereo|c0=c0|c1=c0,volume=1.2dB,alimiter=limit=0.89:level=disabled", "-ar", "48000", "-c:a", "pcm_s16le", f"{O}/voix.wav"], check=True)
n, pk = lufs(f"{O}/voix.wav"); print(f"niveau final {n:.1f} LUFS, crête {pk:.1f} dBFS, durée {t:.2f} s")
fm = lambda v: f"{int(v // 3600):02d}:{int(v % 3600 // 60):02d}:{v % 60:06.3f}".replace(".", ",")
for nomf, sep in (("sous-titres.srt", "\\N"), ("sous-titres-a-livrer.srt", "\n")):
    open(f"{O}/{nomf}", "w", encoding="utf-8").write("\n\n".join(f"{c + 1}\n{fm(a_)} --> {fm(b_)}\n{tx.replace('|', sep)}" for c, (a_, b_, tx) in enumerate(sous)) + "\n")
json.dump(rep, open(f"{O}/reperes.json", "w"), ensure_ascii=False, indent=1)
for i in rep:
    if i not in ("D", "Dv"): print(i, rep[i]["t"], rep[i]["fin"], " ".join(f"{m}@{tt:.2f}" for m, tt in rep[i]["mots"]))
