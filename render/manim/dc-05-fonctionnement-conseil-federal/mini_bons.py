"""Les sept bonhommes de la série, en rang, sur fond transparent : découpés ensuite pour la miniature à photo."""
from briques import *


class Bons(Scene):
    def construct(self):
        for k in range(7):
            m = membre(k, 3.4, "content"); m.clear_updaters()
            for s in m.get_family(): s.clear_updaters()
            m.move_to([-6.0 + 2.0 * k, 0, 0]); self.add(m)
