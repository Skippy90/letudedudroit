from briques import *
from temps import E, M


class Bb(A36):
    L0, L1 = 9, 13

    def construct(self):
        self.debut(0)
        # 9.1 — la Constitution fédérale protège la liberté d'opinion et d'information à l'article 16
        co = constit(None, 0.85).move_to([-5.3, 0.1, 0])
        d1 = carte_droit(bulle_parole(1.05), "Libertés d'opinion et d'information", "Art. 16 Cst.", 7.8, 2.3).move_to([2.2, 1.55, 0])
        d2 = carte_droit(groupe(3, 0.9, "content", 0), "Liberté de réunion", "Art. 22 Cst.", 7.8, 2.3).move_to([2.2, -1.3, 0])
        f1 = fleche(co.get_right() + [0.25, 0.5, 0], d1.get_left() + [-0.2, -0.3, 0]); f2 = fleche(co.get_right() + [0.25, -0.5, 0], d2.get_left() + [-0.2, 0.3, 0])
        self.at(S(9, 1) - 0.02, entre(co), rt=0.3); self.son("plop")
        self.at(W(9, 1, "liberté") - 0.45, GrowArrow(f1), entre(d1, LEFT), rt=0.4); self.son("ding")
        self.sursaut(W(9, 1, "seize") - 0.2, d1)
        # 9.2 — elle garantit aussi la liberté de réunion, à l'article 22
        self.at(W(9, 2, "réunion") - 0.6, GrowArrow(f2), entre(d2, LEFT), rt=0.4); self.son("ding")
        self.sursaut(W(9, 2, "vingt") - 0.2, d2)
        # 10.1 — ces libertés permettent de défendre publiquement une idée et de se réunir pour l'exprimer
        self.vider(S(10, 1) - 0.4, rt=0.3)
        orat = au_pied(cit(1, 2.3, "decide"), -4.6, -2.15); mg = megaphone(1.25).move_to(main_de(orat) + [0.7, 0.55, 0])
        idee = VGroup(RoundedRectangle(corner_radius=0.3, width=2.1, height=1.85, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=3), ampoule(0.95)).move_to([-1.6, 1.9, 0])
        for m in idee.get_family(): m.clear_updaters()
        idee[1].move_to(idee[0].get_center() + 0.08 * DOWN)
        self.at(S(10, 1) - 0.02, entre(orat), FadeIn(mg, scale=0.5), rt=0.3); self.son("hop")
        self.at(W(10, 1, "idée") - 0.5, FadeIn(idee, scale=0.5), orat.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35); self.son("ding")
        lo1 = sous(orat, "Défendre une idée", 22); self.play(FadeIn(lo1), run_time=0.25)
        pub = au_pied(groupe(5, 1.75, "content", 2), 3.4, -2.15); lp1 = sous(pub, "Se réunir pour l'exprimer", 22)
        self.at(W(10, 1, "réunir") - 0.45, LaggedStart(*[FadeIn(b, shift=0.8 * LEFT) for b in pub], lag_ratio=0.12), rt=0.6); self.son("hop", 0.6)
        self.at(W(10, 1, "exprimer") - 0.3, *[b.animate(rate_func=there_and_back).shift(0.15 * UP) for b in pub], FadeIn(lp1), rt=0.35)
        # 10.2 — elles peuvent même fonder un droit conditionnel d'utiliser le domaine public pour manifester
        self.vider(S(10, 2) - 0.4, rt=0.3)
        vg = vignette(-3.65, True, "Manifester sur le domaine public", "un droit, sous conditions", 6.9, 5.2, -0.1, 23)
        place = RoundedRectangle(corner_radius=0.08, width=5.6, height=0.45, fill_color=GRIS, fill_opacity=1, stroke_width=0).move_to([-3.65, -2.25, 0])
        pav = VGroup(*[Line([-6.3 + 0.7 * k, -2.47, 0], [-6.3 + 0.7 * k, -2.03, 0], color=ROUGE_3, stroke_width=2).set_opacity(0.4) for k in range(8)])
        m1 = au_pied(manif(4, 1.3, "content", 1), -3.65, -2.02)
        self.at(S(10, 2) - 0.02, FadeIn(vg.f), FadeIn(place), FadeIn(pav), rt=0.3)
        self.at(W(10, 2, "droit") - 0.4, entre(m1), rt=0.35); self.son("hop")
        self.at(W(10, 2, "domaine") - 0.4, FadeIn(vg.t, shift=0.15 * DOWN), rt=0.35); self.son("ding")
        # 10.3 — mais elles ne donnent pas un droit illimité à occuper n'importe quelle route
        vd = vignette(3.65, False, "Occuper n'importe quelle route", "pas un droit illimité", 6.9, 5.2, -0.1, 23)
        r = route(6.0, 1.15).move_to([3.65, -2.0, 0])
        m2 = au_pied(manif(3, 1.05, "decide", 2), 4.6, voie(r, 1) - 0.2); v2 = voiture(0.8, CIEL).move_to([1.9, voie(r, 0) + 0.17, 0])
        self.at(S(10, 3) - 0.02, FadeIn(vd.f), FadeIn(r), rt=0.3)
        self.at(W(10, 3, "pas") - 0.3, entre(m2), FadeIn(v2, shift=0.8 * RIGHT), rt=0.4); self.son("plop")
        self.at(W(10, 3, "illimité") - 0.4, FadeIn(vd.t, shift=0.15 * DOWN), v2.animate(rate_func=there_and_back).shift(0.08 * LEFT), rt=0.35); self.son("tic")
        # 11.1 — quand l'État limite l'exercice d'un droit fondamental : identifier le droit protégé et l'atteinte
        self.vider(S(11, 1) - 0.4, rt=0.3)
        et = batiment("L'État", 1.0, 24, icone=palais_ch(1.9)).move_to([-5.2, 1.2, 0])
        dr = carte_droit(groupe(3, 0.8, "content", 0), "Liberté de réunion", "Art. 22 Cst.", 6.0, 2.0).move_to([3.7, 1.3, 0])
        fa = fl(et.get_right() + [0.3, 0.1, 0], dr.get_left() + [-0.3, 0, 0], AMBRE, 9); it = interdit(0.55).move_to(fa.get_center() + 0.55 * UP)
        self.at(S(11, 1) - 0.02, entre(et), rt=0.3); self.son("plop")
        self.at(W(11, 1, "limite") - 0.4, GrowArrow(fa), FadeIn(it, scale=1.8), rt=0.35); self.son("thud", 0.5)
        self.at(W(11, 1, "droit") - 0.4, entre(dr, LEFT), rt=0.35)
        lp = loupe(1.0).move_to(dr.get_corner(DL) + [0.9, 0.5, 0]); e1 = puce("1. Le droit protégé", 26).next_to(dr, DOWN, buff=0.35)
        self.at(W(11, 1, "identifier") - 0.3, FadeIn(lp, scale=0.5), rt=0.3); self.son("tic")
        self.at(W(11, 1, "protégé") - 0.45, FadeIn(e1, shift=0.15 * UP), rt=0.3); self.son("plop")
        e2 = puce("2. L'atteinte", 26).next_to(fa, DOWN, buff=0.45)
        self.at(W(11, 1, "atteinte") - 0.45, lp.animate.move_to(fa.get_center() + [0.15, -0.1, 0]), FadeIn(e2, shift=0.15 * UP), rt=0.4); self.son("plop")
        # 11.2 — puis vérifier les conditions de l'article 36
        e3 = VGroup(constit(None, 0.42), puce("3. Les conditions de l'article 36", 26)).arrange(RIGHT, buff=0.35).move_to([0, -2.05, 0])
        for m in e3.get_family(): m.clear_updaters()
        self.at(W(11, 2, "vérifier") - 0.3, FadeIn(e3, shift=0.2 * UP), FadeOut(lp), rt=0.35); self.son("ding")
        self.sursaut(W(11, 2, "trente") - 0.1, e3)
        # 12.1 — quatre exigences : base légale, intérêt public ou droits d'autrui, proportionnalité, essence
        self.vider(S(12, 1) - 0.4, rt=0.3)
        tq = puce("Art. 36 Cst. : quatre exigences", 34).move_to([0, 2.85, 0])
        xs = [-5.3, -1.77, 1.77, 5.3]
        ics = [loi_f("Loi", "", 0.45), groupe(3, 0.8, "content", 0), balance(0.42), noyau_droit(0.42, False)]
        txt = [["Une base légale"], ["Un intérêt public", "ou les droits d'autrui"], ["La proportionnalité"], ["L'essence du droit"]]
        cs = [carte_icone(ics[k], "", 3.3, 3.4, 22, lignes=txt[k]).move_to([xs[k], -0.6, 0]) for k in range(4)]
        nums = [VGroup(Circle(0.3, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 26, ROUGE)).move_to(cs[k].get_top() + 0.5 * UP) for k in range(4)]
        self.at(S(12, 1) - 0.02, FadeIn(tq, scale=0.85), rt=0.35)
        for k, m in enumerate(("base", "intérêt", "proportionnalité", "essence")):
            self.at(W(12, 1, m) - 0.45, entre(cs[k]), FadeIn(nums[k], scale=0.5), rt=0.3); self.son("plop" if k < 3 else "ding")
        self.rl = rail(None)
        self.at(E(12, 1) - 0.05, FadeOut(tq), *[VGroup(cs[k], nums[k]).animate.scale(0.3).move_to(self.rl.cartes[k]).set_opacity(0) for k in range(4)], FadeIn(self.rl), rt=0.45); self.son("souffle", 0.8)
        self.fin()
