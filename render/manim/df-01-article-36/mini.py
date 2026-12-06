"""Fond de la miniature de l'article 36 : une autoroute barrée par une manifestation, le signal d'interdiction et son point d'interrogation.
Le titre est posé par miniature/m.html. Banderole sans slogan ni logo ; aucune position sur le fond du débat."""
from briques import *


class Mini(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        halo = Circle(4.6, fill_color=ROUGE_3, fill_opacity=0.5, stroke_width=0).move_to([4.2, -0.6, 0])
        r = route(15.4, 2.5).move_to([0, -2.55, 0])
        m = manif(5, 2.15, "content", 0); m.move_to([-2.9, r.get_center()[1] + 1.25, 0])
        v1 = voiture(1.9, CIEL).move_to([-6.1, voie(r, 0) + 0.2, 0])
        pied = Rectangle(width=0.16, height=2.3, fill_color=GRIS, fill_opacity=1, stroke_width=0).move_to([4.7, -0.95, 0])
        it = interdit(2.5).move_to([4.7, 1.0, 0])
        q = VGroup(Circle(0.72, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=6), T("?", 84, ENCRE)).move_to([6.15, 2.25, 0])
        self.add(halo, r, pied, it, q, m)
