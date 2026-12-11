from commun5 import *


class Bb(CF):
    L0, L1 = 6, 11

    def construct(self):
        self.debut(0)
        # 6.1 — la Constitution définit le Conseil fédéral en une phrase, à l'article 174
        cs = constit(None, 0.95).move_to([-4.9, 0.1, 0]); a1 = article("Art. 174 Cst.", 30).move_to([-4.9, -2.3, 0])
        self.add(cs); self.play(cs.animate(rate_func=there_and_back).shift(0.12 * UP), run_time=0.4); self.son("plop")
        self.at(W(6, 1, "article") - 0.4, FadeIn(a1, shift=0.2 * UP), rt=0.3); self.son("ding")
        # 6.2 — il est l'autorité directoriale et exécutive suprême de la Confédération
        f = RoundedRectangle(corner_radius=0.2, width=8.2, height=3.4, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=3).move_to([2.3, 0.1, 0])
        l1 = T("« Le Conseil fédéral est l'autorité", 26, ENCRE); m1 = T("directoriale", 30, ROUGE); l2 = T("et", 26, ENCRE); m2 = T("exécutive", 30, ROUGE)
        l3 = T("suprême de la Confédération. »", 26, ENCRE)
        mil = VGroup(m1, l2, m2).arrange(RIGHT, buff=0.22); ci = VGroup(l1, mil, l3).arrange(DOWN, buff=0.3).move_to(f)
        self.at(S(6, 2) - 0.02, FadeIn(f, scale=0.95), FadeIn(l1), rt=0.35); self.son("plop")
        self.at(W(6, 2, "directoriale") - 0.3, FadeIn(m1, scale=0.8), rt=0.3); self.son("tic")
        self.at(W(6, 2, "exécutive") - 0.3, FadeIn(l2), FadeIn(m2, scale=0.8), rt=0.3); self.son("tic")
        self.at(W(6, 2, "suprême") - 0.2, FadeIn(l3), rt=0.3)
        # 7.1 — directoriale : il fixe le cap
        self.vider(S(7, 1) - 0.4, rt=0.3)
        t1 = puce("Directoriale", 34).move_to([-3.7, 2.3, 0]); t2 = puce("Exécutive", 34).move_to([3.7, 2.3, 0]).set_opacity(0.35)
        ci_ = cible(1.1).move_to([-3.7, 0.55, 0]); cap = bandeau("Il fixe le cap", 26).move_to([-3.7, -0.7, 0])
        self.at(S(7, 1) - 0.02, FadeIn(t1, scale=0.85), FadeIn(t2), rt=0.3); self.son("plop")
        self.at(W(7, 1, "cap") - 0.5, FadeIn(ci_, scale=0.6), FadeIn(cap, shift=0.15 * UP), rt=0.35); self.son("ding")
        # 7.2 — il détermine les buts de sa politique ; 7.3 — il planifie et il coordonne les activités de l'État
        p1 = tuile("Les buts de sa politique", CREME, 4.6, 0.62, 20).move_to([-3.7, -1.55, 0])
        p2 = tuile("Planifier", CREME, 2.15, 0.62, 20).move_to([-4.92, -2.35, 0]); p3 = tuile("Coordonner", CREME, 2.3, 0.62, 20).move_to([-2.55, -2.35, 0])
        self.at(W(7, 2, "buts") - 0.3, FadeIn(p1, shift=0.15 * UP), rt=0.3); self.son("tic")
        self.at(W(7, 3, "planifie") - 0.3, FadeIn(p2, shift=0.15 * UP), rt=0.25); self.son("tic")
        self.at(W(7, 3, "coordonne") - 0.3, FadeIn(p3, shift=0.15 * UP), rt=0.25); self.son("tic")
        # 8.1 — exécutive : il veille à la mise en œuvre de la législation
        lo = loi_f("Loi", "fédérale", 0.5).move_to([3.0, 0.55, 0]); co = coche(True, 0.3).move_to([4.4, 0.55, 0])
        ex = bandeau("Mise en œuvre des lois", 26).move_to([3.7, -0.7, 0])
        self.at(S(8, 1) - 0.02, t2.animate.set_opacity(1), t1.animate.set_opacity(0.55), rt=0.3); self.son("plop")
        self.at(S(8, 2) + 0.05, FadeIn(lo, scale=0.8), FadeIn(ex, shift=0.15 * UP), rt=0.3)
        self.at(W(8, 2, "législation") - 0.2, FadeIn(co, scale=0.5), rt=0.25); self.son("ding")
        # 8.2 — et il dirige l'administration fédérale
        of = office(0.6).move_to([2.0, -2.0, 0]); ad = tuile("Dirige l'administration fédérale", CREME, 4.3, 0.62, 19).move_to([4.85, -2.0, 0])
        self.at(S(8, 3) + 0.1, FadeIn(of, scale=0.8), rt=0.3); self.son("plop")
        self.at(W(8, 3, "administration") - 0.3, FadeIn(ad, shift=0.15 * LEFT), rt=0.3)
        # 9.1 — il a encore d'autres tâches
        self.vider(S(9, 1) - 0.4, rt=0.3)
        tt = puce("D'autres tâches", 34).move_to([0, 0.3, 0])
        self.at(S(9, 1) - 0.02, FadeIn(tt, scale=0.85), rt=0.3); self.son("plop")
        # 9.2 à 9.5 — projets de loi, budget, affaires étrangères, ordonnances
        self.at(S(9, 2) - 0.35, tt.animate.scale(0.7).move_to([0, 2.6, 0]), rt=0.3)
        ord_ = ordonnance(0.55); ord_[5].scale(0.84)   # le mot « Ordonnance » un peu réduit : il touchait presque le bord du cahier à cette taille
        ics = [loi_f("Projet", "de loi", 0.6), VGroup(piece(1.0), piece(1.0), piece(1.0)).arrange(RIGHT, buff=0.08), passeport(0.8), ord_]   # les modèles de la série pour la loi et l'ordonnance (demande de l'autrice, 11 décembre 2026)
        txt = [["Prépare", "les projets de loi"], ["Élabore", "le projet de budget"], ["Chargé des", "affaires étrangères"], ["Édicte", "des ordonnances"]]
        cs4 = [carte_icone(ics[k], "", 3.3, 3.0, 21, lignes=txt[k]).move_to([-5.25 + 3.5 * k, 0.1, 0]) for k in range(4)]
        mots = ((2, "projets"), (3, "budget"), (4, "étrangères"), (5, "ordonnances"))
        for k in range(4):
            self.at(S(9, 2 + k) - 0.02, entre(cs4[k]), rt=0.3); self.son("plop")
            self.sursaut(W(9, mots[k][0], mots[k][1]) - 0.1, cs4[k], h=0.1, rt=0.3)
        si = bandeau("Si la Constitution ou une loi l'y autorise", 22).move_to([2.2, -2.3, 0])
        self.at(W(9, 5, "quand") - 0.3, FadeIn(si, shift=0.15 * UP), rt=0.3); self.son("tic")
        # 10.1 — pour accomplir tout cela, la Constitution pose deux principes, à l'article 177
        self.vider(S(10, 1) - 0.4, rt=0.3)
        tp = puce("Deux principes", 36).move_to([0, 2.55, 0]); a2 = article("Art. 177 Cst.", 28).move_to([0, 1.55, 0])
        c10 = constit(None, 0.8).move_to([0, -0.9, 0])
        self.at(S(10, 1) - 0.02, entre(c10), rt=0.3); self.son("hop")
        self.at(W(10, 1, "deux") - 0.4, FadeIn(tp, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(10, 1, "article") - 0.4, FadeIn(a2, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        # 10.2 — le Conseil fédéral décide en collège
        tb = table7(0, 0, 0.6, "content", 1.55, 0.6)
        k1 = carte_icone(tb, "", 5.6, 3.3, 26, lignes=["Le collège décide"]).move_to([-3.4, -0.95, 0])
        self.at(S(10, 2) - 0.4, FadeOut(c10), rt=0.25)
        self.at(S(10, 2) - 0.02, entre(k1), rt=0.35); self.son("plop")
        # 10.3 — et ses affaires sont réparties entre ses membres, par département
        i7 = VGroup(*[VGroup(Circle(0.3, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), ic_dep(k, 0.34)) for k in range(7)]).arrange_in_grid(rows=2, buff=0.14)
        k2 = carte_icone(i7, "", 5.6, 3.3, 26, lignes=["Les affaires réparties", "par département"]).move_to([3.4, -0.95, 0])
        self.at(S(10, 3) - 0.02, entre(k2), rt=0.35); self.son("plop")
        self.sursaut(W(10, 3, "département") - 0.2, k2, h=0.1)
        self.fin()
