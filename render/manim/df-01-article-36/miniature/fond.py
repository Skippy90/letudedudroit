"""Le fond dessiné de la miniature de l'article 36 (fond.png de m.html). Version 5, 20 décembre 2026.
Demandes de l'autrice : « un bonhomme dans une voiture, fâché, qui regarde » ; « encore plus en mode pétage de câble, un éclair ou des trucs
genre BD vers la tête ; le panneau avec sauver la planète ; des arbres et un lac en fond, ou une impression de Lausanne » ; puis, sur la
version 3 : « c'est pas un peu trop chargé ? à quoi sert le "?" ? on voit pas que les manifestants manifestent et tiennent une banderole ;
on pourrait faire l'autoroute moins 2D ? ».
Ce que l'image montre : une autoroute en perspective, qui file vers le lac et les montagnes ; au premier plan, une rangée de manifestants
qui tiennent à deux mains une grande banderole (« Sauvons la planète », slogan générique voulu par l'autrice ; la manifestation de l'arrêt
visait l'élargissement des autoroutes), certains le poing levé ; derrière eux, une voiture arrêtée, vue de face, et son conducteur hors de
lui (visage rouge, bulle d'injures de bande dessinée, éclair) ; un panneau d'autoroute « Lausanne ». Retirés : le signal d'interdiction, le
point d'interrogation (le titre pose déjà la question), la vapeur, le klaxon. Personnages fictifs, aucun logo ; la chaîne ne prend pas parti.
Version 5 (« on reprend, miniature faite par Harvard Law + MBA […] je trouve la voiture trop proche des manifestants ») : la voiture est
arrêtée plus loin sur la chaussée, roues visibles, avec de l'asphalte libre entre elle et la rangée ; six manifestants plus grands au lieu
de sept ; chaussée à deux voies ; horizon plus haut. La lumière et le repère à croix suisse sont posés par m.html.
Le texte de la miniature est posé par m.html.
Rendu : manim render -s -r 1920,1080 fond.py Fond   puis photographier m.html (1920 × 1080)."""
import os, sys, types
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI)); sys.path.append(os.path.join(os.path.dirname(os.path.dirname(ICI)), "style_rouge"))
# Une image fixe n'a pas besoin des instants de la narration : module « temps » vide.
_t = types.ModuleType("temps")
_t.FIN, _t.DERNIERE, _t.NB = 0.0, 0, 0
_t.__getattr__ = lambda nom: (lambda *a, **k: 0.0)
sys.modules["temps"] = _t
from briques import *
from base import _bh

H = 0.6                                   # la ligne d'horizon
BAS = -4.0
G0, D0, G1, D1 = 2.85, 3.25, -9.5, 9.8    # la chaussée : bords gauche et droit à l'horizon, puis en bas de l'image
EAU, MONT, TERRE, FEUILLE, FEUILLE_2, COLERE = "#3E86C6", "#8C1711", "#7A1610", "#2E9E5B", "#1E8A4C", "#EF5B4C"


def _fige(m):
    for s in m.get_family(): s.clear_updaters()
    return m


def pt(u, t):
    """Un point de la chaussée : u de 0 (bord gauche) à 1 (bord droit), t de 0 (horizon) à 1 (bas de l'image)."""
    g = G0 + (G1 - G0) * t; d = D0 + (D1 - D0) * t
    return np.array([g + (d - g) * u, H + (BAS - H) * t, 0])


def arbre(h=2.0):
    tronc = Rectangle(width=0.08 * h, height=0.5 * h, fill_color=BOIS, fill_opacity=1, stroke_width=0).move_to([0, 0.25 * h, 0])
    c = VGroup(Circle(0.32 * h, fill_color=FEUILLE_2, fill_opacity=1, stroke_width=0).move_to([0.06 * h, 0.66 * h, 0]),
               Circle(0.3 * h, fill_color=FEUILLE, fill_opacity=1, stroke_width=0).move_to([-0.04 * h, 0.7 * h, 0]))
    return VGroup(tronc, c)


def au_sol(m, x, y):
    m.shift([x - m.get_center()[0], y - m.get_bottom()[1], 0]); return m


def autoroute():
    ch = Polygon(pt(0, 0), pt(1, 0), pt(1, 1), pt(0, 1), fill_color=ASPHALTE, fill_opacity=1, stroke_width=0)
    bords = VGroup(*[Polygon(pt(u, 0), pt(u + 0.012, 0), pt(u + 0.012, 1), pt(u, 1), fill_color=CREME, fill_opacity=1, stroke_width=0) for u in (0.035, 0.953)])
    tirets = VGroup(*[Polygon(pt(u - 0.006, a), pt(u + 0.006, a), pt(u + 0.006, b), pt(u - 0.006, b), fill_color=CREME, fill_opacity=1, stroke_width=0)
                      for u in (0.5,) for a, b in ((0.05, 0.08), (0.12, 0.17), (0.23, 0.31), (0.4, 0.52), (0.64, 0.82), (0.97, 1.0))])
    # Les glissières : une lisse qui suit chaque bord, de plus en plus haute en approchant, et ses poteaux
    gl = VGroup()
    for u, sg in ((0.0, -1), (1.0, 1)):
        haut = lambda t: pt(u, t) + np.array([sg * 0.12 * t, 0.55 * t, 0])
        gl.add(Polygon(haut(0.02), haut(1.0), haut(1.0) + [0, -0.16, 0], haut(0.02) + [0, -0.01, 0], fill_color=GRIS, fill_opacity=1, stroke_width=0))
        gl.add(*[Line(haut(t) + [0, -0.1 * t, 0], pt(u, t) + [sg * 0.12 * t, 0, 0], color=GRIS, stroke_width=2 + 7 * t) for t in (0.1, 0.16, 0.24, 0.34, 0.47, 0.64, 0.86)])
    return VGroup(ch, bords, tirets, gl)


def voiture_de_face(l=3.5):
    """La voiture de la vidéo (même bleu, mêmes phares), vue de face : on voit le conducteur à travers le pare-brise."""
    ep = 7
    capot = RoundedRectangle(corner_radius=0.3, width=l, height=1.25, fill_color=CIEL, fill_opacity=1, stroke_color=ENCRE, stroke_width=ep).move_to([0, -0.55, 0])
    cabine = RoundedRectangle(corner_radius=0.42, width=l - 0.6, height=1.85, fill_color=CIEL, fill_opacity=1, stroke_color=ENCRE, stroke_width=ep).move_to([0, 0.85, 0])
    vitre = RoundedRectangle(corner_radius=0.26, width=l - 1.0, height=1.3, fill_color=VITRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=ep * 0.6).move_to([0, 0.95, 0])
    h = 2.9
    cond = _fige(_bh(h, COLERE)); visage(cond, h, "decide"); _fige(cond)
    cond.shift(np.array([0.5, 1.05, 0]) - cond[1].get_center())                       # conduite à gauche : à droite pour qui regarde de face
    cond.submobjects[0] = Intersection(cond[0], vitre, fill_color=COLERE, fill_opacity=1, stroke_width=0)       # rien du corps ne dépasse sous le capot
    volant = Arc(radius=0.55, start_angle=PI * 0.12, angle=PI * 0.76, color=ENCRE, stroke_width=ep * 1.3).move_arc_center_to([0.5, -0.12, 0])
    poings = VGroup(*[Circle(0.15, fill_color=COLERE, fill_opacity=1, stroke_color=ENCRE, stroke_width=ep * 0.45).move_to([0.5 + s * 0.44, 0.27, 0]) for s in (-1, 1)])
    cadre = Difference(cabine, vitre, fill_color=CIEL, fill_opacity=1, stroke_width=0)       # la carrosserie repasse devant le corps du conducteur
    traits = VGroup(cabine.copy().set_fill(opacity=0), vitre.copy().set_fill(opacity=0))
    retros = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.36, height=0.26, fill_color=CIEL, fill_opacity=1, stroke_color=ENCRE, stroke_width=ep * 0.6).move_to([s * (l / 2 - 0.12), 0.42, 0]) for s in (-1, 1)])
    phares = VGroup(*[Circle(0.21, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=ep * 0.5).move_to([s * (l / 2 - 0.5), -0.38, 0]) for s in (-1, 1)])
    calandre = RoundedRectangle(corner_radius=0.1, width=1.3, height=0.3, fill_color=ENCRE, fill_opacity=1, stroke_width=0).move_to([0, -0.45, 0])
    roues = VGroup(*[RoundedRectangle(corner_radius=0.1, width=0.55, height=0.6, fill_color="#1B1B1F", fill_opacity=1, stroke_color=ENCRE, stroke_width=ep * 0.5).move_to([s * (l / 2 - 0.55), -1.22, 0]) for s in (-1, 1)])
    ombre = Ellipse(width=l + 0.5, height=0.42, fill_color="#000000", fill_opacity=0.28, stroke_width=0).move_to([0, -1.5, 0])
    g = VGroup(ombre, roues, retros, cabine, vitre, cond, volant, poings, cadre, traits, capot, calandre, phares); g.toit = cabine; g.tete = cond[1]; g.roues = roues; return g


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
        # ---- Le fond : les montagnes de l'autre rive, le lac, la terre
        xs = [-7.3, -6.2, -5.2, -4.1, -3.0, -1.9, -0.8, 0.3, 1.3, 2.4, 3.6, 4.7, 5.6, 6.5, 7.3]
        ys = [1.0, 1.25, 1.02, 1.3, 1.0, 1.28, 1.02, 1.35, 1.05, 1.6, 1.1, 1.75, 1.12, 1.62, 1.05]
        monts = Polygon([-7.3, H + 0.3, 0], *[[x, y, 0] for x, y in zip(xs, ys)], [7.3, H + 0.3, 0], fill_color=MONT, fill_opacity=1, stroke_width=0)
        neige = VGroup(*[Polygon([x, y, 0], [x - 0.2, y - 0.17, 0], [x - 0.05, y - 0.11, 0], [x + 0.07, y - 0.19, 0], [x + 0.2, y - 0.17, 0], fill_color=CREME, fill_opacity=0.9, stroke_width=0)
                         for x, y in zip(xs, ys) if y > 1.5])
        lac = Rectangle(width=14.6, height=0.32, fill_color=EAU, fill_opacity=1, stroke_width=0).move_to([0, H + 0.16, 0])
        reflets = VGroup(*[Line([x, H + 0.17, 0], [x + 0.5, H + 0.17, 0], color=CREME, stroke_width=4).set_opacity(0.55) for x in (-6.4, 0.9, 5.6)])
        terre = Rectangle(width=14.6, height=H - BAS, fill_color=TERRE, fill_opacity=1, stroke_width=0).move_to([0, (H + BAS) / 2, 0])
        self.add(monts, neige, lac, reflets, terre)
        # ---- L'autoroute en perspective, des arbres sur le talus, le panneau « Lausanne »
        self.add(autoroute())
        self.add(au_sol(arbre(1.3), -4.2, -1.1), au_sol(arbre(1.7), -6.4, -1.5), au_sol(arbre(1.0), 6.75, -0.25))       # sous la pastille de deux lignes
        pl = panneau("Lausanne", 1.0, 22, pied=False).move_to([6.05, 1.1, 0])
        pieds = VGroup(*[Rectangle(width=0.07, height=pl.get_bottom()[1] + 0.1, fill_color=GRIS, fill_opacity=1, stroke_width=0).move_to([6.05 + s * 0.5, (pl.get_bottom()[1] - 0.1) / 2, 0]) for s in (-1, 1)])
        self.add(pieds, pl)
        # ---- La voiture arrêtée, vue de face, et son conducteur hors de lui
        v = _fige(voiture_de_face()); v.scale(0.8); v.shift([3.4 - v.toit.get_center()[0], -0.85 - v.roues.get_bottom()[1], 0]); self.add(v)
        bu = bulle_injures(1.0).move_to([2.7, 2.74, 0])
        queue = VGroup(*[Circle(rr, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=5).move_to([x, y, 0]) for rr, x, y in ((0.13, 3.3, 1.97), (0.08, 3.47, 1.8))])
        ec = eclair(1.25).rotate(-0.3).move_to([4.72, 2.22, 0]); ec.set_stroke(ENCRE, 6)
        self.add(queue, bu, ec)
        # ---- Les manifestants : une rangée en travers de la chaussée, la banderole tenue à deux mains, des poings levés
        SOL, hb = -3.85, 2.4
        xs7 = [-5.6 + 2.0 * i for i in range(6)]
        ordre = [4, 1, 0, 2, 3, 5]                                     # jamais de bleu devant la voiture bleue, ni d'ambre devant un phare
        humeurs = ["content", "surpris", "content", "content", "surpris", "content"]
        leve = {1: 1, 3: -1, 5: 1}                                      # rang : côté du poing levé
        haut_b, bas_b = -2.68, -3.62
        gens = VGroup(); bras = VGroup(); mains = VGroup()
        for i, (x, k, hu) in enumerate(zip(xs7, ordre, humeurs)):
            p = _fige(cit(k, hb, hu)); au_sol(p, x, SOL); gens.add(p); coul = p[0].get_fill_color()
            for s in (-1, 1):
                if leve.get(i) == s:
                    a = np.array([x + s * 0.3, SOL + 0.6 * hb, 0]); b = np.array([x + s * 0.66, SOL + 1.06 * hb, 0])
                    bras.add(Line(a, b, color=ENCRE, stroke_width=24).set_cap_style(CapStyleType.ROUND), Line(a, b, color=coul, stroke_width=16).set_cap_style(CapStyleType.ROUND),
                             Circle(0.17, fill_color=coul, fill_opacity=1, stroke_color=ENCRE, stroke_width=4).move_to(b))
                else:
                    mains.add(Circle(0.13, fill_color=coul, fill_opacity=1, stroke_color=ENCRE, stroke_width=4).move_to([x + s * 0.4, haut_b, 0]))
        cx = (xs7[0] + xs7[-1]) / 2; lb = xs7[-1] - xs7[0] + 1.25
        toile = RoundedRectangle(corner_radius=0.08, width=lb, height=haut_b - bas_b, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=6).move_to([cx, (haut_b + bas_b) / 2, 0])
        plis = VGroup(*[Line([cx + s * lb * 0.36, haut_b - 0.08, 0], [cx + s * lb * 0.36, bas_b + 0.08, 0], color=ENCRE, stroke_width=3).set_opacity(0.18) for s in (-1, 1)])
        slogan = T("SAUVONS LA PLANÈTE", 60, ENCRE).move_to(toile)
        if slogan.width > lb - 1.2 or slogan.height > toile.height - 0.14: print("TEXTE DEBORDE banderole", round(slogan.width, 2), round(lb, 2))
        self.add(bras, gens, toile, plis, slogan, mains)
        for nom, m in (("voiture", v), ("bulle", bu), ("gens", gens), ("panneau", pl), ("toile", toile), ("slogan", slogan), ("eclair", ec)):
            print(nom, [round(float(z), 2) for z in (m.get_left()[0], m.get_right()[0], m.get_bottom()[1], m.get_top()[1])])
