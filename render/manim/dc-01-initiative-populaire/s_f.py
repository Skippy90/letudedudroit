from briques import *


def grille(lignes, l=7.4):
    """Un grand bulletin : une ligne par objet, deux cases OUI / NON. g.cases[i] = (case oui, case non)."""
    f = RoundedRectangle(corner_radius=0.12, width=l, height=0.95 * len(lignes) + 1.0, fill_color=CREME, fill_opacity=1, stroke_width=0)
    tete = VGroup(Rectangle(width=l, height=0.6, fill_color=ENCRE, fill_opacity=1, stroke_width=0), T("Bulletin de vote", 22)).align_to(f, UP); tete[1].move_to(tete[0])
    g = VGroup(f, tete); g.cases = []; g.rangs = []
    eo = T("OUI", 18, ENCRE).move_to(f.get_corner(UR) + [-2.0, -0.85, 0]); en = T("NON", 18, ENCRE).move_to(f.get_corner(UR) + [-0.8, -0.85, 0]); g.add(eo, en)
    for i, s in enumerate(lignes):
        y = f.get_top()[1] - 1.45 - 0.95 * i
        t = T(s, 24, ENCRE).move_to([0, y, 0]).align_to(f, LEFT).shift(0.35 * RIGHT)
        co = Square(0.5, color=ENCRE, stroke_width=3).move_to([eo.get_x(), y, 0]); cn = Square(0.5, color=ENCRE, stroke_width=3).move_to([en.get_x(), y, 0])
        g.add(t, co, cn); g.cases.append((co, cn)); g.rangs.append(t)
    return g


def marque(case, couleur=VERT_OK):
    return VGroup(Line(case.get_corner(UL) + [0.08, -0.08, 0], case.get_corner(DR) + [-0.08, 0.08, 0], color=couleur, stroke_width=8), Line(case.get_corner(UR) + [-0.08, -0.08, 0], case.get_corner(DL) + [0.08, 0.08, 0], color=couleur, stroke_width=8))


class F1(Ini):
    L0, L1 = 42, 51

    def construct(self):
        self.debut(2)
        # 42.1 — initiative valable : le Parlement peut lui opposer un contre-projet
        ini = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.72).move_to([-4.8, -0.2, 0]); ok = VGroup(coche(True, 0.28), bandeau("Valable", 22)).arrange(RIGHT, buff=0.15).next_to(ini, DOWN, buff=0.2)
        pa = batiment("Le Parlement", 1.2, 24, ic_parlement(1.0)).move_to([0, 1.9, 0])
        cp = feuille("Contre-projet", ["Art. …", "Autre texte"], 0.72).move_to([4.8, -0.2, 0])
        self.ap(S(42, 1) - 0.05, ini, rt=0.3); self.at(W(42, 1, "valable") - 0.3, FadeIn(ok, scale=0.8), rt=0.3); self.son("ding", 0.4)
        self.ap(W(42, 1, "Parlement") - 0.4, pa, rt=0.3)
        fa = fleche(pa.get_right() + [0.2, -0.4, 0], cp.get_top() + [0, 0.25, 0])
        self.at(W(42, 1, "contre") - 0.5, GrowArrow(fa), rt=0.25); self.play(entre(cp, LEFT), run_time=0.3); self.son("plop")
        vs = puce("face à", 26).move_to([0, -0.2, 0]); self.play(FadeIn(vs, scale=0.7), run_time=0.25)
        # 43.1 — une solution différente au même problème
        pb = puce("Le problème soulevé", 30).move_to([0, -2.3, 0])
        self.at(W(43, 1, "solution") - 0.4, FadeOut(vs), FadeOut(ok), FadeOut(fa), cp.animate(rate_func=there_and_back).scale(1.12), rt=0.4)
        f1 = fleche(pb.get_left() + [-0.1, 0.1, 0], ini.get_bottom() + [0.3, -0.25, 0], CREME); f2 = fleche(pb.get_right() + [0.1, 0.1, 0], cp.get_bottom() + [-0.3, -0.25, 0], CREME)
        self.at(W(43, 1, "problème") - 0.5, FadeIn(pb, shift=0.15 * UP), rt=0.3); self.play(GrowArrow(f1), GrowArrow(f2), run_time=0.35); self.son("hop")
        s1 = bandeau("Solution des initiants", 22).next_to(ini, UP, buff=0.15); s2 = bandeau("Solution des autorités", 22).next_to(cp, UP, buff=0.15)
        self.at(P(43, 1, 0.8), FadeIn(s1), FadeIn(s2), rt=0.3)
        # 44.1 — deux catégories : direct et indirect
        self.vider(S(44, 1) - 0.4, rt=0.3)
        t2 = puce("Deux contre-projets", 38).move_to([0, 2.6, 0])
        vA = cadre(-3.6, "Le contre-projet direct", 6.6, 4.2, -0.45, 27); vB = cadre(3.6, "Le contre-projet indirect", 6.6, 4.2, -0.45, 27)
        self.at(W(44, 1, "deux") - 0.3, FadeIn(t2, scale=0.85), rt=0.35)
        self.at(W(44, 1, "direct") - 0.6, FadeIn(vA, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(W(44, 1, "indirect") - 0.6, FadeIn(vB, shift=0.2 * UP), rt=0.35); self.son("plop")
        # 45 — le direct : une modification de la Constitution, votée en même temps que l'initiative
        cA = constit(None, 0.6).move_to([-5.0, -0.85, 0]); lA = bandeau("Modifie la Constitution", 21).next_to(cA, DOWN, buff=0.12)
        self.at(W(45, 1, "modification") - 0.5, FadeOut(t2), vB.animate.set_opacity(0.3), entre(cA), FadeIn(lA), rt=0.35); self.son("ding", 0.4)
        bA = VGroup(bulletin("Initiative", 0.95, ENCRE), bulletin("Contre-projet", 0.95, ENCRE)).arrange(DOWN, buff=0.15).move_to([-2.0, -0.75, 0])
        for b in bA: b[2].scale(0.55)
        lB = bandeau("Le même jour", 21).next_to(bA, DOWN, buff=0.12)
        self.at(W(45, 2, "même") - 0.5, entre(bA, LEFT), FadeIn(lB), rt=0.35); self.son("plop")
        # 46 — accepter l'un, l'autre, les deux (le double oui), ou rejeter les deux
        self.vider(S(46, 1) - 0.4, rt=0.3)
        gr = grille(["L'initiative", "Le contre-projet"], 7.0).move_to([-2.9, 0.35, 0])
        self.ap(S(46, 1) - 0.05, gr, rt=0.35)
        et = [bandeau("Seulement l'initiative", 24), bandeau("Seulement le contre-projet", 24), puce("Le double oui", 32), bandeau("Ou le double non", 24)]
        for e in et: e.move_to([3.9, 0.35, 0])
        def combi(a, b): return VGroup(marque(gr.cases[0][0 if a else 1], VERT_OK if a else ROUGE), marque(gr.cases[1][0 if b else 1], VERT_OK if b else ROUGE))
        m = combi(True, False); self.at(W(46, 1, "accepter") - 0.2, FadeIn(m), FadeIn(et[0]), rt=0.25); self.son("tic")
        m2 = combi(False, True); self.at(W(46, 1, "accepter", 2) - 0.2, FadeOut(m), FadeOut(et[0]), FadeIn(m2), FadeIn(et[1]), rt=0.25); self.son("tic")
        m3 = combi(True, True); self.at(W(46, 1, "accepter", 3) - 0.2, FadeOut(m2), FadeOut(et[1]), FadeIn(m3), rt=0.25); self.son("tic")
        self.at(W(46, 2, "double") - 0.3, FadeIn(et[2], scale=0.8), rt=0.3); self.son("ding")
        m4 = combi(False, False); self.at(W(46, 3, "rejeter") - 0.3, FadeOut(m3), FadeOut(et[2]), FadeIn(m4), FadeIn(et[3]), rt=0.25); self.son("tic")
        # 47.1 — la question subsidiaire
        qs = VGroup(RoundedRectangle(corner_radius=0.12, width=7.0, height=1.25, fill_color=CREME, fill_opacity=1, stroke_color=AMBRE, stroke_width=6),
                    VGroup(T("Question subsidiaire", 24, ROUGE), T("Si les deux sont acceptés : lequel préférez-vous ?", 20, ENCRE)).arrange(DOWN, buff=0.12)).next_to(gr, DOWN, buff=0.2)
        m5 = combi(True, True)
        self.at(W(47, 1, "question") - 0.4, FadeOut(m4), FadeOut(et[3]), FadeIn(qs, shift=0.2 * UP), rt=0.35); self.son("plop")
        ar = article("Art. 139b de la Constitution", 20).move_to([3.9, 0.35, 0])
        self.at(W(47, 1, "préfèrent") - 0.4, FadeIn(m5), FadeIn(ar), rt=0.3)
        self.sursaut(W(47, 1, "deux") - 0.2, qs)
        # 48 — l'indirect : en général une loi fédérale, sans toucher à la Constitution
        self.vider(S(48, 1) - 0.4, rt=0.3)
        ti = puce("Le contre-projet indirect", 38).move_to([0, 2.6, 0])
        self.at(S(48, 1) + 0.1, FadeIn(ti, scale=0.85), rt=0.35); self.son("thud", 0.4)
        lo = loi("Loi", "fédérale").scale(0.85).move_to([-3.4, -0.3, 0]); ll = sous(lo, "En général, une loi fédérale", 22)
        self.ap(P(48, 2, 0.5), lo, ll, rt=0.35, son="plop")
        co = constit(None, 0.85).move_to([3.4, -0.3, 0]); lc = sous(co, "La Constitution ne change pas", 22)
        self.at(W(48, 3, "préoccupations") - 0.5, lo.animate(rate_func=there_and_back).scale(1.08), rt=0.4)
        self.at(W(48, 3, "sans") - 0.3, entre(co, LEFT), FadeIn(lc), rt=0.35); self.play(co.animate.set_opacity(0.5), run_time=0.25)
        # 49.1 — pas sur le même bulletin
        self.vider(S(49, 1) - 0.4, rt=0.3)
        g2 = grille(["L'initiative"], 6.2).move_to([-3.5, 1.5, 0]); l2 = loi("Loi", "fédérale").scale(0.6).move_to([3.6, 1.6, 0]); h2 = bandeau("Hors du bulletin", 22).next_to(l2, DOWN, buff=0.15)
        self.ap(S(49, 1) - 0.05, g2, rt=0.3); self.at(W(49, 1, "même") - 0.4, entre(l2, LEFT), FadeIn(h2), rt=0.3); self.son("plop")
        # 49.2 — le comité peut retirer son initiative
        cm = groupe(3, 1.3, "neutre").move_to([-5.2, -1.4, 0]); i3 = feuille("Initiative populaire", ["Art. …"], 0.55).move_to([-2.2, -1.4, 0])
        self.at(W(49, 2, "comité") - 0.4, entre(cm), entre(i3), rt=0.35)
        tr = tampon("RETIRÉE", 28).move_to(i3.get_center() + [0.2, -0.2, 0])
        self.at(W(49, 2, "retirer") - 0.3, FadeIn(tr, scale=1.8), g2.animate.set_opacity(0.35), rt=0.25); self.son("thud", 0.6)
        ap = bandeau("Après l'adoption du contre-projet indirect", 21).next_to(i3, RIGHT, buff=0.9)
        self.at(W(49, 2, "adoption") - 0.4, FadeIn(ap, shift=0.15 * LEFT), l2.animate(rate_func=there_and_back).scale(1.12), rt=0.4)
        # 50.1 — un instrument de compromis
        self.vider(S(50, 1) - 0.4, rt=0.3)
        a = feuille("Initiative populaire", ["Art. …"], 0.6).move_to([-4.6, 0.2, 0]); b = feuille("Contre-projet", ["Art. …"], 0.6).move_to([4.6, 0.2, 0])
        self.ap(S(50, 1) - 0.05, a, rt=0.3); self.ap(P(50, 1, 0.12), b, d=LEFT, rt=0.3)
        cmp = puce("Un compromis", 44).move_to([0, 2.0, 0])
        self.at(W(50, 1, "compromis") - 0.5, a.animate.shift(2.7 * RIGHT), b.animate.shift(2.7 * LEFT), FadeIn(cmp, scale=0.6), rt=0.45); self.son("joie")
        self.sursaut(W(50, 1, "système"), cmp)
        self.fin()
