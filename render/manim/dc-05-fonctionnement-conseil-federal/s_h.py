from commun5 import *


class H(CF):
    L0, L1 = 49, 55

    def construct(self):
        self.debut(4); self.chap(5, "À retenir")
        # 49.1 — retenons maintenant cinq éléments essentiels
        tt = puce("Cinq choses à retenir", 36).move_to([0, 0.3, 0])
        self.at(S(49, 1) - 0.02, FadeIn(tt, scale=0.8), rt=0.35); self.son("plop")
        self.at(S(50, 1) - 0.4, tt.animate.scale(0.62).move_to([0, 3.2, 0]), rt=0.35)
        pos = [[-4.7, 1.3, 0], [0, 1.3, 0], [4.7, 1.3, 0], [-2.35, -1.45, 0], [2.35, -1.45, 0]]
        i7 = VGroup(*[VGroup(Circle(0.2, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=1.5), ic_dep(k, 0.22)) for k in range(7)]).arrange(RIGHT, buff=0.06)
        v3 = VGroup(vote(ORIGIN, "Oui", 16), vote(ORIGIN, "Oui", 16), vote(ORIGIN, "Oui", 16)).arrange(RIGHT, buff=0.1)
        ip = VGroup(RoundedRectangle(corner_radius=0.14, width=2.3, height=0.5, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), T("Présidence", 18, ENCRE))
        ics = [conseil(0.62, "content", 0.1), i7, VGroup(membre(0, 0.7, "content"), fl([0, 0, 0], [0.7, 0, 0], AMBRE, 6), ic_dep(4, 0.5)).arrange(RIGHT, buff=0.15), v3, VGroup(ip, membre(3, 0.7, "content")).arrange(RIGHT, buff=0.2)]
        txt = [["Sept membres : l'autorité", "directoriale et exécutive"], ["Un département", "par membre"], ["Le Conseil fédéral répartit ;", "chacun doit accepter"],
               ["En collège, à la majorité,", "trois voix au moins"], ["Le président dirige et représente,", "sans être chef du gouvernement"]]
        cs = [carte_icone(ics[k], "", 4.5, 2.6, 21, lignes=txt[k]).move_to(pos[k]) for k in range(5)]
        nums = [VGroup(Circle(0.27, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 24, ROUGE)).move_to(cs[k].get_corner(UL) + [0.42, -0.42, 0]) for k in range(5)]
        mots = ((50, 1, "autorité"), (51, 1, "département"), (52, 2, "accepter"), (53, 1, "trois"), (54, 2, "chef"))
        for k in range(5):
            self.at(S(50 + k, 1) - 0.02, entre(cs[k]), FadeIn(nums[k], scale=0.5), rt=0.3); self.son("plop" if k < 4 else "ding")
            self.sursaut(W(*mots[k]) - 0.2, cs[k], h=0.1)
        self.fin()
