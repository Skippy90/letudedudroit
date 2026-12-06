from briques import *
from temps import E, M


class H1(Ini):
    L0, L1 = 75, 81

    def construct(self):
        self.debut(3)
        # 75.1 — une particularité importante
        tt = puce("Une particularité : les lois urgentes", 36).move_to([0, 2.75, 0])
        self.at(W(75, 1, "particularité") - 0.4, FadeIn(tt, scale=0.85), rt=0.35); self.son("tic")
        # 76.1 — en principe : la loi n'entre en vigueur qu'après le délai référendaire
        lo = loi_f("Loi", "fédérale", 0.62).move_to([-5.5, 0.3, 0])
        fr = frise_delai(-3.3, 2.2, 0.3, "Publication", "Fin du délai", 20); ev = VGroup(coche(True, 0.3), bandeau("En vigueur", 22)).arrange(RIGHT, buff=0.15).move_to([5.0, 0.3, 0])
        pr = bandeau("En principe", 22).move_to([-0.55, 1.5, 0])
        self.ap(W(76, 1, "loi") - 0.4, lo, rt=0.3); self.play(FadeIn(pr), run_time=0.2)
        self.at(W(76, 1, "après") - 0.9, FadeIn(fr.dep, scale=0.7), Create(fr.axe), rt=0.3); self.play(Create(fr.plein), FadeIn(fr.arr, scale=0.7), run_time=0.6); self.son("hop", 0.6)
        fa = fleche([2.9, 0.3, 0], [3.7, 0.3, 0]); self.at(W(76, 1, "délai") - 0.1, GrowArrow(fa), FadeIn(ev, shift=0.15 * RIGHT), rt=0.3); self.son("ding")
        # 76.2 — et si un référendum aboutit : seulement après l'acceptation en votation
        u = VGroup(urne(0.85), bandeau("Si référendum : après le oui du peuple", 20)).arrange(RIGHT, buff=0.25).move_to([0.9, -1.9, 0])
        self.at(W(76, 2, "référendum") - 0.4, entre(u), rt=0.3); self.son("plop")
        self.sursaut(W(76, 2, "acceptation"), u)
        # 77.1 — les lois déclarées urgentes entrent en vigueur immédiatement (art. 165)
        self.vider(S(77, 1) - 0.4, garder=(tt,), rt=0.3)
        lu = loi_f("Loi", "urgente", 0.8).move_to([-4.6, 0.1, 0]); ec = eclair(0.9).move_to(lu.get_corner(UR) + [0.1, 0, 0])
        im = VGroup(coche(True, 0.36), puce("En vigueur immédiatement", 30)).arrange(RIGHT, buff=0.2).move_to([1.9, 0.7, 0])
        ar = article("Art. 165 de la Constitution", 22).move_to([1.9, -0.7, 0])
        self.ap(W(77, 1, "lois") - 0.4, lu, rt=0.3, son="plop"); self.at(W(77, 1, "urgentes") - 0.3, FadeIn(ec, scale=0.5), rt=0.25); self.son("tic")
        self.at(W(77, 1, "immédiatement") - 0.4, FadeIn(im, scale=0.85), rt=0.3); self.son("ding")
        self.at(W(77, 1, "article") - 0.3, FadeIn(ar, shift=0.15 * UP), rt=0.3)
        # 78 et 79 — deux cas, côte à côte
        self.vider(S(78, 1) - 0.4, garder=(tt,), rt=0.3)
        vA = cadre(-3.65, "Avec base constitutionnelle", 6.8, 4.5, -0.55, 24); vB = cadre(3.65, "Sans base constitutionnelle", 6.8, 4.5, -0.55, 24)
        def frise_u(x, titre_, qui, fin_):
            """Une loi urgente en image : en vigueur tout de suite, le vote dans l'année, et la fin faute de oui."""
            h = T(titre_, 24).move_to([x, -0.1, 0])
            y = -1.0; x0, x1 = x - 2.3, x + 1.9
            axe = Line([x0, y, 0], [x1, y, 0], color=AMBRE, stroke_width=9)
            dep = VGroup(eclair(0.5).move_to([x0, y + 0.45, 0]), Circle(0.14, fill_color=AMBRE, fill_opacity=1, stroke_width=0).move_to([x0, y, 0]), T("En vigueur", 17, CREME, False).move_to([x0 + 0.1, y - 0.38, 0]))
            an = bandeau("dans l'année", 17).move_to([(x0 + x1) / 2, y + 0.38, 0])
            ur = VGroup(urne(0.6).move_to([x1 + 0.45, y + 0.1, 0]), T(qui, 17, CREME, False).move_to([x1 + 0.2, y - 0.62, 0]))
            f_ = VGroup(sablier(0.5), T(fin_, 19, CREME, False)).arrange(RIGHT, buff=0.2).move_to([x, -2.3, 0])
            g = VGroup(h, axe, dep, an, ur, f_); g.h, g.axe, g.dep, g.an, g.ur, g.f = h, axe, dep, an, ur, f_; return g
        A = frise_u(-3.65, "Référendum facultatif", "Le peuple vote", "Sans oui : la loi s'arrête")
        Bq = frise_u(3.65, "Référendum obligatoire", "Peuple et cantons", "Sans double oui : elle s'arrête")
        d1 = bandeau("Plus d'un an", 20).move_to([-3.65, 0.5, 0]); d2 = bandeau("Plus d'un an", 20).move_to([3.65, 0.5, 0])
        # 78.1 — base constitutionnelle, plus d'un an : référendum facultatif
        self.at(W(78, 1, "base") - 0.4, FadeIn(vA, shift=0.2 * UP), rt=0.3); self.son("plop")
        self.at(W(78, 1, "plus") - 0.3, FadeIn(d1), rt=0.25); self.at(W(78, 1, "facultatif") - 0.5, FadeIn(A.h, scale=0.85), rt=0.3); self.son("ding")
        # 78.2 — le vote intervient après l'entrée en vigueur
        self.at(S(78, 2) - 0.02, FadeIn(A.dep, scale=0.7), rt=0.25); self.son("tic")
        self.at(W(78, 2, "après") - 0.5, Create(A.axe), FadeIn(A.an), rt=0.5); self.play(entre(A.ur, LEFT), run_time=0.3); self.son("plop")
        # 78.3 — pas acceptée dans l'année : elle cesse de produire effet
        self.at(W(78, 3, "dans") - 0.5, FadeIn(A.f, shift=0.1 * UP), rt=0.3); self.son("tic")
        self.sursaut(W(78, 3, "cesse"), A.f)
        # 79.1 — aucune base constitutionnelle : référendum obligatoire
        self.at(W(79, 1, "aucune") - 0.4, FadeIn(vB, shift=0.2 * UP), FadeIn(d2), VGroup(vA, A, d1).animate.set_opacity(0.4), rt=0.3); self.son("plop")
        vA.f.set_opacity(0.3)
        self.at(W(79, 1, "obligatoire") - 0.4, FadeIn(Bq.h, scale=0.85), rt=0.3); self.son("ding")
        # 79.2 — peuple et cantons doivent l'accepter dans l'année
        self.at(S(79, 2) - 0.02, FadeIn(Bq.dep, scale=0.7), Create(Bq.axe), FadeIn(Bq.an), rt=0.5)
        self.at(W(79, 2, "accepter") - 0.5, entre(Bq.ur, LEFT), rt=0.3); self.son("plop")
        self.at(W(79, 2, "sinon") - 0.3, FadeIn(Bq.f, shift=0.1 * UP), rt=0.3); self.son("tic")
        # 80.1 — des cas particuliers
        self.at(S(80, 1) - 0.3, VGroup(vA, A, d1).animate.set_opacity(1), rt=0.3); vA.f.set_opacity(0.75)
        self.sursaut(W(80, 1, "cas") - 0.2, vA, vB)
        # 80.2 — à retenir d'abord : obligatoire ou facultatif
        self.vider(S(80, 2) - 0.4, rt=0.3)
        rt_ = puce("À retenir d'abord", 34).move_to([0, 2.6, 0])
        a = carte_icone(vers(constit(None, 0.42), urne(0.8)), "Référendum obligatoire", 5.9, 2.8, 26).move_to([-3.4, -0.2, 0]); b = carte_icone(vers(liste_sig(0.5, 5, 5), urne(0.8)), "Référendum facultatif", 5.9, 2.8, 26).move_to([3.4, -0.2, 0])
        self.at(S(80, 2) - 0.02, FadeIn(rt_, scale=0.85), rt=0.3)
        self.at(S(80, 2) + 0.5, FadeIn(a, shift=0.2 * UP), FadeIn(b, shift=0.2 * UP), rt=0.4); self.son("plop")
        self.sursaut(W(80, 2, "retenez") - 0.2, rt_)
        self.at(W(80, 2, "obligatoire") - 0.3, a.ic.animate(rate_func=there_and_back).scale(1.15), rt=0.4); self.son("ding", 0.4)
        self.at(W(80, 2, "facultatif") - 0.3, b.ic.animate(rate_func=there_and_back).scale(1.15), rt=0.4); self.son("ding", 0.4)
        self.fin()


class I1(Ini):
    L0, L1 = 81, 89

    def construct(self):
        self.debut(3); self.chap(4, "À retenir")
        # 82.1 — initiative et référendum : deux instruments différents
        vA = cadre(-3.65, "L'initiative populaire", 6.8, 4.9, -0.35, 26); vB = cadre(3.65, "Le référendum", 6.8, 4.9, -0.35, 26)
        self.at(W(82, 1, "initiative") - 0.3, FadeIn(vA, shift=0.2 * UP), rt=0.3); self.son("plop")
        self.at(W(82, 1, "référendum") - 0.3, FadeIn(vB, shift=0.2 * UP), rt=0.3); self.son("plop")
        self.sursaut(W(82, 1, "différents"), vA.t, vB.t)
        # 83.1 — initiative : les citoyens demandent une modification de la Constitution
        c1 = groupe(3, 1.0, "content").move_to([-5.6, 0.3, 0]); k1 = constit(None, 0.5).move_to([-1.6, 0.35, 0])
        f1 = fleche(c1.get_right() + [0.2, 0, 0], k1.get_left() + [-0.2, 0, 0]); l1 = T("Modifier la Constitution", 22).move_to([-3.65, -1.1, 0])
        self.at(W(83, 1, "citoyens") - 0.4, entre(c1), rt=0.3); self.at(W(83, 1, "modification") - 0.4, GrowArrow(f1), entre(k1, LEFT), FadeIn(l1), rt=0.35); self.son("ding")
        # 84.1 — référendum facultatif : faire voter une loi adoptée par le Parlement
        c2 = groupe(3, 1.0, "content", 2).move_to([1.7, 0.3, 0]); k2 = loi_f("Loi", "adoptée", 0.42).move_to([4.0, 0.35, 0]); u2 = urne(0.75).move_to([6.0, 0.35, 0])
        l2 = T("Faire voter une loi déjà adoptée", 22).move_to([3.65, -1.1, 0])
        self.at(W(84, 1, "demandent") - 0.4, entre(c2), rt=0.3); self.at(W(84, 1, "loi") - 0.4, entre(k2, LEFT), rt=0.25)
        self.at(W(84, 1, "vote") - 0.4, entre(u2, LEFT), FadeIn(l2), rt=0.3); self.son("ding")
        # 85.1 — dans un cas : les citoyens prennent l'initiative
        m1 = bandeau("Avant : ils proposent", 22).move_to([-3.65, -1.85, 0])
        self.at(S(85, 1) - 0.3, VGroup(vB, c2, k2, u2, l2).animate.set_opacity(0.4), rt=0.3); vB.f.set_opacity(0.3)
        self.at(W(85, 1, "initiative") - 0.4, FadeIn(m1, shift=0.1 * UP), rt=0.3); self.son("plop")
        # 86.1 — dans l'autre : ils interviennent après l'adoption
        m2 = bandeau("Après : ils demandent un vote", 22).move_to([3.65, -1.85, 0])
        self.at(S(86, 1) - 0.3, VGroup(vB, c2, k2, u2, l2).animate.set_opacity(1), VGroup(vA, c1, k1, f1, l1, m1).animate.set_opacity(0.4), rt=0.3); vB.f.set_opacity(0.75); vA.f.set_opacity(0.3)
        self.at(W(86, 1, "après") - 0.4, FadeIn(m2, shift=0.1 * UP), rt=0.3); self.son("plop")
        self.at(W(86, 1, "peuple") - 0.3, glisser_bulletins(u2, list(c2), 0.7), rt=0.8)
        # 87.1 — révision constitutionnelle : référendum obligatoire, sans signatures
        self.vider(S(87, 1) - 0.4, rt=0.3)
        # Entonnoir (demande de l'autrice, 6 décembre 2026) : deux façons de proposer, un seul vote, automatique.
        tq = puce("Qui propose ? Qui décide ?", 32).move_to([0, 2.8, 0])
        pa = ic_parlement(0.95).move_to([-4.9, 1.45, 0]); lpa = T("Le Parlement propose", 20).next_to(pa, DOWN, buff=0.15)
        ci = groupe(3, 0.95, "content", 1).move_to([-5.5, -1.25, 0]); li = liste_sig(0.4, 5, 5).next_to(ci, RIGHT, buff=0.2)
        lci = VGroup(T("Des citoyens proposent", 20), T("Initiative populaire · 100 000 signatures", 16, CREME, False)).arrange(DOWN, buff=0.08).next_to(VGroup(ci, li), DOWN, buff=0.15)
        k3 = constit(None, 0.62).move_to([0.5, 0.1, 0]); lk = bandeau("Modification de la Constitution", 18).next_to(k3, DOWN, buff=0.15)
        f1 = fleche(pa.get_right() + [0.25, -0.1, 0], k3.get_left() + [-0.25, 0.5, 0]); f2 = fleche(li.get_right() + [0.25, 0.1, 0], k3.get_left() + [-0.25, -0.5, 0])
        u3 = urne(1.25).move_to([5.2, 0.75, 0]); f3 = fleche(k3.get_right() + [0.25, 0.2, 0], u3.get_left() + [-0.3, 0, 0])
        lu = VGroup(puce("Référendum obligatoire", 22), T("Vote automatique", 20), T("du peuple et des cantons", 18, CREME, False)).arrange(DOWN, buff=0.1).next_to(u3, DOWN, buff=0.2)
        ar87 = article("Art. 140 al. 1 de la Constitution", 18).move_to([1.4, -2.55, 0])
        self.at(S(87, 1) - 0.02, FadeIn(tq, scale=0.85), entre(k3), FadeIn(lk), rt=0.35); self.son("plop")
        self.at(W(87, 1, "modification") - 0.2, entre(pa, RIGHT), FadeIn(lpa), GrowArrow(f1), rt=0.4); self.son("hop", 0.6)
        self.at(W(87, 1, "doit") - 0.4, entre(ci, RIGHT), entre(li, RIGHT), FadeIn(lci), GrowArrow(f2), rt=0.4); self.son("hop", 0.6)
        self.at(W(87, 1, "soumise") - 0.3, GrowArrow(f3), entre(u3, LEFT), rt=0.35); self.son("plop")
        self.at(W(87, 1, "référendum") - 0.4, FadeIn(lu, shift=0.15 * UP), FadeIn(ar87), rt=0.35); self.son("ding")
        self.at(W(87, 1, "sans") - 0.3, glisser_bulletins(u3, [u3.get_top() + [-1.3, 1.0, 0], u3.get_top() + [0.9, 1.2, 0]]), k3.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.9)
        # 87.2 — une initiative aboutit, elle aussi, à un vote obligatoire du peuple et des cantons (phrase ajoutée le 6 décembre 2026)
        c2a = SurroundingRectangle(VGroup(ci, li, lci), color=AMBRE, stroke_width=5, buff=0.14, corner_radius=0.15)
        self.at(W(87, 2, "initiative") - 0.3, Create(c2a), *[b.animate(rate_func=there_and_back).shift(0.15 * UP) for b in ci], rt=0.45); self.son("plop")
        self.at(W(87, 2, "aboutit") - 0.2, f2.animate(rate_func=there_and_back).set_stroke(width=12), k3.animate(rate_func=there_and_back).scale(1.08), rt=0.5)
        self.at(W(87, 2, "vote") - 0.4, f3.animate(rate_func=there_and_back).set_stroke(width=12), u3.animate(rate_func=there_and_back).scale(1.1), rt=0.5); self.son("ding")
        self.at(W(87, 2, "peuple") - 0.2, glisser_bulletins(u3, [u3.get_top() + [-1.2, 1.0, 0], u3.get_top() + [0.8, 1.2, 0], u3.get_top() + [-0.3, 1.4, 0]]), lu.animate(rate_func=there_and_back).shift(0.1 * UP), rt=0.9)
        # 87.3 — la différence, c'est qui propose : les citoyens, ou le Parlement
        tq2 = puce("La différence : qui propose", 32).move_to(tq)
        c2b = SurroundingRectangle(VGroup(pa, lpa), color=AMBRE, stroke_width=5, buff=0.14, corner_radius=0.15)
        self.at(S(87, 3) - 0.02, FadeOut(tq, shift=0.15 * UP), FadeIn(tq2, shift=0.15 * UP), FadeOut(c2a), rt=0.35); self.son("tic")
        self.at(W(87, 3, "citoyens") - 0.3, FadeIn(c2a), *[b.animate(rate_func=there_and_back).shift(0.15 * UP) for b in ci], rt=0.35); self.son("plop")
        self.at(W(87, 3, "parlement") - 0.3, Create(c2b), pa.animate(rate_func=there_and_back).scale(1.08), rt=0.4); self.son("plop")
        # 88.1 — ces mécanismes se complètent
        self.vider(S(88, 1) - 0.4, rt=0.3)
        ts = [carte_icone(ic, x, 4.3, 2.2, 22) for ic, x in ((vers(groupe(2, 0.7), constit(None, 0.32)), "Initiative populaire"), (vers(constit(None, 0.32), urne(0.6)), "Référendum obligatoire"), (vers(liste_sig(0.36, 5, 5), urne(0.6)), "Référendum facultatif"))]
        for t, x in zip(ts, (-4.7, 0, 4.7)): t.move_to([x, 1.45, 0])
        self.at(S(88, 1) - 0.02, LaggedStart(*[FadeIn(t, shift=0.2 * UP) for t in ts], lag_ratio=0.25), rt=0.6); self.son("plop")
        # 88.2 — le peuple participe à plusieurs étapes de l'élaboration du droit
        ch = Line([-5.8, -0.9, 0], [5.8, -0.9, 0], color=CREME, stroke_width=6); pe = groupe(5, 1.0, "content").move_to([0, -2.0, 0])
        rep = VGroup(*[Circle(0.15, fill_color=AMBRE, fill_opacity=1, stroke_width=0).move_to([x, -0.9, 0]) for x in (-4.7, 0, 4.7)])
        self.at(W(88, 2, "peuple") - 0.4, entre(pe), rt=0.3)
        self.at(W(88, 2, "étapes") - 0.5, Create(ch), LaggedStart(*[FadeIn(r, scale=0.3) for r in rep], lag_ratio=0.3), rt=0.6); self.son("hop")
        self.fin()


class J1(Ini):
    L0, L1 = 89, 95

    def construct(self):
        self.debut(4)
        # 89.1 — cinq éléments à retenir
        tt = puce("Cinq choses à retenir", 40).move_to([0, 2.75, 0])
        self.at(W(89, 1, "cinq") - 0.4, FadeIn(tt, scale=0.85), rt=0.35); self.son("ding")
        donnees_ = [(urne(1.0), ["Un vote", "du peuple", "sur une décision"]),
                    (constit(None, 0.5), ["Obligatoire", "automatique,", "selon la Constitution"]),
                    (vers(liste_sig(0.4, 5, 5), calendrier_jours(100, 0.5)), ["Facultatif", "50 000 citoyens", "ou 8 cantons"]),
                    (VGroup(groupe(3, 0.7), carte_ch(1.5)).arrange(RIGHT, buff=0.15), ["Les majorités", "peuple seul, ou", "peuple et cantons"]),
                    (VGroup(bulletin("OUI", 0.6), bulletin("NON", 0.6)).arrange(RIGHT, buff=0.12), ["S'il aboutit", "le peuple", "décide"])]
        cs = VGroup()
        for k, (ic, lg) in enumerate(donnees_):
            c = carte_icone(ic, "", 2.52, 3.9, 19, lg)
            n = VGroup(Circle(0.3, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 26, ROUGE)).move_to(c.f.get_corner(UL) + [0.12, -0.12, 0])
            c.add(n); c.n = n; cs.add(c)
        cs.arrange(RIGHT, buff=0.14).move_to([0, -0.45, 0])
        inst = [S(90, 1), S(91, 1), S(92, 1), S(93, 1), S(94, 1)]
        for k in range(5):
            self.at(inst[k] + 0.15, FadeIn(cs[k], shift=0.3 * UP, scale=0.9), rt=0.35); self.son("plop")
            self.play(cs[k].ic.animate(rate_func=there_and_back).scale(1.12), run_time=0.35)
            fin_k = (inst[k + 1] if k < 4 else E(94)) - 0.6
            t = inst[k] + 3.4
            while t < fin_k:
                self.sursaut(t, cs[k].ic, h=0.1); t += 3.4
        self.at(E(94) - 0.4, LaggedStart(*[c.ic.animate(rate_func=there_and_back).shift(0.12 * UP) for c in cs], lag_ratio=0.15), rt=0.4)
        self.fin()
