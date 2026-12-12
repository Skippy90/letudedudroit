"""Fond de la miniature : la carte de la Suisse, une liste de signatures, l'urne ; le titre est posé par miniature/m.html."""
from briques import *


class Mini(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        halo = Circle(4.6, fill_color=ROUGE_3, fill_opacity=0.55, stroke_width=0).move_to([3.3, -0.4, 0])
        ch = carte_ch(7.0, ep=2.5).move_to([3.4, 1.1, 0])
        ls = liste_sig(1.15, 5, 5).rotate(-0.1).move_to([1.5, -2.2, 0]); ur = urne(1.7).move_to([5.3, -2.6, 0]); ur.clear_updaters()
        self.add(halo, ch, ls, ur)
