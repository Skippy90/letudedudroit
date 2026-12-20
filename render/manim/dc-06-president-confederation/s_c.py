from commun6 import *


class C(CF):
    L0, L1 = 12, 18

    def construct(self):
        self.debut(0); self.lieu0("hemicycle")
        # 12.1 — en droit, le Parlement est libre
        hm = hemicycle(0.85); hm.move_to([0, 2.3, 0]); t1 = puce("En droit : le Parlement est libre", 30).move_to([0, 0.9, 0])
        co = au_pied(conseil(1.6, "content"), 0, -2.5)
        self.add(hm); self.play(FadeIn(t1, scale=0.85), LaggedStart(*[entre(b) for b in co], lag_ratio=0.05), run_time=0.4); self.son("plop")
        # 12.2 — il peut élire n'importe lequel des sept, sauf le président sortant
        qs = VGroup(*[VGroup(Circle(0.24, fill_color=AMBRE, fill_opacity=1, stroke_width=0), T("?", 24, ENCRE)).move_to(co[k].get_top() + [0, 0.36, 0]) for k in range(7)])
        self.at(W(12, 2, "lequel") - 0.4, LaggedStart(*[FadeIn(q, scale=2) for q in qs], lag_ratio=0.08), rt=0.55); self.son("ding", 0.5)
        xs = coche(False, 0.3).move_to(qs[5]); ls = bandeau("Le sortant", 18).next_to(xs, UP, buff=0.12)
        self.at(W(12, 2, "sauf") - 0.25, FadeOut(qs[5]), FadeIn(xs, scale=2), FadeIn(ls), co[5].animate.set_opacity(0.5), rt=0.3); self.son("thud", 0.5)
        # 13.1 — en pratique, le résultat est presque toujours prévisible
        self.vider(S(13, 1) - 0.4, rt=0.3, lieu="salle")
        t2 = puce("En pratique : le tour de rôle", 32).move_to([0, 2.7, 0])
        c2 = au_pied(conseil(1.8, "content"), 0, -1.3)
        self.at(S(13, 1) - 0.02, FadeIn(t2, scale=0.85), LaggedStart(*[entre(b) for b in c2], lag_ratio=0.05), rt=0.4); self.son("hop")
        # 13.2 — une règle non écrite s'applique : le tour de rôle, selon l'ancienneté
        rg = VGroup(*[VGroup(Circle(0.27, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 24, ROUGE)).move_to([c2[k].get_x(), -1.8, 0]) for k in range(7)])
        la = bandeau("Rang d'ancienneté", 22).move_to([0, -2.5, 0])
        ip = sur(insigne("Président", 18), c2[0]); iv = sur(insigne("Vice-président", 16), c2[1], 0.95)
        self.at(W(13, 2, "tour") - 0.4, FadeIn(ip, shift=0.2 * DOWN), FadeIn(iv, shift=0.2 * DOWN), rt=0.3); self.son("plop")
        self.at(W(13, 2, "ancienneté") - 0.5, LaggedStart(*[FadeIn(r, scale=0.5) for r in rg], lag_ratio=0.08), FadeIn(la), rt=0.5); self.son("tic")
        # 14.1 — les membres deviennent vice-président, puis président l'année suivante, chacun à son tour
        def pas(k, t, rt=0.45):
            self.at(t, ip.animate(path_arc=-0.5).move_to(c2[k].get_top() + [0, 0.42, 0]), iv.animate(path_arc=-0.5).move_to(c2[k + 1].get_top() + [0, 0.95, 0]),
                    c2[k].animate(rate_func=there_and_back).shift(0.12 * UP), rt=rt); self.son("hop", 0.5)
        pas(1, W(14, 1, "vice") - 0.1, 0.4); pas(2, W(14, 1, "année") - 0.3, 0.4); pas(3, W(14, 1, "chacun") - 0.1, 0.4)
        # 15.1 — cette règle ne figure dans aucune loi
        self.vider(S(15, 1) - 0.4, rt=0.3)
        lo = loi_f("Loi", "fédérale", 1.0).move_to([-4.3, 0.2, 0]); cs = constit(None, 0.8).move_to([-1.6, 0.2, 0])
        self.at(S(15, 1) - 0.02, entre(lo), entre(cs), rt=0.3); self.son("plop")
        x1 = pastille_non(lo, 0.36); x2 = pastille_non(cs, 0.36); ln = bandeau("Écrite nulle part", 24).move_to([-2.9, -2.0, 0])
        self.at(W(15, 1, "aucune") - 0.3, FadeIn(x1, scale=2), FadeIn(x2, scale=2), FadeIn(ln, shift=0.15 * UP), rt=0.3); self.son("thud", 0.5)
        # 15.2 — elle s'est pourtant imposée vers 1890
        d90 = carton(["vers 1890", "un usage qui s'impose"], 50).move_to([3.6, 0.2, 0])
        self.at(W(15, 2, "imposée") - 0.4, FadeIn(d90, scale=0.8), rt=0.35); self.son("ding", 0.6)
        # 16.1 — la dernière exception remonte à 1918
        self.vider(S(16, 1) - 0.4, rt=0.3, lieu="archives")
        t16 = puce("La dernière exception", 32).move_to([0, 2.7, 0]); d18 = carton("1918", 56).move_to([0, 1.3, 0])
        self.at(S(16, 1) - 0.02, FadeIn(t16, scale=0.85), rt=0.3)
        self.at(W(16, 1, "mille") - 0.4, FadeIn(d18, scale=0.7), rt=0.3); self.son("tic")
        # 16.2 — Gustave Ador, entré au Conseil fédéral en juin 1917, est élu président pour 1919, après un an et demi seulement
        ga = au_pied(membre(4, 1.9, "content"), -5.2, -1.9); lga = nomme(ga, "Gustave Ador", 22)
        x0, x1, yf = -2.6, 5.2, -1.2
        fr = frise_delai(x0, x1, yf, "Juin 1917", "1919", 24)
        self.at(S(16, 2) - 0.02, d18.animate.scale(0.6).move_to([5.2, 2.6, 0]), entre(ga), FadeIn(lga), rt=0.35); self.son("hop")
        le = bandeau("Entre au Conseil fédéral", 20).move_to([x0 + 0.9, yf + 0.75, 0]); lp = sur(insigne("Président", 18), VGroup(Dot([x1, yf + 0.25, 0])), 0.4)
        self.at(W(16, 2, "juin") - 0.4, FadeIn(fr.axe), FadeIn(fr.dep), FadeIn(le, shift=0.15 * DOWN), rt=0.3); self.son("plop")
        self.at(W(16, 2, "président") - 0.4, Create(fr.plein), FadeIn(fr.arr), FadeIn(lp, shift=0.2 * DOWN), rt=0.5); self.son("ding", 0.6)
        ud = carton("Un an et demi", 34).move_to([(x0 + x1) / 2, yf + 1.5, 0])
        self.at(W(16, 2, "demi") - 0.6, FadeIn(ud, scale=0.8), ga.animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.35); self.son("tic")
        # 17.1 — ce qui varie, c'est le score
        self.vider(S(17, 1) - 0.4, rt=0.3, lieu="hemicycle")
        t17 = puce("Ce qui varie : le score", 34).move_to([0, 2.6, 0]); ur = urne(1.1).move_to([-5.6, 2.3, 0])
        self.at(S(17, 1) - 0.02, FadeIn(t17, scale=0.85), FadeIn(ur, shift=0.2 * DOWN), rt=0.35); self.son("plop")
        # 17.2 — pour 2027, Ignazio Cassis obtient 155 voix
        b1 = barre_nom("Ignazio Cassis, pour 2027", 155, 246, 7.2, CREME).move_to([0, 0.7, 0])
        self.at(W(17, 2, "Cassis") - 0.6, FadeIn(b1, shift=0.2 * LEFT), rt=0.4); self.son("hop", 0.6)
        # 17.3 — pour 2011, Micheline Calmy-Rey avait été élue avec 106 voix : le résultat le plus faible depuis 1979
        b2 = barre_nom("Micheline Calmy-Rey, pour 2011", 106, 246, 7.2, AMBRE).move_to([0, -1.0, 0]); b2.align_to(b1, LEFT)
        self.at(W(17, 3, "Calmy") - 0.6, FadeIn(b2, shift=0.2 * LEFT), rt=0.4); self.son("hop", 0.6)
        lf = bandeau("Le résultat le plus faible depuis 1979", 24).move_to([0, -2.4, 0])
        self.at(W(17, 3, "faible") - 0.5, FadeIn(lf, shift=0.15 * UP), rt=0.3); self.son("tic")
        self.fin()
