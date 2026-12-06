from briques import *
from temps import E, M

A3 = ["Toute restriction d’un droit fondamental", "doit être proportionnée au but visé."]


def mini(icone, texte, l=3.3, h=3.1, taille=21, lignes=None):
    return carte_icone(icone, texte, l, h, taille, lignes=lignes)


class Ee(A36):
    L0, L1 = 22, 29

    def construct(self):
        self.debut(2); self.chap(3, "Proportionnalité"); self.poser_rail(2, ("ok", "ok", None, None), rt=0.2)
        # 22.1 — c'est le cœur de l'article 36, alinéa 3
        al = alinea(3, A3, 26, 7.6).move_to([0, 0.2, 0])
        self.at(S(22, 1) - 0.02, entre(al), rt=0.35); self.son("plop")
        cd = cadre_autour(al.corps[1], 0.1)
        self.at(W(22, 1, "trente") - 0.2, Create(cd), rt=0.4); self.son("tic")
        # 22.2 — une mesure peut avoir une base légale et un objectif légitime, tout en étant inconstitutionnelle : elle va trop loin
        self.at(S(22, 2) - 0.4, FadeOut(cd), al.animate.scale(0.62).move_to([-4.3, 1.45, 0]), rt=0.35)
        me = decision("Refusé", False, "LA MESURE", 1.5).move_to([-4.3, -1.2, 0])
        l1 = ligne_coche(True, "Une base légale", None, 28).move_to([1.2, 1.35, 0]); l2 = ligne_coche(True, "Un objectif légitime", None, 28).move_to([1.2, 0.45, 0])
        for l_ in (l1, l2): l_.align_to([-0.9, 0, 0], LEFT)
        self.at(S(22, 2) - 0.02, entre(me), rt=0.3); self.son("plop")
        self.at(W(22, 2, "base") - 0.4, FadeIn(l1, shift=0.2 * RIGHT), rt=0.3); self.son("ding", 0.7)
        self.at(W(22, 2, "objectif") - 0.4, FadeIn(l2, shift=0.2 * RIGHT), rt=0.3); self.son("ding", 0.7)
        tp = tampon("Inconstitutionnelle", 30).move_to([2.4, -0.75, 0])
        self.at(W(22, 2, "constitutionnel") - 0.6, FadeIn(tp, scale=1.8), rt=0.3); self.son("thud")
        lim = DashedLine([3.6, -2.75, 0], [3.6, -1.7, 0], color=CREME, stroke_width=5); ll = T("but visé", 18, CREME).next_to(lim.get_top(), RIGHT, buff=0.15).shift(0.12 * DOWN)
        ft = fl([-0.9, -2.2, 0], [6.3, -2.2, 0], AMBRE, 10); lt = puce("Elle va trop loin", 24).move_to([0.9, -1.65, 0])
        self.at(W(22, 2, "parce") - 0.3, FadeIn(lim), FadeIn(ll), rt=0.25)
        self.at(W(22, 2, "trop") - 0.35, GrowArrow(ft), FadeIn(lt, shift=0.15 * UP), rt=0.5); self.son("souffle", 0.7)
        # 23.1 — trois temps : l'aptitude, la nécessité, la proportionnalité au sens étroit (la pesée des intérêts)
        self.vid(S(23, 1) - 0.4)
        tq = puce("La proportionnalité : trois temps", 32).move_to([0, 2.1, 0])
        xs = [-4.6, 0, 4.6]
        ks = [mini(cible(1.5), "", 4.0, 3.4, 26, ["L'aptitude"]), mini(echelle_mesures(1.6), "", 4.0, 3.4, 26, ["La nécessité"]), mini(balance(0.6), "", 4.0, 3.4, 24, ["La pesée des intérêts", "proportionnalité au sens étroit"])]
        for k in range(3): ks[k].move_to([xs[k], -0.75, 0])
        nums = [VGroup(Circle(0.28, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 24, ROUGE)).move_to(ks[k].get_corner(UL) + [0.5, -0.45, 0]) for k in range(3)]
        self.at(S(23, 1) - 0.02, FadeIn(tq, scale=0.85), rt=0.35); self.son("plop")
        self.at(W(23, 1, "aptitude") - 0.45, entre(ks[0]), FadeIn(nums[0]), rt=0.3); self.son("plop")
        self.at(W(23, 1, "nécessité") - 0.45, entre(ks[1]), FadeIn(nums[1]), rt=0.3); self.son("plop")
        self.at(W(23, 1, "proportionnalité", 2) - 0.45, entre(ks[2]), FadeIn(nums[2]), rt=0.3); self.son("plop")
        self.sursaut(W(23, 1, "pesée") - 0.15, ks[2])
        self.sr = sousrail(None)
        self.at(E(23, 1) - 0.0, FadeOut(tq), *[VGroup(ks[k], nums[k]).animate.scale(0.25).move_to(self.sr.cartes[k]).set_opacity(0) for k in range(3)], FadeIn(self.sr), rt=0.45); self.son("souffle", 0.8)
        # 24.1 — l'aptitude : la mesure peut-elle atteindre son objectif ?
        self.vid(S(24, 1) - 0.35, rt=0.25)
        ci = cible(2.6).move_to([-4.3, -0.5, 0]); q = question(["La mesure peut-elle", "atteindre son objectif ?"], 36).move_to([2.3, -0.3, 0])
        self.at(S(24, 1) - 0.05, FadeIn(ci[0], scale=0.7), *self.sr.aller(0), rt=0.3); self.son("plop")
        self.at(W(24, 1, "mesure") - 0.4, FadeIn(q, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(24, 1, "atteindre") - 0.3, FadeIn(ci[1], shift=0.6 * (LEFT + DOWN)), rt=0.25); self.son("thud", 0.5)
        # 24.2 — refuser la manifestation empêche évidemment la fermeture de l'autoroute
        self.vid(S(24, 2) - 0.4)
        d = decision("Refusé", False, "DÉCISION", 1.45).move_to([-4.6, 0.2, 0]); ld = sous(d, "Refuser la manifestation", 22)
        r = route(7.0, 1.4).move_to([3.3, -0.2, 0]); fa = fl([-2.6, 0.2, 0], [-0.6, 0.2, 0], AMBRE, 9)
        cols = [CIEL, MENTHE, LILAS]
        vs = VGroup(*[voiture(0.9, cols[k]).move_to([1.2 + 2.0 * k, voie(r, k % 2) + 0.18, 0]) for k in range(3)])
        lo = VGroup(coche(True, 0.24), bandeau("L'autoroute reste ouverte", 22)).arrange(RIGHT, buff=0.15).move_to([3.3, -1.6, 0])
        self.at(S(24, 2) - 0.02, entre(d), FadeIn(ld), rt=0.3); self.son("plop")
        self.at(W(24, 2, "empêche") - 0.4, GrowArrow(fa), FadeIn(r, shift=0.2 * UP), rt=0.35); self.son("hop")
        self.at(W(24, 2, "fermeture") - 0.5, LaggedStart(*[FadeIn(v, shift=1.2 * RIGHT) for v in vs], lag_ratio=0.15), FadeIn(lo, shift=0.15 * UP), rt=0.5); self.son("hop", 0.6)
        # 24.3 — sur ce point, la mesure était apte
        tv = tampon_vert("Apte", 44).move_to([-1.6, 1.55, 0]); mq = self.sr.marque(0, "ok")
        self.at(W(24, 3, "apte") - 0.35, FadeIn(tv, scale=1.8), FadeIn(mq, scale=3), rt=0.3); self.son("ding")
        # 25.1 — la nécessité : une solution moins restrictive qui protège suffisamment les mêmes intérêts ?
        self.vid(S(25, 1) - 0.4)
        ec = echelle_mesures(2.4).move_to([-4.5, -0.7, 0])
        e1 = bandeau("Mesure plus douce", 20).next_to(ec, DOWN, buff=0.25).align_to(ec, LEFT).shift(0.5 * LEFT)
        q = question(["Une solution moins restrictive", "protège-t-elle aussi bien", "les mêmes intérêts ?"], 32).move_to([2.6, -0.4, 0])
        self.at(S(25, 1) - 0.05, FadeIn(ec[0], shift=0.2 * UP), *self.sr.aller(1), rt=0.3); self.son("plop")
        self.at(W(25, 1, "moins") - 0.5, FadeIn(q, scale=0.85), Create(ec[1]), FadeIn(e1), rt=0.4); self.son("ding")
        self.at(W(25, 1, "protège") - 0.2, ec[0][0].animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35)
        # 25.2 — c'est là que les difficultés commencent
        jj = au_pied(juges(3, 1.1, "perplexe"), 2.6, -2.85)
        pdg = panneau_danger(0.8).move_to([5.3, -2.3, 0])
        self.at(S(25, 2) - 0.05, q.animate.shift(0.75 * UP), FadeIn(jj, shift=0.2 * UP), rt=0.3); self.son("hop", 0.6)
        self.at(W(25, 2, "difficultés") - 0.35, FadeIn(pdg, scale=1.7), *[j.animate(rate_func=there_and_back).shift(0.08 * UP) for j in jj], rt=0.3); self.son("tic")
        # 26.1 — le programme prévoyait des concerts, des jeux et des activités pour enfants
        self.vid(S(26, 1) - 0.4)
        tp = puce("Le programme", 30).move_to([0, 1.6, 0])
        nn = VGroup(note_musique(1.3), note_musique(0.9, MENTHE)).arrange(RIGHT, buff=0.3)
        bb = VGroup(ballon(1.2), ballon(1.2, AMBRE), ballon(1.0, LILAS)).arrange(RIGHT, buff=0.15)
        ps = [mini(nn, "Des concerts", 4.0, 3.2, 26), mini(bb, "Des jeux", 4.0, 3.2, 26), mini(enfants(4, 0.95), "", 4.0, 3.2, 24, ["Des activités", "pour enfants"])]
        for k in range(3): ps[k].move_to([xs[k], -1.1, 0])
        self.at(S(26, 1) - 0.02, FadeIn(tp, scale=0.85), rt=0.3); self.son("plop")
        for k, m in enumerate(("concerts", "jeux", "activités")):
            self.at(W(26, 1, m) - 0.45, entre(ps[k]), rt=0.3); self.son("plop")
        # 26.2 — laisser circuler des voitures sur une voie, juste à côté des manifestants, aurait été trop dangereux
        self.vid(S(26, 2) - 0.4)
        jj = au_pied(juges(3, 1.15, "neutre"), -5.6, -2.2); ljj = sous(jj, "Les juges", 20)
        r = route(9.4, 2.0).move_to([2.2, -1.2, 0])
        self.at(S(26, 2) - 0.02, LaggedStart(*[entre(j) for j in jj], lag_ratio=0.12), FadeIn(ljj), FadeIn(r, shift=0.2 * UP), rt=0.4); self.son("hop")
        v1 = voiture(1.0, CIEL).move_to([-0.6, voie(r, 0) + 0.2, 0]); v2 = voiture(1.0, LILAS).move_to([2.6, voie(r, 0) + 0.2, 0]); v3 = voiture(1.0, MENTHE).move_to([5.4, voie(r, 0) + 0.2, 0])
        self.at(W(26, 2, "voitures") - 0.5, *[FadeIn(v, shift=1.4 * RIGHT) for v in (v1, v2, v3)], rt=0.45); self.son("hop")
        mm = au_pied(manif(3, 0.8, "content", 1), 0.6, voie(r, 1) - 0.42); en = au_pied(enfants(4, 0.55), 4.0, voie(r, 1) - 0.42)
        self.at(W(26, 2, "côté") - 0.5, entre(mm), entre(en), rt=0.35); self.son("plop")
        pdg = panneau_danger(1.3).move_to([0.2, 1.25, 0]); ld = puce("Trop dangereux", 30).move_to([3.3, 1.25, 0])
        self.at(W(26, 2, "trop") - 0.4, FadeIn(pdg, scale=1.7), FadeIn(ld, shift=0.15 * DOWN), *[v.animate(rate_func=there_and_back).shift(0.1 * RIGHT) for v in (v1, v2, v3)], rt=0.35); self.son("thud", 0.6)
        self.at(W(26, 2, "dangereux") - 0.3, *[j.animate(rate_func=there_and_back).shift(0.1 * DOWN) for j in jj], rt=0.25)
        # 26.3 — mais fallait-il pour autant tout refuser ?
        self.vid(S(26, 3) - 0.4, rt=0.2)
        q = question(["Fallait-il", "tout refuser ?"], 46).move_to([2.2, -0.3, 0])
        d = decision("Refusé", False, "DÉCISION", 1.7).move_to([-4.2, -0.3, 0])
        self.at(S(26, 3) + 0.1, FadeIn(d, scale=0.8), rt=0.3); self.son("plop")
        self.at(W(26, 3, "pour") - 0.3, FadeIn(q, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(26, 3, "tout") - 0.3, d.animate(rate_func=there_and_back).scale(1.12), rt=0.3)
        # 27.1 à 27.4 — une fermeture de quelques heures ; le giratoire de la Maladière ouvert ; un cortège seulement ; le dimanche
        self.vid(S(27, 1) - 0.4, rt=0.2)
        ta = puce("Des solutions moins restrictives ?", 28).move_to([0, 1.72, 0])
        x4 = [-5.4, -1.8, 1.8, 5.4]
        hh = VGroup(horloge(9, 1.0), fl([0.75, 0, 0], [1.45, 0, 0], CREME, 5), horloge(12, 1.0).move_to([2.2, 0, 0]))
        cal = VGroup(RoundedRectangle(corner_radius=0.1, width=1.9, height=1.5, fill_color=CREME, fill_opacity=1, stroke_width=0), Rectangle(width=1.9, height=0.42, fill_color=ENCRE, fill_opacity=1, stroke_width=0).shift(0.54 * UP), T("DIMANCHE", 16).shift(0.54 * UP), voiture(0.75, CIEL).shift(0.22 * DOWN))
        a4 = [mini(hh, "", 3.4, 3.1, 21, ["Fermer", "quelques heures"]), mini(giratoire(0.95), "", 3.4, 3.1, 21, ["Garder le giratoire", "de la Maladière ouvert"]),
              mini(manif(3, 0.85, "content", 1), "", 3.4, 3.1, 21, ["Seulement", "un cortège"]), mini(cal, "", 3.4, 3.1, 21, ["Le dimanche :", "trafic plus faible"])]
        for k in range(4): a4[k].move_to([x4[k], -1.05, 0])
        self.at(S(27, 1) + 0.1, FadeIn(ta, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(27, 1, "fermeture") - 0.5, entre(a4[0]), rt=0.3); self.son("plop")
        self.at(W(27, 2, "giratoire") - 0.6, entre(a4[1]), rt=0.3); self.son("plop")
        self.at(W(27, 3, "supprimer") - 0.4, entre(a4[2]), rt=0.3); self.son("plop")
        self.sursaut(W(27, 3, "cortège") - 0.15, a4[2])
        self.at(W(27, 4, "dimanche") - 0.5, entre(a4[3]), rt=0.3); self.son("plop")
        self.sursaut(W(27, 4, "faible") - 0.2, a4[3])
        # 28.1 — en 2022, le passage du Tour de France avait entraîné la fermeture du même secteur pendant plusieurs heures
        self.vid(S(28, 1) - 0.4)
        jj = au_pied(juges(3, 1.1, "neutre"), -5.6, -2.3); ljj = sous(jj, "Tribunal fédéral", 20)
        an = date_fr("Année", "2022").scale(0.9).move_to([-5.6, 0.9, 0])
        r = route(9.2, 1.7).move_to([2.3, -1.1, 0])
        self.at(S(28, 1) - 0.02, LaggedStart(*[entre(j) for j in jj], lag_ratio=0.12), FadeIn(ljj), FadeIn(r, shift=0.2 * UP), rt=0.4); self.son("hop")
        self.at(W(28, 1, "deux") - 0.4, entre(an, DOWN), rt=0.3); self.son("tic")
        cy = VGroup(*[cycliste(0.95, c_) for c_ in (MENTHE, AMBRE, LILAS, CIEL)]).arrange(RIGHT, buff=0.55)
        cy.move_to([2.0, r.get_center()[1] + 0.25, 0]); lc = puce("Passage du Tour de France", 24).move_to([2.3, 1.3, 0])
        self.at(W(28, 1, "passage") - 0.4, LaggedStart(*[FadeIn(c, shift=1.2 * RIGHT) for c in cy], lag_ratio=0.12), rt=0.5); self.son("hop")
        self.at(W(28, 1, "tour") - 0.3, FadeIn(lc, shift=0.15 * DOWN), rt=0.3)
        it = interdit(0.6).move_to([-1.6, 0.25, 0]); lf = bandeau("Même secteur fermé, plusieurs heures", 22).move_to([2.6, -2.45, 0])
        self.at(W(28, 1, "fermeture") - 0.45, FadeIn(it, scale=1.8), FadeIn(lf, shift=0.15 * UP), rt=0.3); self.son("thud", 0.5)
        self.at(W(28, 1, "plusieurs") - 0.3, cy.animate(rate_func=rate_functions.ease_in_out_sine).shift(1.5 * RIGHT), rt=0.9)
        # 28.2 — une fermeture était techniquement possible ; pas qu'il fallait forcément autoriser cette manifestation
        self.vid(S(28, 2) - 0.4)
        vg = vignette(-3.65, True, "Une fermeture est", "techniquement possible", 6.9, 4.4, -0.7, 23)
        rg = route(5.6, 1.1).move_to([-3.65, -1.7, 0]); ig = interdit(0.55).move_to([-5.6, -0.45, 0]); cg = VGroup(*[cycliste(0.7, c_) for c_ in (MENTHE, AMBRE)]).arrange(RIGHT, buff=0.5).move_to([-3.2, -1.55, 0])
        vd = vignette(3.65, False, "Il fallait forcément", "autoriser cette manifestation", 6.9, 4.4, -0.7, 23)
        dd = decision("Autorisée", True, "DÉCISION", 1.25).move_to([3.65, -1.4, 0]); ob = bandeau("Pas automatique", 22).next_to(dd, DOWN, buff=0.2)
        self.at(S(28, 2) - 0.02, FadeIn(vg.f), FadeIn(rg), FadeIn(ig), FadeIn(cg), rt=0.3)
        self.at(W(28, 2, "techniquement") - 0.45, FadeIn(vg.t, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        self.at(W(28, 2, "pas") - 0.3, FadeIn(vd.f), FadeIn(dd, scale=0.8), rt=0.3); self.son("plop")
        self.at(W(28, 2, "forcément") - 0.4, FadeIn(vd.t, shift=0.15 * DOWN), FadeIn(ob), dd.animate.set_opacity(0.6), rt=0.35); self.son("tic")
        # 28.3 — les autres solutions devaient être examinées concrètement
        self.vid(S(28, 3) - 0.4)
        ag = au_pied(agent(1.7, "decide"), -5.3, -2.3); lag = sous(ag, "Les autorités", 22)
        m4 = VGroup(*[RoundedRectangle(corner_radius=0.18, width=2.1, height=1.9, fill_color=ROUGE_3, fill_opacity=0.9, stroke_color=CREME, stroke_width=2.5) for _ in range(4)]).arrange(RIGHT, buff=0.3).move_to([2.0, -0.7, 0])
        i4 = [horloge(9, 1.0), giratoire(0.6), manif(3, 0.6, "content", 1), voiture(1.0, CIEL)]
        for k in range(4): i4[k].move_to(m4[k])
        lp = loupe(1.3).move_to(m4[0].get_corner(DR) + [-0.2, 0.15, 0]); pe = puce("À examiner concrètement", 30).move_to([2.0, 1.4, 0])
        self.at(S(28, 3) - 0.02, entre(ag), FadeIn(lag), FadeIn(m4), *[FadeIn(i) for i in i4], rt=0.35); self.son("plop")
        self.at(W(28, 3, "examinées") - 0.5, FadeIn(lp, scale=0.5), FadeIn(pe, shift=0.15 * DOWN), rt=0.3); self.son("tic")
        self.play(lp.animate(rate_func=rate_functions.ease_in_out_sine).move_to(m4[3].get_corner(DR) + [-0.2, 0.15, 0]), run_time=1.0)
        self.fin()
