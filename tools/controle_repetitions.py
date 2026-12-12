"""Contrôle des redites que l'alignement laisse passer (standards « grands arrêts », section voix).

Usage : python tools/controle_repetitions.py <matière>/<slug>

Deux recherches, sur les fichiers déjà produits par tools/alignement.py (rapide, aucune retranscription) :

1. Groupe de mots dit deux fois dans une même phrase montée (« le collège peut ensuite, le collège peut ensuite
   se concentrer ») alors que le texte ne le dit qu'une fois. Remède : couper le texte de voix à la ponctuation
   (table VOIX de sequences.py) pour que l'alignement garde la dernière prise de chaque moitié.
2. Fin de phrase redite après la prise gardée, et laissée de côté : les mots de l'enregistrement brut situés
   entre deux coupes ressemblent à la phrase qui précède plus qu'à celle qui suit. La règle est de monter la
   dernière prise complète.
3. Premier mot d'une phrase reconnu en deux morceaux (« Cinquième » + « mot ») : la phrase est alors datée trop
   tard ; signalé quand le premier mot attendu est plus long que le mot reconnu au début de la prise.

4. Premier ou dernier mot du texte absent de la prise montée : un mot d'annonce dit une seule fois avant une phrase
   reprise plusieurs fois (« Exécutive : il veille… ») tombe avec les prises écartées ; une prise interrompue avant
   son dernier mot (« chargé d… ») peut être gardée à la place de la prise complète qui la suit.

La machine ne tranche pas : chaque signalement se vérifie dans transcription.json, puis à l'oreille de l'autrice.
"""
import difflib, json, re, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
V = R / "voice" / sys.argv[1]
T = json.loads((V / "timings.json").read_text(encoding="utf-8"))
MOTS = json.loads((V / "transcription.json").read_text(encoding="utf-8"))["reponse"]["words"]


def norm(s): return re.findall(r"[a-zà-ÿœ0-9]+", s.lower().replace("’", "'"))


def commun(a, b):
    return difflib.SequenceMatcher(None, a, b).find_longest_match(0, len(a), 0, len(b)).size if a and b else 0


phrases = [(L["ligne"], i, p) for L in T["lignes"] for i, p in enumerate(L["phrases"], 1)]
n = 0

print("1. Groupes de mots dits deux fois dans une phrase montée")
for l, i, p in phrases:
    dits = [m["mot"] for m in p["mots"]]; texte = norm(p["texte"])
    bd = list(zip(dits, dits[1:])); bt = list(zip(texte, texte[1:]))
    rep = sorted({b for b in bd if bd.count(b) > 1 and bt.count(b) < 2})
    if rep:
        n += 1; print(f"   ✗ {l}.{i} : {' / '.join(' '.join(b) for b in rep)} — dit : « {' '.join(dits)} »")

print("2. Fins de phrase redites après la prise gardée")
coupes = []
for ligne in (V / "montage.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"ligne (\d+), phrase (\d+) : prise gardée à [\d.]+ s \(coupe ([\d.]+)–([\d.]+)\)", ligne)
    if m: coupes.append((int(m[1]), int(m[2]), float(m[3]), float(m[4])))
if len(coupes) == len(phrases):
    for k in range(len(coupes) - 1):
        a, b = coupes[k], coupes[k + 1]
        entre = [w for w in MOTS if a[3] - 0.05 <= w["start"] < b[2] - 0.05]
        fin = norm(" ".join(w["text"] for w in entre))[-6:]
        if len(fin) < 2: continue
        avant, apres = commun(fin, norm(phrases[k][2]["texte"])), commun(fin, norm(phrases[k + 1][2]["texte"]))
        if avant >= 2 and avant > apres:
            n += 1; print(f"   ✗ après {a[0]}.{a[1]} (brut {a[3]:.1f}–{b[2]:.1f} s) : « {' '.join(w['text'] for w in entre)[:160]} »")
else:
    print("   (montage.txt et timings.json ne comptent pas le même nombre de phrases : relancer l'alignement)")

print("3. Premier mot d'une phrase coupé en deux par la reconnaissance")
for l, i, p in phrases:
    texte = norm(p["texte"])
    if not p["mots"] or not texte: continue
    premier = p["mots"][0]["mot"]
    if len(texte[0]) >= 8 and len(premier) <= len(texte[0]) - 3 and texte[0].startswith(premier[:4]):
        n += 1; print(f"   ? {l}.{i} : attendu « {texte[0]} », reconnu « {premier} » au début de la prise")

print("4. Premier ou dernier mot du texte absent de la prise montée")
import unicodedata


def nu(m): return "".join(c for c in unicodedata.normalize("NFD", m) if unicodedata.category(c) != "Mn")


for l, i, p in phrases:
    texte = norm(p["texte"]); dits = [m["mot"] for m in p["mots"]]
    if not texte or not dits: continue
    for nom, t, d in (("premier", texte[0], dits[0]), ("dernier", texte[-1], dits[-1])):
        if difflib.SequenceMatcher(None, nu(t), nu(d)).ratio() < 0.6:
            n += 1; print(f"   ? {l}.{i} : {nom} mot attendu « {t} », reconnu « {d} » — dit : « {' '.join(dits)[:110]} »")

print(f"{n} signalement(s)")
