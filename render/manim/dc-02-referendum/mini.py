"""Fond de la miniature du référendum : la loi adoptée, et le bulletin du peuple posé dessus ; le titre est posé par miniature/m.html."""
from briques import *


class Mini(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        halo = Circle(4.4, fill_color=ROUGE_3, fill_opacity=0.55, stroke_width=0).move_to([3.6, -0.2, 0])
        lo = loi_f("Loi", "adoptée", 1.75).rotate(0.07).move_to([2.9, 0.5, 0])
        ok = coche(True, 0.55).move_to(lo.get_corner(UR) + [-0.25, -0.3, 0])
        non = bulletin("NON", 2.3).rotate(-0.12).move_to([5.0, -1.9, 0]); oui = bulletin("OUI", 1.7).rotate(0.1).move_to([1.6, -2.6, 0])
        self.add(halo, lo, ok, oui, non)
