from briques import *


class A(Ini):
    L0, L1 = 1, 7

    def ouverture(self):
        """Logo de la chaîne, puis la carte de la Suisse dans laquelle on entre (demandes de l'autrice, 4 décembre 2026)."""
        self._sons = []
        cam = self.camera.frame; cam.set(width=1.1125 * config.frame_width); cam.move_to([0, -0.45, 0])
        f0 = Rectangle(width=20, height=12, stroke_width=0, fill_color=ROUGE, fill_opacity=1).move_to([0, -0.45, 0]); self.add(f0)
        sy = symbole(1.0).move_to([0, 0.75, 0]); nom = T("L’étude du droit", 64, WHITE).move_to([0, -1.95, 0])
        sg = T("Le droit suisse, une notion à la fois.", 26, WHITE, False).next_to(nom, DOWN, buff=0.3)
        self.wait(0.15)
        for k in (2, 1, 0):
            self.play(FadeIn(sy.etages[k], shift=0.25 * UP), run_time=0.22); self.son("plop", 0.6)
        self.play(Create(sy.toit), run_time=0.3); self.son("ding", 0.6)
        self.play(FadeIn(nom, shift=0.15 * UP), run_time=0.35)
        self.play(FadeIn(sg), run_time=0.3)
        self.wait(0.75)
        ch = carte_ch(7.6).move_to([0, -0.35, 0])
        self.play(FadeOut(VGroup(sy, nom, sg), shift=0.3 * UP), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(ch.c[n], scale=0.6) for n in sorted(ch.c)], lag_ratio=0.03), FadeIn(ch.lacs), run_time=0.9); self.son("hop", 0.6)
        self.play(ch.animate(rate_func=there_and_back).scale(1.04), run_time=0.5)
        self.wait(0.35)
        cible = ch.c[2].get_center()      # on entre par le canton de Berne, au centre de la carte
        self.son("souffle", 1.0)
        self.play(ch.animate(rate_func=rate_functions.ease_in_cubic).scale(16, about_point=cible).shift(np.array([0, -0.45, 0]) - cible), run_time=1.25)
        self.remove(f0); self.debut(); self.add(ch)
        self.play(FadeOut(ch), run_time=0.35); self.remove(ch)

    def construct(self):
        self.ouverture()
        # 1.1 — 100 000 signatures peuvent faire voter tout le pays sur une modification de la Constitution
        ch = carte_ch(3.3).move_to([-5.1, 0.75, 0])
        ls = liste_sig(0.85, 5, 5).move_to([-1.55, 0.75, 0]); n1 = puce("100 000 signatures", 30).next_to(ls, DOWN, buff=0.22)
        ur = urne(1.25).move_to([2.0, 0.6, 0]); lu = sous(ur, "Tout le pays vote", 22)
        co = constit(None, 0.72).move_to([5.3, 0.7, 0])
        VGroup(ch, ls, n1, ur, lu, co).scale(1.18).move_to([0, -0.15, 0])
        self.ap(S(1, 1) - 0.05, ch, rt=0.4)
        self.ap(W(1, 1, "signatures") - 0.5, ls, rt=0.35, son="plop"); self.play(FadeIn(n1, scale=0.8), run_time=0.3)
        f1 = fleche(ls.get_right() + [0.2, 0, 0], ur.get_left() + [-0.2, 0.1, 0])
        self.at(W(1, 1, "voter") - 0.45, GrowArrow(f1), rt=0.25); self.play(entre(ur), FadeIn(lu), run_time=0.35); self.son("hop")
        f2 = fleche(ur.get_right() + [0.25, 0.1, 0], co.get_left() + [-0.2, 0, 0])
        self.at(W(1, 1, "modification") - 0.4, GrowArrow(f2), rt=0.25); self.play(entre(co, LEFT), run_time=0.35); self.son("ding")
        # 2.1 — pas besoin d'être élu, pas besoin de siéger au Parlement
        self.vider(S(2, 1) - 0.4, rt=0.3)
        pa = ic_parlement(1.5).move_to([3.9, -0.7, 0]); lpa = sous(pa, "Le Parlement", 24)
        c1 = cit(1, 2.0, "content").move_to([-4.4, -0.3, 0])
        t1 = tuile("Pas besoin d'être élu", CREME, 4.6, 0.8, 26).move_to([-0.3, 2.4, 0])
        t2 = tuile("Pas besoin de siéger au Parlement", CREME, 6.4, 0.8, 26).next_to(t1, DOWN, buff=0.2, aligned_edge=LEFT)
        self.ap(S(2, 1) - 0.05, c1, t1, rt=0.35, son="plop")
        self.ap(W(2, 1, "siéger") - 0.35, t2, pa, lpa, rt=0.35)
        bx = VGroup(Line(pa.get_corner(UL), pa.get_corner(DR), color=ENCRE, stroke_width=9), Line(pa.get_corner(UR), pa.get_corner(DL), color=ENCRE, stroke_width=9))
        self.play(Create(bx), pa.animate.set_opacity(0.45), run_time=0.3); self.son("tic")
        # 2.2 — une idée, un texte, des citoyens prêts à signer
        self.at(S(2, 2) - 0.4, *[FadeOut(m) for m in (pa, lpa, bx, t1, t2)], c1.animate.move_to([-5.3, -0.7, 0]), rt=0.3)
        am = ampoule(1.3).move_to([-2.3, 0.1, 0]); la = sous(am, "Une idée", 24)
        tx = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.8).move_to([1.3, 0.05, 0]); lt = sous(tx, "Un texte", 24)
        gc = groupe(3, 1.6, "content", 2).move_to([5.2, -0.1, 0]); lg = sous(gc, "Des citoyens prêts à signer", 22)
        self.ap(W(2, 2, "idée") - 0.35, am, la, rt=0.3, son="ding")
        self.ap(W(2, 2, "texte") - 0.35, tx, lt, rt=0.3, son="plop")
        self.ap(W(2, 2, "citoyens") - 0.35, gc, lg, rt=0.35, son="hop")
        # 3.1 — ainsi est née la treizième rente AVS
        self.vider(S(3, 1) - 0.4, rt=0.3)
        ini = feuille("Initiative populaire", ["Pour une 13e rente AVS"], 0.95, 26).move_to([0, 1.75, 0])
        self.at(S(3, 1), FadeIn(ini, scale=0.85), rt=0.4); self.son("plop")
        # 3.2 — ni du Conseil fédéral ni du Parlement
        cf = batiment("Conseil fédéral", 1.25, 22, ic_gouvernement(1.0)).move_to([-4.6, -1.1, 0]); pl = batiment("Parlement", 1.25, 22, ic_parlement(1.0)).move_to([4.6, -1.1, 0])
        self.ap(W(3, 2, "Conseil") - 0.4, cf, rt=0.3)
        x1 = VGroup(Line(cf.b.get_corner(UL), cf.b.get_corner(DR), color=ENCRE, stroke_width=9), Line(cf.b.get_corner(UR), cf.b.get_corner(DL), color=ENCRE, stroke_width=9))
        self.play(Create(x1), run_time=0.25); self.son("tic")
        self.ap(W(3, 2, "Parlement") - 0.4, pl, rt=0.3)
        x2 = VGroup(Line(pl.b.get_corner(UL), pl.b.get_corner(DR), color=ENCRE, stroke_width=9), Line(pl.b.get_corner(UR), pl.b.get_corner(DL), color=ENCRE, stroke_width=9))
        self.play(Create(x2), run_time=0.25); self.son("tic")
        # 3.3 — le peuple et les cantons l'ont acceptée dans les urnes
        u2 = urne(1.3).move_to([0, -1.45, 0]); ok = VGroup(coche(True, 0.36), bandeau("Acceptée par le peuple et les cantons", 23)).arrange(RIGHT, buff=0.2).move_to([0, 0.3, 0])
        self.at(S(3, 3) - 0.3, *[m.animate.set_opacity(0.3) for m in (cf, pl, x1, x2)], entre(u2), rt=0.35); self.son("hop")
        self.at(W(3, 3, "acceptée") - 0.35, FadeIn(ok, scale=0.85), rt=0.35); self.son("joie")
        # 3.4 — ce mécanisme porte un nom
        self.vider(S(3, 4) - 0.4, rt=0.3)
        nm = puce("L'initiative populaire", 54).move_to([0, 0.6, 0])
        self.at(W(3, 4, "initiative") - 0.35, FadeIn(nm, scale=0.7), rt=0.4); self.son("thud", 0.5)
        # 4.1 — les citoyens proposent eux-mêmes une modification de la Constitution
        self.at(S(4, 1) - 0.4, nm.animate.scale(0.5).move_to([0, 2.75, 0]), rt=0.35)
        g1 = groupe(3, 1.5, "content").move_to([-4.9, -0.4, 0]); l1 = sous(g1, "Les citoyens", 22)
        in2 = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.62).move_to([-0.2, -0.3, 0])
        c2 = constit(None, 0.78).move_to([4.9, -0.3, 0]); l2 = sous(c2, "La Constitution fédérale", 22)
        self.ap(S(4, 1), g1, l1, rt=0.35)
        fa = fleche(g1.get_right() + [0.2, 0, 0], in2.get_left() + [-0.2, 0, 0])
        self.at(W(4, 1, "proposer") - 0.4, GrowArrow(fa), rt=0.25); self.play(entre(in2), run_time=0.3); self.son("plop")
        fb = fleche(in2.get_right() + [0.2, 0, 0], c2.get_left() + [-0.2, 0, 0])
        self.at(W(4, 1, "modification") - 0.4, GrowArrow(fb), rt=0.25); self.play(entre(c2, LEFT), FadeIn(l2), run_time=0.35); self.son("ding")
        # 4.2 — entre la première idée et la votation : toute une procédure
        self.vider(S(4, 2) - 0.4, rt=0.3)
        noms = ["L'idée", "Les signatures", "Le Parlement", "La votation"]; xs = [-5.2, -1.75, 1.75, 5.2]
        ics = [ampoule(0.8), liste_sig(0.5, 5, 5), ic_parlement(0.9), urne(0.95)]
        pts = VGroup(*[VGroup(i.move_to([x, 0.75, 0]), bandeau(n, 22).move_to([x, -0.75, 0])) for i, n, x in zip(ics, noms, xs)])
        pts.scale(1.15).move_to([0, -0.2, 0])
        ligne = Line([-6.2, -1.75, 0], [6.2, -1.75, 0], color=CREME, stroke_width=6)
        self.ap(S(4, 2), pts[0], rt=0.3)
        self.at(W(4, 2, "votation") - 0.4, FadeIn(pts[3], shift=0.2 * UP), rt=0.3); self.son("plop")
        self.at(W(4, 2, "toute") - 0.3, Create(ligne), LaggedStart(entre(pts[1]), entre(pts[2]), lag_ratio=0.4), rt=0.7); self.son("hop")
        # 5 — les quatre questions
        self.vider(S(5, 1) - 0.4, rt=0.3)
        qs = [question(["Qui peut lancer", "une initiative ?"], 28, 6.0), question(["Pourquoi", "100 000 signatures ?"], 28, 6.0),
              question(["Quel rôle pour le Conseil", "fédéral et le Parlement ?"], 28, 6.0), question(["Peut-elle être refusée", "avant le vote ?"], 28, 6.0)]
        for q, pos in zip(qs, ([-3.4, 1.75, 0], [3.4, 1.75, 0], [-3.4, -0.85, 0], [3.4, -0.85, 0])): q.move_to(pos)
        for k in range(4):
            self.at(S(5, k + 1) - 0.05, FadeIn(qs[k], scale=0.85), rt=0.35); self.son("plop" if k < 3 else "ding")
        self.sursaut(P(5, 4, 0.6), qs[3])
        # 6.1 — aujourd'hui : les étapes, de la création à l'entrée en vigueur
        self.vider(S(6, 1) - 0.4, rt=0.3)
        tt = puce("L'initiative populaire fédérale", 42).move_to([0, 2.3, 0])
        d1 = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.55).move_to([-5.2, -0.5, 0]); e1 = sous(d1, "La création", 22)
        c3 = constit(None, 0.72).move_to([5.2, -0.4, 0]); e3 = sous(c3, "L'entrée en vigueur", 22)
        ch2 = Line(d1.get_right() + [0.3, 0, 0], c3.get_left() + [-0.3, 0, 0], color=CREME, stroke_width=6)
        rep = VGroup(*[Circle(0.13, fill_color=CREME, fill_opacity=1, stroke_width=0).move_to(ch2.point_from_proportion(a)) for a in (0.25, 0.5, 0.75)])
        self.at(S(6, 1), FadeIn(tt, scale=0.85), rt=0.4)
        self.ap(W(6, 1, "étapes") - 0.4, d1, rt=0.3); self.play(Create(ch2), LaggedStart(*[FadeIn(r, scale=0.3) for r in rep], lag_ratio=0.3), run_time=0.7); self.son("hop")
        self.at(W(6, 1, "création") - 0.3, FadeIn(e1), rt=0.3)
        bille = Circle(0.2, fill_color=AMBRE, fill_opacity=1, stroke_width=0).move_to(ch2.get_start())
        self.at(W(6, 1, "éventuelle") - 0.9, FadeIn(bille), rt=0.15); self.play(bille.animate.move_to(ch2.get_end()), run_time=0.9)
        self.play(entre(c3, LEFT), FadeIn(e3), run_time=0.35); self.son("ding")
        self.fin()
