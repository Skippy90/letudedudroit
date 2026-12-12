from briques import *


class E1(Ini):
    L0, L1 = 31, 37

    def construct(self):
        self.debut(2)
        # 31.1 — art. 139 al. 3 : trois conditions
        co = constit("Art. 139", 0.95).move_to([-5.0, 0.2, 0]); al = bandeau("alinéa 3", 24).next_to(co, DOWN, buff=0.15)
        ts = VGroup(tuile("L'unité de la forme", CREME, 8.6, 0.9, 28), tuile("L'unité de la matière", CREME, 8.6, 0.9, 28), tuile("Les règles impératives du droit international", CREME, 8.6, 0.9, 24)).arrange(DOWN, buff=0.25).move_to([2.2, 0.75, 0])
        t3 = puce("Trois conditions", 32).next_to(ts, UP, buff=0.3)
        self.ap(S(31, 1) - 0.05, co, rt=0.35, son="plop"); self.at(W(31, 1, "alinéa") - 0.3, FadeIn(al), rt=0.25)
        self.at(W(31, 1, "conditions") - 0.5, FadeIn(t3, scale=0.85), rt=0.3)
        self.ap(W(31, 1, "forme") - 0.7, ts[0], d=LEFT, rt=0.3, son="ding", g=0.4); self.ap(W(31, 1, "matière") - 0.7, ts[1], d=LEFT, rt=0.3, son="ding", g=0.4)
        self.ap(W(31, 1, "respect") - 0.4, ts[2], d=LEFT, rt=0.3, son="ding", g=0.4)
        # 31.2 — une limite non écrite : l'initiative manifestement inexécutable
        ne = VGroup(RoundedRectangle(corner_radius=0.12, width=8.6, height=0.9, stroke_color=AMBRE, stroke_width=5, fill_color=ROUGE_3, fill_opacity=0.8), T("Manifestement inexécutable", 28, AMBRE)).move_to([2.2, -2.3, 0])
        ne[0].set_stroke(AMBRE, 5); ln = bandeau("Limite non écrite, issue de la pratique", 22).next_to(ne, UP, buff=0.12)
        self.at(W(31, 2, "limite") - 0.4, FadeIn(ln, shift=0.1 * UP), rt=0.3)
        self.at(W(31, 2, "manifestement") - 0.4, FadeIn(ne, scale=0.9), rt=0.35); self.son("plop")
        self.sursaut(W(31, 2, "vote") - 0.2, ne)
        # 32 — l'unité de la forme
        self.vider(S(32, 1) - 0.4, rt=0.3)
        tf = puce("1. L'unité de la forme", 40).move_to([0, 2.6, 0])
        self.at(S(32, 1) + 0.2, FadeIn(tf, scale=0.85), rt=0.35); self.son("thud", 0.4)
        fa = feuille("Projet rédigé", ["Art. …", "al. 1  …………", "al. 2  …………"], 0.75).move_to([-4.5, -0.2, 0]); fb = feuille("Termes généraux", ["Objectif :", "………………"], 0.75).move_to([4.5, -0.2, 0])
        ou = puce("ou", 34).move_to([0, -0.2, 0])
        self.ap(W(32, 2, "projet") - 0.5, fa, rt=0.3, son="plop")
        self.at(W(32, 2, "soit", 2) - 0.2, FadeIn(ou, scale=0.6), rt=0.25); self.ap(W(32, 2, "proposition") - 0.4, fb, d=LEFT, rt=0.3, son="plop")
        # 32.3 — pas de mélange
        mx = feuille("Mélange", ["Art. …", "Objectif : ……"], 0.7).move_to([0, -0.3, 0]); cx = croix(mx)
        self.at(S(32, 3) - 0.1, FadeOut(ou), fa.animate.shift(0.5 * LEFT).set_opacity(0.45), fb.animate.shift(0.5 * RIGHT).set_opacity(0.45), FadeIn(mx, scale=0.8), rt=0.35)
        self.at(W(32, 3, "mélangées") - 0.4, Create(cx), rt=0.3); self.son("tic")
        # 33 — l'unité de la matière : un rapport intrinsèque entre les parties
        self.vider(S(33, 1) - 0.4, rt=0.3)
        tm = puce("2. L'unité de la matière", 40).move_to([0, 2.6, 0])
        self.at(S(33, 1) + 0.2, FadeIn(tm, scale=0.85), rt=0.35); self.son("thud", 0.4)
        pA = tuile("Partie A", CREME, 3.6, 1.3, 32).move_to([-3.6, 0.1, 0]); pB = tuile("Partie B", CREME, 3.6, 1.3, 32).move_to([3.6, 0.1, 0])
        ch = Line(pA.get_right(), pB.get_left(), color=AMBRE, stroke_width=10); ri = puce("Un rapport intrinsèque", 30).move_to([0, 1.5, 0])
        ar = article("Art. 75 de la loi sur les droits politiques", 20).move_to([0, -2.2, 0])
        self.ap(W(33, 2, "rapport") - 0.8, pA, pB, rt=0.3)
        self.at(W(33, 2, "rapport") - 0.3, Create(ch), FadeIn(ri, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(33, 2, "parties") - 0.4, FadeIn(ar), pA.animate(rate_func=there_and_back).shift(0.12 * UP), pB.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.4)
        # 34 — l'exemple : supprimer un impôt et interdire une publicité
        self.vider(S(34, 1) - 0.4, garder=(tm,), rt=0.3)
        m1 = tuile("Supprimer un impôt", CREME, 5.4, 1.2, 28).move_to([-3.7, 0.3, 0]); m2 = tuile("Interdire la publicité\npour les jeux d'argent", CREME, 5.4, 1.2, 26).move_to([3.7, 0.3, 0])
        en = bandeau("Une seule initiative", 24).move_to([0, 1.55, 0])
        self.at(S(34, 1) + 0.3, FadeIn(en), rt=0.3)
        self.ap(W(34, 1, "supprimer") - 0.35, m1, rt=0.3, son="plop"); self.ap(W(34, 1, "interdire") - 0.35, m2, d=LEFT, rt=0.3, son="plop")
        lc = lien_casse(m1.get_right() + [0.1, 0, 0], m2.get_left() + [-0.1, 0, 0]); al = puce("Aucun lien", 30).move_to([0, -1.0, 0])
        self.at(S(34, 2) - 0.05, FadeIn(lc), rt=0.3); self.at(W(34, 2, "aucun") - 0.3, FadeIn(al, scale=0.8), rt=0.3); self.son("tic")
        # 35.1 — pour la première, contre la seconde
        pe = cit(1, 1.6, "neutre").move_to([-0.6, -1.35, 0])
        k1 = coche(True, 0.32).next_to(m1, DOWN, buff=0.2); k2 = coche(False, 0.32).next_to(m2, DOWN, buff=0.2)
        self.at(S(35, 1) - 0.3, FadeOut(al), FadeOut(tm), FadeOut(en), VGroup(m1, m2, lc).animate.shift(1.0 * UP), entre(pe), rt=0.4)
        k1.next_to(m1, DOWN, buff=0.2); k2.next_to(m2, DOWN, buff=0.2)
        self.at(W(35, 1, "favorable") - 0.3, FadeIn(k1, scale=0.5), rt=0.25); self.son("ding", 0.4)
        self.at(W(35, 1, "opposée") - 0.3, FadeIn(k2, scale=0.5), rt=0.25); self.son("tic")
        # 35.2 — un seul vote pour l'ensemble
        bu = bulletin("?", 1.3, AMBRE).move_to([3.7, -1.55, 0]); lb = bandeau("Un seul bulletin pour les deux", 22).next_to(bu, UP, buff=0.15)
        self.at(W(35, 2, "ensemble") - 0.5, entre(bu, LEFT), FadeIn(lb), rt=0.35); self.son("plop"); humeur(pe, "perplexe")
        self.sursaut(W(35, 2, "contrainte"), pe)
        self.sursaut(W(35, 2, "deux") - 0.2, m1, m2)
        # 36 — ce que le principe évite ; il protège la liberté de vote
        self.vider(S(36, 1) - 0.4, rt=0.3)
        p3 = cit(1, 1.9, "content").move_to([-4.3, -1.2, 0]); bv = bulletin("OUI", 0.85).move_to([-1.9, -1.45, 0])
        bo = parapluie(2.3).move_to([-3.3, 0.75, 0])      # le parapluie, pas le bouclier (standards, section 4)
        t36 = puce("L'unité de la matière", 34).move_to([2.9, 1.0, 0]); pr = puce("protège la liberté de vote", 34).move_to([2.9, -0.3, 0])
        self.at(S(36, 1) - 0.05, entre(p3), entre(bv), FadeIn(t36, scale=0.85), rt=0.35)
        self.at(W(36, 2, "protège") - 0.4, FadeIn(bo, shift=0.5 * DOWN), rt=0.35); self.son("ding")
        self.at(W(36, 2, "liberté") - 0.3, FadeIn(pr, shift=0.15 * UP), rt=0.3)
        self.fin()


class E2(Ini):
    L0, L1 = 37, 42

    def construct(self):
        self.debut(2)
        # 37.1 — les règles impératives du droit international
        tt = puce("3. Les règles impératives du droit international", 32).move_to([0, 2.6, 0])
        self.at(S(37, 1) + 0.3, FadeIn(tt, scale=0.85), rt=0.35); self.son("thud", 0.4)
        self.sursaut(W(37, 1, "impératives"), tt)
        # 37.2 — torture, esclavage, génocide
        ex = VGroup(*[tuile(x, CREME, 3.9, 1.5, 26) for x in ("Interdiction\nde la torture", "Interdiction\nde l'esclavage", "Interdiction\ndu génocide")]).arrange(RIGHT, buff=0.35).move_to([0, 0.0, 0])
        for k, m in enumerate(("torture", "esclavage", "génocide")):
            self.ap(W(37, 2, m) - 0.5, ex[k], rt=0.3, son="plop")
        # 38.1 — une tension avec un traité ne suffit pas
        self.vider(S(38, 1) - 0.4, rt=0.3)
        ini = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.75).move_to([-4.4, 0.2, 0]); tr = traite("Traité", "international").scale(0.78).move_to([4.6, 0.2, 0])      # l'icône du traité : couverture bleu nuit et or, globe
        ec = eclair(1.4).move_to([0, 0.3, 0]); lt = bandeau("Une tension", 24).next_to(ec, DOWN, buff=0.2)
        self.at(W(38, 1, "initiative") - 0.4, entre(ini), rt=0.3); self.ap(W(38, 1, "traité") - 0.5, tr, d=LEFT, rt=0.3)
        self.at(W(38, 1, "tension") - 0.3, FadeIn(ec, scale=0.5), FadeIn(lt), rt=0.25); self.son("tic")
        pn = puce("Pas automatiquement nulle", 34).move_to([0, 2.5, 0])
        self.at(W(38, 1, "automatiquement") - 0.4, FadeIn(pn, scale=0.85), rt=0.35); self.son("ding")
        # 38.2 — seules les règles impératives comptent ici
        ri = VGroup(RoundedRectangle(corner_radius=0.12, width=8.6, height=0.95, stroke_color=AMBRE, stroke_width=6, fill_color=CREME, fill_opacity=1), T("Seules les règles impératives comptent ici", 28, ENCRE)).move_to([0, -2.0, 0])
        self.at(W(38, 2, "règles") - 0.6, FadeIn(ri, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.sursaut(W(38, 2, "international") - 0.3, ri)
        # 39.1 — l'Assemblée fédérale déclare l'initiative totalement ou partiellement nulle
        self.vider(S(39, 1) - 0.4, rt=0.3)
        af = batiment("Assemblée fédérale", 1.5, 24, ic_parlement(1.0)).move_to([-4.3, 0.2, 0]); i2 = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.8).move_to([2.6, 0.75, 0])
        self.ap(W(39, 1, "Assemblée") - 0.5, af, rt=0.35, son="plop"); self.ap(W(39, 1, "déclare") - 0.3, i2, d=LEFT, rt=0.3)
        tn = tampon("NULLE", 42).move_to(i2.get_center() + [0, -0.3, 0])
        self.at(W(39, 1, "totalement") - 0.35, FadeIn(tn, scale=1.8), rt=0.2); self.son("thud", 0.7)
        tp = VGroup(tuile("Totalement", CREME, 3.0, 0.8, 26), T("ou", 24, CREME, False), tuile("Partiellement", CREME, 3.0, 0.8, 26)).arrange(RIGHT, buff=0.25).move_to([2.6, -1.25, 0])
        self.at(W(39, 1, "totalement") + 0.1, entre(tp[0]), rt=0.25); self.at(W(39, 1, "partiellement") - 0.3, FadeIn(tp[1]), entre(tp[2]), rt=0.25)
        ar = article("Art. 139 al. 3 de la Constitution", 20).move_to([2.6, -2.35, 0]); self.play(FadeIn(ar), run_time=0.3)
        # 40.1 — c'est déjà arrivé, mais c'est rare
        self.vider(S(40, 1) - 0.4, rt=0.3)
        ra = puce("Rare", 54).move_to([0, 0.3, 0])
        self.at(W(40, 1, "rare") - 0.3, FadeIn(ra, scale=0.6), rt=0.3); self.son("ding")
        # 40.2 — 16 décembre 1977 : « Contre la vie chère et l'inflation »
        cal = date_fr("16 décembre", "1977").move_to([-4.8, 0.6, 0])
        i3 = feuille("Initiative populaire", ["Contre la vie chère", "et l'inflation"], 0.85, 24).move_to([1.6, 0.8, 0])
        self.at(S(40, 2) - 0.1, ra.animate.scale(0.5).move_to([-4.8, 2.6, 0]), entre(cal, DOWN), rt=0.35); self.son("plop")
        self.ap(W(40, 2, "initiative") - 0.3, i3, d=LEFT, rt=0.3)
        t3 = tampon("NULLE", 40).move_to(i3.get_right() + [0.2, -0.5, 0])
        self.at(W(40, 2, "nulle") - 0.3, FadeIn(t3, scale=1.8), rt=0.2); self.son("thud", 0.7)
        um = VGroup(coche(False, 0.3), bandeau("L'unité de la matière n'est pas respectée", 23)).arrange(RIGHT, buff=0.2).move_to([1.6, -1.15, 0])
        self.at(W(40, 2, "respecte") - 0.4, FadeIn(um, shift=0.15 * UP), rt=0.3)
        # 40.3 — quatre nullités totales, une partielle
        self.vider(S(40, 3) - 0.4, garder=(ra,), rt=0.3)
        fs = VGroup(*[feuille("Initiative", ["………"], 0.38) for _ in range(5)]).arrange(RIGHT, buff=0.3).move_to([0, 0.3, 0])
        self.at(S(40, 3) - 0.05, LaggedStart(*[entre(f) for f in fs[:4]], lag_ratio=0.15), rt=0.5)
        xs = VGroup(*[croix(f) for f in fs[:4]]); l4 = puce("4 entièrement nulles", 28).next_to(fs[:4], DOWN, buff=0.35)
        self.at(W(40, 3, "quatre") - 0.2, LaggedStart(*[Create(x) for x in xs], lag_ratio=0.15), FadeIn(l4), rt=0.6); self.son("tic")
        dm = Line(fs[4].get_corner(UL), fs[4].get_center(), color=ENCRE, stroke_width=9); l1 = puce("1 en partie", 28).next_to(fs[4], DOWN, buff=0.35)
        self.at(P(40, 3, 0.72), entre(fs[4]), rt=0.3); self.play(Create(dm), FadeIn(l1), run_time=0.3); self.son("tic")
        # 41 — un contrôle juridique, pas un contrôle politique
        self.vider(S(41, 1) - 0.4, rt=0.3)
        p4 = ic_parlement(1.6).move_to([0, 1.5, 0])
        a = VGroup(coche(True, 0.4), T("Un contrôle juridique", 36)).arrange(RIGHT, buff=0.3).move_to([0, -0.5, 0])
        b = VGroup(coche(False, 0.4), T("Pas un contrôle politique", 36)).arrange(RIGHT, buff=0.3).move_to([0, -1.75, 0]); b.align_to(a, LEFT)
        self.ap(S(41, 1) - 0.05, p4, rt=0.3); self.at(W(41, 1, "contrôle") - 0.4, entre(a, RIGHT), rt=0.35); self.son("ding")
        self.at(W(41, 2, "invalider") - 0.4, entre(b, RIGHT), rt=0.35); self.son("tic")
        self.sursaut(W(41, 2, "orientation"), b)
        self.fin()
