from briques import *
from temps import E, M

A2 = ["Toute restriction d’un droit fondamental", "doit être justifiée par un intérêt public", "ou par la protection d’un droit", "fondamental d’autrui."]


class D(A36):
    L0, L1 = 18, 22

    def construct(self):
        self.debut(1); self.chap(2, "Intérêt public"); self.poser_rail(1, ("ok", None, None, None), rt=0.2)
        # 18.1 — deuxième question : pourquoi restreindre la liberté ?
        ag = au_pied(agent(1.6, "neutre"), -4.9, -2.3); lag = sous(ag, "L'autorité", 22)
        it = interdit(0.9).move_to(main_de(ag) + [0.95, 0.6, 0])
        q = question(["Pourquoi restreindre", "la liberté ?"], 40).move_to([2.6, 0.2, 0])
        self.at(S(18, 1) - 0.02, entre(ag), FadeIn(lag), FadeIn(it, scale=0.6), rt=0.3); self.son("plop")
        self.at(W(18, 1, "pourquoi") - 0.4, FadeIn(q, scale=0.85), rt=0.35); self.son("ding")
        # 18.2 — l'article 36 exige un intérêt public ou la protection d'un droit fondamental d'autrui
        self.vid(S(18, 2) - 0.4)
        al = alinea(2, A2, 22, 6.5).move_to([-3.55, -0.3, 0])
        self.at(S(18, 2) - 0.02, entre(al), rt=0.35); self.son("plop")
        k1 = carte_icone(groupe(4, 0.9, "content", 0), "", 3.1, 2.9, 22, lignes=["Un intérêt public"]).move_to([2.0, -0.35, 0])
        pp = VGroup(parapluie(0.55), cit(3, 0.95, "content")); pp[1].next_to(pp[0], DOWN, buff=-0.2)
        k2 = carte_icone(pp, "", 3.1, 2.9, 22, lignes=["Le droit fondamental", "d'autrui"]).move_to([5.4, -0.35, 0])
        ou = T("ou", 26, CREME).move_to([3.7, 1.55, 0])
        c1 = cadre_autour(al.corps[1], 0.08)
        self.at(W(18, 2, "intérêt") - 0.45, entre(k1), Create(c1), rt=0.35); self.son("plop")
        c2 = cadre_autour(VGroup(al.corps[2], al.corps[3]), 0.08)
        self.at(W(18, 2, "protection") - 0.45, entre(k2), FadeIn(ou), Transform(c1, c2), rt=0.35); self.son("plop")
        self.sursaut(W(18, 2, "quelqu") - 0.1, k2)
        # 19.1 — fermer l'autoroute pouvait perturber le trafic, reporter des véhicules, compliquer les déplacements des secours
        self.vid(S(19, 1) - 0.4)
        r = route(12.6, 1.35).move_to([0, 0.75, 0])
        zone = Rectangle(width=4.4, height=1.35, fill_color=AMBRE, fill_opacity=0.3, stroke_color=AMBRE, stroke_width=3).move_to([4.1, 0.75, 0])
        it9 = interdit(0.7).move_to([1.9, 2.0, 0]); lf = puce("Tronçon fermé", 22).move_to([4.2, 2.0, 0])
        self.at(S(19, 1) - 0.05, FadeIn(r, shift=0.2 * UP), FadeIn(zone), FadeIn(it9, scale=1.8), FadeIn(lf, shift=0.15 * DOWN), rt=0.35); self.son("thud", 0.5)
        cols = [CIEL, MENTHE, LILAS, AMBRE]
        vs = VGroup(*[voiture(0.85, cols[k]).move_to([1.0 - 1.45 * k, voie(r, k % 2) + 0.17, 0]) for k in range(4)])
        self.at(W(19, 1, "perturber") - 0.45, LaggedStart(*[FadeIn(v, shift=1.2 * RIGHT) for v in vs], lag_ratio=0.15), rt=0.6); self.son("hop")
        lt = bandeau("Trafic perturbé", 22).move_to([-4.6, 2.0, 0])
        self.at(W(19, 1, "trafic") - 0.2, FadeIn(lt, shift=0.15 * DOWN), *[v.animate(rate_func=there_and_back).shift(0.06 * LEFT) for v in vs], rt=0.3)
        r2 = route(8.4, 0.95).move_to([1.6, -2.1, 0])
        ch = chemin_pointille([[-0.4, 0.05, 0], [-0.9, -0.9, 0], [0.2, -1.55, 0], [1.2, -1.75, 0]])[0]
        v5 = voiture(0.7, CIEL).move_to([2.2, voie(r2, 0) + 0.14, 0]); v6 = voiture(0.7, LILAS).move_to([4.2, voie(r2, 1) + 0.14, 0]); lr = bandeau("Report sur d'autres routes", 22).move_to([-4.6, -2.1, 0])
        self.at(W(19, 1, "reporter") - 0.4, FadeIn(r2, shift=0.2 * UP), Create(ch), rt=0.4); self.son("plop")
        self.at(W(19, 1, "routes") - 0.5, FadeIn(v5, shift=0.9 * RIGHT), FadeIn(v6, shift=0.9 * RIGHT), FadeIn(lr), rt=0.4); self.son("hop", 0.6)
        sc = secours(1.0).move_to([-5.2, voie(r, 1) + 0.2, 0]); ls = puce("Les secours", 22).move_to([-5.2, -0.55, 0])
        self.at(W(19, 1, "compliquer") - 0.3, *[v.animate(rate_func=there_and_back).shift(0.06 * LEFT) for v in vs], rt=0.3)
        self.at(W(19, 1, "secours") - 0.6, FadeIn(sc, shift=0.9 * RIGHT), FadeIn(ls, shift=0.15 * UP), rt=0.35); self.son("grelot", 0.5)
        self.play(sc.eclats.animate(rate_func=there_and_back).scale(1.5), run_time=0.3)
        # 20.1 — la sécurité et la circulation sont de véritables intérêts publics
        self.vid(S(20, 1) - 0.4)
        ka = carte_icone(panneau_danger(1.3), "La sécurité", 3.6, 3.0, 26).move_to([-0.1, -0.3, 0]); kb = carte_icone(voiture(1.5), "La circulation", 3.6, 3.0, 26).move_to([4.0, -0.3, 0])
        self.at(S(20, 1) - 0.05, entre(ka), rt=0.3); self.son("plop")
        self.at(W(20, 1, "circulation") - 0.45, entre(kb), rt=0.3); self.son("plop")
        ca = coche(True, 0.3).move_to(ka.get_corner(UR) + [-0.1, -0.1, 0]); cb = coche(True, 0.3).move_to(kb.get_corner(UR) + [-0.1, -0.1, 0])
        ti = puce("De véritables intérêts publics", 28).move_to([1.95, 1.85, 0])
        self.at(W(20, 1, "véritables") - 0.4, FadeIn(ca, scale=2.5), FadeIn(cb, scale=2.5), FadeIn(ti, shift=0.15 * DOWN), rt=0.35); self.son("ding")
        # 20.2 — le Tribunal fédéral ne les nie pas
        jj = au_pied(juges(3, 1.3, "neutre"), -5.0, -2.2); ljj = sous(jj, "Tribunal fédéral", 20)
        self.at(S(20, 2) - 0.05, LaggedStart(*[entre(j) for j in jj], lag_ratio=0.12), FadeIn(ljj), rt=0.4); self.son("hop")
        mq = self.rl.marque(1, "ok")
        self.at(W(20, 2, "nie") - 0.3, *[j.animate(rate_func=there_and_back).shift(0.1 * DOWN) for j in jj], FadeIn(mq, scale=3), rt=0.35); self.son("ding")
        # 20.3 — mais leur existence ne termine pas l'analyse
        self.at(S(20, 3) - 0.3, FadeOut(ti), VGroup(ka, ca, kb, cb).animate.scale(0.72).move_to([-0.9, -0.4, 0]), rt=0.35)
        fa = fl([2.1, -0.4, 0], [3.6, -0.4, 0], AMBRE, 10); sv = question(["Et ensuite ?"], 30).move_to([5.35, -0.4, 0])
        pa = bandeau("L'analyse continue", 24).move_to([4.7, -1.5, 0])
        self.at(W(20, 3, "pas") - 0.8, GrowArrow(fa), FadeIn(sv, scale=0.8), rt=0.35); self.son("hop")
        self.at(W(20, 3, "analyse") - 0.3, FadeIn(pa, shift=0.15 * UP), *self.rl.aller(2), rt=0.4); self.son("tic")
        self.play(*self.rl.aller(1), run_time=0.3)
        # 21.1 — un droit fondamental ne disparaît pas dès que son exercice dérange
        self.vid(S(21, 1) - 0.4)
        dr = carte_droit(groupe(3, 0.9, "content", 0), "Liberté de réunion", "Art. 22 Cst.", 7.2, 2.3).move_to([-2.4, 0.6, 0])
        self.at(S(21, 1) - 0.02, entre(dr), rt=0.3); self.son("plop")
        vk = voiture(1.4, CIEL).move_to([4.6, -1.6, 0]); kl = VGroup(*[Arc(radius=r_, start_angle=PI - 0.5, angle=1.0, color=AMBRE, stroke_width=6).move_arc_center_to(vk.get_left() + [0.1, 0.1, 0]) for r_ in (0.4, 0.65, 0.9)])
        pd = puce("Il ne disparaît pas", 28).move_to([-2.4, -1.35, 0])
        self.at(W(21, 1, "disparaît") - 0.5, dr.animate(rate_func=there_and_back).set_opacity(0.45), rt=0.5)
        self.play(FadeIn(pd, scale=0.85), run_time=0.25); self.son("ding")
        self.at(W(21, 1, "dérange") - 0.5, FadeIn(vk, shift=0.8 * LEFT), FadeIn(kl), rt=0.3); self.son("grelot", 0.5)
        ld = sous(vk, "Son exercice dérange", 22)
        self.play(FadeIn(ld), kl.animate(rate_func=there_and_back).scale(1.15), run_time=0.3)
        # 21.2 — les autorités doivent encore examiner jusqu'où elles peuvent le limiter
        self.vid(S(21, 2) - 0.4)
        ag2 = au_pied(agent(1.7, "perplexe"), -5.2, -2.3); la2 = sous(ag2, "Les autorités", 22)
        cu = curseur(7.6, 0.12).move_to([1.6, -0.6, 0])
        e0 = bandeau("Aucune limite", 22).move_to([-1.9, -1.5, 0]); e1 = bandeau("Interdiction totale", 22).move_to([5.0, -1.5, 0])
        qj = question(["Jusqu'où ?"], 44).move_to([1.6, 1.1, 0])
        lp = loupe(1.0).move_to(main_de(ag2) + [0.5, 0.45, 0])
        self.at(S(21, 2) - 0.02, entre(ag2), FadeIn(la2), FadeIn(cu), FadeIn(e0), FadeIn(e1), rt=0.35); self.son("plop")
        self.at(W(21, 2, "examiner") - 0.4, FadeIn(lp, scale=0.5), rt=0.3); self.son("tic")
        self.at(W(21, 2, "jusqu") - 0.4, FadeIn(qj, scale=0.8), cu.bouton.animate(rate_func=rate_functions.ease_in_out_sine).shift(5.6 * RIGHT), rt=0.9); self.son("souffle", 0.6)
        self.play(cu.bouton.animate(rate_func=rate_functions.ease_in_out_sine).shift(2.6 * LEFT), run_time=0.7)
        self.fin()
