from briques import *


def remplir(g, n, couleur=VERT_OK):
    """Animations : n voix cantonales passent à la couleur (cases entières d'abord, puis demi-cases)."""
    an = []; tot = 0.0
    for c, p in g.cases:
        if tot + p > n + 1e-6: continue
        an.append(c.animate.set_fill(couleur, 1)); tot += p
    return an


class G1(Ini):
    L0, L1 = 51, 57

    def construct(self):
        self.debut(2); self.chap(3, "La votation")
        # 51 — notre initiative rédigée : valable, pas retirée, soumise aux électeurs
        ini = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.85).move_to([-4.2, 0.1, 0])
        cs = VGroup(ligne_coche(True, "Déclarée valable", None, 28), ligne_coche(True, "Pas retirée", None, 28)).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0.6, 0.8, 0])
        ur = urne(1.5).move_to([4.9, -0.2, 0]); lu = sous(ur, "Soumise aux électeurs", 22)
        self.ap(S(51, 1) - 0.05, ini, rt=0.35, son="plop")
        self.ap(S(51, 2) - 0.05, cs[0], d=RIGHT, rt=0.3, son="ding", g=0.4); self.ap(S(51, 3) - 0.05, cs[1], d=RIGHT, rt=0.3, son="ding", g=0.4)
        fa = fleche(ini.get_right() + [0.3, -0.6, 0], ur.get_left() + [-0.3, 0, 0])
        self.at(S(51, 4) - 0.05, GrowArrow(fa), entre(ur, LEFT), FadeIn(lu), rt=0.4); self.son("hop")
        # 52 — la double majorité
        self.vider(S(52, 1) - 0.4, rt=0.3)
        td = puce("La double majorité", 42).move_to([0, 2.65, 0])
        self.at(W(52, 1, "double") - 0.4, FadeIn(td, scale=0.8), rt=0.35); self.son("thud", 0.5)
        vA = cadre(-3.65, "La majorité du peuple", 6.7, 4.4, -0.45, 27); vB = cadre(3.65, "La majorité des cantons", 6.7, 4.4, -0.45, 27)
        pe = groupe(6, 1.05, "content").move_to([-3.65, -0.2, 0]); ca = carte_ch(4.0).move_to([3.65, -1.25, 0])
        self.at(S(52, 2) - 0.05, FadeIn(vA, shift=0.2 * UP), entre(pe), rt=0.35); self.son("plop")
        self.at(S(52, 3) - 0.05, FadeIn(vB, shift=0.2 * UP), FadeIn(ca, scale=0.85), rt=0.35); self.son("plop")
        # 53.1 — plus de oui que de non dans l'ensemble du pays
        x0 = -6.3
        bo = barre_h(3.4, 0.55, VERT_OK).move_to([x0, -1.35, 0], aligned_edge=LEFT); bn = barre_h(2.5, 0.55, ROUGE).move_to([x0, -2.05, 0], aligned_edge=LEFT)
        bn.set_stroke(CREME, 2)
        lo = T("OUI", 24).next_to(bo, RIGHT, buff=0.2); ln = T("NON", 24).next_to(bn, RIGHT, buff=0.2)
        self.at(S(53, 1) - 0.3, td.animate.set_opacity(0.0), vB.animate.set_opacity(0.3), ca.animate.set_opacity(0.3), pe.animate.shift(0.55 * UP), rt=0.35)
        self.at(W(53, 1, "oui") - 0.4, GrowFromEdge(bo, LEFT), FadeIn(lo), rt=0.4); self.son("ding", 0.4)
        self.at(W(53, 1, "non") - 0.3, GrowFromEdge(bn, LEFT), FadeIn(ln), rt=0.35)
        self.sursaut(P(53, 1, 0.85), *pe)
        # 53.2 — les bulletins blancs et nuls ne comptent pas
        bl = VGroup(bulletin("BLANC", 0.7, "#8A8A8A"), bulletin("NUL", 0.7, "#8A8A8A")).arrange(DOWN, buff=0.12).move_to([-1.1, -1.7, 0])
        for b in bl: b[2].scale(0.7)
        self.at(W(53, 2, "blancs") - 0.4, entre(bl[0], LEFT), rt=0.25); self.at(W(53, 2, "nuls") - 0.35, entre(bl[1], LEFT), rt=0.25)
        xs = VGroup(croix(bl[0], ENCRE, 6), croix(bl[1], ENCRE, 6)); self.at(W(53, 2, "comptent") - 0.4, Create(xs), bl.animate.set_opacity(0.5), rt=0.3); self.son("tic")
        ar = article("Art. 13 de la loi sur les droits politiques", 18).move_to([-3.65, -3.0, 0])
        # 54.1 — canton par canton
        self.at(S(54, 1) - 0.3, vB.animate.set_opacity(1), ca.animate.set_opacity(1), *[m.animate.set_opacity(0.3) for m in (vA, pe, bo, bn, lo, ln, bl, xs)], rt=0.35)
        vB.f.set_opacity(0.75)
        ordre = [22, 25, 24, 26, 10, 2, 23, 11, 12, 13, 19, 3, 6, 7, 4, 5, 9, 1, 14, 20, 8, 17, 15, 16, 18, 21]
        self.at(W(54, 1, "canton") - 0.3, LaggedStart(*[ca.c[n].animate(rate_func=there_and_back).set_fill(AMBRE) for n in ordre], lag_ratio=0.08), rt=1.8); self.son("zip", 0.6)
        # 54.2 — le vote populaire dans le canton détermine la voix du canton
        be = ca.c[2]; etq = VGroup(bulletin("OUI", 0.6), fl([0, 0, 0], [0.7, 0, 0], AMBRE), puce("1 voix", 24)).arrange(RIGHT, buff=0.15).scale(0.8).move_to([3.65, 0.42, 0])
        self.at(S(54, 2) - 0.05, be.animate.set_fill(VERT_OK), rt=0.3)
        self.at(W(54, 2, "résultat") - 0.3, entre(etq[0]), rt=0.25); self.at(W(54, 2, "détermine") - 0.3, GrowArrow(etq[1]), FadeIn(etq[2], scale=0.7), rt=0.3); self.son("ding")
        # 54.3 — vingt cantons : une voix ; six cantons : une demi-voix
        self.at(S(54, 3) - 0.35, FadeOut(etq), be.animate.set_fill(CREME), FadeOut(vA), FadeOut(pe), FadeOut(VGroup(bo, bn, lo, ln, bl, xs)), VGroup(vB, ca).animate.shift(7.3 * LEFT), rt=0.45)
        vx = voix_cantons(0.8).move_to([3.55, 0.35, 0])
        l20 = bandeau("20 cantons : 1 voix", 23).next_to(vx.pleines, UP, buff=0.2); l6 = bandeau("6 : ½ voix", 23).next_to(vx.demies, UP, buff=0.2).align_to(vx.demies, RIGHT).align_to(l20, DOWN)
        self.at(S(54, 3) - 0.05, LaggedStart(*[FadeIn(c, scale=0.5) for c in vx.pleines], lag_ratio=0.03), FadeIn(l20), rt=0.6); self.son("plop")
        self.at(W(54, 3, "six") - 0.3, LaggedStart(*[FadeIn(c, scale=0.5) for c in vx.demies], lag_ratio=0.06), FadeIn(l6), *[ca.c[n].animate.set_fill(AMBRE) for n in DEMI], rt=0.6); self.son("plop")
        ar2 = article("Art. 142 de la Constitution", 20).move_to([3.5, -2.6, 0]); self.play(FadeIn(ar2), run_time=0.3)
        # 55 — vingt-trois voix ; il en faut au moins douze
        t23 = puce("23 voix cantonales", 34).move_to([3.5, 2.3, 0])
        self.at(W(55, 1, "vingt") - 0.4, FadeIn(t23, scale=0.8), rt=0.35); self.son("ding")
        self.at(W(55, 2, "douze") - 0.5, LaggedStart(*remplir(vx, 12), lag_ratio=0.06), rt=0.8); self.son("zip", 0.6)
        t12 = puce("Au moins 12", 34).move_to([3.5, -1.55, 0]); self.play(FadeIn(t12, scale=0.8), FadeOut(l6), run_time=0.3)
        # 56.1 — gagner le vote du peuple et échouer devant les cantons
        self.vider(S(56, 1) - 0.4, rt=0.3)
        a = VGroup(coche(True, 0.45), T("Le peuple : oui", 36)).arrange(RIGHT, buff=0.3).move_to([-3.4, 1.2, 0])
        b = VGroup(coche(False, 0.45), T("Les cantons : non", 36)).arrange(RIGHT, buff=0.3).move_to([-3.4, -0.3, 0]); b.align_to(a, LEFT)
        i2 = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.75).move_to([3.9, 0.5, 0])
        self.at(W(56, 1, "gagner") - 0.3, entre(a, RIGHT), entre(i2, LEFT), rt=0.35); self.son("ding")
        self.at(W(56, 1, "faute") - 0.5, entre(b, RIGHT), rt=0.3); self.son("tic")
        tj = tampon("REJETÉE", 38).move_to(i2.get_center() + [0, -0.3, 0])
        self.at(W(56, 1, "quand") - 0.5, FadeIn(tj, scale=1.8), rt=0.2); self.son("thud", 0.7)
        self.fin()


class G2(Ini):
    L0, L1 = 57, 60

    def construct(self):
        self.debut(3)
        # 57.1 — l'exemple du début : la treizième rente AVS
        ini = feuille("Initiative populaire", ["Pour une 13e rente AVS"], 0.95, 26).move_to([0, 2.2, 0])
        self.at(W(57, 1, "treizième") - 0.6, FadeIn(ini, scale=0.85), rt=0.4); self.son("plop")
        # 58.1 — 3 mars 2024 : 58,25 % de oui
        cal = date_fr("3 mars", "2024").scale(0.9).move_to([-5.6, 0.0, 0])
        self.at(S(58, 1) - 0.05, entre(cal, DOWN), rt=0.35); self.son("ding", 0.4)
        L = 7.6; x0 = -3.6
        bo = barre_h(L * 0.5825, 0.7, VERT_OK).move_to([x0, 0.35, 0], aligned_edge=LEFT); bn = barre_h(L * 0.4175, 0.7, ROUGE_4).move_to([x0, -0.55, 0], aligned_edge=LEFT)
        po = T("58,25 % de oui", 34).next_to(bo, RIGHT, buff=0.25); pn = T("non", 24, CREME, False).next_to(bn, RIGHT, buff=0.25)
        lp = bandeau("Le peuple", 22).move_to([x0 + 0.8, 1.1, 0])
        self.at(W(58, 1, "recueille") - 0.3, FadeIn(lp), GrowFromEdge(bo, LEFT), GrowFromEdge(bn, LEFT), rt=0.6)
        self.at(W(58, 1, "cinquante") - 0.3, FadeIn(po, scale=0.8), FadeIn(pn), rt=0.3); self.son("joie")
        # 58.2 — quinze voix cantonales sur vingt-trois
        vx = voix_cantons(0.82).move_to([0.2, -2.1, 0]); lc = bandeau("Les cantons", 22).next_to(vx, LEFT, buff=0.3)
        self.at(S(58, 2) - 0.05, FadeIn(vx, shift=0.2 * UP), FadeIn(lc), rt=0.35)
        import s_g as _sg
        self.at(W(58, 2, "quinze") - 0.3, LaggedStart(*_sg.remplir(vx, 15), lag_ratio=0.05), rt=0.8); self.son("zip", 0.6)
        v15 = T("15 voix sur 23", 30).next_to(vx, RIGHT, buff=0.35); self.play(FadeIn(v15, scale=0.8), run_time=0.3)
        src = T("Résultat officiel : Feuille fédérale 2024 996", 16, CREME, False).set_opacity(0.85).move_to([4.0, 1.35, 0])
        self.add(src)
        # 59.1 — double majorité atteinte : acceptée
        ta = VGroup(RoundedRectangle(corner_radius=0.1, width=4.4, height=1.0, color=VERT_OK, stroke_width=7, fill_color=CREME, fill_opacity=1), T("ACCEPTÉE", 40, VERT_OK)).rotate(-0.08).move_to([4.7, -0.7, 0])
        self.at(W(59, 1, "atteinte") - 0.4, bo.animate(rate_func=there_and_back).shift(0.1 * UP), vx.animate(rate_func=there_and_back).shift(0.1 * UP), rt=0.4)
        self.at(W(59, 1, "acceptée") - 0.3, FadeOut(src), FadeIn(ta, scale=1.7), rt=0.25); self.son("thud", 0.7)
        # 59.2 — en vigueur dès ce moment, sauf si le texte prévoit autre chose
        self.vider(S(59, 2) - 0.4, rt=0.3)
        co = constit(None, 0.95).move_to([-4.2, 0.0, 0]); ev = puce("En vigueur dès l'acceptation", 32).move_to([2.3, 1.1, 0])
        sf = bandeau("Sauf si le texte prévoit autre chose", 24).move_to([2.3, 0.0, 0]); ar = article("Art. 195 de la Constitution", 20).move_to([2.3, -1.2, 0])
        self.at(S(59, 2) - 0.05, entre(co), FadeIn(ev, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(59, 2, "sauf") - 0.3, FadeIn(sf, shift=0.15 * UP), FadeIn(ar), rt=0.3)
        self.sursaut(W(59, 2, "autre"), sf)
        self.fin()
