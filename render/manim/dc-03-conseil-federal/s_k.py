from briques import *
from temps import E, M


class K(CF):
    L0, L1 = 98, 104

    def construct(self):
        self.debut(4); self.chap(5, "À retenir")
        # 98.1 — pour résumer, retenez cinq éléments
        tt = puce("Cinq choses à retenir", 36).move_to([0, 0.3, 0])
        self.at(S(98, 1) - 0.02, FadeIn(tt, scale=0.8), rt=0.35); self.son("plop")
        self.at(S(99, 1) - 0.4, tt.animate.scale(0.62).move_to([0, 3.2, 0]), rt=0.35)
        pos = [[-4.7, 1.15, 0], [0, 1.15, 0], [4.7, 1.15, 0], [-2.35, -1.65, 0], [2.35, -1.65, 0]]
        d45 = VGroup(VGroup(T("4 ans", 30, AMBRE), T("le mandat", 16, CREME)).arrange(DOWN, buff=0.08), VGroup(T("1 an", 30, AMBRE), T("la présidence", 16, CREME)).arrange(DOWN, buff=0.08)).arrange(RIGHT, buff=0.5)
        ics = [VGroup(hemicycle(0.36), sieges(7, 0.24, 0.04)).arrange(RIGHT, buff=0.25), VGroup(cit(2, 0.9, "content"), petit_bulletin(1.5), coche(True, 0.2)).arrange(RIGHT, buff=0.15), VGroup(urne(0.8), cadenas(0.5)).arrange(RIGHT, buff=0.15),
               VGroup(*[siege(0.3, c_) for c_ in ("#5E9C84", "#5E9C84", "#B08A2E", "#B08A2E", "#8D74A8", "#8D74A8", "#5A8CAA")]).arrange(RIGHT, buff=0.05), d45]
        txt = [["Sept membres élus par", "246 parlementaires"], ["Éligible : qui a", "le droit de vote fédéral"], ["Vote secret, siège par siège,", "majorité absolue"],
               ["Formule magique :", "une pratique, pas une règle"], ["Élus pour quatre ans ;", "présidence : un an"]]
        cs = [carte_icone(ics[k], "", 4.5, 2.6, 23, lignes=txt[k]).move_to(pos[k]) for k in range(5)]
        nums = [VGroup(Circle(0.27, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 24, ROUGE)).move_to(cs[k].get_corner(UL) + [0.42, -0.42, 0]) for k in range(5)]
        mots = ((99, "deux"), (100, "éligible"), (101, "majorité"), (102, "pratique"), (103, "année"))
        for k in range(5):
            self.at(S(99 + k, 1) - 0.02, entre(cs[k]), FadeIn(nums[k], scale=0.5), rt=0.3); self.son("plop" if k < 4 else "ding")
            self.sursaut(W(mots[k][0], 1, mots[k][1]) - 0.2, cs[k], h=0.1)
        self.fin()
