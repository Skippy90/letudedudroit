from briques import *
class Pl(Scene):
    def construct(self):
        self.add(Rectangle(width=17, height=10, stroke_width=0).set_fill(ROUGE, 1))
        g = VGroup(pouce(2.2), bouton_abo(1.25), cloche(1.5), pouce(1.0)).arrange(RIGHT, buff=0.9); self.add(g)
