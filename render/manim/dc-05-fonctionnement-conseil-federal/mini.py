"""Fond de la miniature de l'épisode 05 (le fonctionnement du Conseil fédéral) : le collège de sept, et une
conseillère fédérale qui a voté non (bulle de pensée « Non ») mais annonce le oui du collège (bulle de parole verte).
Le titre est posé par miniature/m.html. Couleurs neutres, aucune couleur de parti."""
from briques import *
from commun5 import vote


class Mini(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        halo = Circle(4.6, fill_color=ROUGE_3, fill_opacity=0.5, stroke_width=0).move_to([4.2, -0.6, 0])
        # le collège, en retrait
        co = conseil(1.2, "content", 0.3, 6); co.move_to([-1.2, -2.95, 0]); co.set_opacity(0.55)
        # la conseillère fédérale, au premier plan : elle pense non, elle dit oui
        cf = au_pied(membre(1, 3.7, "neutre"), 5.0, -3.85)
        tn = T("Non", 54, ROUGE); fn = RoundedRectangle(corner_radius=0.35, width=tn.width + 0.8, height=tn.height + 0.6, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=5)
        non = VGroup(fn, tn.move_to(fn)); non.move_to([2.35, -0.95, 0])
        b1 = Circle(0.17, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=4).move_to([3.45, -1.35, 0]); b2 = Circle(0.1, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=4).move_to([3.85, -1.45, 0])
        t = T("Oui", 62, ENCRE); f = RoundedRectangle(corner_radius=0.3, width=t.width + 0.9, height=t.height + 0.7, fill_color=VERT, fill_opacity=1, stroke_color=ENCRE, stroke_width=5)
        q = Polygon(f.get_bottom() + [0.1, 0.04, 0], f.get_bottom() + [0.6, 0.04, 0], f.get_bottom() + [0.55, -0.5, 0], fill_color=VERT, fill_opacity=1, stroke_color=ENCRE, stroke_width=5)
        oui = VGroup(q, f, t.move_to(f)); f.set_z_index(2); t.set_z_index(3); oui.move_to([4.6, 1.45, 0])
        self.add(halo, co, cf, non, b1, b2, oui)
