from briques import *


class Bb(Ini):
    L0, L1 = 7, 14

    def construct(self):
        self.debut(0)
        # 7.1 — l'un des principaux instruments de la démocratie directe
        tt = puce("La démocratie directe", 40).move_to([0, 2.55, 0])
        i1 = tuile("L'initiative populaire", AMBRE, 5.2, 1.0, 30).move_to([-3.2, 0.9, 0]); i2 = tuile("Le référendum", CREME, 5.2, 1.0, 30).move_to([3.2, 0.9, 0])
        self.at(S(7, 1) - 0.05, FadeIn(tt, scale=0.85), rt=0.4)
        self.ap(W(7, 1, "initiative") - 0.35, i1, rt=0.3, son="plop")
        self.at(W(7, 1, "instruments") - 0.3, entre(i2), rt=0.3); self.play(i2.animate.set_opacity(0.45), i1.animate(rate_func=there_and_back).scale(1.08), run_time=0.4)
        # 7.2 — provoquer une décision populaire sur une modification de la Constitution
        g1 = groupe(3, 1.45).move_to([-5.0, -1.3, 0]); ur = urne(1.25).move_to([0, -1.3, 0]); co = constit(None, 0.62).move_to([5.0, -1.25, 0])
        l1 = sous(g1, "Les citoyens", 22); lu = sous(ur, "Une décision populaire", 22)
        self.ap(S(7, 2) - 0.05, g1, l1, rt=0.35)
        f1 = fleche(g1.get_right() + [0.25, 0, 0], ur.get_left() + [-0.3, 0, 0])
        self.at(W(7, 2, "décision") - 0.5, GrowArrow(f1), rt=0.25); self.play(entre(ur), FadeIn(lu), run_time=0.35); self.son("hop")
        f2 = fleche(ur.get_right() + [0.3, 0, 0], co.get_left() + [-0.25, 0, 0])
        self.at(W(7, 2, "modification") - 0.45, GrowArrow(f2), rt=0.25); self.play(entre(co, LEFT), run_time=0.35); self.son("ding")
        # 8.1 — un point important
        self.vider(S(8, 1) - 0.4, rt=0.3)
        pi = puce("Un point important", 44).move_to([0, 2.3, 0])
        self.at(S(8, 1) + 0.3, FadeIn(pi, scale=0.7), rt=0.35); self.son("thud", 0.5)
        # 8.2 — au niveau fédéral, pas de modification directe d'une loi
        ini = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.7).move_to([-5.0, -0.5, 0])
        lo = loi("Loi", "fédérale").scale(0.78).move_to([0.2, -0.45, 0]); co = constit(None, 0.78).move_to([5.1, -0.45, 0])
        self.ap(S(8, 2) - 0.05, ini, rt=0.3)
        fa = fleche(ini.get_right() + [0.2, 0, 0], lo.get_left() + [-0.25, 0, 0], CREME)
        self.at(W(8, 2, "modifier") - 0.5, GrowArrow(fa), entre(lo), rt=0.35); self.son("plop")
        cx = croix(lo); nn = bandeau("Pas une loi", 24).next_to(lo, DOWN, buff=0.18)
        self.at(W(8, 2, "loi") - 0.3, Create(cx), FadeIn(nn), lo.animate.set_opacity(0.5), fa.animate.set_opacity(0.4), rt=0.3); self.son("tic")
        # 8.3 — elle vise la Constitution fédérale
        fb = ArcBetweenPoints(ini.get_top() + [0.3, 0.15, 0], co.get_top() + [-0.2, 0.2, 0], angle=-0.9, color=AMBRE, stroke_width=7).add_tip(tip_length=0.3)
        oc = bandeau("La Constitution fédérale", 24).next_to(co, DOWN, buff=0.18)
        self.at(S(8, 3) - 0.1, FadeOut(pi), Create(fb), rt=0.4); self.play(entre(co, LEFT), FadeIn(oc), run_time=0.35); self.son("ding")
        ce = cercle(co); self.play(Create(ce), run_time=0.3)
        # 9.1 — la Constitution distingue deux possibilités
        self.vider(S(9, 1) - 0.4, rt=0.3)
        t9 = puce("Deux possibilités", 40).move_to([0, 2.6, 0])
        self.at(S(9, 1) + 0.2, FadeIn(t9, scale=0.85), rt=0.4)
        # 9.2 — art. 138 : révision totale ; 9.3 — art. 139 : révision partielle
        a = constit("Art. 138", 0.85).move_to([-3.6, 0.15, 0]); la = VGroup(puce("Révision totale", 30), bandeau("Toute la Constitution", 22)).arrange(DOWN, buff=0.15).next_to(a, DOWN, buff=0.22)
        b = constit("Art. 139", 0.85).move_to([3.6, 0.15, 0]); lb = VGroup(puce("Révision partielle", 30), bandeau("Modifier ou ajouter des dispositions", 22)).arrange(DOWN, buff=0.15).next_to(b, DOWN, buff=0.22)
        self.ap(S(9, 2) - 0.05, a, rt=0.35, son="plop"); self.at(W(9, 2, "totale") - 0.4, FadeIn(la[0], scale=0.85), rt=0.3); self.play(FadeIn(la[1]), run_time=0.25)
        self.ap(S(9, 3) - 0.05, b, rt=0.35, son="plop"); self.at(W(9, 3, "partielle") - 0.4, FadeIn(lb[0], scale=0.85), rt=0.3)
        self.at(W(9, 3, "modifier") - 0.3, FadeIn(lb[1], shift=0.1 * UP), rt=0.3)
        # 10.1 — la seconde nous intéresse
        cb = cercle(VGroup(b, lb), AMBRE, 0.2)
        self.at(W(10, 1, "seconde") - 0.3, Create(cb), VGroup(a, la).animate.set_opacity(0.3), rt=0.4); self.son("ding")
        # 10.2 — un groupe de citoyens, un nouveau principe de protection de l'environnement
        self.vider(S(10, 2) - 0.4, rt=0.3)
        gr = groupe(4, 1.6, "content").move_to([-4.3, -0.9, 0]); lg = sous(gr, "Un groupe de citoyens", 22)
        bu = bulle_pensee("Protéger l'environnement", 24, CREME).next_to(gr, UP, buff=0.3)
        co2 = constit(None, 0.85).move_to([4.6, -0.3, 0])
        self.ap(W(10, 2, "groupe") - 0.4, gr, lg, rt=0.35, son="hop")
        fc = fleche(gr.get_right() + [0.3, 0.2, 0], co2.get_left() + [-0.3, 0, 0])
        self.at(W(10, 2, "inscrire") - 0.4, GrowArrow(fc), entre(co2, LEFT), rt=0.4)
        self.at(W(10, 2, "nouveau") - 0.3, FadeIn(bu, scale=0.7), rt=0.35); self.son("plop")
        self.sursaut(W(10, 2, "environnement") - 0.1, *gr)
        # 11 — première forme : un texte entièrement rédigé
        self.vider(S(11, 1) - 0.4, rt=0.3)
        vA = cadre(-3.55, "Le projet rédigé"); vB = cadre(3.55, "Les termes généraux")
        fA = feuille("Initiative populaire", ["Art. …", "al. 1  ………………", "al. 2  ………………"], 0.72).move_to([-3.55, -0.55, 0])
        self.at(S(11, 1) - 0.05, FadeIn(vA, shift=0.2 * UP), rt=0.35); self.ap(W(11, 1, "texte") - 0.35, fA, rt=0.3, son="plop")
        pr = bandeau("Le texte exact des articles", 23).next_to(fA, DOWN, buff=0.2)
        self.at(W(11, 2, "précisément") - 0.3, FadeIn(pr), rt=0.3)
        self.at(W(11, 2, "dispositions") - 0.2, LaggedStart(*[m.animate(rate_func=there_and_back).shift(0.18 * RIGHT) for m in fA.corps], lag_ratio=0.25), rt=0.8)
        self.sursaut(W(11, 2, "introduire"), fA)
        # 12 — seconde forme : les termes généraux
        fB = feuille("Initiative populaire", ["Objectif :", "mieux protéger", "l'environnement"], 0.6).move_to([1.95, -0.7, 0])
        self.at(S(12, 1) - 0.05, FadeIn(vB, shift=0.2 * UP), rt=0.35); self.ap(W(12, 1, "termes") - 0.4, fB, rt=0.3, son="plop")
        self.sursaut(W(12, 2, "objectif"), fB)
        pa = ic_parlement(0.85).move_to([5.3, -0.05, 0]); lpa = bandeau("Les autorités", 20).next_to(pa, DOWN, buff=0.1)
        fd = fleche(fB.get_right() + [0.1, 0.15, 0], pa.get_left() + [-0.1, -0.1, 0])
        self.at(W(12, 2, "autorités") - 0.4, GrowArrow(fd), entre(pa), FadeIn(lpa), rt=0.35); self.son("hop")
        ar = feuille("Constitution", ["Art. …"], 0.5).move_to([5.3, -1.75, 0])
        self.at(W(12, 2, "traduire") - 0.4, entre(ar, DOWN), rt=0.35); self.son("plop")
        self.sursaut(W(12, 2, "dispositions"), ar)
        # 13 — deux formes, deux procédures ; la plupart : le projet rédigé
        dp = puce("Deux formes, deux procédures", 30).move_to([0, 2.75, 0])
        self.at(W(13, 1, "prévues") - 0.3, FadeIn(dp, scale=0.85), rt=0.35)
        self.at(W(13, 1, "procédures") - 0.4, vA.animate(rate_func=there_and_back).shift(0.12 * UP), vB.animate(rate_func=there_and_back).shift(0.12 * DOWN), rt=0.5)
        ca = cercle(vA, AMBRE, 0.08)
        self.at(W(13, 2, "plupart") - 0.2, Create(ca), rt=0.4); self.son("ding")
        self.at(W(13, 2, "texte") - 0.3, *[m.animate.set_opacity(0.3) for m in (vB, fB, pa, lpa, fd, ar)], rt=0.4)
        ne = puce("La forme que nous suivons", 28).move_to([-3.55, 2.5, 0])
        self.at(S(13, 3) - 0.05, FadeIn(ne, shift=0.15 * DOWN), FadeOut(dp), rt=0.35); self.son("plop")
        self.fin()
