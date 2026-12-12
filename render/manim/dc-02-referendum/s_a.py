from briques import *
from temps import E, M


class A(Ini):
    L0, L1 = 1, 9

    def logo(self, duree=2.7):
        """Le logo de la chaîne avec sa marque sonore : trois étages, puis le toit. Se joue tout de suite, en temps de vidéo."""
        sy = symbole(0.9).move_to([0, 0.95, 0]); nom = T("L’étude du droit", 60, WHITE).move_to([0, -1.55, 0])
        self.son("marque", 1.0)
        for k in (2, 1, 0): self.play(FadeIn(sy.etages[k], shift=0.25 * UP), run_time=0.11)
        self.play(Create(sy.toit), FadeIn(nom, shift=0.15 * UP), run_time=0.35)
        self.wait(duree - 0.68 - 0.3); self.play(FadeOut(VGroup(sy, nom), shift=0.2 * UP), run_time=0.3)

    def construct(self):
        # « En Suisse » : fond uni, seul le contour du pays ; on le traverse, puis coupe franche vers la scène (norme de la série)
        cam = self.camera.frame; cam.set(width=self.ZOOM * config.frame_width); cam.move_to([0, self.CY, 0])
        f0 = Rectangle(width=20, height=12, stroke_width=0, fill_color=ROUGE, fill_opacity=1).move_to([0, self.CY, 0])
        gd = contour_ch(7.6).move_to([0, self.CY, 0]); self.add(f0, gd)
        t_z = M(S(1, 1)) + 0.08
        self.wait(t_z); cible = gd.centre.get_center()
        self.play(gd.animate(rate_func=rate_functions.ease_in_cubic).scale(18, about_point=cible), run_time=0.5)
        self.remove(f0, gd); self.debut(); self._sons.append((round(t_z, 3), "souffle", 1.0))
        # 1.1 — une loi adoptée par le Parlement n'est pas encore définitive
        pa = ic_parlement(1.45).move_to([-4.9, 0.2, 0]); lpa = sous(pa, "Le Parlement", 24)
        lo = loi_f("Loi", "adoptée", 0.8).move_to([0.2, 0.3, 0])
        f1 = fleche(pa.get_right() + [0.25, 0, 0], lo.get_left() + [-0.25, 0, 0])
        self.play(FadeIn(pa, scale=1.15), FadeIn(lpa), run_time=0.2)
        self.at(W(1, 1, "loi") - 0.4, GrowArrow(f1), entre(lo, LEFT), rt=0.35); self.son("plop")
        sb = sablier(1.2).move_to([4.6, 0.9, 0]); pd = puce("Pas encore définitive", 28).move_to([4.6, -0.75, 0])
        self.at(W(1, 1, "pas") - 0.35, entre(sb), FadeIn(pd, scale=0.8), rt=0.35); self.son("tic")
        # 1.2 — 50 000 signatures : le peuple a le dernier mot
        self.at(S(1, 2) - 0.4, FadeOut(VGroup(pa, lpa, f1, sb, pd)), lo.animate.scale(0.8).move_to([-5.3, 0.3, 0]), rt=0.35)
        ls = liste_sig(0.9, 5, 5).move_to([-1.3, 0.45, 0]); n1 = puce("50 000 signatures", 26).next_to(ls, DOWN, buff=0.22)
        self.ap(S(1, 2) - 0.02, ls, rt=0.3, son="plop"); self.play(FadeIn(n1, scale=0.8), run_time=0.3)
        ur = urne(1.4).move_to([4.2, 0.4, 0]); lu = sous(ur, "Le peuple a le dernier mot", 24)
        f2 = fleche(ls.get_right() + [0.25, 0, 0], ur.get_left() + [-0.35, 0, 0])
        self.at(W(1, 2, "peuple") - 0.45, GrowArrow(f2), entre(ur, LEFT), rt=0.35); self.son("hop")
        self.at(W(1, 2, "dernier") - 0.3, FadeIn(lu, shift=0.15 * UP), rt=0.3); self.son("ding")
        self.play(glisser_bulletins(ur, [ur.get_top() + [-1.6, 1.0, 0], ur.get_top() + [1.5, 1.1, 0], ur.get_top() + [-0.9, 1.5, 0]]), run_time=0.9)
        # 2.1 — c'est ce qui est arrivé au mariage pour tous
        self.vider(S(2, 1) - 0.4, rt=0.3)
        al = alliances(1.25).move_to([0, 0.75, 0]); tm = puce("Le mariage pour tous", 44).move_to([0, -1.2, 0])
        self.at(W(2, 1, "mariage") - 0.45, FadeIn(al, scale=0.7), FadeIn(tm, scale=0.8), rt=0.4); self.son("ding")
        # 2.2 — 18 décembre 2020 : le Parlement modifie le Code civil ; le mariage s'ouvre aux couples de même sexe
        self.at(S(2, 2) - 0.4, FadeOut(tm), al.animate.scale(0.5).move_to([5.9, 2.75, 0]), rt=0.35)
        cal = date_fr("18 décembre", "2020").scale(0.9).move_to([-5.4, 1.7, 0])
        pa2 = ic_parlement(1.2).move_to([-5.4, -1.0, 0]); lp2 = sous(pa2, "Le Parlement", 22)
        cc = code_civil(0.78).move_to([-1.2, 0.0, 0]); lcc = sous(cc, "Modification du Code civil", 22)
        self.ap(S(2, 2) - 0.02, cal, d=DOWN, rt=0.3, son="tic")
        self.ap(W(2, 2, "Parlement") - 0.35, pa2, lp2, rt=0.3)
        fa = fleche(pa2.get_right() + [0.2, 0.3, 0], cc.get_left() + [-0.2, -0.2, 0])
        self.at(W(2, 2, "modification") - 0.4, GrowArrow(fa), entre(cc, LEFT), FadeIn(lcc), rt=0.35); self.son("plop")
        cp = couples(1.25, 0.45).move_to([3.9, 0.0, 0]); lcp = sous(cp, "Le mariage ouvert à tous les couples", 22)
        self.at(W(2, 2, "ouverture") - 0.3, LaggedStart(*[entre(c) for c in cp], lag_ratio=0.25), rt=0.7); self.son("hop")
        self.at(W(2, 2, "couples") - 0.2, FadeIn(lcp), rt=0.3); self.saut(*[b for c in cp for b in c])
        # 3.1 — des citoyens opposés à cette réforme lancent un référendum
        self.vider(S(3, 1) - 0.4, rt=0.3)
        op = groupe(4, 1.45, "decide", 0).move_to([-4.6, -0.2, 0]); lop = sous(op, "Des citoyens opposés", 22)
        rf = demande_ref(0.85, ("Contre la modification", "du Code civil")).move_to([2.9, 0.9, 0])
        self.at(S(3, 1) - 0.02, LaggedStart(*[entre(b) for b in op], lag_ratio=0.12), FadeIn(lop), rt=0.5); self.son("hop")
        self.at(W(3, 1, "référendum") - 0.5, FadeIn(rf, scale=0.8), rt=0.35); self.son("thud", 0.5)
        # 3.2 — ils récoltent les signatures nécessaires pour demander une votation
        l3 = liste_sig(0.8, 5, 0).move_to([1.2, -1.45, 0])
        self.ap(S(3, 2) - 0.02, l3, rt=0.3)
        self.at(W(3, 2, "signatures") - 0.5, tracer_signatures(l3, range(5)), *[b.animate(rate_func=there_and_back).shift(0.15 * UP) for b in op], rt=0.9); self.son("hop", 0.6)
        u3 = urne(1.1).move_to([5.0, -1.45, 0]); f3 = fleche(l3.get_right() + [0.2, 0, 0], u3.get_left() + [-0.3, 0, 0])
        self.at(W(3, 2, "votation") - 0.45, GrowArrow(f3), entre(u3, LEFT), rt=0.35); self.son("plop")
        # 4.1 — 26 septembre 2021 : le peuple se prononce sur une loi déjà adoptée
        self.vider(S(4, 1) - 0.4, rt=0.3)
        c4 = date_fr("26 septembre", "2021").scale(1.0).move_to([-5.3, 0.6, 0])
        pe = groupe(5, 1.3, "neutre", 1).move_to([-0.6, -0.9, 0]); lpe = sous(pe, "Le peuple suisse", 22)
        u4 = urne(1.35).move_to([-0.6, 1.5, 0])
        cc4 = code_civil(0.62).move_to([4.9, 0.9, 0]); l4 = VGroup(coche(True, 0.24), bandeau("Déjà adoptée", 22)).arrange(RIGHT, buff=0.15).next_to(cc4, DOWN, buff=0.25)
        self.ap(S(4, 1) - 0.02, c4, d=DOWN, rt=0.3, son="tic")
        self.at(W(4, 1, "peuple") - 0.35, LaggedStart(*[entre(b) for b in pe], lag_ratio=0.1), FadeIn(lpe), rt=0.5)
        self.at(W(4, 1, "prononcer") - 0.4, entre(u4, DOWN), rt=0.3); self.son("plop")
        self.play(glisser_bulletins(u4, list(pe), lag=0.12), run_time=1.0)
        self.at(W(4, 1, "loi") - 0.3, entre(cc4, LEFT), rt=0.3); self.at(W(4, 1, "déjà") - 0.3, FadeIn(l4, shift=0.15 * UP), rt=0.3); self.son("ding", 0.4)
        # 5.1 — 64,1 % des votants acceptent
        self.vider(S(5, 1) - 0.4, rt=0.3)
        L = 9.0; x0 = -5.6
        bo = barre_h(L * 0.641, 0.85, VERT_OK).move_to([x0, 0.9, 0], aligned_edge=LEFT); bn = barre_h(L * 0.359, 0.85, ROUGE_4).move_to([x0, -0.25, 0], aligned_edge=LEFT)
        po = T("64,1 % de oui", 40).next_to(bo, RIGHT, buff=0.3); pn = T("non", 26, CREME, False).next_to(bn, RIGHT, buff=0.3)
        tr = puce("Résultat", 34).move_to([x0 + 1.1, 2.3, 0])
        self.at(S(5, 1) - 0.02, FadeIn(tr, scale=0.8), rt=0.3)
        self.at(W(5, 1, "soixante") - 0.4, GrowFromEdge(bo, LEFT), GrowFromEdge(bn, LEFT), rt=0.6)
        self.at(W(5, 1, "votants") - 0.3, FadeIn(po, scale=0.8), FadeIn(pn), rt=0.3); self.son("joie")
        src = T("Votation populaire du 26 septembre 2021", 16, CREME, False).set_opacity(0.85).move_to([x0, -1.2, 0], aligned_edge=LEFT)
        self.play(FadeIn(src), run_time=0.25)
        # 5.2 — entrée en vigueur le 1er juillet 2022
        self.at(S(5, 2) - 0.4, FadeOut(VGroup(bn, pn, src, tr)), VGroup(bo, po).animate.scale(0.6).move_to([0, 2.5, 0]), rt=0.4)
        al5 = alliances(1.1).move_to([-4.4, -0.2, 0]); c5 = date_fr("1er juillet", "2022").scale(1.0).move_to([0.1, -0.2, 0])
        ev = VGroup(coche(True, 0.4), puce("En vigueur", 34)).arrange(RIGHT, buff=0.25).move_to([4.6, -0.2, 0])
        self.at(W(5, 2, "mariage") - 0.4, FadeIn(al5, scale=0.7), rt=0.3)
        self.at(W(5, 2, "juillet") - 0.7, entre(c5, DOWN), rt=0.3); self.son("tic")
        self.at(W(5, 2, "vigueur") - 0.3, FadeIn(ev, scale=0.8), rt=0.3); self.son("ding")
        # 6.1 — un instrument de la démocratie directe : le référendum
        self.vider(S(6, 1) - 0.4, rt=0.3)
        dd = bandeau("Un instrument de la démocratie directe suisse", 28).move_to([0, 1.6, 0]); nm = puce("Le référendum", 62).move_to([0, -0.2, 0])
        h6 = VGroup(code_civil(0.4), fl([0, 0, 0], [0.6, 0, 0], AMBRE), liste_sig(0.45, 5, 5), fl([0, 0, 0], [0.6, 0, 0], AMBRE), urne(0.8), fl([0, 0, 0], [0.6, 0, 0], AMBRE), alliances(0.6)).arrange(RIGHT, buff=0.3).move_to([0, 0.3, 0])
        for m in h6.get_family(): m.clear_updaters()
        self.at(S(6, 1) - 0.02, LaggedStart(*[FadeIn(m, shift=0.2 * RIGHT) for m in h6], lag_ratio=0.15), rt=1.0); self.son("hop", 0.6)
        self.at(W(6, 1, "instruments") - 0.5, h6.animate.scale(0.6).move_to([0, 2.75, 0]), FadeIn(dd, shift=0.15 * UP), rt=0.35)
        self.at(W(6, 1, "référendum") - 0.4, FadeIn(nm, scale=0.7), rt=0.4); self.son("thud", 0.5)
        # 7 — les trois questions
        self.vider(S(7, 1) - 0.4, rt=0.3)
        qs = [question(["Comment", "fonctionne-t-il ?"], 30, 5.4), question(["Vote automatique,", "ou 50 000 signatures ?"], 30, 6.2), question(["Et si les électeurs", "rejettent la loi ?"], 30, 5.8)]
        qs[0].move_to([-2.6, 1.7, 0]); qs[1].move_to([3.6, 1.7, 0]); qs[2].move_to([1.2, -0.9, 0])
        pq = cit(3, 2.1, "perplexe").move_to([-5.4, -1.1, 0]); pts = VGroup(*[T("?", 54, AMBRE).move_to(pq.get_top() + [dx, dy, 0]) for dx, dy in ((-0.5, 0.35), (0.45, 0.55), (1.0, 0.1))])
        self.play(entre(pq), run_time=0.25)
        for k in range(3):
            self.at(S(7, k + 1) - 0.02, FadeIn(qs[k], scale=0.85), FadeIn(pts[k], scale=0.4), pq.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35); self.son("plop" if k < 2 else "ding")
        self.sursaut(P(7, 2, 0.6), qs[1]); self.sursaut(P(7, 3, 0.6), qs[2])
        # le logo et la marque sonore, entre l'accroche et « Bienvenue »
        self.vider(E(7) - 0.02, rt=0.3)
        self.wait(0.15); self.logo()
        # 8.1 — bienvenue
        tt = puce("Le référendum en Suisse", 46).move_to([0, 2.7, 0])
        self.at(S(8, 1) - 0.02, FadeIn(tt, scale=0.85), rt=0.4)
        # 8.2 — les étapes d'un référendum, et ses deux grandes formes
        ch2 = Line([-5.6, 1.0, 0], [5.6, 1.0, 0], color=CREME, stroke_width=6)
        rep = VGroup(*[Circle(0.15, fill_color=CREME, fill_opacity=1, stroke_width=0).move_to(ch2.point_from_proportion(a)) for a in (0, 0.25, 0.5, 0.75, 1)])
        le = bandeau("Les étapes", 22).next_to(ch2, UP, buff=0.3)
        self.at(W(8, 2, "étapes") - 0.5, Create(ch2), LaggedStart(*[FadeIn(r, scale=0.3) for r in rep], lag_ratio=0.2), FadeIn(le), rt=0.7); self.son("hop")
        a = carte_icone(vers(constit(None, 0.36), urne(0.7)), "Le référendum obligatoire", 5.8, 2.4, 24).move_to([-3.3, -1.25, 0]); b = carte_icone(vers(liste_sig(0.42, 5, 5), urne(0.7)), "Le référendum facultatif", 5.8, 2.4, 24).move_to([3.3, -1.25, 0])
        self.at(W(8, 2, "obligatoire") - 0.4, FadeIn(a, shift=0.2 * UP), rt=0.3); self.son("plop")
        self.at(W(8, 2, "facultatif") - 0.4, FadeIn(b, shift=0.2 * UP), rt=0.3); self.son("plop")
        self.fin()
