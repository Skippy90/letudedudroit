from commun6 import *


class A(CF):
    L0, L1 = 1, 6

    def logo(self, duree=2.7):
        """Le logo de la chaîne avec sa marque sonore : trois étages, puis le toit."""
        sy = symbole(0.9).move_to([0, 0.95, 0]); nom = T("L’étude du droit", 60, WHITE).move_to([0, -1.55, 0])
        self.son("marque", 1.0)
        for k in (2, 1, 0): self.play(FadeIn(sy.etages[k], shift=0.25 * UP), run_time=0.11)
        self.play(Create(sy.toit), FadeIn(nom, shift=0.15 * UP), run_time=0.35)
        self.wait(duree - 0.68 - 0.3); self.play(FadeOut(VGroup(sy, nom), shift=0.2 * UP), run_time=0.3)

    def construct(self):
        self.debut(); self.lieu0("palais")
        # 1.1 — le premier janvier 2027, la Suisse change de président (la scène est là dès le premier mot)
        co = au_pied(conseil(2.0, "content"), 0, -2.1); ins = sur(insigne("Présidence", 20), co[5]); e5 = ceindre(co[5]).echarpe; e0 = ceindre(co[0]).echarpe; e0.set_opacity(0)   # l'écharpe passe du président sortant au nouveau
        da = date_fr("1er janvier", "2027").scale(1.1).move_to([-5.3, 2.0, 0]); dr = drapeau_ch(1.2).move_to([5.5, 1.7, 0])
        self.add(co, ins); self.play(FadeIn(da, shift=0.2 * DOWN), FadeIn(dr, shift=0.2 * DOWN), run_time=0.4); self.son("souffle", 1.0)
        self.at(W(1, 1, "change") - 0.35, ins.animate(path_arc=-0.6).move_to(co[0].get_top() + [0, 0.42, 0]), e5.animate.set_opacity(0), e0.animate.set_opacity(1), co[0].animate(rate_func=there_and_back).shift(0.16 * UP), rt=0.6); self.son("ding", 0.6)
        # 1.2 — Ignazio Cassis succède à Guy Parmelin
        n0 = nomme(co[0], "Ignazio Cassis", 24); n5 = nomme(co[5], "Guy Parmelin", 24)
        self.at(W(1, 2, "Cassis") - 0.5, FadeIn(n0, shift=0.15 * UP), rt=0.3); self.son("plop")
        self.at(W(1, 2, "Parmelin") - 0.45, FadeIn(n5, shift=0.15 * UP), co[5].animate(rate_func=there_and_back).shift(0.1 * DOWN), rt=0.3); self.son("plop", 0.7)
        # 2.1 — pourtant, vous n'avez pas voté
        self.vider(S(2, 1) - 0.4, rt=0.3, lieu=None)
        vous = au_pied(groupe(4, 1.7, "content", 0), -4.4, -2.1); lv = sous(vous, "Vous", 26); ur = urne(1.35).move_to([-4.4, 1.5, 0])
        self.at(S(2, 1) - 0.02, LaggedStart(*[entre(b) for b in vous], lag_ratio=0.1), FadeIn(lv), FadeIn(ur, shift=0.2 * DOWN), rt=0.4); self.son("hop")
        pn = coche(False, 0.42).move_to(ur.get_corner(UR) + [0.1, 0.1, 0])
        self.at(W(2, 1, "pas") - 0.25, FadeIn(pn, scale=2), rt=0.3); self.son("thud", 0.6)
        humeur(vous, "perplexe")
        # 2.2 — ce sont les parlementaires qui l'ont élu, le 9 décembre
        hm = hemicycle(1.05); hm.move_to([4.2, 0.9, 0]); lh = bandeau("L'Assemblée fédérale", 24).next_to(hm, DOWN, buff=0.18)
        pr = pres_a(president(1.9), -0.6, -2.3)
        self.at(W(2, 2, "parlementaires") - 0.45, FadeIn(hm, shift=0.2 * DOWN), FadeIn(lh), rt=0.35); self.son("plop")
        fe = fl(hm.get_corner(DL) + [-0.1, 0.35, 0], pr.i.get_right() + [0.2, 0.0, 0], AMBRE, 8)
        self.at(W(2, 2, "élu") - 0.4, FadeIn(pr, shift=0.3 * UP), GrowArrow(fe), rt=0.35); self.son("ding", 0.6)
        d9 = puce("9 décembre 2026", 26).move_to([4.2, 2.85, 0])
        self.at(W(2, 2, "neuf") - 0.4, FadeIn(d9, shift=0.15 * DOWN), rt=0.3); self.son("tic")
        # 2.3 — et dans un an, il devra céder sa place
        an = carton("1 an", 48).move_to([0.4, 1.9, 0]); sb = sablier(1.0).next_to(an, LEFT, buff=0.3)
        self.at(W(2, 3, "an") - 0.45, FadeIn(an, scale=0.7), FadeIn(sb, scale=0.6), rt=0.3); self.son("tic")
        self.at(W(2, 3, "céder") - 0.35, pr.i.animate.shift(1.7 * LEFT + 0.2 * UP).set_opacity(0.45), Rotate(sb, PI), rt=0.5)
        # 3.1 à 3.3 — il ne choisit pas ses collègues ; il ne peut pas les renvoyer ; douze mille francs de plus par an
        self.vider(S(3, 1) - 0.4, rt=0.3, lieu="palais")
        p3 = pres_a(president(2.5), -4.6, -2.5)
        l1 = ligne_coche(False, "Choisir ses collègues", None, 36); l2 = ligne_coche(False, "Les renvoyer", None, 36)
        VGroup(l1, l2).arrange(DOWN, buff=0.55, aligned_edge=LEFT).move_to([1.9, 1.4, 0])
        self.at(S(3, 1) - 0.02, FadeIn(p3, shift=0.3 * UP), rt=0.3); self.son("hop")
        self.at(W(3, 1, "collègues") - 0.5, FadeIn(l1, shift=0.2 * LEFT), rt=0.3); self.son("thud", 0.5)
        self.at(W(3, 2, "renvoyer") - 0.45, FadeIn(l2, shift=0.2 * LEFT), rt=0.3); self.son("thud", 0.5)
        pc = piece(1.3).move_to([-0.9, -1.6, 0]); c12 = carton(["+ 12 000 francs", "par an"], 46).move_to([2.7, -1.6, 0])
        self.at(W(3, 3, "rapporte") - 0.3, FadeIn(pc, scale=0.5), rt=0.3); self.son("plop")
        self.at(W(3, 3, "douze") - 0.4, FadeIn(c12, scale=0.8), pc.animate(path_arc=0.4).move_to(main_de(p3.p) + [0.6, -0.1, 0]), rt=0.45); self.son("ding", 0.6)
        # 4.1 — alors, à quoi sert le président de la Confédération ?
        self.vider(S(4, 1) - 0.4, rt=0.3, lieu=None)
        q4 = question(["À quoi sert le président", "de la Confédération ?"], 50).move_to([0.6, 1.8, 0])
        p4 = pres_a(president(2.1, "perplexe"), -5.0, -2.5)
        self.at(S(4, 1) - 0.02, FadeIn(q4, scale=0.85), FadeIn(p4, shift=0.3 * UP), rt=0.35); self.son("ding")
        # 4.2 à 4.4 — qui le choisit ? que peut-il décider seul ? qui est le chef de l'État suisse ?
        qs = VGroup(*[puce(s, 32) for s in ("Qui le choisit ?", "Que décide-t-il seul ?", "Qui est le chef de l'État ?")]).arrange(DOWN, buff=0.3).move_to([1.2, -1.35, 0])
        for k, (p, m) in enumerate(((2, "qui"), (3, "que"), (4, "qui"))):
            self.at(S(4, p) - 0.02, FadeIn(qs[k], shift=0.2 * LEFT), rt=0.28); self.son("plop", 0.7)
        self.sursaut(E(4, 4) - 0.45, p4.p)
        # le logo et la marque sonore, entre l'accroche et « Bienvenue »
        self.vider(E(4, 4) + 0.35, rt=0.3, lieu=None)
        self.wait(0.15); self.logo()
        # 5.1 — bienvenue
        tt = puce("Le président de la Confédération", 46).move_to([0, 2.2, 0]); p5 = pres_a(president(2.6), 0, -2.6)
        self.at(S(5, 1) - 0.02, FadeIn(tt, scale=0.85), FadeIn(p5, shift=0.3 * UP), rt=0.4)
        self.sursaut(E(5, 1) - 0.4, p5.p)
        self.fin()
