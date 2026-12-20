"""À quoi sert le président de la Confédération ? (droit constitutionnel, épisode 06) : instants des phrases dans la narration, et temps de la vidéo
(pauses réglées sur le sens). Socle : l'épisode 03 (l'élection du Conseil fédéral)."""
import json, re, unicodedata, os
from pathlib import Path
_F = Path(os.environ.get("D296_TIMINGS", "/home/claude/letudedudroit/voice/droit-constitutionnel/06-president-confederation/timings.json"))
_d = json.loads(_F.read_text())
ESTIMATION = _d.get("voix") == "estimation"
# Guillemet fermant resté en tête de phrase après le découpage du texte de voix : il revient à la fin de la phrase précédente (affichage)
for _l in _d["lignes"]:
    for _i, _p in enumerate(_l["phrases"]):
        if _p["texte"].startswith("» ") and _i: _p["texte"] = _p["texte"][2:]; _l["phrases"][_i - 1]["texte"] += " »"
PH = {(l["ligne"], i + 1): p for l in _d["lignes"] for i, p in enumerate(l["phrases"])}
NB = {l["ligne"]: len(l["phrases"]) for l in _d["lignes"]}
DUREE = _d["duree"]; DERNIERE = max(NB)


def S(l, p=1): return PH[(l, p)]["debut"]
def E(l, p=None): return PH[(l, p or NB[l])]["fin"]
def P(l, p, f): return S(l, p) + f * (E(l, p) - S(l, p))


def _n(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum())


def W(l, p, mot, n=1):
    """Début du n-ième mot commençant par « mot » dans la phrase (instants approchés)."""
    k = 0
    for m in PH[(l, p)].get("mots", []):
        x = m["mot"]
        if any(_n(c).startswith(_n(mot)) for c in (x, x.split("'")[-1], x.split("’")[-1])):
            k += 1
            if k == n: return m["debut"]
    import difflib   # la machine écrit parfois le mot autrement (accord, nom propre) : on prend alors le mot le plus proche
    k = 0; c_ = _n(mot)
    for m in PH[(l, p)].get("mots", []):
        if difflib.SequenceMatcher(None, c_, _n(m["mot"])[:len(c_) + 1]).ratio() >= 0.72:
            k += 1
            if k == n: return m["debut"]
    print("MOT INTROUVABLE", l, p, mot); return S(l, p) + 0.3 * (E(l, p) - S(l, p))


def B(l):
    """Frontière avant la ligne l : milieu du silence."""
    return 0.0 if l == 1 else (E(l - 1) + S(l)) / 2


# Parties à l'écran (fil conducteur : l'affaire, base légale, intérêt public, proportionnalité, essence, à retenir)
CHAPITRES = (18, 27, 34, 40, 49)
BLOCS = {6, 12, 21, 30, 43, 55}
VIRAGES = {13, 20, 25, 32, 36, 45, 58}
P_PHRASE, P_SEQ, P_VIRAGE, P_BLOC, P_CHAPITRE = 0.55, 0.85, 1.05, 1.25, 1.45     # cadence posée des vidéos généralistes (standards, section 10)
# la question qui clôt les faits se détache ; le logo et la marque sonore avant « Bienvenue » ; « tout refuser ? » ; la question finale, puis un silence pour réfléchir
PAUSES = {((4, 4), (5, 1)): 3.6, ((58, 2), (59, 1)): 1.8}   # le logo avant « Bienvenue » ; un temps pour réfléchir après la question finale
OUVERTURE = 0.0      # secondes de vidéo avant la première phrase : logo, puis la carte de la Suisse dans laquelle on entre
AJOUTS = [(B(l) + 0.01, 1.2) for l in CHAPITRES] + [(0.0, OUVERTURE * 1.05)]
_c = sorted(PH)
for _a, _b in zip(_c, _c[1:]):
    _g = PH[_b]["debut"] - PH[_a]["fin"]; _m = (PH[_a]["fin"] + PH[_b]["debut"]) / 2; _force = True
    if (_a, _b) in PAUSES: _cible = PAUSES[(_a, _b)]; _m -= 0.02
    elif _a[0] != _b[0]:
        _cible = P_CHAPITRE if _b[0] in CHAPITRES else P_BLOC if _b[0] in BLOCS else P_VIRAGE if _b[0] in VIRAGES else P_SEQ
    else: _cible = P_PHRASE; _force = False
    if (_force or _g > _cible) and abs(_cible - _g) > 0.01: AJOUTS.append((_m, _cible - _g))


def _silences_internes():
    """Silences de plus d'une demi-seconde à l'intérieur d'une phrase (souffle, jonction de prises) : ramenés à 0,35 s."""
    import numpy as np, soundfile as sf
    f = _F.with_name("narration.wav"); cache = Path("/tmp/cf6v/silences.json")
    if cache.exists():
        c = json.loads(cache.read_text())
        if c.get("cle") == [str(f), f.stat().st_mtime]: return c["s"]
    x, fr = sf.read(str(f)); x = x[:, 0] if x.ndim > 1 else x
    h = int(0.01 * fr); nb = len(x) // h; env = np.sqrt((x[:nb * h].reshape(nb, h) ** 2).mean(1) + 1e-12); seuil = float(np.percentile(env, 10)) * 6
    out = []
    for p in PH.values():
        a, b = int((p["debut"] + 0.15) / 0.01), int((p["fin"] - 0.15) / 0.01); k = a
        while k < b:
            if env[k] < seuil:
                j = k
                while j < b and env[j] < seuil: j += 1
                if (j - k) * 0.01 >= 0.5: out.append([(k + j) * 0.005, 0.35 - (j - k) * 0.01])
                k = j
            else: k += 1
    cache.parent.mkdir(parents=True, exist_ok=True); cache.write_text(json.dumps({"cle": [str(f), f.stat().st_mtime], "s": out}))
    return out


INTERNES = [] if ESTIMATION else _silences_internes()
AJOUTS += [tuple(x) for x in INTERNES]
FIN = E(DERNIERE) + 1.0   # sortie muette si la séquence 52 n'est pas enregistrée
K = 1.0 if ESTIMATION else 1.0   # la voix réelle est légèrement accélérée (hauteur conservée)


def M0(t): return t + sum(s for x, s in AJOUTS if x < t)
def M(t): return M0(t) / K
