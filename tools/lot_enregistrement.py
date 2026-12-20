"""Réunit plusieurs feuilles d'enregistrement en un seul document (PDF et Word), avec une page de garde : la liste, l'état de chaque script,
le nombre de passages et de mots, la durée de lecture estimée et la page où il commence.

Usage : python tools/lot_enregistrement.py lot.json <dossier de sortie>
lot.json : {"date": "20 décembre 2026", "nom": "Scripts_a_enregistrer_lot_2026-12-20", "chapeau": "...", "notes": ["..."],
            "scripts": [{"titre", "serie", "langue", "passages", "mots", "etat", "pdf", "docx"}]}
Les feuilles viennent de tools/script_arret_annote.py ; elles ne sont pas modifiées. Durée de lecture : 2,8 mots par seconde (débit mesuré de l'autrice).
PDF : Chrome sans écran pour la page de garde, pypdf pour la fusion. Word : tools/lot_couverture_docx.js, puis docxcompose."""
import html, json, subprocess, sys
from pathlib import Path
from pypdf import PdfReader, PdfWriter
RACINE = Path(__file__).resolve().parent.parent
d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); S = Path(sys.argv[2]); S.mkdir(parents=True, exist_ok=True)
fr = lambda n: f"{n:,}".replace(",", " ")
def lecture(m): s = m / 2.8; return f"{int(s // 60)} min {int(s % 60 // 10) * 10:02d}" if s >= 60 else f"{int(s)} s"
page = 2
for s in d["scripts"]:
    s["debut"] = page; s["pages"] = len(PdfReader(s["pdf"]).pages); page += s["pages"]; s["mots_txt"] = fr(s["mots"]); s["lecture"] = lecture(s["mots"])
d["total_passages"] = sum(s["passages"] for s in d["scripts"]); tm = sum(s["mots"] for s in d["scripts"]); d["total_mots"] = fr(tm); d["total_lecture"] = lecture(tm)
d["entete"] = f"L’ÉTUDE DU DROIT / LOT D’ENREGISTREMENT · {d['date'].upper()}"
e = html.escape
lignes = "".join(f"<tr><td class=n>{k + 1}</td><td><b>{e(s['titre'])}</b><div class=s>{e(s['serie'])}</div></td><td>{e(s['langue'])}</td><td class=c>{s['passages']}</td><td class=c>{s['mots_txt']}</td>"
                 f"<td class=c>{s['lecture']}</td><td class=e>{e(s['etat'])}</td><td class=c>p. {s['debut']}</td></tr>" for k, s in enumerate(d["scripts"]))
h = S / "_garde.html"
h.write_text(f"""<!doctype html><meta charset="utf-8"><style>
@page{{size:A4 landscape;margin:13mm 14mm 14mm}}body{{font-family:Inter,Helvetica,Arial,sans-serif;font-size:9.6pt;line-height:1.32;color:#161616}}
.h{{text-align:right;font-size:8pt;letter-spacing:1.5px;color:#888}}h1{{font-size:19pt;margin:4pt 0 2pt}}.st{{color:#555;margin-bottom:7pt}}
table{{border-collapse:collapse;width:100%}}th{{font-size:8pt;letter-spacing:1.5px;color:#888;text-align:left;padding:4pt 7pt;border-bottom:1.5px solid #161616}}
td{{vertical-align:top;padding:4pt 7pt;border-bottom:1px solid #e3e3e3}}.n{{color:#DA291C;font-weight:700;width:3%}}.s{{color:#666;font-size:8.4pt}}.c{{white-space:nowrap}}.e{{font-size:8.8pt;width:36%}}
tr.t td{{font-weight:700;border-bottom:none}}.mode{{border-left:4px solid #DA291C;background:#fbf3f1;padding:6pt 10pt;font-size:8.8pt;margin-top:8pt}}.mode p{{margin:0 0 3pt}}
</style><div class=h>{e(d['entete'])}</div><h1>Scripts à enregistrer</h1><div class=st>{e(d['chapeau'])}</div>
<table><tr><th></th><th>SCRIPT</th><th>LANGUE</th><th>PASSAGES</th><th>MOTS</th><th>LECTURE</th><th>ÉTAT</th><th>DÉBUT</th></tr>{lignes}
<tr class=t><td></td><td>Total</td><td></td><td class=c>{d['total_passages']}</td><td class=c>{d['total_mots']}</td><td class=c>{d['total_lecture']}</td><td></td><td></td></tr></table>
<div class=mode>{"".join(f"<p>{e(n)}</p>" for n in d['notes'])}</div>""", encoding="utf-8")
garde = S / "_garde.pdf"
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={garde}", h.as_uri()], check=True, capture_output=True)
assert len(PdfReader(garde).pages) == 1, "la page de garde déborde sur deux pages"
w = PdfWriter()
for f in [garde] + [Path(s["pdf"]) for s in d["scripts"]]:
    for p in PdfReader(f).pages: w.add_page(p)
for k, s in enumerate(d["scripts"]): w.add_outline_item(f"{k + 1}. {s['titre']}", s["debut"] - 1)
pdf = S / (d["nom"] + ".pdf"); w.write(pdf); h.unlink(); garde.unlink()
# Word
j = S / "_lot.json"; j.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8"); g = S / "_garde.docx"
subprocess.run(["node", str(RACINE / "tools" / "lot_couverture_docx.js"), str(j), str(g)], check=True); j.unlink()
from docx import Document
from docx.enum.text import WD_BREAK
from docxcompose.composer import Composer
maitre = Document(g); c = Composer(maitre)
for s in d["scripts"]:
    maitre.add_paragraph().add_run().add_break(WD_BREAK.PAGE); c.append(Document(s["docx"]))
docx = S / (d["nom"] + ".docx"); c.save(docx); g.unlink()
print(pdf, len(PdfReader(pdf).pages), "pages"); print(docx)
for s in d["scripts"]: print(f"  p. {s['debut']:3d}  {s['pages']:2d} p.  {s['titre']}")
