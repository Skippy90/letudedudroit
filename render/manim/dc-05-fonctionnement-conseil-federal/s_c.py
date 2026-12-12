from commun5 import *


class C(CF):
    L0, L1 = 11, 18

    def construct(self):
        self.debut(0); self.chap(1, "Les départements")
        # 11.1 — commençons par les départements ; 11.2 — l'administration fédérale est divisée en départements
        ad = VGroup(RoundedRectangle(corner_radius=0.2, width=11.6, height=1.0, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=3), T("L'administration fédérale", 28, ENCRE)).move_to([0, 2.1, 0])
        self.at(S(11, 1) - 0.02, FadeIn(ad, shift=0.2 * DOWN), rt=0.35); self.son("plop")
        xs = [-5.1 + 1.7 * k for k in range(7)]
        cols = VGroup(*[RoundedRectangle(corner_radius=0.12, width=1.5, height=2.0, fill_color=ROUGE_4, fill_opacity=1, stroke_color=CREME, stroke_width=2.5).move_to([x, 0.2, 0]) for x in xs])
        ics = VGroup(*[ic_dep(k, 0.62).move_to([xs[k], 0.2, 0]) for k in range(7)])
        self.at(W(11, 2, "divisée") - 0.3, LaggedStart(*[FadeIn(VGroup(cols[k], ics[k]), shift=0.25 * DOWN) for k in range(7)], lag_ratio=0.08), rt=0.8); self.son("hop")
        # 11.3 — chacun est dirigé par un membre du Conseil fédéral
        ms = VGroup(*[au_pied(membre(k, 1.0, "content"), xs[k], -2.55) for k in range(7)])
        self.at(S(11, 3) - 0.02, LaggedStart(*[entre(m) for m in ms], lag_ratio=0.07), rt=0.7); self.son("plop")
        self.sursaut(W(11, 3, "membre") - 0.1, *ms, h=0.1)
        # 12 — sept membres, donc sept départements : les sept noms, un à un
        self.vider(S(12, 1) - 0.4, rt=0.3)
        n7 = puce("7 membres, 7 départements", 32).move_to([0, 2.6, 0])
        self.at(S(12, 1) - 0.02, FadeIn(n7, scale=0.85), rt=0.3); self.son("plop")
        pos = [[-4.75, 1.35, 0], [0, 1.35, 0], [4.75, 1.35, 0], [-2.75, -0.1, 0], [3.5, -0.1, 0], [-3.6, -1.55, 0], [3.3, -1.55, 0]]
        lar = [4.3, 4.3, 4.3, 6.2, 4.3, 6.2, 7.0]
        ds = [dep(k, lar[k], 1.2, 22).move_to(pos[k]) for k in range(7)]
        for k in range(7):
            self.at(S(12, 2 + k) - 0.05, entre(ds[k]), rt=0.28); self.son("plop" if k < 6 else "ding", 0.7)
        self.sursaut(W(12, 8, "énergie") - 0.1, ds[6], h=0.08, rt=0.3)
        # 13.1 — chaque département regroupe des offices
        self.vider(S(13, 1) - 0.4, rt=0.3)
        to = puce("Des offices", 30).move_to([0, 2.6, 0])
        d1 = dep(1, 4.2, 1.2, 22).move_to([-3.9, 1.1, 0]); d6 = dep(6, 6.8, 1.25, 21).move_to([3.3, 1.1, 0])
        self.at(S(13, 1) - 0.02, FadeIn(to, scale=0.85), entre(d1), entre(d6), rt=0.35); self.son("plop")
        # 13.2 — l'Office fédéral de la santé publique est rattaché au Département de l'intérieur
        o1 = VGroup(office(0.65), T("Office fédéral", 18, CREME), T("de la santé publique", 18, CREME)).arrange(DOWN, buff=0.1).move_to([-3.9, -1.5, 0])
        f1 = fl(o1.get_top() + [0, 0.1, 0], d1.get_bottom() + [0, -0.12, 0], AMBRE, 7)
        self.at(W(13, 2, "office") - 0.3, FadeIn(o1, shift=0.2 * UP), rt=0.3); self.son("plop")
        self.at(W(13, 2, "rattaché") - 0.3, GrowArrow(f1), rt=0.3); self.son("hop", 0.6)
        # 13.3 — l'OFROU est rattaché au département chargé des transports (dernière prise complète de l'autrice ; l'étiquette donne le nom entier)
        o2 = VGroup(office(0.65), T("Office fédéral", 18, CREME), T("des routes (OFROU)", 18, CREME)).arrange(DOWN, buff=0.1).move_to([3.3, -1.5, 0])
        f2 = fl(o2.get_top() + [0, 0.1, 0], d6.get_bottom() + [0, -0.12, 0], AMBRE, 7)
        self.at(S(13, 3) - 0.02, FadeIn(o2, shift=0.2 * UP), rt=0.3); self.son("plop")
        self.at(W(13, 3, "rattaché") - 0.3, GrowArrow(f2), rt=0.3); self.son("hop", 0.6)
        # 14.1 — la personne placée à la tête d'un département est souvent appelée ministre
        self.vider(S(14, 1) - 0.4, rt=0.3)
        ch = au_pied(membre(3, 2.0, "content"), -3.2, -2.3); d4 = dep(4, 3.2, 1.1, 20).move_to([-3.2, 2.2, 0])
        self.at(S(14, 1) - 0.02, entre(ch), FadeIn(d4, shift=0.15 * DOWN), rt=0.35); self.son("plop")
        bm = bulle_mot("« Ministre »", CREME, 24).move_to([0.4, 0.9, 0])
        self.at(W(14, 1, "ministre") - 0.4, FadeIn(bm, scale=0.7), rt=0.3); self.son("tic")
        # 14.2 — la loi, elle, parle de chef de département
        lo = loi_f("Loi", "fédérale", 0.55).move_to([3.0, -1.2, 0]); cd = puce("Chef de département", 28).move_to([4.2, 0.9, 0])
        self.at(S(14, 2) - 0.02, FadeIn(lo, scale=0.8), rt=0.3); self.son("plop")
        self.at(W(14, 2, "chef") - 0.3, FadeIn(cd, shift=0.15 * DOWN), bm.animate.set_opacity(0.45), rt=0.3); self.son("ding")
        # 15.1 — le chef de département dirige son département sous sa propre responsabilité politique
        # L'étiquette « Sous sa responsabilité politique » est retirée : avec la bulle, c'était dit deux fois (autrice, 12 décembre 2026).
        self.at(S(15, 1) - 0.3, FadeOut(VGroup(bm, lo)), cd.animate.move_to([3.4, 2.3, 0]), rt=0.3)
        bj = bulle_mot("Je suis responsable", CREME, 22, cote=-1).move_to(ch.get_top() + [1.75, 0.45, 0])   # demande de l'autrice : la personne le dit elle-même
        self.at(W(15, 1, "responsabilité") - 0.4, FadeIn(bj, scale=0.7), ch.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35); self.son("plop")
        # 15.2 — il peut donner des instructions, procéder à des contrôles et intervenir lui-même dans une affaire
        i3 = [megaphone(0.6), loupe(0.6), dossier(0.6)]; n3 = ["Donner des instructions", "Contrôler", "Intervenir lui-même"]
        l3 = VGroup(*[VGroup(i3[k].set(height=0.6), tuile(n3[k], CREME, 4.2, 0.66, 21)).arrange(RIGHT, buff=0.3) for k in range(3)]).arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to([3.4, 0.2, 0])
        for k, m in enumerate(("instructions", "contrôles", "intervenir")):
            self.at(W(15, 2, m) - 0.35, FadeIn(l3[k], shift=0.2 * LEFT), rt=0.28); self.son("plop", 0.7)
        # 16.1 — à côté des sept départements, il y a la Chancellerie fédérale
        self.vider(S(16, 1) - 0.4, rt=0.3)
        s7 = VGroup(*[VGroup(Circle(0.42, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), ic_dep(k, 0.46)) for k in range(7)]).arrange(RIGHT, buff=0.2).move_to([-2.6, 1.3, 0])
        l7 = sous(s7, "Les sept départements", 20)
        cf_ = VGroup(RoundedRectangle(corner_radius=0.2, width=4.0, height=1.5, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=3), VGroup(T("La Chancellerie", 24, ENCRE), T("fédérale", 24, ENCRE)).arrange(DOWN, buff=0.08)).move_to([4.6, 1.3, 0])
        self.at(S(16, 1) - 0.02, FadeIn(s7, shift=0.15 * UP), FadeIn(l7), rt=0.35); self.son("plop")
        self.at(W(16, 1, "chancellerie") - 0.4, FadeIn(cf_, scale=0.85), rt=0.35); self.son("ding")
        # 16.2 — c'est l'état-major du Conseil fédéral
        em = bandeau("L'état-major du Conseil fédéral", 24).move_to([4.6, 0.05, 0])
        self.at(W(16, 2, "état") - 0.3, FadeIn(em, shift=0.15 * UP), rt=0.3); self.son("tic")
        # 16.3 — elle est dirigée par le chancelier ou la chancelière de la Confédération
        cc = au_pied(cit(4, 1.5, "content"), 4.6, -2.6); lcc = VGroup(T("Le chancelier", 20, CREME), T("ou la chancelière", 20, CREME)).arrange(DOWN, buff=0.06).next_to(cc, LEFT, buff=0.3)
        self.at(S(16, 3) + 0.1, entre(cc), rt=0.3); self.son("plop")
        self.at(W(16, 3, "chancelier") - 0.3, FadeIn(lcc, shift=0.15 * RIGHT), rt=0.3)
        # 17.1 — le chancelier prend part aux séances du gouvernement
        self.vider(S(17, 1) - 0.4, rt=0.3)
        tb = table7(-1.6, 0.3, 1.0, "content", 2.9, 1.15); ch8 = au_pied(cit(4, 1.25, "content"), 3.4, -1.05); l8 = sous(ch8, "Le chancelier", 20)
        self.at(S(17, 1) - 0.02, FadeIn(tb.t), FadeIn(tb.m, shift=0.15 * UP), rt=0.35); self.son("plop")
        self.at(W(17, 1, "part") - 0.3, entre(ch8, LEFT), FadeIn(l8), rt=0.3); self.son("hop")
        # 17.2 — mais il n'est pas un huitième conseiller fédéral
        h8 = VGroup(T("8e conseiller fédéral", 26, CREME)); h8.move_to([4.6, 2.3, 0]); bx = Line(h8.get_left() + [-0.1, 0, 0], h8.get_right() + [0.1, 0, 0], color=CREME, stroke_width=6)
        self.at(W(17, 2, "huitième") - 0.4, FadeIn(h8, shift=0.15 * DOWN), rt=0.3)
        self.at(W(17, 2, "huitième") + 0.25, Create(bx), rt=0.25); self.son("thud", 0.5)
        # 17.3 — sa voix est consultative : il donne son avis, il ne vote pas
        vc = puce("Voix consultative", 28).move_to([4.9, 1.2, 0])
        self.at(W(17, 3, "consultative") - 0.4, FadeOut(VGroup(h8, bx)), FadeIn(vc, scale=0.85), rt=0.3); self.son("ding")
        av = VGroup(coche(True, 0.22), T("Il donne son avis", 22, CREME)).arrange(RIGHT, buff=0.2).move_to([5.3, -2.15, 0])
        nv = VGroup(coche(False, 0.22), T("Il ne vote pas", 22, CREME)).arrange(RIGHT, buff=0.2).move_to([5.15, -2.72, 0])
        self.at(W(17, 3, "avis") - 0.4, FadeIn(av, shift=0.15 * UP), rt=0.25); self.son("tic")
        self.at(W(17, 3, "vote") - 0.4, FadeIn(nv, shift=0.15 * UP), rt=0.25); self.son("thud", 0.4)
        self.fin()
