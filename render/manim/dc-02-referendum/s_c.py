from briques import *


def remplir(g, n, couleur=VERT_OK):
    an = []; tot = 0.0
    for c, p in g.cases:
        if tot + p > n + 1e-6: continue
        an.append(c.animate.set_fill(couleur, 1)); tot += p
    return an


class C1(Ini):
    L0, L1 = 17, 24

    def construct(self):
        self.debut(0); self.chap(1, "Référendum obligatoire")
        # 17.1 — commençons par le référendum obligatoire
        co = constit(None, 0.95).move_to([4.9, -0.1, 0])
        o17 = carte_icone(vers(constit(None, 0.6), urne(1.1)), "Le vote est automatique", 6.6, 3.2, 28).move_to([0, 0.1, 0])
        self.at(S(17, 1) + 0.1, FadeIn(o17, scale=0.85), rt=0.35); self.son("plop")
        self.at(S(18, 1) - 0.35, FadeOut(o17, shift=0.2 * UP), rt=0.25)
        # 18.1 — le Parlement souhaite modifier la Constitution
        pa = ic_parlement(1.5).move_to([-4.9, 0.1, 0]); lpa = sous(pa, "Le Parlement", 24)
        self.ap(W(18, 1, "Parlement") - 0.4, pa, lpa, rt=0.35, son="plop")
        self.at(W(18, 1, "Constitution") - 0.5, entre(co, LEFT), rt=0.35); self.son("ding")
        # 18.2 — il prépare un projet, en débat et l'adopte
        pr = page("Projet", ["Modification", "de la Constitution"], taille=22).scale(0.7).move_to([0, 1.3, 0])
        et = VGroup(VGroup(stylo(1.1), bandeau("Préparer", 20)).arrange(DOWN, buff=0.18), VGroup(VGroup(bulle_mot("Pour", "#BFE3C0"), bulle_mot("Contre", "#F2C14E", cote=-1)).arrange(RIGHT, buff=0.12), bandeau("Débattre", 20)).arrange(DOWN, buff=0.18), VGroup(tampon_vert("ADOPTÉ", 22), bandeau("Adopter", 20)).arrange(DOWN, buff=0.18)).arrange(RIGHT, buff=0.7, aligned_edge=DOWN).move_to([0.1, -1.45, 0])
        self.ap(W(18, 2, "projet") - 0.4, pr, et[0], rt=0.3, son="plop"); self.play(et[0][0].animate(rate_func=there_and_back).shift(0.25 * RIGHT + 0.1 * DOWN), run_time=0.3)
        self.at(W(18, 2, "débat") - 0.3, FadeIn(et[1][1]), LaggedStart(FadeIn(et[1][0][0], scale=0.4), FadeIn(et[1][0][1], scale=0.4), lag_ratio=0.5), rt=0.4); self.son("tic")
        ok = coche(True, 0.3).move_to(pr.get_corner(UR)); self.at(P(18, 2, 0.78), FadeIn(et[2][1]), FadeIn(et[2][0], scale=1.8), FadeIn(ok, scale=0.5), rt=0.25); self.son("thud", 0.5)
        # 19.1 — contrairement à une loi ordinaire : pas d'entrée en vigueur sur la seule décision du Parlement
        fa = fleche(pr.get_right() + [0.25, 0, 0], co.get_left() + [-0.25, 0.6, 0])
        self.at(W(19, 1, "modification") - 0.4, FadeOut(et), GrowArrow(fa), rt=0.3)
        st = VGroup(puce("Pas encore en vigueur", 30), bandeau("L'accord du Parlement ne suffit pas", 24)).arrange(DOWN, buff=0.2).move_to([0, -1.4, 0])
        bx = barre_x(Square(0.8).move_to(fa), 8)
        self.at(W(19, 1, "entrer") - 0.4, Create(bx), fa.animate.set_opacity(0.4), FadeIn(st[0], scale=0.8), rt=0.3); self.son("tic")
        self.at(W(19, 1, "simplement") - 0.3, FadeIn(st[1], shift=0.15 * UP), rt=0.3)
        # 20.1 — elle doit être soumise au peuple et aux cantons
        self.vider(S(20, 1) - 0.4, rt=0.3)
        ob = puce("Vote obligatoire", 40).move_to([0, 2.7, 0])
        pe = groupe(6, 1.15, "content").move_to([-3.7, 0.0, 0]); lpe = sous(pe, "Le peuple", 24)
        ca = carte_ch(4.6).move_to([3.7, 0.1, 0]); lca = bandeau("Les cantons", 24).move_to([3.7, -1.75, 0])
        self.at(W(20, 1, "doit") - 0.1, FadeIn(ob, scale=0.8), rt=0.3); self.son("thud", 0.5)
        self.at(W(20, 1, "peuple") - 0.35, LaggedStart(*[entre(b) for b in pe], lag_ratio=0.08), FadeIn(lpe), rt=0.45); self.son("plop")
        self.at(W(20, 1, "cantons") - 0.35, FadeIn(ca, scale=0.85), FadeIn(lca), rt=0.4); self.son("plop")
        # 21.1 — article 140, alinéa 1
        ar = article("Art. 140 al. 1 de la Constitution", 24).move_to([0, -2.5, 0])
        self.at(W(21, 1, "article") - 0.3, FadeIn(ar, shift=0.15 * UP), rt=0.3); self.son("ding", 0.4)
        self.at(P(21, 1, 0.55), glisser_bulletins(ca, list(pe), lag=0.1), colorer_cantons(ca, [1, 2, 22, 25, 24, 10, 26, 21, 23, 12, 13, 19, 3, 11]), rt=1.0); self.son("hop", 0.6)
        self.play(*[m.animate.set_fill(CREME) for n, m in ca.c.items()], run_time=0.3)
        # 22.1 — révisions constitutionnelles, et d'autres décisions importantes
        self.vider(S(22, 1) - 0.4, rt=0.3)
        tq = puce("Quand le vote est-il obligatoire ?", 34).move_to([0, 2.75, 0])
        c1 = VGroup(constit(None, 0.8), bandeau("Révisions de la Constitution", 22), T("projet du Parlement ou initiative populaire", 16, CREME, False)).arrange(DOWN, buff=0.14).move_to([-4.5, -0.25, 0])
        self.at(S(22, 1) - 0.02, FadeIn(tq, scale=0.85), rt=0.35)
        self.ap(W(22, 1, "révisions") - 0.4, c1, rt=0.3, son="plop")
        # 23.1 — adhésion à une organisation de sécurité collective ou à une communauté supranationale
        c2 = VGroup(traite("Organisation", "de sécurité collective").scale(0.82), bandeau("Adhésion", 22)).arrange(DOWN, buff=0.2).move_to([0.2, -0.1, 0])
        c3 = VGroup(traite("Communauté", "supranationale").scale(0.82), bandeau("Adhésion", 22)).arrange(DOWN, buff=0.2).move_to([4.7, -0.1, 0])
        self.at(W(22, 1, "également") - 0.3, c1.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35)
        self.ap(W(23, 1, "organisation") - 0.5, c2, rt=0.3, son="plop")
        self.ap(W(23, 1, "communauté") - 0.4, c3, rt=0.3, son="plop")
        self.sursaut(P(23, 1, 0.9), c2, c3)
        self.fin()


class C2(Ini):
    L0, L1 = 24, 29

    def construct(self):
        self.debut(1)
        # 24.1 — certaines lois urgentes sans base constitutionnelle, valables plus d'un an
        lu = loi_f("Loi", "urgente", 0.8).move_to([-5.1, 0.2, 0]); ec = eclair(0.9).move_to(lu.get_corner(UR) + [0.1, 0.0, 0])
        cs = VGroup(ligne_coche(False, "Pas de base dans la Constitution", None, 25), ligne_coche(True, "Valable plus d'un an", None, 25)).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0.3, 1.2, 0])
        ob = puce("Référendum obligatoire", 30).move_to([0.6, -0.6, 0])
        self.ap(W(24, 1, "lois") - 0.4, lu, rt=0.3, son="plop"); self.at(W(24, 1, "urgentes") - 0.3, FadeIn(ec, scale=0.5), rt=0.25); self.son("tic")
        self.at(W(24, 1, "obligatoire") - 0.4, FadeIn(ob, scale=0.8), rt=0.3); self.son("ding")
        self.at(W(24, 1, "base") - 0.4, entre(cs[0], RIGHT), rt=0.3); self.at(W(24, 1, "validité") - 0.4, entre(cs[1], RIGHT), rt=0.3)
        # 24.2 — elles entrent en vigueur avant la votation, qui a lieu dans l'année
        self.at(S(24, 2) - 0.4, FadeOut(cs), FadeOut(ob), VGroup(lu, ec).animate.scale(0.7).move_to([-5.7, 1.7, 0]), rt=0.35)
        fr = frise_delai(-3.4, 5.4, 0.3, "Entrée en vigueur", "Votation", 22); an = bandeau("Dans l'année", 22).move_to([1.0, 0.95, 0]); fr.plein.set_opacity(0)
        self.at(W(24, 2, "vigueur") - 0.5, FadeIn(fr.dep, scale=0.7), Create(fr.axe), rt=0.4); self.son("ding")
        u = urne(0.9).move_to([5.4, 1.45, 0])
        self.at(W(24, 2, "votation") - 0.4, FadeIn(fr.arr, scale=0.7), entre(u, DOWN), rt=0.3); self.son("plop")
        fr.plein.set_opacity(1); self.at(W(24, 2, "année") - 0.6, Create(fr.plein), FadeIn(an), rt=0.6)
        ar = article("Art. 140 al. 1 let. c et art. 165 de la Constitution", 20).move_to([0.6, -2.3, 0]); self.play(FadeIn(ar), run_time=0.3)
        # 25.1 — peuple et cantons : la double majorité
        self.vider(S(25, 1) - 0.4, rt=0.3)
        td = puce("La double majorité", 44).move_to([0, 2.7, 0])
        vA = cadre(-3.65, "La majorité des votants", 6.7, 4.2, -0.5, 26); vB = cadre(3.65, "La majorité des cantons", 6.7, 4.2, -0.5, 26)
        p25 = groupe(5, 1.3, "content").move_to([-3.4, -0.2, 0]); c25 = carte_ch(4.4).move_to([3.5, -0.1, 0]); et25 = T("et", 40).move_to([0.2, -0.1, 0])
        self.at(W(25, 1, "peuple") - 0.4, LaggedStart(*[entre(b) for b in p25], lag_ratio=0.08), rt=0.4); self.son("plop")
        self.at(W(25, 1, "cantons") - 0.4, FadeIn(et25), FadeIn(c25, scale=0.85), rt=0.35); self.son("plop")
        self.at(W(25, 1, "double") - 0.4, FadeIn(td, scale=0.8), *[b.animate(rate_func=there_and_back).shift(0.15 * UP) for b in p25], rt=0.35); self.son("thud", 0.5)
        self.at(S(26, 1) - 0.4, FadeOut(VGroup(p25, c25, et25)), rt=0.3)
        # 26.1 — la majorité des votants et la majorité des voix cantonales
        pe = groupe(6, 1.05, "content").move_to([-3.65, 0.25, 0])
        bo = barre_h(3.4, 0.5, VERT_OK).move_to([-6.3, -1.3, 0], aligned_edge=LEFT); bn = barre_h(2.5, 0.5, ROUGE).move_to([-6.3, -1.95, 0], aligned_edge=LEFT).set_stroke(CREME, 2)
        lo = T("OUI", 22).next_to(bo, RIGHT, buff=0.2); ln = T("NON", 22).next_to(bn, RIGHT, buff=0.2)
        self.at(W(26, 1, "votants") - 0.7, FadeIn(vA, shift=0.2 * UP), entre(pe), rt=0.35); self.son("plop")
        self.play(GrowFromEdge(bo, LEFT), GrowFromEdge(bn, LEFT), FadeIn(lo), FadeIn(ln), run_time=0.4)
        vx = voix_cantons(0.72).move_to([3.65, 0.0, 0]); t12 = bandeau("Au moins 12 voix sur 23", 22).move_to([3.65, -1.6, 0])
        self.at(W(26, 1, "voix") - 0.7, FadeIn(vB, shift=0.2 * UP), FadeIn(vx, scale=0.9), rt=0.35); self.son("plop")
        self.play(LaggedStart(*remplir(vx, 12), lag_ratio=0.05), FadeIn(t12), run_time=0.7); self.son("hop", 0.6)
        ar2 = article("Art. 142 al. 2 à 4 de la Constitution", 18).move_to([0, -3.0 + 0.32, 0])
        # 27.1 — une nuance importante
        self.vider(S(27, 1) - 0.4, rt=0.3)
        nu = puce("Une nuance", 40).move_to([0, 2.7, 0])
        self.at(S(27, 1) + 0.2, FadeIn(nu, scale=0.8), rt=0.3); self.son("tic")
        # 27.2 — article 140 alinéa 2 : la majorité du peuple suffit
        ar3 = article("Art. 140 al. 2 de la Constitution", 24).move_to([-3.3, 1.3, 0])
        p2 = groupe(5, 1.1, "content").move_to([-3.6, -0.7, 0]); sf = VGroup(coche(True, 0.3), bandeau("La majorité du peuple suffit", 24)).arrange(RIGHT, buff=0.2).next_to(p2, DOWN, buff=0.25)
        self.at(W(27, 2, "article") - 0.3, FadeIn(ar3, shift=0.15 * UP), rt=0.3); self.son("ding", 0.4)
        self.at(W(27, 2, "majorité") - 0.4, entre(p2), FadeIn(sf), rt=0.35); self.son("plop")
        # 27.3 — initiative pour la révision totale : le peuple vote d'abord sur le principe
        ini = page("Initiative populaire", ["Révision totale", "de la Constitution"], taille=22).scale(0.7).move_to([3.7, 1.0, 0])
        q = question(["Faut-il réviser", "toute la Constitution ?"], 24, 5.0).move_to([3.7, -1.2, 0])
        self.at(W(27, 3, "initiative") - 0.4, FadeIn(ini, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(27, 3, "principe") - 0.9, FadeIn(q, scale=0.85), rt=0.35); self.son("ding")
        # 28.1 — le référendum obligatoire n'exige pas toujours la double majorité
        self.vider(S(28, 1) - 0.4, rt=0.3)
        a = carte_icone(VGroup(groupe(3, 0.8), carte_ch(1.9)).arrange(RIGHT, buff=0.3), "Peuple et cantons", 5.6, 2.4, 24).move_to([-3.3, 0.75, 0]); b = carte_icone(groupe(4, 0.8), "Peuple seul", 5.6, 2.4, 24).move_to([3.3, 0.75, 0])
        la = bandeau("Art. 140 al. 1", 22).next_to(a, DOWN, buff=0.2); lb = bandeau("Art. 140 al. 2", 22).next_to(b, DOWN, buff=0.2)
        tr = puce("Obligatoire ≠ toujours double majorité", 34).move_to([0, 2.7, 0])
        self.at(S(28, 1) - 0.02, FadeIn(tr, scale=0.85), rt=0.35); self.son("plop")
        self.at(W(28, 1, "systématiquement") - 0.4, FadeIn(a, shift=0.2 * UP), FadeIn(la), FadeIn(b, shift=0.2 * UP), FadeIn(lb), rt=0.4)
        # 28.2 — identifier la catégorie
        lp = loupe(0.9).move_to([0, -1.35, 0]); ic = bandeau("Identifier la catégorie", 26).next_to(lp, DOWN, buff=0.2)
        self.at(W(28, 2, "identifier") - 0.3, FadeIn(lp, scale=0.5), FadeIn(ic), rt=0.3); self.son("ding")
        self.play(lp.animate.move_to(a.get_corner(DR)), run_time=0.5); self.play(lp.animate.move_to(b.get_corner(DL)), run_time=0.6)
        self.fin()
