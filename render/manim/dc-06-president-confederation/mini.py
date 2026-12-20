"""Fond de la miniature de l'épisode 06 (le président de la Confédération) : le président de l'année au premier plan, son insigne,
un sablier (un an), ses six collègues en retrait. Le titre est posé par miniature/m.html. Couleurs neutres, aucune couleur de parti, aucune ressemblance."""
from commun6 import *


class Mini(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        halo = Circle(4.2, fill_color=ROUGE_3, fill_opacity=0.55, stroke_width=0).move_to([3.4, -1.6, 0])
        co = conseil(1.55, "content", 0.3, 7); autres = VGroup(*[co[k] for k in range(1, 7)]).arrange(RIGHT, buff=0.3, aligned_edge=DOWN); autres.move_to([-3.2, -2.75, 0]); autres.set_opacity(0.6)
        p = ceindre(membre(0, 3.7, "content"), 0.022); p.shift([2.6 - p.get_x(), -3.75 - p.get_bottom()[1], 0])
        ins = insigne("Présidence", 40); ins.move_to([2.6, p.get_top()[1] + 0.6, 0])
        cad = RoundedRectangle(corner_radius=0.2, width=1.9, height=2.5, fill_color=ROUGE_4, fill_opacity=1, stroke_color=CREME, stroke_width=6).move_to([5.75, -1.55, 0]); sb = sablier(2.0).move_to(cad)
        an = VGroup(RoundedRectangle(corner_radius=0.18, width=2.2, height=1.0, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=5), T("1 an", 54, ENCRE)).move_to([5.75, 0.42, 0])
        self.add(halo, autres, cad, sb, an, p, ins)
