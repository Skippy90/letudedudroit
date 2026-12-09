"""Les sept sièges occupés de la miniature, seuls et sur fond transparent, pour les poser sur une photo."""
from briques import *


class Rang(Scene):
    def construct(self):
        sg = sieges(7, 1.0, 0.28).move_to([0, 0, 0]); co = conseil(1.32, "content", 0.3)
        for k in range(7): co[k].move_to(sg[k].get_center() + 0.19 * UP)
        self.add(sg, co)
