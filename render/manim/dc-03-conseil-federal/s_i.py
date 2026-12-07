from briques import *
from temps import E, M


def insigne(texte="Présidence", taille=18):
    """L'insigne de la présidence : une pastille ambre, sans couronne ni emblème."""
    t = T(texte, taille, ENCRE); return VGroup(RoundedRectangle(corner_radius=0.16, width=t.width + 0.4, height=t.height + 0.3, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), t)


class I(CF):
    L0, L1 = 83, 92

    def construct(self):
        self.debut(4)
        # 83.1 — mais alors, parmi les sept membres du gouvernement, qui devient président de la Confédération ?
        co = au_pied(conseil(1.6, "content"), 0, -2.2)
        q = question(["Qui devient président", "de la Confédération ?"], 40).move_to([0, 1.7, 0])
        self.at(S(83, 1) - 0.02, LaggedStart(*[entre(b) for b in co], lag_ratio=0.06), rt=0.5); self.son("plop")
        self.at(W(83, 1, "qui") - 0.4, FadeIn(q, scale=0.85), rt=0.35); self.son("ding")
        # 84.1 — la réponse se trouve à l'article 176 de la Constitution
        self.vider(S(84, 1) - 0.4, garder=(co,), rt=0.3)
        cs = constit(None, 0.7).move_to([-2.2, 1.9, 0]); a1 = article("Art. 176 Cst.", 30).move_to([1.2, 1.9, 0])
        self.at(S(84, 1) - 0.02, entre(cs), rt=0.3); self.son("plop")
        self.at(W(84, 1, "article") - 0.4, FadeIn(a1, shift=0.3 * LEFT), rt=0.3); self.son("ding")
        # 85.1 — chaque année, l'Assemblée fédérale élit l'un des sept membres à la présidence de la Confédération
        self.at(S(85, 1) - 0.4, FadeOut(cs), a1.animate.move_to([-5.2, 2.5, 0]).scale(0.85), rt=0.35)
        hm = hemicycle(0.55); hm.move_to([4.9, 1.6, 0]); lh = bandeau("L'Assemblée fédérale", 20).next_to(hm, UP, buff=0.12)
        ins = insigne("Présidence", 20).move_to(co[2].get_top() + 0.5 * UP)
        self.at(S(85, 1) - 0.02, FadeIn(hm, scale=0.9), FadeIn(lh), rt=0.3); self.son("plop")
        fe = fl(hm.get_left() + [-0.15, -0.2, 0], ins.get_right() + [0.5, 0.35, 0], AMBRE, 7)
        self.at(W(85, 1, "fédérale") + 0.1, GrowArrow(fe), rt=0.3); self.son("hop", 0.6)
        self.at(W(85, 1, "présidence") - 0.6, FadeIn(ins, shift=0.3 * DOWN), co[2].animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.4); self.son("ding")
        # 86.1 — le mandat dure un an
        an = VGroup(RoundedRectangle(corner_radius=0.1, width=1.7, height=1.5, fill_color=CREME, fill_opacity=1, stroke_width=0), T("1 an", 40, ROUGE)).move_to([0.2, 1.7, 0])
        self.at(S(86, 1) - 0.02, FadeIn(an, scale=0.7), rt=0.3); self.son("tic")
        # 86.2 — le président ne peut pas être réélu à cette fonction pour l'année suivante
        ns = bandeau("Pas de réélection l'année suivante", 22).move_to([0.2, 0.45, 0])
        self.at(W(86, 2, "pas") - 0.3, FadeIn(ns, shift=0.15 * UP), rt=0.3); self.son("thud", 0.5)
        # 87.1 — le Parlement élit également un vice-président du Conseil fédéral
        vp = insigne("Vice-présidence", 18)
        self.at(S(87, 1) - 0.3, FadeOut(VGroup(an, ns, fe)), ins.animate.move_to(co[2].get_top() + [-0.7, 0.5, 0]), rt=0.3)
        vp.move_to(co[3].get_top() + [0.9, 0.5, 0])
        self.at(W(87, 1, "vice") - 0.4, FadeIn(vp, shift=0.3 * DOWN), co[3].animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.4); self.son("ding")
        # 88.1 — en pratique, une rotation liée à l'ancienneté des membres du gouvernement
        ro = bandeau("En pratique : une rotation, selon l'ancienneté", 22).move_to([0.6, 1.9, 0])
        self.at(S(88, 1) + 0.1, FadeIn(ro, shift=0.15 * DOWN), FadeOut(VGroup(hm, lh)), rt=0.3)
        self.at(W(88, 1, "rotation") - 0.4, ins.animate.move_to(co[3].get_top() + [-0.7, 0.5, 0]), vp.animate.move_to(co[4].get_top() + [0.9, 0.5, 0]), rt=0.6); self.son("hop")
        self.at(W(88, 1, "ancienneté") - 0.4, ins.animate.move_to(co[4].get_top() + [-0.7, 0.5, 0]), vp.animate.move_to(co[5].get_top() + [0.9, 0.5, 0]), rt=0.6); self.son("hop")
        # 89.1 — le président n'est pas un chef de gouvernement doté d'une autorité hiérarchique sur les six autres
        self.vider(S(89, 1) - 0.4, rt=0.3)
        vg = vignette(-3.65, False, "Un chef au-dessus", "des six autres", 6.9, 4.4, -0.7, 24)
        ch = membre(2, 1.3, "decide").move_to([-3.65, -0.35, 0]); six = VGroup(*[membre(k, 0.8, "neutre") for k in (0, 1, 3, 4, 5, 6)]).arrange(RIGHT, buff=0.2, aligned_edge=DOWN).move_to([-3.65, -2.0, 0])
        self.at(S(89, 1) - 0.02, FadeIn(vg.f), entre(ch), FadeIn(six, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(W(89, 1, "pas") - 0.3, FadeIn(vg.t, shift=0.15 * DOWN), rt=0.3); self.son("thud", 0.5)
        # 90.1 — il préside les séances et représente, mais le gouvernement reste un collège de sept membres
        vd = vignette(3.65, True, "Un collège de sept membres", None, 6.9, 4.4, -0.7, 24)
        tb = Ellipse(width=3.4, height=1.2, fill_color=BOIS, fill_opacity=1, stroke_color=ENCRE, stroke_width=3).move_to([3.65, -1.5, 0])
        c7 = VGroup(*[membre(k, 0.85, "content").move_to([3.65 + 2.1 * np.cos(a), -1.2 + 0.95 * np.sin(a), 0]) for k, a in enumerate(np.linspace(0.12 * PI, 0.88 * PI, 7))])
        r1 = bandeau("préside les séances", 18).move_to([2.0, -2.6, 0]); r2 = bandeau("représente", 18).move_to([5.3, -2.6, 0])
        self.at(S(90, 1) - 0.02, FadeIn(vd.f), FadeIn(c7), FadeIn(tb), rt=0.35); self.son("plop")
        self.at(W(90, 1, "préside") - 0.3, FadeIn(r1, shift=0.1 * UP), rt=0.25)
        self.at(W(90, 1, "représentation") - 0.5, FadeIn(r2, shift=0.1 * UP), rt=0.25)
        self.at(W(90, 1, "collège") - 0.5, FadeIn(vd.t, shift=0.15 * DOWN), *[b.animate(rate_func=there_and_back).shift(0.08 * UP) for b in c7], rt=0.4); self.son("ding")
        # 91.1 — une distinction importante avec les régimes où le président concentre une grande partie du pouvoir exécutif
        di = puce("Une distinction importante", 26).move_to([0, 2.45, 0])
        self.at(S(91, 1) + 0.1, FadeIn(di, scale=0.85), rt=0.3); self.son("tic")
        self.at(W(91, 1, "concentre") - 0.4, ch.animate(rate_func=there_and_back).scale(1.15), rt=0.5)
        self.fin()
