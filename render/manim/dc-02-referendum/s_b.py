from briques import *


class Bb(Ini):
    L0, L1 = 9, 17

    def construct(self):
        self.debut(0)
        # 9.1 — démocratie représentative : les citoyens élisent des représentants qui adoptent les lois
        tt = puce("La démocratie représentative", 36).move_to([0, 2.7, 0])
        ci = groupe(5, 1.3, "content").move_to([-4.9, -0.3, 0]); lci = sous(ci, "Les citoyens", 22)
        pa = ic_parlement(1.4).move_to([0.2, -0.1, 0]); lpa = sous(pa, "Les représentants", 22)
        lo = loi_f("Loi", "", 0.66).move_to([5.2, -0.1, 0]); llo = sous(lo, "Les lois", 22)
        self.at(S(9, 1) - 0.02, FadeIn(tt, scale=0.85), rt=0.35)
        self.at(W(9, 1, "citoyens") - 0.4, LaggedStart(*[entre(b) for b in ci], lag_ratio=0.1), FadeIn(lci), rt=0.5)
        f1 = fleche(ci.get_right() + [0.2, 0, 0], pa.get_left() + [-0.25, 0, 0]); e1 = bandeau("élisent", 20).next_to(f1, UP, buff=0.12)
        self.at(W(9, 1, "élisent") - 0.35, GrowArrow(f1), FadeIn(e1), entre(pa, LEFT), FadeIn(lpa), rt=0.4); self.son("plop")
        self.play(glisser_bulletins(pa, list(ci), lag=0.1), run_time=0.8)
        f2 = fleche(pa.get_right() + [0.25, 0, 0], lo.get_left() + [-0.2, 0, 0]); e2 = bandeau("adoptent", 20).next_to(f2, UP, buff=0.12)
        self.at(W(9, 1, "adoptent") - 0.35, GrowArrow(f2), FadeIn(e2), entre(lo, LEFT), FadeIn(llo), rt=0.4); self.son("plop")
        # 10.1 — en Suisse : complétée par la démocratie directe
        t2 = puce("+ la démocratie directe", 36).move_to([0, 2.7, 0])
        self.at(S(10, 1) - 0.35, FadeOut(tt, shift=0.2 * UP), rt=0.25)
        self.at(W(10, 1, "instruments") - 0.5, FadeIn(t2, scale=0.85), rt=0.35); self.son("ding")
        # 10.2 — le peuple intervient dans des décisions législatives et constitutionnelles
        f3 = CurvedArrow(ci.get_top() + [0.3, 0.25, 0], lo.get_top() + [-0.2, 0.25, 0], angle=-0.6, color=AMBRE, stroke_width=7)
        e3 = puce("Le peuple intervient", 24).move_to([0.2, 1.75, 0])
        self.at(W(10, 2, "intervenir") - 0.5, Create(f3), FadeIn(e3, scale=0.8), VGroup(f1, e1, f2, e2).animate.set_opacity(0.35), rt=0.5); self.son("hop")
        co = constit(None, 0.42).move_to([2.8, -1.85, 0])
        self.at(W(10, 2, "constitutionnelles") - 0.4, entre(co), rt=0.3); self.saut(*ci)
        # 11.1 — le référendum est l'un de ces instruments
        self.vider(S(11, 1) - 0.4, rt=0.3)
        nm = puce("Le référendum", 50).move_to([0, 2.5, 0])
        self.at(W(11, 1, "référendum") - 0.3, FadeIn(nm, scale=0.75), rt=0.35); self.son("thud", 0.5)
        # 11.2 — soumettre une décision des autorités à un vote populaire
        au = batiment("Les autorités", 1.2, 22).move_to([-5.0, -0.3, 0]); de = page("Décision", ["des autorités"], taille=22).scale(0.72).move_to([-0.6, -0.1, 0])
        ur = urne(1.35).move_to([4.6, -0.1, 0]); lu = sous(ur, "Un vote populaire", 22)
        self.ap(W(11, 2, "décision") - 0.5, au, de, rt=0.35, son="plop")
        fa = fleche(de.get_right() + [0.25, 0, 0], ur.get_left() + [-0.35, 0, 0])
        self.at(W(11, 2, "vote") - 0.45, GrowArrow(fa), entre(ur, LEFT), FadeIn(lu), rt=0.4); self.son("hop")
        d2_ = de.copy(); self.add(d2_); self.play(d2_.animate(path_arc=-0.5).scale(0.3).move_to(ur.get_top()), run_time=0.6); self.play(FadeOut(d2_, shift=0.2 * DOWN), run_time=0.2)
        # 12.1 — tous les référendums ne fonctionnent pas de la même manière
        self.vider(S(12, 1) - 0.4, rt=0.3)
        at_ = puce("Attention : deux formes", 40).move_to([0, 2.7, 0])
        vA = cadre(-3.65, "Obligatoire", 6.7, 4.3, -0.45, 28); vB = cadre(3.65, "Facultatif", 6.7, 4.3, -0.45, 28)
        self.at(W(12, 1, "attention") - 0.2, FadeIn(at_, scale=0.8), rt=0.3); self.son("tic")
        self.at(W(12, 1, "même") - 0.5, FadeIn(vA.f, shift=0.2 * UP), FadeIn(vB.f, shift=0.2 * UP), rt=0.4)
        # 13.1 — certains sont obligatoires
        self.at(S(13, 1) - 0.02, FadeIn(vA.t, scale=0.8), vB.f.animate.set_opacity(0.3), rt=0.3); self.son("plop")
        # 13.2 — la Constitution impose la votation, sans signatures
        co2 = constit(None, 0.6).move_to([-5.5, -0.75, 0]); u2 = urne(1.1).move_to([-1.9, -0.2, 0])
        fb = fleche(co2.get_right() + [0.2, 0.5, 0], u2.get_left() + [-0.3, 0, 0]); im = bandeau("impose la votation", 20).move_to([-3.6, -2.3, 0])
        self.at(W(13, 2, "Constitution") - 0.35, entre(co2), rt=0.3)
        self.at(W(13, 2, "impose") - 0.35, GrowArrow(fb), entre(u2, LEFT), FadeIn(im), rt=0.35); self.son("hop")
        ls = liste_sig(0.42, 5, 5).move_to([-3.7, -1.5, 0]); bx = barre_x(ls, 7)
        self.at(W(13, 2, "sans") - 0.35, FadeOut(im), entre(ls), rt=0.25); self.at(W(13, 2, "signatures") - 0.4, Create(bx), ls.animate.set_opacity(0.5), rt=0.3); self.son("tic")
        # 14.1 — d'autres sont facultatifs
        self.at(S(14, 1) - 0.3, vB.f.animate.set_opacity(0.75), *[m.animate.set_opacity(0.35) for m in (co2, u2, fb, ls, bx)], vA.f.animate.set_opacity(0.3), rt=0.3)
        self.at(S(14, 1) - 0.02, FadeIn(vB.t, scale=0.8), rt=0.3); self.son("plop")
        # 14.2 — un vote seulement si les conditions sont remplies
        cs = VGroup(ligne_coche(True, "Demande dans le délai", None, 23), ligne_coche(True, "Assez de signatures", None, 23)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([2.6, -0.3, 0])
        u3 = urne(0.9).move_to([6.1, -0.2, 0])
        self.at(W(14, 2, "vote") - 0.4, entre(u3), u3.animate.set_opacity(0.4), rt=0.3)
        self.at(W(14, 2, "conditions") - 0.4, LaggedStart(*[entre(c, RIGHT) for c in cs], lag_ratio=0.5), rt=0.6); self.son("ding", 0.4)
        self.at(W(14, 2, "remplies") - 0.3, u3.animate.set_opacity(1), rt=0.3); self.son("ding")
        # 15.1 — cette distinction est fondamentale
        self.at(S(15, 1) - 0.3, vA.f.animate.set_opacity(0.75), *[m.animate.set_opacity(1) for m in (co2, u2, fb)], FadeOut(VGroup(ls, bx)), rt=0.3)
        self.sursaut(P(15, 1, 0.5), vA.t, vB.t)
        # 15.2 — articles 140 et 141 de la Constitution
        a1 = article("Art. 140 de la Constitution", 20).move_to([-3.65, -2.1, 0]); a2 = article("Art. 141 de la Constitution", 20).move_to([3.65, -2.1, 0])
        self.at(W(15, 2, "cent") - 0.4, FadeIn(a1, shift=0.15 * UP), rt=0.3); self.son("ding", 0.4)
        self.at(W(15, 2, "cent", 2) - 0.3, FadeIn(a2, shift=0.15 * UP), cs.animate.shift(0.25 * UP), rt=0.3); self.son("ding", 0.4)
        # 16.1 — elle détermine aussi les règles de majorité
        self.at(S(16, 1) - 0.35, FadeOut(at_), rt=0.25)
        mj = puce("Elle fixe aussi les règles de majorité", 34).move_to([0, 2.7, 0])
        self.at(W(16, 1, "détermine") - 0.4, FadeIn(mj, scale=0.85), rt=0.35); self.son("plop")
        self.sursaut(W(16, 1, "majorité") - 0.1, vA, vB)
        self.fin()
