"""Fond de la miniature de l'ATF 123 I 296 : l'institutrice devant le tableau noir, ses élèves ; le titre est posé par miniature/m.html."""
from base import *


class Mini(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        halo = Circle(4.4, fill_color=ROUGE_3, fill_opacity=0.55, stroke_width=0).move_to([3.4, -0.6, 0])
        tb = tableau_noir(2.6, "").move_to([3.6, 0.9, 0])
        ins = institutrice(4.4, "content").move_to([1.2, -1.75, 0]); ins.clear_updaters()
        enf = enfants(4, 1.7, "content").move_to([5.0, -2.75, 0])
        for b in enf: b.clear_updaters()
        self.add(halo, tb, enf, ins)
