from briques import *


class G1(Ini):
    L0, L1 = 64, 75

    def construct(self):
        self.debut(3)
        # 64.1 — revenons à notre exemple
        al = alliances(0.7).move_to([-6.2, 2.8, 0]); tm = puce("Le mariage pour tous", 34).move_to([-2.9, 2.8, 0])
        self.at(W(64, 1, "exemple") - 0.5, FadeIn(al, scale=0.7), FadeIn(tm, scale=0.85), rt=0.35); self.son("ding")
        # frise des étapes : 65 à 71
        xs = [-5.6, -2.8, 0.0, 2.8, 5.6]; y = -0.5
        axe = Line([xs[0], y, 0], [xs[-1], y, 0], color=CREME, stroke_width=6).set_opacity(0.5)
        def etape(x, date, ic, lib):
            p = Circle(0.15, fill_color=AMBRE, fill_opacity=1, stroke_width=0).move_to([x, y, 0])
            d = bandeau(date, 16).move_to([x, y - 0.5, 0]); ic.move_to([x, y + 1.3, 0]); l = T(lib, 18, CREME, False).move_to([x, y - 1.05, 0])
            return VGroup(p, d, ic, l)
        e1 = etape(xs[0], "Décembre 2020", code_civil(0.55), "Le Parlement adopte")
        e2 = etape(xs[1], "Référendum", liste_sig(0.6, 5, 5), "Les signatures")
        e3 = etape(xs[2], "Avril 2021", VGroup(RoundedRectangle(corner_radius=0.08, width=1.9, height=0.6, color=VERT_OK, stroke_width=5, fill_color=CREME, fill_opacity=1), T("ABOUTI", 22, VERT_OK)), "L'aboutissement")
        e4 = etape(xs[3], "26 septembre 2021", urne(1.0), "Le peuple vote")
        e5 = etape(xs[4], "1er juillet 2022", alliances(0.8), "Entrée en vigueur")
        # 65.1 — décembre 2020 : le Parlement modifie le Code civil
        cp = couples(0.8, 0.3).move_to([4.6, 2.65, 0])
        self.at(S(65, 1) - 0.02, Create(axe), FadeIn(e1, shift=0.2 * UP), rt=0.4); self.son("plop")
        self.at(W(65, 1, "couples") - 0.5, LaggedStart(*[entre(c) for c in cp], lag_ratio=0.2), rt=0.5); self.son("hop")
        # 66.1 — un référendum est lancé, les signatures sont récoltées
        self.at(W(66, 1, "référendum") - 0.4, FadeIn(e2, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.sursaut(W(66, 1, "signatures") - 0.1, e2[2])
        # 67.1 — avril 2021 : aboutissement constaté
        self.at(W(67, 1, "aboutissement") - 0.6, FadeIn(e3, shift=0.2 * UP), rt=0.35); self.son("thud", 0.5)
        sr = T("Décision d'aboutissement : Feuille fédérale 2021 963", 16, CREME, False).set_opacity(0.85).move_to([0, -2.55, 0])
        self.at(W(67, 1, "avril") - 0.3, FadeIn(sr), rt=0.25)
        # 68.1 — 26 septembre 2021 : les citoyens votent
        self.at(S(68, 1) - 0.02, FadeIn(e4, shift=0.2 * UP), FadeOut(sr), rt=0.35); self.son("plop")
        self.sursaut(W(68, 1, "prononcer") - 0.1, e4[2])
        # 69.1 — 64,1 % acceptent
        self.at(S(69, 1) - 0.4, *[m.animate.set_opacity(0.3) for m in (e1, e2, e3)], FadeOut(cp), rt=0.3)
        L = 6.0; bo = barre_h(L * 0.641, 0.6, VERT_OK).move_to([-4.2, -2.4, 0], aligned_edge=LEFT); bn = barre_h(L * 0.359, 0.6, ROUGE_4).next_to(bo, RIGHT, buff=0.06)
        po = puce("64,1 % de oui", 32).next_to(bn, RIGHT, buff=0.3)
        self.at(W(69, 1, "soixante") - 0.4, GrowFromEdge(bo, LEFT), rt=0.4); self.play(GrowFromEdge(bn, LEFT), FadeIn(po, scale=0.8), run_time=0.3); self.son("joie")
        # 70.1 — pas de double majorité : référendum facultatif sur une loi
        self.vider(S(70, 1) - 0.4, garder=(al, tm), rt=0.3)
        a = carte_icone(VGroup(groupe(4, 0.9), T("64,1 %", 34)).arrange(RIGHT, buff=0.35), "Majorité du peuple", 5.8, 2.5, 24).move_to([-3.4, 0.55, 0]); ca_ = coche(True, 0.34).move_to(a.get_corner(UR) + [-0.1, -0.1, 0]); a.add(ca_)
        b = carte_icone(carte_ch(2.6).set_opacity(0.55), "Majorité des cantons : pas exigée", 6.2, 2.5, 22).move_to([3.4, 0.55, 0])
        pq = bandeau("Référendum facultatif sur une modification de loi", 24).move_to([0, -1.55, 0])
        self.at(S(70, 1) - 0.02, FadeIn(a, scale=0.85), rt=0.3); self.son("ding", 0.4)
        self.at(W(70, 1, "nécessaire") - 0.4, FadeIn(b, scale=0.85), rt=0.3); self.son("tic")
        self.at(W(70, 1, "facultatif") - 0.5, FadeIn(pq, shift=0.15 * UP), rt=0.3); self.son("ding", 0.4)
        # 71.1 — le Conseil fédéral fixe l'entrée en vigueur au 1er juillet 2022
        self.vider(S(71, 1) - 0.4, garder=(al, tm), rt=0.3)
        cf = batiment("Conseil fédéral", 1.3, 22, ic_gouvernement(1.0)).move_to([-4.6, -0.3, 0]); c5 = date_fr("1er juillet", "2022").move_to([0.3, -0.2, 0])
        ev = VGroup(coche(True, 0.4), puce("En vigueur", 34)).arrange(RIGHT, buff=0.25).move_to([4.6, -0.2, 0])
        fa = fleche(cf.get_right() + [0.2, 0.2, 0], c5.get_left() + [-0.25, 0, 0])
        self.ap(W(71, 1, "Conseil") - 0.4, cf, rt=0.3, son="plop")
        self.at(W(71, 1, "entrée") - 0.4, GrowArrow(fa), entre(c5, DOWN), rt=0.35); self.son("tic")
        self.at(W(71, 1, "juillet") - 0.5, FadeIn(ev, scale=0.8), rt=0.3); self.son("ding")
        sr2 = T("Recueil officiel 2021 747", 16, CREME, False).set_opacity(0.85).move_to([0.3, -1.6, 0]); self.play(FadeIn(sr2), run_time=0.2)
        # 72.1 — une décision du Parlement soumise au contrôle du peuple avant son entrée en vigueur
        self.vider(S(72, 1) - 0.4, rt=0.3)
        pa = ic_parlement(1.3).move_to([-5.2, 0.4, 0]); lpa = sous(pa, "Décision du Parlement", 20)
        u = urne(1.4).move_to([0, 0.5, 0]); lu = sous(u, "Contrôle du peuple", 20)
        v = VGroup(coche(True, 0.4), bandeau("Entrée en vigueur", 22)).arrange(DOWN, buff=0.25).move_to([5.2, 0.3, 0])
        f1 = fleche(pa.get_right() + [0.25, 0, 0], u.get_left() + [-0.35, 0, 0]); f2 = fleche(u.get_right() + [0.35, 0, 0], v.get_left() + [-0.25, 0, 0])
        self.ap(W(72, 1, "décision") - 0.4, pa, lpa, rt=0.3, son="plop")
        self.at(W(72, 1, "contrôle") - 0.4, GrowArrow(f1), entre(u, LEFT), FadeIn(lu), rt=0.35); self.son("hop")
        self.at(W(72, 1, "avant") - 0.3, GrowArrow(f2), entre(v, LEFT), rt=0.35); self.son("ding")
        # 73.1 — demander un référendum ne veut pas dire que la loi sera rejetée
        self.vider(S(73, 1) - 0.4, rt=0.3)
        mc = puce("Souvent mal compris", 34).move_to([0, 2.7, 0])
        a2 = carte_icone(vers(pile_listes(2, 0.4), urne(0.7)), "Demander un référendum", 5.4, 2.3, 24).move_to([-3.7, 0.75, 0]); ne = T("≠", 64).move_to([-0.2, 0.75, 0]); b2 = carte_icone(VGroup(loi_f("Loi", "", 0.4), tampon("REFUSÉE", 22)).arrange(RIGHT, buff=0.25), "Rejeter la loi", 5.0, 2.3, 24).move_to([3.3, 0.75, 0])
        self.at(W(73, 1, "mal") - 0.5, FadeIn(mc, scale=0.85), rt=0.3); self.son("tic")
        self.at(W(73, 1, "demander") - 0.3, FadeIn(a2, shift=0.2 * UP), rt=0.3)
        self.at(W(73, 1, "signifie") - 0.3, FadeIn(ne, scale=0.6), rt=0.25); self.at(W(73, 1, "rejetteront") - 0.5, FadeIn(b2, shift=0.2 * UP), rt=0.3); self.son("plop")
        # 74.1 — le référendum donne une décision populaire
        u2 = urne(1.0).move_to([-3.6, -1.75, 0])
        self.at(W(74, 1, "décision") - 0.5, entre(u2), rt=0.3); self.son("hop")
        # 74.2 — le résultat dépend du vote
        bs = VGroup(bulletin("OUI", 0.9), T("ou", 28), bulletin("NON", 0.9)).arrange(RIGHT, buff=0.35).move_to([2.6, -1.75, 0])
        self.at(W(74, 2, "résultat") - 0.3, LaggedStart(*[entre(x) for x in bs], lag_ratio=0.3), rt=0.6); self.son("ding")
        self.fin()
