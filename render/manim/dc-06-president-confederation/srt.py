"""Sous-titres de l'ATF 123 I 296 (affaire Dahlab) : le texte lu, en morceaux courts, sur le temps de la vidéo."""
import sys
sys.path.insert(0, "/home/claude/cf6")
from temps import *
import importlib.util as _iu
_sp = _iu.spec_from_file_location("seq", "/home/claude/letudedudroit/scripts/droit-constitutionnel/06-president-confederation/sequences.py"); _q = _iu.module_from_spec(_sp); _sp.loader.exec_module(_q)
# Le texte affiché reprend les chiffres du script : table VOIX de sequences.py lue à l'envers, les plus longs d'abord
REMPL = sorted([(v, k) for k, v in _q.VOIX if "\n" not in v], key=lambda x: -len(x[0]))
# Nombres que le script écrit en lettres : le texte du bas les donne en chiffres (standards, section 5). L'écran montre les mêmes chiffres.
REMPL += [("douze mille francs", "12 000 francs"), ("cent cinquante-cinq voix", "155 voix"), ("cent six voix", "106 voix")]
REMPL.sort(key=lambda x: -len(x[0]))
MAXC = 42          # standard : une ligne courte, lisible sur téléphone
PETITS = {"l", "à", "de", "du", "des", "le", "la", "les", "un", "une", "et", "ou", "en", "au", "aux", "que", "qui", "ne", "se", "sa", "son", "ses", "leur", "leurs", "ce", "cette", "ces", "par", "pour", "sur", "dans", "avec", "sans", "est", "a", "il", "elle", "ils", "elles", "on", "y", "plus", "très", "d'un", "d'une", "qu'il", "qu'elle", "qu'une", "qu'un"}
import difflib, re as _re
def h(t):
    ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
def _n(x): return _re.sub(r"[^\w]", "", x.lower())
def mots_affiches(p):
    """Les mots affichés (chiffres arabes) avec leurs instants, repris des mots lus (nombres en lettres)."""
    brut = p["texte"]; txt = brut
    for a, b in REMPL: txt = txt.replace(a, b).replace(a.capitalize(), b)
    D = txt.split(); Sx = p.get("mots") or []
    if not Sx:
        tot = sum(len(m) + 1 for m in D); t = p["debut"]; out = []
        for m in D:
            e = t + (p["fin"] - p["debut"]) * (len(m) + 1) / tot; out.append([m, t, e]); t = e
        return out
    out = [None] * len(D)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [_n(w["mot"]) for w in Sx], [_n(m) for m in D], autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1): out[j1 + k] = [D[j1 + k], Sx[i1 + k]["debut"], Sx[i1 + k]["fin"]]
        elif j2 > j1:
            a = Sx[i1]["debut"] if i2 > i1 else (Sx[i1 - 1]["fin"] if i1 else p["debut"]); b = Sx[i2 - 1]["fin"] if i2 > i1 else a
            tot = sum(len(m) + 1 for m in D[j1:j2]); t = a
            for k in range(j1, j2):
                e = t + (b - a) * (len(D[k]) + 1) / tot; out[k] = [D[k], t, e]; t = e
    return out
def decoupe(ms):
    """Coupe en lignes de MAXC caractères au plus : de préférence après une ponctuation, jamais sur un petit mot."""
    n = len(ms); INF = 1e9; best = [INF] * (n + 1); prev = [0] * (n + 1); best[0] = 0
    for j in range(1, n + 1):
        for i in range(max(0, j - 12), j):
            L = len(" ".join(m[0] for m in ms[i:j]))
            if L > MAXC and j - i > 1: continue
            if i > 0 and ms[i][0] in (":", "?", "!", ";", "»"): continue
            dernier = ms[j - 1][0]; c = 0.04 * (L - 32) ** 2 + (14 if L < 14 and (i > 0 or j < n) else 0)
            if j < n:
                if dernier[-1] in ",;:.?!": c -= 7
                if _n(dernier) in PETITS or dernier in (":", "«"): c += 12
                if dernier[:1].isupper() and ms[j][0][:1].isupper() and dernier[-1] not in ",;:.?!" and j - i > 1: c += 12   # jamais de coupe au milieu d'un nom (« Ignazio / Cassis »)
                if _re.fullmatch(r"[\d ]+", dernier) or dernier in ("avait", "a", "ont", "est", "sont"): c += 6   # ni entre un nombre et son nom, ni entre l'auxiliaire et le participe
            if best[i] + c + 3 < best[j]: best[j] = best[i] + c + 3; prev[j] = i
    cp = []; j = n
    while j > 0: cp.append((prev[j], j)); j = prev[j]
    return [ms[a:b] for a, b in reversed(cp)]
def blocs():
    """[(début vidéo, fin vidéo, [(mot, début vidéo, fin vidéo)])] pour tout le texte."""
    cles = sorted(PH); out = []
    for i, c in enumerate(cles):
        p = PH[c]; suiv = PH[cles[i + 1]]["debut"] if i + 1 < len(cles) else p["fin"] + 1
        lignes = decoupe(mots_affiches(p))
        for k, L in enumerate(lignes):
            d = M(L[0][1]) if k else M(min(p["debut"], L[0][1]))
            f = M(lignes[k + 1][0][1]) if k < len(lignes) - 1 else min(M(p["fin"]) + 0.4, M(suiv) - 0.05)
            f = max(f, d + 0.3); out.append((d, f, [(m, M(a), M(b)) for m, a, b in L]))
    for k in range(len(out) - 1):            # jamais deux lignes à l'écran en même temps
        if out[k][1] > out[k + 1][0]: out[k] = (out[k][0], out[k + 1][0], out[k][2])
    return out
if __name__ == "__main__":
    B_ = blocs()
    open(sys.argv[1], "w").write("\n".join(f"{n}\n{h(d)} --> {h(f)}\n{' '.join(m[0] for m in L)}\n" for n, (d, f, L) in enumerate(B_, 1)))
    print(len(B_), max(len(" ".join(m[0] for m in L)) for _, _, L in B_))
