"""Miniature verticale du reel « Comment sont répartis les départements ? » (1080 × 1920), demandée par l'autrice le 20 décembre 2026 :
« un design sans Marco mais avec tous les départements du Conseil fédéral » ; « tu peux aussi utiliser la partie du bas pour la miniature,
il n'y aura pas de texte ». Aucune personne, aucun nom, aucune date : la miniature ne vieillit pas. Les sept pictogrammes sont ceux de la
vidéo et du reel (commun5._ic) ; le drapeau suisse et « Conseil fédéral » sont le repère du reel ; toute la hauteur est utilisée, puisqu'une
miniature n'a pas de sous-titres.
Zone sûre (capture de l'autrice du 20 décembre 2026) : l'étagère des Shorts de YouTube ne montre que le centre de l'image, environ 1080 × 1607,
et pose une pastille « Nouveau » en haut à gauche ; une grille en 3:4 ne montre que 1080 × 1440. Tout ce qui compte tient donc dans la bande
centrale de 1080 × 1440 (y entre -7,2 et 7,2), et rien d'important n'est en haut à gauche de cette bande. Seule la marque reste au-dessus.
Rendu : manim render -s -r 1080,1920 miniature_departements.py Miniature"""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); DEPOT = os.path.dirname(os.path.dirname(os.path.dirname(ICI)))
sys.path.insert(0, os.path.join(DEPOT, "render", "manim", "dc-05-fonctionnement-conseil-federal"))
sys.path.append(os.path.join(DEPOT, "render", "manim", "style_rouge"))       # kit.py, dont dépendent les briques
os.environ.setdefault("D296_TIMINGS", os.path.join(DEPOT, "voice", "droit-constitutionnel", "05-fonctionnement-conseil-federal", "timings.json"))
# Une image fixe n'a pas besoin des instants de la narration : on donne aux briques un module « temps » vide, pour que la miniature se rende
# aussi sans l'enregistrement (les fichiers son ne sont pas dans le dépôt).
import types
_t = types.ModuleType("temps")
for _n in ("S", "E", "P", "W", "B", "M"): setattr(_t, _n, lambda *a, **k: 0.0)
_t.FIN, _t.DERNIERE, _t.NB = 0.0, 0, 0
_t.__getattr__ = lambda nom: (lambda *a, **k: 0.0)
sys.modules["temps"] = _t
from briques import *
from commun5 import _ic

config.frame_height = 19.2; config.frame_width = 10.8


def drapeau_ch(c=0.62):
    return VGroup(Square(c, fill_color="#DA291C", fill_opacity=1, stroke_color=CREME, stroke_width=7),
                  Rectangle(width=c * 0.625, height=c * 0.1875, fill_color=WHITE, fill_opacity=1, stroke_width=0),
                  Rectangle(width=c * 0.1875, height=c * 0.625, fill_color=WHITE, fill_opacity=1, stroke_width=0))


def tuile_dep(k, c):
    f = RoundedRectangle(corner_radius=0.16 * c, width=c, height=c, fill_color=CREME, fill_opacity=1, stroke_width=0)
    o = f.copy().set_fill("#5A0A08", 0.55).shift([0.0, -0.12, 0])        # une ombre portée, pour détacher la tuile du fond
    return VGroup(o, f, _ic(k, c * 0.52).move_to(f))


def _fige(m):
    for s in m.get_family(): s.clear_updaters()
    return m


class Miniature(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        self.add(Circle(4.6, fill_color=ROUGE_2, fill_opacity=0.30, stroke_width=0).move_to([-4.0, 6.2, 0]),
                 Circle(4.2, fill_color=ROUGE_2, fill_opacity=0.30, stroke_width=0).move_to([4.2, -5.6, 0]))
        # La marque, en haut, comme dans le reel
        marque = VGroup(symbole(0.3), T("L’étude du droit", 46, WHITE)).arrange(RIGHT, buff=0.3).move_to([0, 8.8, 0])
        # Le repère : drapeau suisse et « Conseil fédéral »
        rep = VGroup(drapeau_ch(0.95), T("Conseil fédéral", 72, WHITE)).arrange(RIGHT, buff=0.35).move_to([0, 6.05, 0])
        # Le titre : « 7 départements »
        n7 = T("7", 250, AMBRE); dd = T("départements", 70, WHITE)
        titre = VGroup(n7, dd).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).move_to([0, 3.95, 0]); dd.shift([0, 0.45, 0])
        # Les sept départements, en nid d'abeilles : 2, 3, 2
        C = 2.45; places = [(-1.33, 1.1), (1.33, 1.1), (-2.66, -1.55), (0.0, -1.55), (2.66, -1.55), (-1.33, -4.2), (1.33, -4.2)]
        tuiles = VGroup(*[tuile_dep(k, C).move_to([x, y, 0]) for k, (x, y) in enumerate(places)])
        q = question(["Comment sont-ils répartis ?"], 46).move_to([0, -6.45, 0])
        # Hors de la zone sûre, donc visible seulement quand l'image est montrée entière : la signature, en bas
        sig = VGroup(T("Le droit suisse démocratisé,", 38, CREME, False), T("notion par notion", 38, CREME, False)).arrange(DOWN, buff=0.16).move_to([0, -8.45, 0])
        self.add(_fige(VGroup(marque, rep, titre, tuiles, q, sig)))
        for m in (rep, titre, tuiles, q):
            if m.get_top()[1] > 7.1 or m.get_bottom()[1] < -7.1: print("HORS ZONE SURE", round(m.get_top()[1], 2), round(m.get_bottom()[1], 2))
        for m in (marque, rep, titre, tuiles, q):
            if m.get_right()[0] > 5.15 or m.get_left()[0] < -5.15 or m.get_top()[1] > 9.4 or m.get_bottom()[1] < -9.4: print("HORS CADRE", m.get_left()[0], m.get_right()[0], m.get_top()[1], m.get_bottom()[1])
