// Page de garde Word d'un lot de scripts à enregistrer (appelé par tools/lot_enregistrement.py) : node lot_couverture_docx.js lot.json sortie.docx
const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, BorderStyle, PageOrientation, AlignmentType, ShadingType } = require("docx");
const d = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const P = (t, o = {}) => new Paragraph({ spacing: { after: o.after ?? 80 }, alignment: o.align, children: [new TextRun({ text: t, font: "Arial", size: o.size ?? 21, bold: o.bold, color: o.color, italics: o.italics })] });
const L = [700, 5200, 1300, 1100, 1100, 1300, 4438];           // n°, script, langue, passages, mots, lecture, état : 15 138 au total
const bord = { style: BorderStyle.SINGLE, size: 4, color: "DDDDDD" };
const C = (enfants, i, tete) => new TableCell({ width: { size: L[i], type: WidthType.DXA }, margins: { top: 70, bottom: 70, left: 100, right: 100 },
  shading: tete ? { type: ShadingType.CLEAR, fill: "F3F3F3" } : undefined, borders: { top: bord, bottom: bord, left: bord, right: bord }, children: enfants });
const tete = new TableRow({ tableHeader: true, children: ["N°", "Script", "Langue", "Passages", "Mots", "Lecture", "État"].map((t, i) => C([P(t, { size: 17, bold: true, color: "666666", after: 0 })], i, true)) });
const lignes = d.scripts.map((s, k) => new TableRow({ cantSplit: true, children: [
  C([P(String(k + 1), { bold: true, color: "DA291C", after: 0 })], 0), C([P(s.titre, { bold: true, after: 20 }), P(s.serie, { size: 18, color: "666666", after: 0 })], 1),
  C([P(s.langue, { after: 0 })], 2), C([P(String(s.passages), { after: 0 })], 3), C([P(s.mots_txt, { after: 0 })], 4), C([P(s.lecture, { after: 0 })], 5), C([P(s.etat, { size: 19, after: 0 })], 6)] }));
const total = new TableRow({ children: [C([P("", { after: 0 })], 0), C([P("Total", { bold: true, after: 0 })], 1), C([P("", { after: 0 })], 2), C([P(String(d.total_passages), { bold: true, after: 0 })], 3),
  C([P(d.total_mots, { bold: true, after: 0 })], 4), C([P(d.total_lecture, { bold: true, after: 0 })], 5), C([P("", { after: 0 })], 6)] });
const doc = new Document({ sections: [{ properties: { page: { size: { width: 11906, height: 16838, orientation: PageOrientation.LANDSCAPE }, margin: { top: 740, bottom: 790, left: 850, right: 850 } } },
  children: [P(d.entete, { size: 16, color: "888888", align: AlignmentType.RIGHT, after: 160 }), P("Scripts à enregistrer", { size: 42, bold: true, after: 60 }), P(d.chapeau, { color: "555555", after: 200 }),
    new Table({ width: { size: 15138, type: WidthType.DXA }, columnWidths: L, rows: [tete, ...lignes, total] }), P("", { after: 120 }), ...d.notes.map(n => P(n, { size: 19, after: 70 }))] }] });
Packer.toBuffer(doc).then(b => fs.writeFileSync(process.argv[3], b));
