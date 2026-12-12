from briques import *
from temps import E, M


class Ff(A36):
    L0, L1 = 29, 35

    def construct(self):
        self.debut(3); self.poser_rail(2, ("ok", "ok", None, None), rt=0.2)
        self.sr = sousrail(1, ("ok", None, None)); self.play(FadeIn(self.sr), run_time=0.2)
        # 29.1 — vient la pesée des intérêts : quels sacrifices le refus impose-t-il aux manifestants ?
        e, y0 = 1.6, -0.15
        bal = balance(e).move_to([0, y0 - 0.4 * e, 0])
        xg, xd = bal.pg[1].get_x(), bal.pd[1].get_x(); yp = bal.pg[1].get_bottom()[1] + 0.12
        self.at(S(29, 1) - 0.05, FadeIn(bal, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(W(29, 1, "pesée") - 0.4, *self.sr.aller(2), bal.pg.animate(rate_func=there_and_back).shift(0.1 * DOWN), bal.pd.animate(rate_func=there_and_back).shift(0.1 * DOWN), rt=0.45); self.son("tic")
        hg = puce("Les manifestants", 22).move_to([xg, 1.72, 0]); hd = puce("La collectivité", 22).move_to([xd, 1.72, 0])
        mg = au_pied(manif(3, 0.8, "decide", 1), -6.3, -2.6); dr = decision("Refusé", False, "DÉCISION", 0.72).move_to([-6.3, 0.5, 0])
        q1 = question(["Quels sacrifices", "pour les manifestants ?"], 22).move_to([xg, yp + 1.15, 0]); q2 = question(["Quels intérêts", "de la collectivité ?"], 22).move_to([xd, yp + 1.15, 0])
        self.at(W(29, 1, "sacrifices") - 0.4, FadeIn(q1, scale=0.85), FadeIn(dr, scale=0.8), rt=0.3); self.son("plop")
        self.at(W(29, 1, "manifestants") - 0.5, entre(mg), rt=0.35); self.son("hop")
        # 29.2 — et quels intérêts de la collectivité protège-t-il ?
        cg = au_pied(groupe(3, 0.8, "neutre", 4), 6.3, -2.6); pc = parapluie(0.6).move_to([6.3, -0.6, 0])
        self.at(W(29, 2, "intérêts") - 0.4, FadeIn(q2, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(29, 2, "collectivité") - 0.4, entre(cg), rt=0.3); self.son("hop")
        self.at(W(29, 2, "protège") - 0.3, FadeIn(pc, shift=0.2 * DOWN), rt=0.3)

        TG, TD = [], []

        def poser(cote, k, texte, icone):
            t = tuile_poids(texte, icone, 3.9, 19).scale(1.12).move_to([xg if cote < 0 else xd, yp + 0.34 + 0.68 * k, 0])
            (TG if cote < 0 else TD).append(t); return t

        def colonne(cote, *ms):
            g = VGroup(*ms).arrange(DOWN, buff=0.3).move_to([cote * 6.3, -0.9, 0]); return g

        # 30.1 — le lieu avait une force symbolique : protester contre l'élargissement des autoroutes, sur une autoroute
        self.at(S(30, 1) - 0.35, FadeOut(VGroup(dr, mg, cg, pc, q1, q2)), FadeIn(hg, shift=0.15 * DOWN), FadeIn(hd, shift=0.15 * DOWN), rt=0.3)
        rs = route(1.7, 0.9); ms = manif(3, 0.55, "decide", 1).move_to(rs.get_center() + 0.3 * UP); c1 = VGroup(rs, ms).move_to([-6.3, -0.9, 0])
        t1 = poser(-1, 0, "Un lieu symbolique", route(1.0, 0.5))
        self.at(S(30, 1) - 0.02, FadeIn(c1, shift=0.2 * UP), rt=0.3); self.son("plop")
        self.at(W(30, 1, "symbolique") - 0.45, FadeIn(t1, shift=0.5 * DOWN), rt=0.3); self.son("thud", 0.5)
        self.at(W(30, 1, "sur") - 0.2, ms.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.4)
        # 30.2 — le débat précédant la votation fédérale du 24 novembre 2024
        c2 = colonne(-1, date_fr("24 novembre", "2024").scale(0.62), urne(1.0))
        t2 = poser(-1, 1, "Débat avant la votation", urne(0.5))
        self.at(S(30, 2) - 0.35, FadeOut(c1), rt=0.3)
        self.at(W(30, 2, "débat") - 0.45, FadeIn(c2[1], shift=0.2 * UP), FadeIn(t2, shift=0.5 * DOWN), rt=0.3); self.son("thud", 0.5)
        self.at(W(30, 2, "vingt") - 0.45, FadeIn(c2[0], shift=0.2 * DOWN), rt=0.3); self.son("tic")
        # 30.3 — l'effet d'appel dépend de sa résonance médiatique, pas seulement du nombre de passants
        c3 = colonne(-1, journal(0.95), ecran(0.85))
        t3 = poser(-1, 2, "Résonance médiatique", journal(0.4))
        jj = au_pied(juges(3, 0.8, "neutre"), 6.3, -2.6); ljj = bandeau("Les juges", 18).next_to(jj, UP, buff=0.15)
        self.at(S(30, 3) - 0.35, FadeOut(c2), rt=0.3)
        self.at(S(30, 3) - 0.02, LaggedStart(*[entre(j) for j in jj], lag_ratio=0.12), FadeIn(ljj), rt=0.35); self.son("hop", 0.6)
        self.at(W(30, 3, "résonance") - 0.5, FadeIn(c3, shift=0.2 * UP), FadeIn(t3, shift=0.5 * DOWN), rt=0.3); self.son("thud", 0.5)
        self.at(W(30, 3, "passants") - 0.4, c3.animate(rate_func=there_and_back).scale(1.1), rt=0.4)
        # 31.1 — en face : environ 20 000 véhicules un samedi
        self.at(S(31, 1) - 0.35, FadeOut(VGroup(c3, jj, ljj)), rt=0.3)
        u1 = poser(1, 0, "Environ 20 000 véhicules", voiture(0.5))
        vv = VGroup(*[voiture(0.55, c_) for c_ in (CIEL, MENTHE, LILAS, AMBRE, CIEL, LILAS)]).arrange_in_grid(3, 2, buff=(0.15, 0.25)).move_to([6.35, -1.0, 0])
        self.at(S(31, 1) - 0.02, bal.pd.animate(rate_func=there_and_back).shift(0.08 * DOWN), rt=0.3)
        self.at(W(31, 1, "tronçon") - 0.4, LaggedStart(*[FadeIn(v, shift=0.5 * RIGHT) for v in vv], lag_ratio=0.1), rt=0.5); self.son("hop")
        self.at(W(31, 1, "vingt") - 0.45, FadeIn(u1, shift=0.5 * DOWN), rt=0.3); self.son("thud", 0.5)
        # 31.2 — sa fermeture pouvait perturber la circulation et les déplacements d'autres usagers
        u2 = poser(1, 1, "Circulation perturbée", panneau_danger(0.4))
        self.at(W(31, 2, "perturber") - 0.45, FadeIn(u2, shift=0.5 * DOWN), *[v.animate(rate_func=there_and_back).shift(0.07 * LEFT) for v in vv], rt=0.3); self.son("thud", 0.5)
        self.sursaut(W(31, 2, "déplacements") - 0.2, vv, h=0.08)
        # 31.3 — ces intérêts comptaient réellement, eux aussi
        ck = coche(True, 0.3).move_to([xd, yp + 1.75, 0])
        self.at(W(31, 3, "réellement") - 0.4, FadeIn(ck, scale=2.5), u1.animate(rate_func=there_and_back).scale(1.06), u2.animate(rate_func=there_and_back).scale(1.06), rt=0.4); self.son("ding")
        # 31.4 — mais ce tronçon est nettement moins fréquenté que d'autres autoroutes de la région
        bs = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.5, height=h_, fill_color=c_, fill_opacity=1, stroke_color=ENCRE, stroke_width=2) for h_, c_ in ((0.55, AMBRE), (1.25, CREME), (1.6, CREME))]).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)
        c4 = bs.move_to([6.3, -1.0, 0])
        n1 = bandeau("Tronçon moins fréquenté", 20).move_to([4.6, -2.7, 0])
        self.at(S(31, 4) - 0.35, FadeOut(VGroup(vv, ck)), rt=0.3)
        self.at(W(31, 4, "tronçon") - 0.4, FadeIn(c4, shift=0.2 * UP), rt=0.3); self.son("plop")
        self.at(W(31, 4, "moins") - 0.4, FadeIn(n1), u1.animate.set_opacity(0.6), bs[0].animate(rate_func=there_and_back).scale(1.15), rt=0.35); self.son("tic")
        # 31.5 — et des itinéraires de report existaient
        self.at(S(31, 5) - 0.35, FadeOut(VGroup(c4, n1)), rt=0.3)
        ra, rb = route(1.7, 0.5).move_to([6.3, -0.3, 0]), route(1.7, 0.5).move_to([6.3, -1.6, 0])
        ch = chemin_pointille([[5.7, -0.3, 0], [5.9, -0.9, 0], [6.4, -1.3, 0], [6.9, -1.6, 0]])[0]; xr = interdit(0.4).move_to([6.85, -0.3, 0])
        n2 = bandeau("Des itinéraires de report", 20).move_to([4.6, -2.7, 0])
        self.at(W(31, 5, "itinéraires") - 0.45, FadeIn(ra), FadeIn(rb), FadeIn(xr), Create(ch), FadeIn(n2), u2.animate.set_opacity(0.6), rt=0.45); self.son("hop")
        # la balance ne penche pas : le script ne dit pas quel plateau l'emporte, seulement que les solutions moins incisives n'ont pas été examinées
        self.at(E(31, 5) - 0.3, *[m.animate(rate_func=there_and_back).shift(0.1 * DOWN) for m in (bal.pg, bal.pd, *TG, *TD)], rt=0.6); self.son("souffle", 0.6)
        # 32.1 — mais la circulation automobile n'a pas automatiquement priorité sur la liberté de réunion
        self.vid(S(32, 1) - 0.4)
        kv = carte_icone(voiture(1.6), "La circulation automobile", 4.6, 3.0, 24).move_to([-4.2, -0.8, 0])
        kr = carte_droit(groupe(3, 0.9, "content", 0), "Liberté de réunion", "Art. 22 Cst.", 5.6, 2.2).move_to([3.9, -0.8, 0])
        pr = prioritaire(1.5).move_to([-0.35, -0.6, 0])
        self.at(S(32, 1) - 0.02, entre(kv), rt=0.3); self.son("plop")
        self.at(W(32, 1, "automatiquement") - 0.6, FadeIn(pr, scale=0.6), rt=0.3); self.son("plop")
        xx = croix(pr, ENCRE, 10); lpn = puce("Pas de priorité automatique", 26).move_to([0, 1.5, 0])
        self.at(W(32, 1, "priorité") - 0.3, Create(xx), FadeIn(lpn, shift=0.15 * DOWN), rt=0.3); self.son("thud", 0.5)
        self.at(W(32, 1, "liberté") - 0.45, entre(kr, LEFT), rt=0.35); self.son("ding")
        # 32.2 — une autorité doit rechercher une conciliation concrète entre les intérêts en présence
        self.at(S(32, 2) - 0.5, FadeOut(VGroup(pr, xx, lpn)), kv.animate.scale(0.8).move_to([-4.9, -0.2, 0]), kr.animate.scale(0.8).move_to([4.6, -0.2, 0]), rt=0.35)
        ag = au_pied(agent(1.7, "decide"), -0.15, -2.6); lag = puce("L'autorité", 20).move_to([-0.15, 1.05, 0])
        self.at(S(32, 2) + 0.1, entre(ag), FadeIn(lag), rt=0.3); self.son("hop")
        b1, b2 = bras_tendu(ag, -1), bras_tendu(ag, 1)
        self.at(W(32, 2, "rechercher") - 0.3, FadeIn(b1), FadeIn(b2), rt=0.25)
        lc = puce("Une conciliation concrète", 28).move_to([0, 1.75, 0])
        self.at(W(32, 2, "conciliation") - 0.45, kv.animate.shift(1.0 * RIGHT), kr.animate.shift(1.0 * LEFT), FadeOut(lag), FadeIn(lc, shift=0.15 * DOWN), rt=0.5); self.son("ding")
        self.sursaut(W(32, 2, "intérêts") - 0.1, kv, kr, h=0.1)
        # 33.1 — le refus pur et simple violait la proportionnalité : des mesures moins incisives pas suffisamment examinées
        self.vid(S(33, 1) - 0.4, rt=0.2)
        jj = au_pied(juges(3, 1.25, "neutre"), -5.4, -2.3); ljj = sous(jj, "Tribunal fédéral", 20)
        dref = decision("Refusé", False, "DÉCISION", 1.3).move_to([-1.9, 0.75, 0]); lre = sous(dref, "Le refus pur et simple", 20)
        self.at(S(33, 1) + 0.1, LaggedStart(*[entre(j) for j in jj], lag_ratio=0.12), FadeIn(ljj), rt=0.4); self.son("hop")
        self.at(W(33, 1, "refus") - 0.4, FadeIn(dref, scale=0.8), FadeIn(lre), rt=0.3); self.son("plop")
        tp = tampon("Proportionnalité violée", 30).move_to([3.7, 0.75, 0]); mq = self.rl.marque(2, "non")
        self.at(W(33, 1, "violait") - 0.35, FadeIn(tp, scale=1.8), FadeIn(mq, scale=3), *[j.animate(rate_func=there_and_back).shift(0.1 * UP) for j in jj], rt=0.3); self.son("thud")
        m4 = VGroup(*[RoundedRectangle(corner_radius=0.15, width=1.45, height=1.35, fill_color=ROUGE_3, fill_opacity=0.9, stroke_color=CREME, stroke_width=2.5) for _ in range(4)]).arrange(RIGHT, buff=0.2).move_to([2.6, -1.9, 0])
        i4 = [horloge(9, 0.8), giratoire(0.45), manif(3, 0.45, "content", 1), voiture(0.8, CIEL)]
        for k in range(4): i4[k].move_to(m4[k])
        lm = bandeau("Des mesures moins incisives", 20).next_to(m4, UP, buff=0.18)
        self.at(W(33, 1, "mesures") - 0.45, FadeIn(m4), *[FadeIn(i) for i in i4], FadeIn(lm), rt=0.35); self.son("plop")
        lpq = loupe(0.9).move_to(m4.get_right() + [0.55, 0.0, 0]); xl = croix(lpq, ENCRE, 7)
        self.at(W(33, 1, "suffisamment") - 0.5, FadeIn(lpq, scale=0.5), rt=0.25)
        self.at(W(33, 1, "examinées") - 0.3, Create(xl), lm.animate(rate_func=there_and_back).scale(1.08), rt=0.3); self.son("tic")
        # 34.1 — attention à la nuance : pas de droit absolu de manifester sur toutes les autoroutes
        self.vid(S(34, 1) - 0.4)
        at = VGroup(panneau_danger(0.75), puce("Attention à la nuance", 28)).arrange(RIGHT, buff=0.3).move_to([0, 1.72, 0])
        self.at(S(34, 1) - 0.02, FadeIn(at, scale=0.85), rt=0.3); self.son("tic")
        vg = vignette(-3.65, False, "Un droit absolu de manifester", "sur toutes les autoroutes", 6.9, 3.9, -1.0, 22)
        rg = route(5.4, 1.1).move_to([-3.65, -2.1, 0]); mg = manif(3, 0.75, "decide", 1); mg.move_to([-3.65, rg.get_center()[1] + 0.35, 0])
        self.at(W(34, 1, "tribunal") - 0.3, FadeIn(vg.f), FadeIn(rg), FadeIn(mg), rt=0.3); self.son("plop")
        self.at(W(34, 1, "pas") - 0.3, FadeIn(vg.t, shift=0.15 * DOWN), rt=0.3); self.son("thud", 0.5)
        self.sursaut(W(34, 1, "toutes") - 0.1, mg, h=0.1)
        # 34.2 — il a censuré la manière dont cette demande précise avait été refusée
        vd = vignette(3.65, True, "Le refus de cette demande", "précise est censuré", 6.9, 3.9, -1.0, 22)
        dm = demande(0.75, "Demande", "d'autorisation").move_to([2.1, -1.75, 0]); dq = decision("Refusé", False, "DÉCISION", 0.95).move_to([5.0, -1.75, 0]); fq = fl(dm.get_right() + [0.15, 0, 0], dq.get_left() + [-0.15, 0, 0], AMBRE, 6)
        self.at(S(34, 2) - 0.02, FadeIn(vd.f), rt=0.25)
        self.at(W(34, 2, "manière") - 0.5, FadeIn(vd.t, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        self.at(W(34, 2, "demande") - 0.4, entre(dm), rt=0.3); self.son("plop")
        xq = croix(dq, ENCRE, 8)
        self.at(W(34, 2, "refusée") - 0.5, GrowArrow(fq), FadeIn(dq, scale=0.8), rt=0.3)
        self.play(Create(xq), run_time=0.3); self.son("thud", 0.5)
        self.fin()
