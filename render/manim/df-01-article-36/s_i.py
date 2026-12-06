from briques import *
from temps import E, M


class I(A36):
    L0, L1 = 41, 44

    def construct(self):
        self.debut(5)
        # 41.1 — retenons la méthode
        tm = puce("La méthode", 46).move_to([0, 0.4, 0]); et = au_pied(cit(1, 1.5, "content"), -5.6, -2.6)
        self.at(S(41, 1) - 0.02, FadeIn(tm, scale=0.8), entre(et), rt=0.35); self.son("plop")
        # 41.2 — d'abord, identifier le droit fondamental touché et l'atteinte
        self.at(S(41, 2) - 0.4, tm.animate.scale(0.6).move_to([0, 3.15, 0]), FadeOut(et), rt=0.35)
        e1 = carte_icone(VGroup(parapluie(0.6), groupe(3, 0.75, "content", 0)).arrange(DOWN, buff=-0.1), "", 5.4, 3.6, 26, lignes=["Le droit fondamental touché"]).move_to([-3.3, -0.5, 0])
        e2 = carte_icone(VGroup(palais_ch(1.3), fl([0.9, 0, 0], [1.9, 0, 0], AMBRE, 8), interdit(0.7).move_to([2.6, 0, 0])), "", 5.4, 3.6, 26, lignes=["L'atteinte"]).move_to([3.3, -0.5, 0])
        n1 = VGroup(Circle(0.32, fill_color=CREME, fill_opacity=1, stroke_width=0), T("A", 28, ROUGE)).move_to(e1.get_top() + 0.48 * UP)
        n2 = VGroup(Circle(0.32, fill_color=CREME, fill_opacity=1, stroke_width=0), T("B", 28, ROUGE)).move_to(e2.get_top() + 0.48 * UP)
        self.at(W(41, 2, "droit") - 0.5, entre(e1), FadeIn(n1, scale=0.5), rt=0.3); self.son("plop")
        self.at(W(41, 2, "atteinte") - 0.5, entre(e2), FadeIn(n2, scale=0.5), rt=0.3); self.son("plop")
        # 41.3 — ensuite : base légale, motif légitime, proportionnalité, essence inviolable
        self.vider(S(41, 3) - 0.4, garder=(tm,), rt=0.3)
        xs = [-5.4, -1.8, 1.8, 5.4]
        ics = [loi_f("Loi", "", 0.42), groupe(3, 0.75, "content", 0), balance(0.36), noyau_droit(0.38)]
        txt = [["Base légale"], ["Motif légitime"], ["Proportionnalité"], ["Essence inviolable"]]
        cs = [carte_icone(ics[k], "", 3.3, 2.6, 22, lignes=txt[k]).move_to([xs[k], 0.55, 0]) for k in range(4)]
        nums = [VGroup(Circle(0.26, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 22, ROUGE)).move_to(cs[k].get_top() + 0.4 * UP) for k in range(4)]
        en = bandeau("Ensuite", 22).move_to([0, 2.5, 0])
        self.at(S(41, 3) - 0.02, FadeIn(en), rt=0.25)
        for k, m in enumerate(("base", "motif", "proportionnalité", "essence")):
            self.at(W(41, 3, m) - 0.45, entre(cs[k]), FadeIn(nums[k], scale=0.5), rt=0.3); self.son("plop" if k < 3 else "ding")
        # 42.1 — et dans la proportionnalité
        cad = RoundedRectangle(corner_radius=0.28, width=3.55, height=2.85, color=AMBRE, stroke_width=6).move_to(cs[2])
        self.at(S(42, 1) - 0.02, Create(cad), *[cs[k].animate.set_opacity(0.45) for k in (0, 1, 3)], *[nums[k].animate.set_opacity(0.45) for k in (0, 1, 3)], rt=0.4); self.son("tic")
        # 42.2 — aptitude, nécessité, pesée des intérêts
        x3 = [-2.0, 1.8, 5.6]
        s3 = [carte_icone(cible(0.9), "Aptitude", 3.3, 1.95, 22), carte_icone(echelle_mesures(1.0), "Nécessité", 3.3, 1.95, 22), carte_icone(balance(0.26), "Pesée des intérêts", 3.3, 1.95, 22)]
        for k in range(3): s3[k].move_to([x3[k], -1.95, 0])
        tr = VGroup(*[Line(cad.get_bottom(), s3[k].get_top(), color=AMBRE, stroke_width=4) for k in range(3)])
        for k, m in enumerate(("aptitude", "nécessité", "pesée")):
            self.at(W(42, 2, m) - 0.4, entre(s3[k]), Create(tr[k]), rt=0.3); self.son("plop")
        # 42.3 — c'est souvent là que se joue la solution d'un cas pratique
        cp = feuille("Cas pratique", ["Solution ?"], 0.5).move_to([-5.6, -1.9, 0])
        self.at(W(42, 3, "là") - 0.3, *[s.animate(rate_func=there_and_back).shift(0.12 * UP) for s in s3], rt=0.4); self.son("ding")
        self.at(W(42, 3, "cas") - 0.5, entre(cp), rt=0.3); self.son("plop")
        # 43.1 — dans l'affaire de Lausanne, la base légale et l'intérêt public ne suffisaient pas
        self.vider(S(43, 1) - 0.4, rt=0.3)
        pl = panneau("Lausanne", 1.5, 22).move_to([-4.6, 1.55, 0]); r = route(4.8, 1.2).move_to([-4.6, -0.6, 0]); mm = manif(3, 0.85, "decide", 1).move_to(r.get_center() + 0.4 * UP)
        v1 = tampon_vert("Base légale", 36).move_to([2.2, 1.3, 0]); v2 = tampon_vert("Intérêt public", 36).move_to([2.6, 0.05, 0])
        k1 = coche(True, 0.3).next_to(v1, RIGHT, buff=0.25); k2 = coche(True, 0.3).next_to(v2, RIGHT, buff=0.25)
        ns = puce("Cela ne suffisait pas", 32).move_to([2.8, -1.6, 0])
        self.at(S(43, 1) - 0.02, entre(pl, DOWN), FadeIn(r), FadeIn(mm), rt=0.35); self.son("plop")
        self.at(W(43, 1, "base") - 0.45, FadeIn(v1, scale=1.6), FadeIn(k1), rt=0.3); self.son("ding", 0.7)
        self.at(W(43, 1, "intérêt") - 0.45, FadeIn(v2, scale=1.6), FadeIn(k2), rt=0.3); self.son("ding", 0.7)
        self.at(W(43, 1, "ne") - 0.3, FadeIn(ns, shift=0.15 * UP), rt=0.3); self.son("thud", 0.5)
        # 43.2 — le Tribunal fédéral exigeait un véritable examen des restrictions moins incisives
        self.vider(S(43, 2) - 0.4, rt=0.3)
        jj = au_pied(juges(3, 1.3, "neutre"), -5.2, -2.3); ljj = sous(jj, "Tribunal fédéral", 20)
        m4 = VGroup(*[RoundedRectangle(corner_radius=0.18, width=2.0, height=1.8, fill_color=ROUGE_3, fill_opacity=0.9, stroke_color=CREME, stroke_width=2.5) for _ in range(4)]).arrange(RIGHT, buff=0.28).move_to([1.8, -0.9, 0])
        i4 = [horloge(9, 1.0), giratoire(0.6), manif(3, 0.6, "content", 1), voiture(1.0, CIEL)]
        for k in range(4): i4[k].move_to(m4[k])
        lm = bandeau("Les restrictions moins incisives", 22).next_to(m4, DOWN, buff=0.25)
        pe = puce("Un véritable examen", 32).move_to([1.8, 1.35, 0]); lp = loupe(1.3).move_to(m4[0].get_corner(UR) + [-0.1, 0.0, 0])
        self.at(S(43, 2) - 0.02, LaggedStart(*[entre(j) for j in jj], lag_ratio=0.12), FadeIn(ljj), FadeIn(m4), *[FadeIn(i) for i in i4], rt=0.4); self.son("hop")
        self.at(W(43, 2, "véritable") - 0.4, FadeIn(pe, scale=0.85), FadeIn(lp, scale=0.5), rt=0.3); self.son("ding")
        self.at(W(43, 2, "restrictions") - 0.5, FadeIn(lm, shift=0.15 * UP), rt=0.35); self.son("plop")
        self.play(lp.animate(rate_func=rate_functions.ease_in_out_sine).move_to(m4[3].get_corner(UR) + [-0.1, 0.0, 0]), run_time=0.9)
        self.fin()
