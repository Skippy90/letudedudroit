"""La voiture ajoutée à la miniature de l'article 36 (demande de l'autrice du 20 décembre 2026 : « un bonhomme dans une voiture, fâché,
qui regarde »). Même voiture que dans la vidéo (briques.voiture : couleur, phare, roues), agrandie et tournée vers les manifestants, avec
une grande vitre pour que le conducteur se voie ; visage « decide » (sourcils froncés), le visage fâché de la série ; trois arcs de klaxon.
Aucune personne réelle. Rendu sur fond transparent, puis posé sur la miniature par ajouter_voiture.py.
Rendu : manim render -s -t -r 1920,1080 voiture_fachee.py Voiture"""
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

EP = 7          # épaisseur du trait, à l'échelle de la miniature


class Voiture(Scene):
    def construct(self):
        coul = CIEL
        cabine = RoundedRectangle(corner_radius=0.32, width=2.4, height=1.5, fill_color=coul, fill_opacity=1, stroke_color=ENCRE, stroke_width=EP).move_to([0.35, 1.05, 0])
        vitre = RoundedRectangle(corner_radius=0.2, width=1.95, height=1.05, fill_color=VITRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=EP * 0.6).move_to([0.35, 1.15, 0])
        # Le conducteur : un bonhomme de la série, dont on ne voit que la tête et les épaules derrière la vitre
        h = 2.2
        cond = _bh(h, "#F4978E"); visage(cond, h, "decide")
        for s in cond.get_family(): s.clear_updaters()
        cond.shift([0.2 - cond.get_center()[0], (vitre.get_top()[1] - 0.09) - cond.get_top()[1], 0])
        bas = Rectangle(width=2.4 - 0.1, height=0.3, fill_color=coul, fill_opacity=1, stroke_width=0).move_to([0.35, 0.47, 0])       # la portière cache le corps
        caisse = RoundedRectangle(corner_radius=0.3, width=3.9, height=1.15, fill_color=coul, fill_opacity=1, stroke_color=ENCRE, stroke_width=EP).move_to([0, -0.05, 0])
        ligne = Line([-0.72, 0.5, 0], [-0.72, -0.35, 0], color=ENCRE, stroke_width=EP * 0.5); poignee = Line([0.0, 0.18, 0], [0.3, 0.18, 0], color=ENCRE, stroke_width=EP * 0.7)
        roues = VGroup(*[VGroup(Circle(0.46, fill_color="#1B1B1F", fill_opacity=1, stroke_color=CREME, stroke_width=EP * 0.6), Circle(0.17, fill_color=GRIS, fill_opacity=1, stroke_width=0)).move_to([x, -0.52, 0]) for x in (-1.2, 1.25)]).shift([0, -0.08, 0])
        phare = Circle(0.15, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=EP * 0.4).move_to([-1.78, 0.12, 0])
        klaxon = VGroup(*[Arc(radius=r, start_angle=PI * 0.78, angle=PI * 0.44, color=AMBRE, stroke_width=EP * 1.3).move_arc_center_to([-1.75, 0.15, 0]) for r in (0.55, 0.85, 1.15)])
        self.add(cabine, vitre, cond, bas, caisse, ligne, poignee, roues, phare, klaxon)
