from briques import *
from temps import E, M


class J(CF):
    L0, L1 = 92, 98

    def construct(self):
        self.debut(4); self.poser_parcours(3, (0, 1, 2), rt=0.2)
        # 92.1 — revenons au moment où une personne vient d'être élue au Conseil fédéral
        s1 = siege(1.5).move_to([-4.4, -0.7, 0]); el = membre(3, 2.0, "content").move_to(s1.get_center() + 0.28 * UP); le = puce("Élue", 30).move_to([-4.4, 1.6, 0])
        self.at(S(92, 1) - 0.02, FadeIn(s1, shift=0.2 * UP), entre(el), rt=0.35); self.son("plop")
        self.at(W(92, 1, "élu") - 0.4, FadeIn(le, scale=0.8), rt=0.3); self.son("joie", 0.6)
        # 93.1 — elle doit d'abord accepter son élection
        ba = bulle_mot("J'accepte mon élection", CREME, 24).move_to([-1.2, 1.5, 0]); m3 = self.rl.marque(3)
        self.at(W(93, 1, "accepter") - 0.4, FadeOut(le), FadeIn(ba, scale=0.7), FadeIn(m3, scale=3), rt=0.35); self.son("ding")
        # 93.2 — elle prête ensuite serment ou fait la promesse solennelle
        br = bras_tendu(el, 1)
        k1 = puce("Le serment", 30).move_to([2.6, 0.9, 0]); ou = T("ou", 26, CREME).move_to([2.6, 0.05, 0]); k2 = puce("La promesse solennelle", 30).move_to([2.6, -0.8, 0])
        self.at(S(93, 2) - 0.3, FadeOut(ba), *self.rl.aller(4), rt=0.3)
        self.at(W(93, 2, "serment") - 0.4, FadeIn(br), FadeIn(k1, scale=0.85), rt=0.3); self.son("ding")
        self.at(W(93, 2, "promesse") - 0.5, FadeIn(ou), FadeIn(k2, scale=0.85), rt=0.3); self.son("ding")
        # 93.3 — elle s'engage à observer la Constitution et les lois, et à remplir les devoirs de sa charge
        self.at(S(93, 3) - 0.35, FadeOut(VGroup(k1, ou, k2)), rt=0.3)
        cs = constit(None, 0.62).move_to([0.4, 0.6, 0]); lo = loi_f("Loi", "", 0.55).move_to([2.9, 0.6, 0]); dv = feuille("Sa charge", ["Ses devoirs"], 0.6).move_to([5.5, 0.6, 0])
        l1 = bandeau("Observer la Constitution et les lois", 22).move_to([1.65, -1.1, 0]); l2 = bandeau("Remplir ses devoirs", 22).move_to([5.3, -2.0, 0])
        self.at(W(93, 3, "constitution") - 0.5, entre(cs), rt=0.3); self.son("plop")
        self.at(W(93, 3, "lois") - 0.4, entre(lo), FadeIn(l1, shift=0.1 * UP), rt=0.3); self.son("plop")
        self.at(W(93, 3, "devoirs") - 0.5, entre(dv), FadeIn(l2, shift=0.1 * UP), rt=0.3); self.son("plop")
        # 94.1 — renouvellement intégral ordinaire : entrée en fonction le premier janvier suivant
        self.vid(S(94, 1) - 0.4)
        m4 = self.rl.marque(4)
        def cas(x, a, ic, b):
            f = RoundedRectangle(corner_radius=0.2, width=6.9, height=4.4, fill_color=ROUGE_3, fill_opacity=0.75, stroke_width=0).move_to([x, -0.6, 0])
            t = bandeau(a, 24).move_to([x, 1.15, 0]); ic.move_to([x, -0.35, 0]); s_ = puce(b, 24).move_to([x, -2.1, 0]); return VGroup(f, t, ic, s_)
        j1 = VGroup(RoundedRectangle(corner_radius=0.1, width=2.3, height=1.8, fill_color=CREME, fill_opacity=1, stroke_width=0), Rectangle(width=2.3, height=0.45, fill_color=ENCRE, fill_opacity=1, stroke_width=0).shift(0.675 * UP), T("JANVIER", 16).shift(0.675 * UP), T("1er", 50, ROUGE).shift(0.2 * DOWN))
        c1 = cas(-3.65, "Renouvellement intégral", j1, "Le 1er janvier suivant")
        c2 = cas(3.65, "Élection de remplacement", calendrier_jours(2, 1.15), "Au plus tard deux mois après")
        self.at(S(94, 1) - 0.02, FadeIn(c1[0]), FadeIn(c1[1]), FadeIn(m4, scale=3), *self.rl.aller(5), rt=0.35); self.son("plop")
        self.at(W(94, 1, "janvier") - 0.9, FadeIn(c1[2], scale=0.7), FadeIn(c1[3], shift=0.15 * UP), rt=0.35); self.son("ding")
        self.at(S(94, 2) - 0.02, FadeIn(c2[0]), FadeIn(c2[1]), rt=0.3); self.son("plop")
        self.at(W(94, 2, "deux") - 0.5, FadeIn(c2[2], scale=0.7), FadeIn(c2[3], shift=0.15 * UP), rt=0.35); self.son("ding")
        # 95.1 — chaque conseiller fédéral dirige un département de l'administration fédérale
        self.vid(S(95, 1) - 0.4)
        co = conseil(1.25, "content", 0.75); co.move_to([0, 0.6, 0])
        dp = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.1, width=1.45, height=0.9, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), T(f"Dép. {k + 1}", 18, ENCRE)).move_to([co[k].get_x(), -1.2, 0]) for k in range(7)])
        ld = bandeau("Sept départements de l'administration fédérale", 24).move_to([0, -2.45, 0])
        self.at(S(95, 1) - 0.02, LaggedStart(*[entre(b) for b in co], lag_ratio=0.06), rt=0.45); self.son("plop")
        self.at(W(95, 1, "département") - 0.6, LaggedStart(*[FadeIn(d, shift=0.2 * UP) for d in dp], lag_ratio=0.08), FadeIn(ld), rt=0.7); self.son("hop")
        # 96.1 — mais ce n'est pas le Parlement qui attribue directement les départements
        hm = hemicycle(0.5); hm.move_to([-5.6, 1.7, 0]); xh = barre_x(hm, 8)
        self.at(S(96, 1) - 0.3, co.animate.shift(0.25 * DOWN), dp.animate.shift(0.15 * DOWN), FadeIn(hm, scale=0.9), rt=0.35); self.son("plop")
        self.at(W(96, 1, "pas") - 0.3, Create(xh), rt=0.3); self.son("thud", 0.5)
        # 96.2 — le Conseil fédéral décide lui-même de leur répartition
        dc = puce("Le Conseil fédéral répartit lui-même", 28).move_to([1.2, 2.1, 0])
        self.at(S(96, 2) - 0.02, FadeIn(dc, scale=0.85), rt=0.3); self.son("ding")
        self.at(W(96, 2, "répartition") - 0.6, dp[1].animate(path_arc=0.8).move_to(dp[4].get_center()), dp[4].animate(path_arc=0.8).move_to(dp[1].get_center()), rt=0.8); self.son("hop")
        # 97.1 — une fois constitué, le gouvernement exerce ses compétences de manière collégiale
        self.vid(S(97, 1) - 0.4)
        tb = Ellipse(width=5.2, height=1.7, fill_color=BOIS, fill_opacity=1, stroke_color=ENCRE, stroke_width=3).move_to([0, -1.3, 0])
        c7 = VGroup(*[membre(k, 1.15, "content").move_to([3.2 * np.cos(a), -0.8 + 1.5 * np.sin(a), 0]) for k, a in enumerate(np.linspace(0.1 * PI, 0.9 * PI, 7))])
        lc = puce("De manière collégiale", 30).move_to([0, 2.2, 0]); lg = bandeau("Le gouvernement", 24).move_to([0, -2.6, 0])
        self.at(S(97, 1) - 0.02, FadeIn(c7), FadeIn(tb), FadeIn(lg), rt=0.35); self.son("plop")
        self.at(W(97, 1, "collégiale") - 0.5, FadeIn(lc, scale=0.85), rt=0.3); self.son("ding")
        # 97.2 — les décisions prises par le Conseil fédéral sont celles du gouvernement dans son ensemble
        dd = decision("Décision", True, "LE CONSEIL FÉDÉRAL", 1.1).move_to([0, -1.3, 0])
        self.at(W(97, 2, "décisions") - 0.3, FadeIn(dd, scale=0.7), rt=0.35); self.son("plop")
        self.at(W(97, 2, "ensemble") - 0.5, *[b.animate(rate_func=there_and_back).shift(0.1 * DOWN) for b in c7], dd.animate(rate_func=there_and_back).scale(1.08), rt=0.45); self.son("ding")
        self.fin()
