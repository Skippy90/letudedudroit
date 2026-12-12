from briques import *
from temps import E, M


class D1(Ini):
    L0, L1 = 29, 36

    def construct(self):
        self.debut(1); self.chap(2, "Référendum facultatif")
        o29 = carte_icone(vers(liste_sig(0.7, 5, 5), urne(1.1)), "Des signatures, puis un vote", 6.8, 3.2, 28).move_to([0, 0.1, 0])
        self.at(S(29, 1) + 0.1, FadeIn(o29, scale=0.85), rt=0.35); self.son("plop")
        self.at(S(30, 1) - 0.35, FadeOut(o29, shift=0.2 * UP), rt=0.25)
        # 30.1 — le Parlement adopte une nouvelle loi fédérale
        pa = ic_parlement(1.4).move_to([-5.0, 0.3, 0]); lpa = sous(pa, "Le Parlement", 24)
        lo = loi_f("Nouvelle", "loi", 0.85).move_to([-0.6, 0.3, 0])
        self.ap(W(30, 1, "Parlement") - 0.4, pa, lpa, rt=0.35, son="plop")
        f1 = fleche(pa.get_right() + [0.25, 0, 0], lo.get_left() + [-0.25, 0, 0])
        self.at(W(30, 1, "loi") - 0.5, GrowArrow(f1), entre(lo, LEFT), rt=0.35); self.son("ding")
        # 31.1 — certaines personnes estiment qu'elle ne devrait pas entrer en vigueur
        ci = trio(1.5, "perplexe").move_to([4.5, 0.1, 0]); lci = sous(ci, "Trois citoyens", 22)
        bu = bulle_pensee("Pas d'accord", 22).next_to(ci, UP, buff=0.15)
        self.at(W(31, 1, "personnes") - 0.4, LaggedStart(*[entre(b) for b in ci], lag_ratio=0.12), FadeIn(lci), rt=0.45)
        self.at(W(31, 1, "pas") - 0.4, FadeIn(bu, scale=0.7), rt=0.3); self.son("tic")
        # 31.2 — elles souhaitent que le peuple décide de l'accepter ou de la rejeter
        self.at(S(31, 2) - 0.35, FadeOut(VGroup(pa, lpa, f1, bu)), lo.animate.move_to([-5.2, 0.3, 0]), VGroup(ci, lci).animate.move_to([5.2, 0.1, 0]), rt=0.4)
        ur = urne(1.4).move_to([0, 1.0, 0]); lu = sous(ur, "Le peuple décide", 22)
        bs = VGroup(bulletin("OUI", 1.0), bulletin("NON", 1.0)).arrange(RIGHT, buff=0.5).move_to([0, -1.7, 0])
        self.at(W(31, 2, "peuple") - 0.4, entre(ur, DOWN), FadeIn(lu), rt=0.3); self.son("plop")
        self.at(W(31, 2, "accepter") - 0.35, entre(bs[0]), rt=0.25); self.at(W(31, 2, "rejeter") - 0.35, entre(bs[1]), rt=0.25); self.son("tic")
        self.play(glisser_bulletins(ur, list(ci)), run_time=0.9)
        # 32.1 — elles peuvent lancer un référendum facultatif
        self.vider(S(32, 1) - 0.4, rt=0.3)
        nm = puce("Le référendum facultatif", 46).move_to([0, 0.4, 0])
        g32 = trio(1.6, "decide").move_to([-2.6, -1.4, 0]); l32 = liste_sig(0.8, 5, 0).move_to([3.2, -1.3, 0])
        self.at(W(32, 1, "lancer") - 0.3, LaggedStart(*[entre(b) for b in g32], lag_ratio=0.1), rt=0.4)
        self.at(W(32, 1, "référendum") - 0.5, FadeIn(nm, scale=0.75), entre(l32, LEFT), rt=0.35); self.son("thud", 0.5)
        self.play(*[b.animate(rate_func=there_and_back).shift(0.18 * UP) for b in g32], tracer_signatures(l32, [0, 1]), run_time=0.6)
        # 33.1 — article 141 : 50 000 citoyens, dans les 100 jours
        self.at(S(33, 1) - 0.4, nm.animate.scale(0.6).move_to([0, 2.8, 0]), FadeOut(VGroup(g32, l32)), rt=0.35)
        ar = article("Art. 141 de la Constitution", 22).move_to([0, 1.85, 0])
        ls = liste_sig(0.85, 5, 5).move_to([-4.8, -0.35, 0]); n1 = puce("50 000 citoyens", 30).move_to([-1.2, 0.35, 0]); dv = bandeau("ayant le droit de vote", 22).next_to(n1, DOWN, buff=0.18)
        fr = frise_delai(2.6, 6.3, -0.2, "Publication", "100 jours", 22)
        self.at(W(33, 1, "article") - 0.3, FadeIn(ar, shift=0.15 * DOWN), rt=0.3)
        self.at(W(33, 1, "cinquante") - 0.5, entre(ls), rt=0.25)
        c_ = compteur_anime(self, [-1.2, 0.35, 0], 0, 50000, 0.8, 34); self.remove(c_); self.add(n1); self.son("ding")
        self.at(W(33, 1, "droit") - 0.3, FadeIn(dv, shift=0.1 * UP), rt=0.25)
        self.at(W(33, 1, "délai") - 0.5, FadeIn(fr.dep, scale=0.7), Create(fr.axe), rt=0.3); self.play(Create(fr.plein), FadeIn(fr.arr, scale=0.7), run_time=0.7); self.son("hop", 0.6)
        # 34.1 — ou huit cantons
        self.at(S(34, 1) - 0.4, FadeOut(VGroup(ls, dv, fr, ar)), n1.animate.move_to([-3.9, 1.4, 0]), rt=0.35)
        ou = T("ou", 34).move_to([0, 1.4, 0]); n2 = puce("8 cantons", 30).move_to([3.9, 1.4, 0])
        l1 = liste_sig(0.7, 5, 5).move_to([-3.9, -0.8, 0]); ca = carte_ch(4.4).move_to([3.9, -0.9, 0])
        self.at(S(34, 1) - 0.02, entre(l1), rt=0.3)
        self.at(W(34, 1, "huit") - 0.4, FadeIn(ou), FadeIn(n2, scale=0.8), FadeIn(ca, scale=0.85), rt=0.35); self.son("ding")
        huit = [22, 25, 24, 26, 10, 23, 21, 2]     # huit cantons pris pour l'exemple : aucun cas réel visé
        self.play(LaggedStart(*[ca.c[n].animate.set_fill(AMBRE) for n in huit], lag_ratio=0.12), run_time=0.9); self.son("hop", 0.6)
        ex = T("Huit cantons pris pour l'exemple", 16, CREME, False).set_opacity(0.85).next_to(ca, DOWN, buff=0.12); self.play(FadeIn(ex), run_time=0.2)
        # 35.1 — l'initiative : 100 000 signatures en dix-huit mois
        self.vider(S(35, 1) - 0.4, rt=0.3)
        vA = cadre(-3.65, "L'initiative populaire", 6.7, 4.4, -0.3, 26); vB = cadre(3.65, "Le référendum facultatif", 6.7, 4.4, -0.3, 26)
        pA = pile_listes(4, 0.4).move_to([-6.0, 0.45, 0]); a1 = T("100 000 signatures", 27).move_to([-2.85, 0.45, 0])
        cA = calendrier_jours(18, 0.72).move_to([-6.0, -1.4, 0]); a2 = T("18 mois", 27).move_to([-3.9, -1.4, 0])
        pB = pile_listes(2, 0.4).move_to([1.2, 0.45, 0]); b1 = T("50 000 signatures", 27).move_to([4.3, 0.6, 0])
        cB = calendrier_jours(100, 0.72).move_to([1.2, -1.4, 0]); b2 = T("100 jours", 27).move_to([3.3, -1.25, 0])
        self.at(S(35, 1) - 0.02, FadeIn(vA, shift=0.2 * UP), rt=0.3)
        self.at(W(35, 1, "cent") - 0.3, LaggedStart(*[entre(p) for p in pA], lag_ratio=0.2), FadeIn(a1, scale=0.8), rt=0.45); self.son("plop")
        self.at(W(35, 1, "dix") - 0.3, entre(cA, DOWN), FadeIn(a2, scale=0.8), rt=0.3); self.son("plop")
        # 35.2 — le référendum : moins de signatures, délai bien plus court
        self.at(S(35, 2) - 0.02, FadeIn(vB, shift=0.2 * UP), rt=0.3)
        m1 = bandeau("Moins de signatures", 20).next_to(b1, DOWN, buff=0.14); m2 = bandeau("Délai bien plus court", 20).next_to(b2, DOWN, buff=0.14).align_to(b2, LEFT)
        self.at(W(35, 2, "moins") - 0.3, LaggedStart(*[entre(p) for p in pB], lag_ratio=0.2), FadeIn(b1, scale=0.8), FadeIn(m1), rt=0.4); self.son("ding")
        self.at(W(35, 2, "délai") - 0.3, entre(cB, DOWN), FadeIn(b2, scale=0.8), FadeIn(m2), rt=0.3); self.son("ding")
        self.sursaut(E(35, 2) - 0.4, cA, cB)
        self.fin()


class D2(Ini):
    L0, L1 = 36, 42

    def construct(self):
        self.debut(2)
        # 36.1 — pourquoi cette différence ?
        q = question(["Pourquoi cette différence ?"], 40, 8.0).move_to([0, 0.5, 0])
        self.at(S(36, 1) - 0.02, FadeIn(q, scale=0.8), rt=0.35); self.son("plop")
        # 37.1 — le référendum ne propose pas un nouveau texte constitutionnel
        self.at(S(37, 1) - 0.4, q.animate.scale(0.55).move_to([0, 2.8, 0]), rt=0.35)
        nv = VGroup(page("Nouveau texte", ["Art. …", "Constitution"], taille=22).scale(0.8), bandeau("Proposer un nouveau texte", 22)).arrange(DOWN, buff=0.2).move_to([-3.8, 0.0, 0])
        self.ap(W(37, 1, "proposer") - 0.4, nv, rt=0.3, son="plop")
        bx = barre_x(nv[0], 9); self.at(W(37, 1, "nouveau") - 0.2, Create(bx), nv.animate.set_opacity(0.5), rt=0.3); self.son("tic")
        # 37.2 — il sert à demander un vote sur un acte déjà adopté
        ac = VGroup(loi_f("Acte", "adopté", 0.8), bandeau("Demander un vote sur un acte déjà adopté", 22)).arrange(DOWN, buff=0.2).move_to([3.5, 0.0, 0])
        ok = coche(True, 0.3).move_to(ac[0].get_corner(UR))
        self.ap(W(37, 2, "vote") - 0.5, ac, rt=0.3, son="plop"); self.at(W(37, 2, "déjà") - 0.3, FadeIn(ok, scale=0.5), rt=0.25); self.son("ding")
        # 38 à 40 — ce qui peut être soumis au référendum facultatif
        self.vider(S(38, 1) - 0.4, rt=0.3)
        tt = puce("Quels actes ?", 38).move_to([0, 2.75, 0])
        d1 = VGroup(loi_f("Loi", "fédérale", 0.8), bandeau("Les lois fédérales", 22)).arrange(DOWN, buff=0.2).move_to([-4.7, 0.1, 0])
        d2 = VGroup(page("Arrêté fédéral", ["Art. 1", "Art. 2"], l=3.6, taille=20).scale(0.95), bandeau("Certains arrêtés fédéraux", 22)).arrange(DOWN, buff=0.2).move_to([0, 0.1, 0])
        d3 = VGroup(traite("Traité", "international").scale(0.8), bandeau("Certains traités", 22)).arrange(DOWN, buff=0.2).move_to([4.7, 0.1, 0])
        self.at(S(38, 1) - 0.02, FadeIn(tt, scale=0.85), rt=0.3)
        self.ap(W(38, 1, "lois") - 0.4, d1, rt=0.3, son="plop")
        self.ap(W(39, 1, "arrêtés") - 0.4, d2, rt=0.3, son="plop")
        self.ap(W(39, 1, "traités") - 0.4, d3, rt=0.3, son="plop")
        ar = article("Art. 141 al. 1 de la Constitution", 22).move_to([0, -2.45, 0])
        self.at(W(39, 1, "conditions") - 0.4, FadeIn(ar, shift=0.15 * UP), rt=0.3)
        # 40.1 — par exemple : des accords contenant des règles de droit importantes
        self.at(S(40, 1) - 0.3, d1.animate.set_opacity(0.35), d2.animate.set_opacity(0.35), FadeOut(ar), rt=0.3)
        ex = bandeau("Par exemple : règles de droit importantes", 22).move_to([3.3, -2.45, 0])
        self.at(W(40, 1, "règles") - 0.4, FadeIn(ex, shift=0.15 * UP), rt=0.3); self.son("ding", 0.4)
        self.sursaut(W(40, 1, "référendum") - 0.2, d3)
        # 41.1 — pas contre une décision administrative, une ordonnance ou un jugement
        self.vider(S(41, 1) - 0.4, rt=0.3)
        tn = puce("Pas de référendum fédéral contre…", 34).move_to([0, 2.75, 0])
        ns = [VGroup(decision_admin(1.25), bandeau("Une décision administrative", 20)).arrange(DOWN, buff=0.2),
              VGroup(ordonnance(0.72), bandeau("Une ordonnance", 20)).arrange(DOWN, buff=0.2),
              VGroup(jugement(1.1), bandeau("Un jugement", 20)).arrange(DOWN, buff=0.2)]
        for n, x in zip(ns, (-4.7, 0, 4.7)): n.move_to([x, 0.3, 0])
        self.at(S(41, 1) - 0.02, FadeIn(tn, scale=0.85), rt=0.3)
        xs = []
        for k, m in enumerate(("décision", "ordonnance", "jugement")):
            self.ap(W(41, 1, m) - 0.4, ns[k], rt=0.25); x = pastille_non(ns[k][0], 0.32); xs.append(x); self.play(FadeIn(x, scale=1.8), run_time=0.2); self.son("tic")
        # 41.2 — l'acte doit appartenir à une catégorie soumise au référendum
        ct = VGroup(coche(True, 0.3), bandeau("L'acte doit appartenir à une catégorie prévue", 24)).arrange(RIGHT, buff=0.2).move_to([0, -2.3, 0])
        self.at(W(41, 2, "catégorie") - 0.6, FadeIn(ct, shift=0.15 * UP), rt=0.3); self.son("ding")
        self.fin()
