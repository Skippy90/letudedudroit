"""Le fond dessiné de la miniature de l'article 36 (fond.png de m.html), refait le 20 décembre 2026.
Demandes de l'autrice : « un bonhomme dans une voiture, fâché, qui regarde », puis « encore plus en mode pétage de câble, genre avec un éclair
ou des trucs genre BD vers la tête ; le panneau pourrait avoir un truc genre sauver la planète ; des arbres et un lac en fond, ou une
impression de Lausanne ».
Ce que l'image montre : les manifestants sur l'autoroute, leur banderole (« Sauvons la planète », slogan générique voulu par l'autrice ; la
manifestation de l'arrêt visait l'élargissement des autoroutes), un automobiliste hors de lui (éclairs, bulle d'injures de bande dessinée,
vapeur, klaxon), le signal d'interdiction et son point d'interrogation ; au fond le lac, les montagnes, des arbres, et un panneau d'autoroute
« Lausanne » (l'affaire se passe à l'entrée de Lausanne). Personnages fictifs, aucun logo ; la chaîne ne prend pas parti.
Le texte de la miniature est posé par m.html. Ce fichier est dans le dépôt, avec fond.png, pour ne plus avoir à redessiner le fond.
Rendu : manim render -s -r 1920,1080 fond.py Fond   puis photographier m.html (1920 × 1080)."""
import os, sys, types
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI)); sys.path.append(os.path.join(os.path.dirname(os.path.dirname(ICI)), "style_rouge"))
# Une image fixe n'a pas besoin des instants de la narration : module « temps » vide.
_t = types.ModuleType("temps")
for _n in ("S", "E", "P", "W", "B", "M"): setattr(_t, _n, lambda *a, **k: 0.0)
_t.FIN, _t.DERNIERE, _t.NB = 0.0, 0, 0
_t.__getattr__ = lambda nom: (lambda *a, **k: 0.0)
sys.modules["temps"] = _t
from briques import *
from base import _bh

SOL = -1.33          # le haut de la chaussée
EAU, MONT, FEUILLE, FEUILLE_2 = "#3E86C6", "#8C1711", "#2E9E5B", "#1E8A4C"


def _fige(m):
    for s in m.get_family(): s.clear_updaters()
    return m


def arbre(h=2.0):
    tronc = Rectangle(width=0.16 * h / 2, height=0.5 * h, fill_color=BOIS, fill_opacity=1, stroke_width=0).move_to([0, 0.25 * h, 0])
    c = VGroup(Circle(0.32 * h, fill_color=FEUILLE_2, fill_opacity=1, stroke_width=0).move_to([0.06 * h, 0.66 * h, 0]),
               Circle(0.3 * h, fill_color=FEUILLE, fill_opacity=1, stroke_width=0).move_to([-0.04 * h, 0.7 * h, 0]))
    return VGroup(tronc, c)


def voiture_fachee(ep=7):
    """La voiture de la vidéo (couleur, phare, roues), agrandie et tournée vers la gauche, grande vitre, conducteur hors de lui."""
    coul = CIEL
    cabine = RoundedRectangle(corner_radius=0.32, width=2.4, height=1.5, fill_color=coul, fill_opacity=1, stroke_color=ENCRE, stroke_width=ep).move_to([0.35, 1.05, 0])
    vitre = RoundedRectangle(corner_radius=0.2, width=1.95, height=1.05, fill_color=VITRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=ep * 0.6).move_to([0.35, 1.15, 0])
    h = 2.2
    cond = _fige(_bh(h, "#EF5B4C")); visage(cond, h, "decide"); _fige(cond)          # rouge de colère
    cond.shift([0.2 - cond.get_center()[0], (vitre.get_top()[1] - 0.09) - cond.get_top()[1], 0])
    tete = np.array([0.2, vitre.get_top()[1] - 0.09 - 0.14 * h, 0])
    bas = Rectangle(width=2.3, height=0.3, fill_color=coul, fill_opacity=1, stroke_width=0).move_to([0.35, 0.47, 0])       # la portière cache le corps
    caisse = RoundedRectangle(corner_radius=0.3, width=3.9, height=1.15, fill_color=coul, fill_opacity=1, stroke_color=ENCRE, stroke_width=ep).move_to([0, -0.05, 0])
    ligne = Line([-0.72, 0.5, 0], [-0.72, -0.4, 0], color=ENCRE, stroke_width=ep * 0.5); poignee = Line([0.0, 0.18, 0], [0.3, 0.18, 0], color=ENCRE, stroke_width=ep * 0.7)
    roues = VGroup(*[VGroup(Circle(0.46, fill_color="#1B1B1F", fill_opacity=1, stroke_color=CREME, stroke_width=ep * 0.6), Circle(0.17, fill_color=GRIS, fill_opacity=1, stroke_width=0)).move_to([x, -0.6, 0]) for x in (-1.2, 1.25)])
    phare = Circle(0.15, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=ep * 0.4).move_to([-1.78, 0.12, 0])
    klaxon = VGroup(*[Arc(radius=r, start_angle=PI * 0.78, angle=PI * 0.44, color=AMBRE, stroke_width=ep * 1.4).move_arc_center_to([-1.75, 0.15, 0]) for r in (0.55, 0.85, 1.15, 1.45)])
    # Bande dessinée : la vapeur de colère au-dessus du toit
    fumee = VGroup(*[Circle(r, fill_color=CREME, fill_opacity=0.95, stroke_color=ENCRE, stroke_width=ep * 0.5).move_to([x, y, 0]) for x, y, r in ((1.15, 1.98, 0.17), (1.42, 2.14, 0.22), (1.2, 2.34, 0.14))])
    g = VGroup(klaxon, cabine, vitre, cond, bas, caisse, ligne, poignee, roues, phare, fumee); g.toit = cabine; return g


def bulle_injures(r=1.0):
    """La bulle d'injures de bande dessinée : une étoile à pointes, des signes à la place des mots."""
    n = 11; pts = []
    for k in range(2 * n):
        a = PI / 2 + k * PI / n; rr = r * (1.0 if k % 2 == 0 else 0.72)
        pts.append([1.45 * rr * np.cos(a), 0.82 * rr * np.sin(a), 0])
    f = Polygon(*pts, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=7)
    s = VGroup(T("#", 46, ENCRE), T("@", 46, "#C4161C"), T("!", 50, ENCRE), T("?", 46, "#C4161C"), T("!", 50, ENCRE)).arrange(RIGHT, buff=0.07).move_to(f)
    if s.width > 2 * 1.45 * 0.72 * r - 0.15: print("TEXTE DEBORDE bulle")
    return VGroup(f, s)


class Fond(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        self.add(Circle(6.67, fill_color="#B92015", fill_opacity=1, stroke_width=0).move_to([4.0, 0.3, 0]))
        # ---- Le paysage : les montagnes de l'autre rive, le lac, des arbres
        xs = [-7.3, -6.3, -5.4, -4.4, -3.3, -2.3, -1.3, -0.3, 0.8, 1.9, 3.0, 4.2, 5.3, 6.3, 7.3]
        ys = [-0.75, -0.3, -0.72, -0.12, -0.7, -0.28, -0.74, -0.34, -0.78, -0.22, -0.74, -0.3, -0.78, -0.4, -0.8]
        monts = Polygon([-7.3, SOL, 0], *[[x, y, 0] for x, y in zip(xs, ys)], [7.3, SOL, 0], fill_color=MONT, fill_opacity=1, stroke_width=0)
        neige = VGroup(*[Polygon([x, y, 0], [x - 0.22, y - 0.2, 0], [x - 0.05, y - 0.14, 0], [x + 0.08, y - 0.22, 0], [x + 0.22, y - 0.2, 0], fill_color=CREME, fill_opacity=0.9, stroke_width=0)
                         for x, y in zip(xs, ys) if y > -0.45])
        lac = Rectangle(width=14.6, height=0.36, fill_color=EAU, fill_opacity=1, stroke_width=0).move_to([0, SOL + 0.18, 0])
        reflets = VGroup(*[Line([x, SOL + 0.2, 0], [x + 0.5, SOL + 0.2, 0], color=CREME, stroke_width=4).set_opacity(0.55) for x in (-6.6, -3.0, 0.2, 3.6, 5.9)])
        arbres = VGroup(arbre(1.6).move_to([-6.95, SOL + 0.8, 0]), arbre(1.7).move_to([5.6, SOL + 0.85, 0]), arbre(2.3).move_to([6.7, SOL + 1.15, 0]))
        self.add(monts, neige, lac, reflets, arbres)
        # ---- Le panneau d'autoroute « Lausanne », suspendu : l'affaire se passe à l'entrée de Lausanne
        pl = panneau("Lausanne", 1.0, 40, pied=False).move_to([2.45, 3.0, 0])
        tiges = VGroup(*[Rectangle(width=0.08, height=4.0 - pl.get_top()[1], fill_color=GRIS, fill_opacity=1, stroke_width=0).move_to([pl.get_center()[0] + s * 0.6, (4.0 + pl.get_top()[1]) / 2, 0]) for s in (-1, 1)])
        self.add(tiges, pl)
        # ---- L'autoroute
        r = route(14.6, 2.35).move_to([0, -2.5, 0]); self.add(r)
        # ---- Le signal d'interdiction et son point d'interrogation
        mat = Rectangle(width=0.11, height=2.0, fill_color=GRIS, fill_opacity=1, stroke_width=0).move_to([4.69, -1.1, 0])
        sig = interdit(2.52).move_to([4.69, 1.17, 0]); sig[0].set_stroke(WHITE, 9)
        pq = VGroup(Circle(0.72, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=9), T("?", 112, ENCRE)).move_to([6.15, 2.43, 0])
        self.add(mat, sig, pq)
        # ---- Les manifestants et leur banderole
        gens = _fige(groupe(5, 2.08, "content", 0, buff=0.22)); gens.move_to([-3.4, -2.89 + gens.height / 2, 0])
        toile = RoundedRectangle(corner_radius=0.07, width=5.4, height=0.8, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=5).move_to([-3.4, -0.08, 0])
        hampes = VGroup(*[Line([-3.4 + s * 2.4, 0.42, 0], [-3.4 + s * 2.4, -0.9, 0], color=BOIS, stroke_width=11) for s in (-1, 1)])
        slogan = T("Sauvons la planète", 37, ENCRE).move_to(toile)
        if slogan.width > toile.width - 0.4: print("TEXTE DEBORDE banderole")
        self.add(hampes, toile, slogan, gens)
        # ---- L'automobiliste hors de lui
        v = _fige(voiture_fachee()); v.scale(0.9); v.shift([5.3 - v.get_right()[0], -3.2 - v.get_bottom()[1], 0])
        bu = bulle_injures(1.0).move_to([1.78, 1.1, 0])
        ec = eclair(1.15).rotate(-0.25).move_to(v.toit.get_top() + np.array([-0.45, 0.62, 0])); ec.set_stroke(ENCRE, 6)          # l'éclair au-dessus de la tête
        ec2 = eclair(0.8).rotate(0.6).move_to(v.toit.get_corner(UL) + np.array([-0.5, 0.15, 0])); ec2.set_stroke(ENCRE, 5)
        queue = VGroup(ec2, *[Circle(rr, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=5).move_to([x, y, 0]) for rr, x, y in ((0.13, 2.1, 0.22), (0.08, 2.34, 0.0))])
        self.add(v, queue, bu, ec)
        for nom, m in (("voiture", v), ("bulle", bu), ("gens", gens), ("panneau", pl), ("toit", v.toit), ("eclair", ec), ("banderole", toile)):
            print(nom, [round(float(z), 2) for z in (m.get_left()[0], m.get_right()[0], m.get_bottom()[1], m.get_top()[1])])
