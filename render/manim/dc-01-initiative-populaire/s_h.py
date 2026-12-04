from briques import *


class H1(Ini):
    L0, L1 = 60, 65

    def construct(self):
        self.debut(3); self.chap(4, "Et après ?")
        # 60.1 — acceptée ne veut pas dire appliquée dès le lendemain
        ini = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.75).move_to([-4.4, 0.3, 0])
        ta = VGroup(RoundedRectangle(corner_radius=0.1, width=3.2, height=0.8, color=VERT_OK, stroke_width=6, fill_color=CREME, fill_opacity=1), T("ACCEPTÉE", 30, VERT_OK)).rotate(-0.08).move_to(ini.get_center() + [0, -0.35, 0])
        self.ap(S(60, 1) - 0.05, ini, rt=0.3); self.play(FadeIn(ta, scale=1.6), run_time=0.2); self.son("thud", 0.5)
        ld = date_fr("Le lendemain", "?").scale(0.95).move_to([3.4, 0.4, 0]); ap = bandeau("Tout s'applique déjà ?", 26).next_to(ld, DOWN, buff=0.25)
        fa = fleche(ini.get_right() + [0.4, 0, 0], ld.get_left() + [-0.4, 0, 0], CREME)
        self.at(W(60, 1, "toutes") - 0.4, GrowArrow(fa), rt=0.3)
        self.play(entre(ld, DOWN), FadeIn(ap), run_time=0.35); self.son("plop")
        pt = puce("Pas toujours", 34).move_to([3.4, 2.4, 0]); self.at(W(60, 1, "appliquées") - 0.4, FadeIn(pt, scale=0.8), rt=0.3)
        # 61.1 — certaines dispositions produisent directement des effets
        self.vider(S(61, 1) - 0.4, rt=0.3)
        co = constit(None, 0.85).move_to([-5.2, 0.0, 0])
        r1 = VGroup(tuile("Disposition précise", CREME, 4.2, 0.9, 26), fl([0, 0, 0], [1.3, 0, 0], AMBRE), VGroup(coche(True, 0.3), T("Effet direct", 30)).arrange(RIGHT, buff=0.2)).arrange(RIGHT, buff=0.3).move_to([1.6, 1.2, 0])
        r2 = VGroup(tuile("Disposition générale", CREME, 4.2, 0.9, 26), fl([0, 0, 0], [1.3, 0, 0], AMBRE), loi("Loi", "fédérale").scale(0.42), T("puis l'exécution", 24, CREME, False)).arrange(RIGHT, buff=0.3).move_to([1.9, -1.3, 0])
        r2[0].align_to(r1[0], LEFT); r2[1].align_to(r1[1], LEFT); r2[2].next_to(r2[1], RIGHT, buff=0.3); r2[3].next_to(r2[2], RIGHT, buff=0.25)
        self.ap(S(61, 1) - 0.05, co, rt=0.3)
        self.ap(W(61, 1, "précises") - 0.6, r1[0], d=LEFT, rt=0.3, son="plop")
        self.at(W(61, 1, "directement") - 0.3, GrowArrow(r1[1]), FadeIn(r1[2], scale=0.8), rt=0.35); self.son("ding")
        # 61.2 — d'autres nécessitent des lois et des mesures d'exécution
        self.ap(S(61, 2) - 0.05, r2[0], d=LEFT, rt=0.3, son="plop")
        self.at(W(61, 2, "lois") - 0.4, GrowArrow(r2[1]), entre(r2[2]), rt=0.3); self.at(W(61, 2, "mesures") - 0.3, FadeIn(r2[3], shift=0.15 * LEFT), rt=0.3)
        # 62.1 — la treizième rente : versée une fois par an, en décembre, dès 2026
        self.vider(S(62, 1) - 0.4, rt=0.3)
        tt = puce("La 13e rente AVS", 38).move_to([0, 2.6, 0])
        pa = batiment("Le Parlement", 1.2, 22, ic_parlement(1.0)).move_to([-5.0, 0.3, 0]); lm = bandeau("fixe les modalités", 22).next_to(pa, DOWN, buff=0.12)
        cal = date_fr("Décembre", "2026").scale(0.95).move_to([-1.3, 0.3, 0]); u1 = puce("Une fois par an", 28).next_to(cal, DOWN, buff=0.25)
        self.at(S(62, 1) - 0.05, FadeIn(tt, scale=0.85), rt=0.35)
        self.ap(W(62, 1, "Parlement") - 0.4, pa, rt=0.3, son="plop"); self.at(W(62, 1, "modalités") - 0.4, FadeIn(lm), rt=0.25)
        self.at(W(62, 1, "versée") - 0.3, FadeIn(u1, scale=0.85), rt=0.3)
        self.at(W(62, 1, "décembre") - 0.4, entre(cal, DOWN), rt=0.35); self.son("ding")
        self.sursaut(P(62, 1, 0.92), cal)
        # 62.2 — le financement reste débattu : hausse de la TVA rejetée le 29 novembre 2026
        fi = puce("Financement : encore débattu", 24).move_to([3.9, 1.5, 0])
        self.at(S(62, 2) - 0.05, VGroup(pa, lm).animate.set_opacity(0.35), FadeIn(fi, shift=0.15 * DOWN), rt=0.35); self.son("plop")
        c2 = date_fr("29 novembre", "2026").scale(0.6).move_to([2.9, 0.0, 0]); bn = bulletin("NON", 1.0).move_to([5.1, 0.0, 0])
        self.at(W(62, 2, "vingt") - 0.3, entre(c2, DOWN), rt=0.3)
        tv = bandeau("Hausse de la TVA : rejetée", 23).move_to([3.9, -1.3, 0])
        self.at(W(62, 2, "hausse") - 0.3, FadeIn(tv, shift=0.15 * UP), rt=0.3)
        self.at(W(62, 2, "rejetée") - 0.4, FadeIn(bn, scale=0.6), rt=0.3); self.son("tic")
        # 63.1 — modifier la Constitution et la mettre en œuvre : deux opérations
        self.vider(S(63, 1) - 0.4, rt=0.3)
        a = VGroup(constit(None, 0.7), puce("Modifier la Constitution", 28)).arrange(DOWN, buff=0.3).move_to([-3.7, -0.2, 0])
        b = VGroup(loi("Loi", "fédérale").scale(0.7), puce("La mettre en œuvre", 28)).arrange(DOWN, buff=0.3).move_to([3.7, -0.2, 0])
        d2 = bandeau("Deux opérations différentes", 26).move_to([0, 2.6, 0])
        self.ap(W(63, 1, "modifier") - 0.4, a, rt=0.35, son="plop"); self.ap(W(63, 1, "mettre") - 0.4, b, d=LEFT, rt=0.35, son="plop")
        self.at(W(63, 1, "deux") - 0.3, FadeIn(d2, scale=0.85), a.animate.shift(0.3 * LEFT), b.animate.shift(0.3 * RIGHT), rt=0.4); self.son("ding")
        self.sursaut(W(63, 1, "essentielle"), d2) if False else None
        # 64 — la votation n'est pas forcément la fin
        self.vider(S(64, 1) - 0.4, rt=0.3)
        ur = urne(1.4).move_to([-4.8, 0.0, 0]); lu = sous(ur, "La votation", 22)
        ch = Line([-3.3, 0, 0], [5.9, 0, 0], color=CREME, stroke_width=7); p1 = batiment("Débats parlementaires", 1.0, 20, ic_parlement(1.0)).move_to([0.2, 1.3, 0]); p2 = VGroup(loi("Loi", "fédérale").scale(0.5), bandeau("Nouvelles décisions", 20)).arrange(DOWN, buff=0.15).move_to([4.3, 1.45, 0])
        self.ap(S(64, 1) - 0.05, ur, lu, rt=0.3)
        self.at(W(64, 1, "arrête") - 0.3, Create(ch), rt=0.8)
        self.ap(W(64, 2, "débats") - 0.4, p1, d=DOWN, rt=0.3, son="plop"); self.ap(W(64, 2, "nouvelles") - 0.4, p2, d=DOWN, rt=0.3, son="plop")
        self.fin()


class I1(Ini):
    L0, L1 = 65, 70

    def construct(self):
        self.debut(4)
        # 65.1 — un autre instrument : le référendum
        vA = cadre(-3.65, "L'initiative populaire", 6.7, 5.0, -0.2, 28); vB = cadre(3.65, "Le référendum facultatif", 6.7, 5.0, -0.2, 28)
        self.at(W(65, 1, "initiative") - 0.4, FadeIn(vA, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(W(65, 1, "référendum") - 0.5, FadeIn(vB, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.sursaut(W(65, 1, "instrument"), vA)
        # 66.1 — l'initiative : demander une modification de la Constitution
        gA = groupe(3, 1.0).move_to([-5.6, 0.2, 0]); cA = constit(None, 0.5).move_to([-1.7, 0.2, 0]); fA = fleche(gA.get_right() + [0.2, 0, 0], cA.get_left() + [-0.2, 0, 0])
        tA = bandeau("Proposer de modifier la Constitution", 20).move_to([-3.65, -1.25, 0])
        self.at(S(66, 1) - 0.05, entre(gA), rt=0.3); self.at(W(66, 1, "modification") - 0.5, GrowArrow(fA), entre(cA, LEFT), FadeIn(tA), rt=0.35); self.son("ding", 0.4)
        # 66.2 — le référendum : un vote sur une loi déjà adoptée par le Parlement
        lB = loi("Loi", "fédérale").scale(0.45).move_to([1.7, -0.15, 0]); gB = groupe(3, 0.95, "neutre", 2).move_to([5.6, -0.15, 0]); uB = urne(0.75).move_to([3.65, -0.15, 0])
        tB = bandeau("Voter sur une loi déjà adoptée", 20).move_to([3.65, -1.25, 0])
        self.at(S(66, 2) - 0.05, entre(gB), rt=0.3)
        self.at(W(66, 2, "vote") - 0.4, entre(uB), rt=0.3); self.at(W(66, 2, "loi") - 0.4, entre(lB), FadeIn(tB), rt=0.3); self.son("ding", 0.4)
        self.sursaut(W(66, 2, "adoptée"), lB)
        # 67 — 50 000 signatures en 100 jours, ou huit cantons
        nA = VGroup(T("100 000 signatures", 22), T("18 mois", 22, CREME, False)).arrange(DOWN, buff=0.1).move_to([-3.65, -2.05, 0])
        nB = VGroup(T("50 000 signatures", 22), T("100 jours", 22, CREME, False)).arrange(DOWN, buff=0.1).move_to([3.0, -2.05, 0])
        self.at(W(67, 1, "cinquante") - 0.3, FadeIn(nB[0], scale=0.8), FadeIn(nA.set_opacity(0.6)), rt=0.3); self.son("plop")
        self.at(W(67, 1, "jours") - 0.5, FadeIn(nB[1]), rt=0.25)
        h8 = puce("ou 8 cantons", 20).move_to([5.7, -2.05, 0])
        self.at(W(67, 2, "huit") - 0.3, FadeIn(h8, scale=0.8), rt=0.3); self.son("ding", 0.4)
        ar = article("Art. 141 de la Constitution", 18).scale(0.8).move_to([3.65, 0.98, 0]); self.play(FadeIn(ar), run_time=0.3)
        # 68.1 — deux mécanismes, deux fonctions
        df = puce("Deux fonctions différentes", 30).move_to([0, 2.85, 0])
        self.at(W(68, 1, "mais") - 0.3, FadeIn(df, scale=0.85), rt=0.35); self.son("thud", 0.4)
        self.sursaut(W(68, 1, "intervenir"), *gA, *gB) if False else None
        # 69 — retenir : proposer / se prononcer
        self.vider(S(69, 1) - 0.4, rt=0.3)
        a = VGroup(puce("L'initiative", 34), T("Les citoyens proposent", 32), T("une modification de la Constitution", 24, CREME, False)).arrange(DOWN, buff=0.25).move_to([0, 1.3, 0])
        b = VGroup(puce("Le référendum facultatif", 34), T("Les citoyens se prononcent", 32), T("sur un acte adopté par les autorités", 24, CREME, False)).arrange(DOWN, buff=0.25).move_to([0, -1.5, 0])
        self.at(W(69, 1, "initiative") - 0.4, FadeIn(a[0], scale=0.85), rt=0.3); self.at(W(69, 1, "proposent") - 0.4, FadeIn(a[1], shift=0.15 * UP), rt=0.3); self.son("ding", 0.4)
        self.at(W(69, 1, "modification") - 0.3, FadeIn(a[2]), rt=0.25)
        self.at(W(69, 2, "référendum") - 0.4, FadeIn(b[0], scale=0.85), rt=0.3); self.at(W(69, 2, "prononcer") - 0.6, FadeIn(b[1], shift=0.15 * UP), rt=0.3); self.son("ding", 0.4)
        self.at(W(69, 2, "acte") - 0.3, FadeIn(b[2]), rt=0.25)
        self.fin()


class J1(Ini):
    L0, L1 = 70, 76

    def construct(self):
        self.debut(4)
        tt = puce("Cinq choses à retenir", 42).move_to([0, 2.7, 0])
        self.at(S(70, 1) + 0.2, FadeIn(tt, scale=0.8), rt=0.4); self.son("thud", 0.5)
        tx = [("Une révision de la Constitution", None), ("100 000 signatures en 18 mois", None), ("Aboutie ne veut pas dire valable", "Forme · matière · droit international impératif"),
              ("La majorité du peuple et des cantons", None), ("Souvent, des lois pour l'appliquer", None)]
        ls = VGroup()
        for k, (a, b) in enumerate(tx):
            n = VGroup(Circle(0.34, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 30, ROUGE)); t = VGroup(T(a, 30), *([T(b, 20, CREME, False)] if b else [])).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            ls.add(VGroup(n, t).arrange(RIGHT, buff=0.35))
        ls.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, -0.45, 0])
        t0 = [S(71, 1), S(72, 1), S(73, 1), S(74, 1), S(75, 1)]
        for k in range(5):
            sub = ls[k][1][1] if len(ls[k][1]) > 1 else None
            if sub is not None: sub.set_opacity(0)
            self.at(t0[k] + 0.25, entre(ls[k], RIGHT), *[m.animate.set_opacity(0.5) for m in ls[:k]], rt=0.35); self.son("ding", 0.45)
            if k == 2: self.at(W(73, 2, "forme") - 0.5, sub.animate.set_opacity(1), rt=0.3)
            self.sursaut(t0[k] + 2.6, ls[k][0])
        self.at(E(75) - 0.2 if False else F_(75) + 0.1, *[m.animate.set_opacity(1) for m in ls], rt=0.4)
        self.fin()
