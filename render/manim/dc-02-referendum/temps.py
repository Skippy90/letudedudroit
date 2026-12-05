"""Le référendum en Suisse (droit constitutionnel, épisode 02) : instants des phrases dans la narration, et temps de la vidéo (pauses réglées sur le sens).
Avant l'enregistrement : instants estimés (D296_TIMINGS=/tmp/refv/timings_estimes.json, 2,8 mots par seconde, débit mesuré
de l'autrice). Après : timings.json de l'enregistrement aligné ; les silences internes sont alors resserrés comme pour l'ATF 121 I 367."""
import json, re, unicodedata, os
from pathlib import Path
_F = Path(os.environ.get("D296_TIMINGS", "/home/claude/letudedudroit/voice/droit-constitutionnel/02-referendum/timings.json"))
_d = json.loads(_F.read_text())
ESTIMATION = _d.get("voix") == "estimation"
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


# Parties à l'écran (fil conducteur : l'idée, les signatures, le Parlement, la votation, et après ?)
CHAPITRES = (17, 29, 53, 81)
BLOCS = {9, 24, 36, 42, 48, 64, 75, 89, 95, 103}
VIRAGES = {12, 27, 34, 51, 58, 73}
P_PHRASE, P_SEQ, P_VIRAGE, P_BLOC, P_CHAPITRE = 0.55, 0.85, 1.05, 1.25, 1.2     # cadence posée (demande de l'autrice, 5 décembre 2026)
PAUSES = {((7, 3), (8, 1)): 3.6, ((101, 2), (102, 1)): 1.6}     # 5 → 6 : le logo et la marque sonore, après l'accroche     # la question finale, puis un silence pour réfléchir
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
    f = _F.with_name("narration.wav"); cache = Path("/tmp/refv/silences.json")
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
