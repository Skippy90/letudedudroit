from briques import *
from temps import E, M

A1 = ["Toute restriction d’un droit fondamental", "doit être fondée sur une base légale.", "Les restrictions graves doivent être", "prévues par une loi.", "Les cas de danger sérieux, direct", "et imminent sont réservés."]


class C(A36):
    L0, L1 = 13, 18

    def construct(self):
        self.debut(0); self.chap(1, "Base légale"); self.poser_rail(0, rt=0.2)
        # 13.1 — première question : sur quel texte l'autorité s'appuie-t-elle ?
        ag = au_pied(agent(1.6, "neutre"), -4.9, -2.3); lag = sous(ag, "L'autorité", 22)
        ref = decision("Refusé", False, "DÉCISION", 1.15).move_to(main_de(ag) + [1.25, 0.55, 0])
        q = question(["Sur quel texte", "s'appuie-t-elle ?"], 38).move_to([2.9, 1.15, 0])
        lo = loi_f("Loi", "", 0.62).move_to([2.2, -1.4, 0]); qm = T("?", 90, AMBRE).move_to([4.2, -1.3, 0])
        self.at(S(13, 1) - 0.02, entre(ag), FadeIn(lag), FadeIn(ref, scale=0.7), rt=0.3); self.son("plop")
        self.at(W(13, 1, "texte") - 0.4, FadeIn(q, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(13, 1, "appuie") - 0.3, entre(lo), FadeIn(qm, scale=0.4), rt=0.3); self.son("tic")
        # 13.2 — une restriction ne peut pas être imposée simplement parce qu'un responsable politique la juge opportune
        self.vid(S(13, 2) - 0.4)
        vg = vignette(-3.65, False, "Un responsable la juge opportune", None, 6.9, 4.3, -0.75, 21)
        rp = au_pied(agent(1.5, "content"), -5.2, -2.6); bp = bulle_pensee("Opportun !", 22).move_to(rp.get_top() + [1.0, 0.55, 0]); i1 = interdit(0.95).move_to([-2.2, -1.6, 0])
        fa1 = fleche(rp.get_right() + [0.3, 0, 0], i1.get_left() + [-0.2, 0, 0])
        self.at(S(13, 2) - 0.05, FadeIn(vg.f), FadeIn(i1, scale=1.8), rt=0.3); self.son("thud", 0.5)
        self.at(W(13, 2, "responsable") - 0.45, entre(rp), GrowArrow(fa1), rt=0.3); self.son("plop")
        self.at(W(13, 2, "opportune") - 0.45, FadeIn(bp, scale=0.6), FadeIn(vg.t, shift=0.15 * DOWN), rt=0.35); self.son("tic")
        vd = vignette(3.65, True, "Une base légale", None, 6.9, 4.3, -0.75, 21)
        l2 = loi_f("Loi", "", 0.55).move_to([2.2, -1.55, 0]); i2 = interdit(0.95).move_to([5.3, -1.6, 0]); fa2 = fleche(l2.get_right() + [0.3, 0, 0], i2.get_left() + [-0.2, 0, 0])
        self.at(E(13, 2) - 0.25, FadeIn(vd, shift=0.15 * UP), entre(l2), GrowArrow(fa2), FadeIn(i2, scale=0.7), rt=0.4); self.son("ding")
        # 14.1 — les restrictions graves doivent être prévues par une loi, au sens formel : un texte adopté par le législateur
        self.vid(S(14, 1) - 0.4)
        al = alinea(1, A1, 22, 6.3).move_to([-3.6, -0.5, 0])
        self.at(S(14, 1) - 0.02, entre(al), rt=0.35); self.son("plop")
        cd = cadre_autour(VGroup(al.corps[2], al.corps[3]), 0.1)
        self.at(W(14, 1, "restrictions") - 0.35, Create(cd), rt=0.4); self.son("tic")
        lo = loi_f("Loi", "fédérale", 0.66).move_to([5.4, 0.75, 0]); pf = puce("Loi au sens formel", 26).move_to([3.6, -1.15, 0])
        pa = ic_parlement(1.25).move_to([1.9, 0.75, 0]); fp = fleche(pa.get_right() + [0.2, 0, 0], lo.get_left() + [-0.25, 0, 0]); ba = bandeau("adoptée par le législateur", 21).move_to([3.6, -1.95, 0])
        self.at(W(14, 1, "loi") - 0.4, entre(lo, LEFT), rt=0.3); self.son("plop")
        self.at(W(14, 1, "formel") - 0.45, FadeIn(pf, scale=0.85), rt=0.3); self.son("ding")
        self.at(W(14, 1, "adopté") - 0.4, entre(pa), GrowArrow(fp), rt=0.35); self.son("hop")
        self.at(W(14, 1, "législateur") - 0.3, FadeIn(ba, shift=0.15 * UP), rt=0.3)
        # 15.1 — il réserve toutefois les situations de danger sérieux, direct et imminent
        cd2 = cadre_autour(VGroup(al.corps[4], al.corps[5]), 0.1)
        self.at(S(15, 1) - 0.35, FadeOut(VGroup(lo, pf, pa, fp, ba)), Transform(cd, cd2), rt=0.35)
        pdg = panneau_danger(1.7).move_to([3.7, 1.25, 0])
        ps = VGroup(puce("Sérieux", 26), puce("Direct", 26), puce("Imminent", 26)).arrange(RIGHT, buff=0.3).move_to([3.7, -0.35, 0])
        self.at(W(15, 1, "danger") - 0.4, FadeIn(pdg, scale=1.6), rt=0.3); self.son("thud", 0.5)
        for k, m in enumerate(("sérieux", "direct", "imminent")):
            self.at(W(15, 1, m) - 0.3, FadeIn(ps[k], scale=0.7), rt=0.25); self.son("tic")
        # 15.2 — cette exception d'urgence ne constitue pas une permission générale d'agir sans base légale
        ex = bandeau("Une exception d'urgence", 24).move_to([3.7, -1.2, 0])
        pg = ligne_coche(False, "Une permission générale", "d'agir sans base légale", 24).move_to([3.7, -2.25, 0])
        self.at(W(15, 2, "exception") - 0.35, FadeIn(ex, shift=0.15 * UP), pdg.animate(rate_func=there_and_back).scale(1.1), rt=0.3)
        self.at(W(15, 2, "pas") - 0.25, FadeIn(pg, shift=0.15 * UP), rt=0.35); self.son("tic")
        self.sursaut(W(15, 2, "sans") - 0.1, pg)
        # 16.1 — la législation sur les routes nationales et la circulation : l'autoroute aux véhicules autorisés, pas aux piétons
        self.vid(S(16, 1) - 0.4)
        r = route(8.6, 1.5).move_to([2.6, -1.55, 0])
        self.at(S(16, 1) - 0.05, FadeIn(r, shift=0.2 * UP), rt=0.3); self.son("souffle", 0.5)
        la = loi("Routes", "nationales").scale(0.72).move_to([-5.9, 0.75, 0]); lb = loi("Circulation", "routière").scale(0.72).move_to([-3.75, 0.75, 0])   # noms des lois comme dans le script, sans sigle
        self.at(W(16, 1, "routes") - 0.5, entre(la), rt=0.3); self.son("plop")
        self.at(W(16, 1, "circulation") - 0.4, entre(lb), rt=0.3); self.son("plop")
        v1 = voiture(0.95, CIEL).move_to([3.4, voie(r, 0) + 0.2, 0]); v2 = voiture(0.95, MENTHE).move_to([5.3, voie(r, 1) + 0.2, 0])
        lv = VGroup(coche(True, 0.24), bandeau("Véhicules autorisés", 22)).arrange(RIGHT, buff=0.15).move_to([4.5, 0.05, 0])
        self.at(W(16, 1, "véhicules") - 0.4, FadeIn(v1, shift=1.2 * RIGHT), FadeIn(v2, shift=1.2 * RIGHT), FadeIn(lv, shift=0.15 * UP), rt=0.45); self.son("hop")
        pi = au_pied(cit(2, 1.25, "perplexe"), -0.6, r.get_top()[1] + 0.05); ip = interdit(0.62).move_to(pi.get_top() + [0.75, 0.25, 0]); lpi = bandeau("Piétons : accès interdit", 22).move_to([-0.3, 1.85, 0])
        self.at(W(16, 1, "interdit") - 0.35, entre(pi), FadeIn(ip, scale=1.8), rt=0.3); self.son("thud", 0.5)
        self.at(W(16, 1, "piétons") - 0.35, FadeIn(lpi, shift=0.15 * UP), rt=0.3)
        # 16.2 — c'est sur ce cadre légal que les juges s'appuient
        jj = au_pied(juges(3, 1.15, "neutre"), -4.85, -2.3); ljj = sous(jj, "Tribunal fédéral", 20)
        self.at(S(16, 2) - 0.02, LaggedStart(*[entre(j) for j in jj], lag_ratio=0.12), FadeIn(ljj), rt=0.4); self.son("hop")
        bg = baguette(jj[1], VGroup(la, lb).get_bottom() + [0, -0.12, 0])
        self.at(W(16, 2, "cadre") - 0.3, FadeIn(bg), VGroup(la, lb).animate(rate_func=there_and_back).shift(0.1 * UP), rt=0.35); self.son("tic")
        # 17.1 — le Tribunal fédéral admet que l'exigence d'une base légale est satisfaite
        self.vid(S(17, 1) - 0.4, jj, ljj, la, lb)
        self.play(VGroup(la, lb).animate.scale(1.1).move_to([-1.2, 0.1, 0]), VGroup(jj, ljj).animate.scale(1.25).move_to([-5.3, -1.0, 0]), run_time=0.3)
        tv = tampon_vert("Base légale : satisfaite", 30).move_to([4.2, 0.1, 0])
        mq = self.rl.marque(0, "ok")
        self.at(W(17, 1, "exigence") - 0.3, *[j.animate(rate_func=there_and_back).shift(0.1 * DOWN) for j in jj], rt=0.3)
        self.at(W(17, 1, "satisfaite") - 0.5, FadeIn(tv, scale=1.6), FadeIn(mq, scale=3), rt=0.35); self.son("ding")
        # 17.2 — cela ne signifie pas que toute manifestation sur une autoroute doit automatiquement être refusée
        self.at(S(17, 2) - 0.35, FadeOut(VGroup(la, lb)), tv.animate.scale(0.65).move_to([-5.0, 1.75, 0]), rt=0.3)
        r7 = route(7.6, 1.4).move_to([2.9, -2.0, 0]); m7 = au_pied(manif(4, 1.05, "decide", 1), 1.2, voie(r7, 1) - 0.2)
        d7 = decision("Refusé", False, "DÉCISION", 1.45).move_to([4.6, 1.75, 0]); la7 = bandeau("Automatiquement ?", 22).next_to(d7, DOWN, buff=0.2)
        self.at(W(17, 2, "manifestation") - 0.45, FadeIn(r7, shift=0.2 * UP), entre(m7), rt=0.35); self.son("plop")
        self.at(W(17, 2, "automatiquement") - 0.45, FadeIn(d7, scale=0.8), FadeIn(la7), rt=0.3); self.son("tic")
        x7 = croix(d7, ENCRE, 9); p7 = puce("Pas de refus automatique", 26).move_to([4.6, 0.3, 0])
        self.at(W(17, 2, "refusée") - 0.3, Create(x7), FadeOut(la7), d7.animate.set_opacity(0.55), rt=0.3); self.son("plop")
        self.play(FadeIn(p7, scale=0.85), *[b.animate(rate_func=there_and_back).shift(0.12 * UP) for b in m7.gens], run_time=0.3)
        self.fin()
