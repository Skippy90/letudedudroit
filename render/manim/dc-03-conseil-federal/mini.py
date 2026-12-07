"""Fond de la miniature du Conseil fédéral : sept sièges occupés, l'urne fermée à clé du scrutin secret.
Le grand « 7 » et le titre sont posés par miniature/m.html. Couleurs neutres, aucune couleur de parti."""
from briques import *


class Mini(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        halo = Circle(4.4, fill_color=ROUGE_3, fill_opacity=0.5, stroke_width=0).move_to([-4.6, 0.4, 0])
        sg = sieges(7, 1.0, 0.28).move_to([0.9, -2.3, 0]); co = conseil(1.32, "content", 0.3)
        for k in range(7): co[k].move_to(sg[k].get_center() + 0.19 * UP)
        self.add(halo, sg, co)
