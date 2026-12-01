"""Fiche de cours de FR-01, Commune de Morsang-sur-Orge (Conseil d'État, 27 octobre 1995), en PDF : mise en page de tools/fiche.py, en bleu.

Rien n'est rédigé ici : tout vient de tts.txt (chiffres remis en chiffres) et de la réponse à la question finale, tirée de l'audit.
Usage : python fiche_fr01.py [sortie.pdf]
"""
import ast, html, subprocess, sys, tempfile
from pathlib import Path
ICI = Path(__file__).resolve().parent
RACINE = next((p for p in ICI.parents if (p / "tools" / "fiche.py").exists()), Path("/home/claude/letudedudroit"))
sys.path.insert(0, str(RACINE / "tools"))
from fiche import CSS
_src = (ICI / "srt.py").read_text(encoding="utf-8")
REMPL = next(ast.literal_eval(n.value) for n in ast.parse(_src).body if isinstance(n, ast.Assign) and n.targets[0].id == "REMPL")
e = html.escape
SOURCES = [("Conseil d'État, Assemblée, 27 octobre 1995, Commune de Morsang-sur-Orge, n° 136727 (Lebon p. 372)", "https://www.conseil-etat.fr/fr/arianeweb/CE/decision/1995-10-27/136727"),
           ("Article L. 131-2 du Code des communes (version de 1991), cité par l'arrêt ; repris aujourd'hui à l'article L. 2212-2 du Code général des collectivités territoriales", "https://www.legifrance.gouv.fr"),
           ("Conseil d'État, Section, 18 décembre 1959, Société « Les Films Lutetia », n° 36385 (le précédent évoqué sans être nommé)", "")]
SLUG = "arrets-francais/fr-01-morsang-sur-orge"
blocs = [b.split("\n") for b in (RACINE / "scripts" / SLUG / "tts.txt").read_text(encoding="utf-8").strip().split("\n\n")]


def L(n, phrases=None):
    t = " ".join(p for i, p in enumerate(blocs[n - 1], 1) if phrases is None or i in phrases)
    for a, b in REMPL: t = t.replace(a, b).replace(a.capitalize(), b)
    return t


def para(*ts): return "".join(f"<p>{e(t)}</p>" for t in ts)


reponse = "Le motif retenu n'est ni le danger pour le participant, ni un trouble propre à la commune. C'est l'atteinte à la dignité de la personne humaine, que le Conseil d'État range parmi les composantes de l'ordre public : par son objet même, l'attraction porte atteinte à cette dignité, même si des mesures de sécurité ont été prises et même si le participant est consentant et rémunéré. La première question, elle, appelle votre avis : la vidéo ne la tranche pas."
symbole = (RACINE / "docs/marque/symbole.svg").read_text(encoding="utf-8")
corps = f"""<div class="bandeau">{symbole}<div><p>L’étude du droit · Les grands arrêts français · Conseil d’État, Assemblée · 27 octobre 1995</p><h1>Commune de Morsang-sur-Orge : la dignité humaine, composante de l’ordre public</h1></div></div>
<div class="corps">
<h2>Les faits</h2>{para(L(4) + " " + L(5, [2, 3]) + " " + L(6, [1]), L(7))}
<h2>La procédure</h2>{para(L(12) + " " + L(13), L(14, [3]) + " " + L(15))}
<h2>La question</h2>{para(L(16))}
<h2>Le raisonnement</h2>{para(L(9) + " " + L(17, [1]), L(18, [2]) + " " + L(19), L(20, [2, 3]) + " " + L(21, [2]) + " " + L(22))}
<h2>Les libertés invoquées</h2>{para(L(23, [2, 3]) + " " + L(24), L(25))}
<h2>La décision</h2>{para(L(27) + " " + L(28) + " " + L(29, [1]))}
<h2>La portée</h2>{para(L(30, [2]) + " " + L(31), L(32), L(37))}
<h2>Le piège</h2>{para(L(39) + " " + L(40))}
<h2>À retenir</h2>{para(L(41))}
<h2>À vous</h2><div class="question"><p>{e(L(43))}</p><p><b>Réponse :</b> {e(reponse)}</p></div>
<h2>Arrêts et article cités</h2>
<ul>{"".join(f'<li>{e(t)}' + (f'<br><span class="lien">{e(u)}</span>' if u else '') + '</li>' for t, u in SOURCES)}</ul>
<p class="pied">Droit étranger : cette fiche porte sur le droit administratif français et ne décrit pas le droit suisse. Arrêt lu en entier le 26 novembre 2026 sur ArianeWeb, la base du Conseil d’État. Introduction pédagogique, qui ne remplace pas un conseil juridique. Contenu sous licence CC BY-SA 4.0 · L’étude du droit.</p>
</div>"""
BLEU = "h2{color:#000091}.bandeau{background:#000091}.question{border-color:#000091}"
cible = Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE / "out" / "arrets-francais--fr-01-morsang-sur-orge--fiche.pdf"
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "fiche.html"; p.write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}body{{font-size:9pt}}{BLEU}</style>{corps}", encoding="utf-8")
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto(process.argv[1]);"
          "await p.pdf({path:process.argv[2],format:'A4',printBackground:true});await b.close()})()")
    subprocess.run(["node", "-e", js, p.as_uri(), str(cible.resolve())], check=True)
print("Fiche :", cible)
