"""Fiche de cours de l'ATF 123 I 296 (affaire Dahlab), en PDF : mise en page de tools/fiche.py. Tout vient de tts.txt (chiffres remis en chiffres).
Usage : python fiche.py [sortie.pdf]"""
import html, subprocess, sys, tempfile, importlib.util
from pathlib import Path
RACINE = Path("/home/claude/letudedudroit"); sys.path.insert(0, str(RACINE / "tools"))
from fiche import CSS
SLUG = "arrets/atf-123-i-296-dahlab"
sp = importlib.util.spec_from_file_location("seq", RACINE / "scripts" / SLUG / "sequences.py"); q = importlib.util.module_from_spec(sp); sp.loader.exec_module(q)
REMPL = sorted([(v, k) for k, v in q.VOIX if "\n" not in v], key=lambda x: -len(x[0]))
e = html.escape
blocs = [b.split("\n") for b in (RACINE / "scripts" / SLUG / "tts.txt").read_text(encoding="utf-8").strip().split("\n\n")]


def L(n, phrases=None):
    t = " ".join(p for i, p in enumerate(blocs[n - 1], 1) if phrases is None or i in phrases)
    for a, b in REMPL: t = t.replace(a, b).replace(a.capitalize(), b)
    return t


def para(*ts): return "".join(f"<p>{e(t)}</p>" for t in ts)


SOURCES = [("ATF 123 I 296, IIe Cour de droit public, 12 novembre 1997 (extrait publié, en français)", "https://www.bger.ch"),
           ("Cour européenne des droits de l'homme, décision du 15 février 2001, Dahlab c. Suisse, requête n° 42393/98", "https://hudoc.echr.coe.int"),
           ("ATF 142 I 49 (2C_121/2015), 11 décembre 2015, commune scolaire de St. Margrethen", "https://www.bger.ch"),
           ("Constitution fédérale, art. 15 (liberté de conscience et de croyance)", "https://www.fedlex.admin.ch/eli/cc/1999/404/fr")]
symbole = (RACINE / "docs/marque/symbole.svg").read_text(encoding="utf-8")
corps = f"""<div class="bandeau">{symbole}<div><p>L’étude du droit · Grands arrêts de droit constitutionnel · Tribunal fédéral · 12 novembre 1997</p><h1>ATF 123 I 296, l’affaire Dahlab : le foulard d’une enseignante à l’école publique</h1></div></div>
<div class="corps">
<h2>Les faits</h2>{para(L(5) + " " + L(6), L(7, [2]) + " " + L(8, [3]) + " " + L(10, [1, 2]) + " " + L(13, [1]) + " " + L(14))}
<h2>La question</h2>{para(L(3, [2]) + " " + L(19))}
<h2>Le droit applicable</h2>{para(L(15, [2, 3]) + " " + L(16) + " " + L(17, [2, 3]))}
<h2>La base légale</h2>{para(L(20, [2]) + " " + L(21, [2]) + " " + L(22), L(23) + " " + L(24, [1, 2]))}
<h2>La neutralité de l’État</h2>{para(L(25, [2]) + " " + L(26) + " " + L(27, [3]))}
<h2>La proportionnalité</h2>{para(L(29, [2]) + " " + L(30, [1, 2]) + " " + L(31), L(32) + " " + L(34) + " " + L(35))}
<h2>À Strasbourg</h2>{para(L(37, [2]) + " " + L(38, [1, 2]) + " " + L(39) + " " + L(40, [2, 3]))}
<h2>L’élève de St. Margrethen (ATF 142 I 49)</h2>{para(L(42) + " " + L(43) + " " + L(45, [2, 3]) + " " + L(46, [2, 3]))}
<h2>À retenir</h2>{para(L(48) + " " + L(49))}
<h2>À vous</h2><div class="question"><p>{e(L(50, [2, 3]))}</p><p><b>Repère :</b> la vidéo ne tranche pas cette question. L’arrêt de 1997 répond pour une enseignante de l’école publique genevoise ; l’ATF 142 I 49 répond autrement pour une élève.</p></div>
<h2>Décisions et article cités</h2>
<ul>{"".join(f'<li>{e(t)}<br><span class="lien">{e(u)}</span></li>' for t, u in SOURCES)}</ul>
<p class="pied">Le droit genevois cité (loi sur l’instruction publique, séparation de l’Église et de l’État) est celui de 1996-1997 ; il ne vaut pas pour les autres cantons. Introduction pédagogique, qui ne remplace pas un conseil juridique. Contenu sous licence CC BY-SA 4.0 · L’étude du droit.</p>
</div>"""
cible = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/d296v/fiche.pdf")
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "fiche.html"; p.write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}body{{font-size:8.6pt}}</style>{corps}", encoding="utf-8")
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto(process.argv[1]);"
          "await p.pdf({path:process.argv[2],format:'A4',printBackground:true});await b.close()})()")
    subprocess.run(["node", "-e", js, p.as_uri(), str(cible.resolve())], check=True)
print("Fiche :", cible)
