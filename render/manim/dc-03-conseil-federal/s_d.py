from briques import *
from temps import E, M


def duree4(x0=-4.6, x1=4.6, y=0.0):
    """Une législature : quatre années sur une ligne. g.cases[k]."""
    g = VGroup(); g.cases = []
    for k in range(4):
        a = x0 + (x1 - x0) * k / 4; b = x0 + (x1 - x0) * (k + 1) / 4
        c = VGroup(Rectangle(width=b - a - 0.08, height=0.6, fill_color=CREME, fill_opacity=1, stroke_width=0).move_to([(a + b) / 2, y, 0]), T(f"{k + 1}", 22, ROUGE).move_to([(a + b) / 2, y, 0]))
        g.cases.append(c); g.add(c)
    g.add(T("années", 18, CREME).move_to([x1 + 0.75, y, 0])); return g


class D(CF):
    L0, L1 = 30, 39

    def construct(self):
        self.debut(1); self.chap(2, "Le scrutin")
        # 30.1 — les membres du Conseil fédéral sont élus pour quatre ans
        co = au_pied(conseil(1.35, "content"), 0, -0.2); l4 = duree4(-4.6, 4.6, -1.5); t4 = puce("Un mandat de quatre ans", 30).move_to([0, 2.45, 0])
        self.at(S(30, 1) - 0.02, LaggedStart(*[entre(b) for b in co], lag_ratio=0.06), rt=0.45); self.son("plop")
        self.at(W(30, 1, "quatre") - 0.5, LaggedStart(*[FadeIn(c, shift=0.2 * RIGHT) for c in l4.cases], lag_ratio=0.2), FadeIn(l4[-1]), FadeIn(t4, scale=0.85), rt=0.7); self.son("ding")
        # 31.1 — renouvellement intégral après les élections au Conseil national, pendant la session d'hiver
        self.vider(S(31, 1) - 0.4, rt=0.3)
        e1 = carte_icone(VGroup(urne(1.0), points(20, 10, CREME, 0.06, 0.2)).arrange(RIGHT, buff=0.3), "", 4.2, 3.0, 22, lignes=["Élections fédérales", "au Conseil national"]).move_to([-4.6, -0.4, 0])
        e2 = carte_icone(palais_ch(1.5), "", 4.2, 3.0, 22, lignes=["Session d'hiver", "du Parlement"]).move_to([0, -0.4, 0])
        e3 = carte_icone(sieges(7, 0.42, 0.08), "", 4.2, 3.0, 22, lignes=["Renouvellement intégral", "du Conseil fédéral"]).move_to([4.6, -0.4, 0])
        f1 = fl([-2.45, -0.4, 0], [-2.15, -0.4, 0], AMBRE, 8); f2 = fl([2.15, -0.4, 0], [2.45, -0.4, 0], AMBRE, 8)
        self.at(S(31, 1) - 0.02, entre(e3), rt=0.3); self.son("plop")
        self.at(W(31, 1, "après") - 0.4, entre(e1), GrowArrow(f1), rt=0.3); self.son("plop")
        self.at(W(31, 1, "session") - 0.5, entre(e2), GrowArrow(f2), rt=0.3); self.son("ding")
        # 32.1 — les sept sièges sont alors soumis à l'élection, même si les sortants souhaitent continuer
        self.vider(S(32, 1) - 0.4, rt=0.3)
        sg = sieges(7, 0.95, 0.3).move_to([0, -1.2, 0]); co = conseil(1.25, "content", 0.3)
        for k in range(7): co[k].move_to(sg[k].get_center() + 0.18 * UP)
        us = VGroup(*[urne(0.42).move_to(s_.get_center() + 1.55 * UP) for s_ in sg]); t7 = puce("Les sept sièges remis en jeu", 30).move_to([0, 2.45, 0])
        self.at(S(32, 1) - 0.02, FadeIn(sg, shift=0.2 * UP), FadeIn(co), rt=0.35); self.son("plop")
        self.at(W(32, 1, "soumis") - 0.5, LaggedStart(*[FadeIn(u, shift=0.2 * DOWN) for u in us], lag_ratio=0.08), FadeIn(t7, scale=0.85), rt=0.6); self.son("hop")
        bc = bulle_mot("Je continue", CREME, 20).move_to(co[1].get_top() + [0.9, 0.45, 0]); bc.shift(0.9 * UP)
        self.at(W(32, 1, "sortants") - 0.3, us.animate.set_opacity(0.35), FadeIn(bc, scale=0.6), co[1].animate(rate_func=there_and_back).shift(0.1 * UP), rt=0.35); self.son("plop")
        # 33.1 — mais une élection peut également être organisée pendant une législature
        self.vider(S(33, 1) - 0.4, rt=0.3)
        l4 = duree4(-4.6, 4.6, 1.4); tl = bandeau("Une législature", 24).move_to([0, 2.4, 0])
        mk = VGroup(Triangle(fill_color=AMBRE, fill_opacity=1, stroke_width=0).scale(0.22).rotate(PI).move_to([0.9, 2.0, 0]))
        self.at(S(33, 1) - 0.02, FadeIn(l4, shift=0.2 * UP), FadeIn(tl), rt=0.35); self.son("plop")
        self.at(W(33, 1, "pendant") - 0.4, FadeIn(mk, shift=0.3 * DOWN), l4.cases[2].animate(rate_func=there_and_back).scale(1.1), rt=0.35); self.son("tic")
        # 34.1 — c'est notamment le cas lorsqu'un conseiller fédéral démissionne
        sg = sieges(7, 0.85, 0.28).move_to([0, -1.4, 0]); co = conseil(1.1, "content", 0.3)
        for k in range(7): co[k].move_to(sg[k].get_center() + 0.16 * UP)
        dm = feuille("Démission", ["Je quitte ma fonction"], 0.5).move_to([5.3, 0.3, 0])
        self.at(S(34, 1) - 0.02, FadeIn(sg, shift=0.2 * UP), FadeIn(co), rt=0.35); self.son("plop")
        self.at(W(34, 1, "démissionne") - 0.5, co[5].animate.shift(1.3 * UP + 1.0 * RIGHT).set_opacity(0), FadeIn(dm, scale=0.7), rt=0.6); self.son("souffle", 0.7)
        cad = RoundedRectangle(corner_radius=0.2, width=1.15, height=1.7, color=AMBRE, stroke_width=6).move_to(sg[5].get_center() + 0.05 * UP)
        self.play(Create(cad), run_time=0.3)
        # 35.1 — le Parlement élit une personne pour occuper le siège vacant, jusqu'à la fin du mandat en cours
        nv = membre(3, 1.1, "content").move_to([-6.2, -1.2, 0]); ur = urne(0.8).move_to([-5.0, 0.0, 0])
        self.at(S(35, 1) - 0.02, FadeIn(ur, scale=0.7), FadeIn(nv, shift=0.4 * RIGHT), FadeOut(dm), rt=0.35); self.son("plop")
        self.at(W(35, 1, "occuper") - 0.5, nv.animate(path_arc=-0.6).move_to(sg[5].get_center() + 0.16 * UP), FadeOut(ur), rt=0.8); self.son("hop")
        fin = VGroup(Line([0.9, 0.95, 0], [4.6, 0.95, 0], color=AMBRE, stroke_width=9), T("jusqu'à la fin du mandat en cours", 20, AMBRE).move_to([2.75, 0.55, 0]))
        self.at(W(35, 1, "jusqu") - 0.4, FadeOut(cad), Create(fin[0]), FadeIn(fin[1]), rt=0.4); self.son("ding")
        # 36.1 — deux situations : le renouvellement intégral, tous les quatre ans ; l'élection de remplacement, quand un siège se libère
        self.vider(S(36, 1) - 0.4, rt=0.3)
        td = bandeau("Deux situations", 24).move_to([0, 2.55, 0])
        def cas(x, a, b, ic):
            f = RoundedRectangle(corner_radius=0.2, width=6.9, height=4.2, fill_color=ROUGE_3, fill_opacity=0.75, stroke_width=0).move_to([x, -0.55, 0])
            t = puce(a, 26).move_to([x, 1.05, 0]); s_ = bandeau(b, 22).move_to([x, -2.15, 0]); ic.move_to([x, -0.5, 0]); return VGroup(f, t, ic, s_)
        c1 = cas(-3.65, "Le renouvellement intégral", "Tous les quatre ans", sieges(7, 0.62, 0.12))
        s6 = sieges(7, 0.62, 0.12); s6.set_opacity(0.35); s6[5].set_opacity(1)
        c2 = cas(3.65, "L'élection de remplacement", "Quand un siège se libère", s6)
        self.at(S(36, 1) + 0.1, FadeIn(td, shift=0.15 * DOWN), rt=0.3)
        self.at(W(36, 1, "renouvellement") - 0.5, FadeIn(c1[0]), FadeIn(c1[1], scale=0.85), FadeIn(c1[2]), rt=0.35); self.son("plop")
        self.at(W(36, 1, "quatre") - 0.6, FadeIn(c1[3], shift=0.15 * UP), rt=0.3)
        self.at(W(36, 1, "remplacement") - 0.9, FadeIn(c2[0]), FadeIn(c2[1], scale=0.85), FadeIn(c2[2]), rt=0.35); self.son("plop")
        self.at(W(36, 1, "siège") - 0.5, FadeIn(c2[3], shift=0.15 * UP), rt=0.3); self.son("ding")
        # 37.1 — une fois la date fixée, les parlementaires se réunissent dans la salle du Conseil national, à Berne
        self.vider(S(37, 1) - 0.4, rt=0.3)
        cal = VGroup(RoundedRectangle(corner_radius=0.1, width=1.9, height=1.8, fill_color=CREME, fill_opacity=1, stroke_width=0), Rectangle(width=1.9, height=0.45, fill_color=ENCRE, fill_opacity=1, stroke_width=0).shift(0.675 * UP), T("DATE FIXÉE", 15).shift(0.675 * UP), coche(True, 0.4).shift(0.2 * DOWN)).move_to([-5.3, 0.3, 0])
        hm = hemicycle(1.25); hm.move_to([1.0, -0.9, 0]); ls = puce("La salle du Conseil national, à Berne", 26).move_to([1.0, 2.3, 0])
        self.at(S(37, 1) - 0.02, FadeIn(cal, scale=0.8), rt=0.3); self.son("tic")
        self.at(W(37, 1, "parlementaires") - 0.4, LaggedStart(FadeIn(hm.cn, lag_ratio=0.003), FadeIn(hm.ce, lag_ratio=0.01), FadeIn(hm.trib), lag_ratio=0.3), rt=1.0); self.son("souffle", 0.8)
        self.at(W(37, 1, "salle") - 0.4, FadeIn(ls, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        # 38.1 — et c'est là que commence véritablement le scrutin
        ur = urne(1.4).move_to([5.6, -0.2, 0]); lu = sous(ur, "Le scrutin", 24)
        self.at(W(38, 1, "commence") - 0.4, FadeIn(ur, shift=0.4 * DOWN), FadeIn(lu), rt=0.35); self.son("thud", 0.6)
        self.fin()
