from commun5 import *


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
        self.debut()
        # 1.1 — Marco Chiesa vient d'être élu au Conseil fédéral (la scène est là dès le premier mot)
        hm = hemicycle(0.95); hm.move_to([-4.3, 0.5, 0]); lh = bandeau("L'Assemblée fédérale", 20).next_to(hm, DOWN, buff=0.2)
        mc = au_pied(membre(6, 2.1, "content"), 2.2, -2.2); lmc = nomme(mc, "Marco Chiesa", 24)
        da = puce("9 décembre 2026", 26).move_to([2.2, 2.45, 0])
        self.add(hm, lh); self.play(FadeIn(mc, shift=0.4 * UP), run_time=0.4); self.son("souffle", 1.0)
        fe = fl(hm.get_right() + [0.2, 0, 0], mc.get_left() + [-0.35, 0.3, 0], AMBRE, 8)
        self.at(W(1, 1, "élu") - 0.4, GrowArrow(fe), FadeIn(lmc, shift=0.15 * UP), FadeIn(da, shift=0.15 * DOWN), rt=0.35); self.son("ding", 0.6)
        self.sursaut(W(1, 1, "conseil") - 0.1, mc, h=0.16)
        # 1.2 — dès le lendemain, on sait déjà quel département il dirigera en 2027 : l'économie, la formation et la recherche
        self.at(S(1, 2) - 0.35, FadeOut(VGroup(hm, lh, fe)), mc.animate.shift(4.6 * LEFT), lmc.animate.shift(4.6 * LEFT), rt=0.4)
        le = puce("Le lendemain", 26).move_to(da); d5 = dep(5, 5.6, 1.7, 26).move_to([3.0, 0.2, 0])
        an = VGroup(RoundedRectangle(corner_radius=0.12, width=2.3, height=0.8, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5), T("Dès 2027", 26, ENCRE)).move_to([3.0, -1.6, 0])
        self.at(S(1, 2) + 0.05, FadeOut(da, shift=0.15 * UP), FadeIn(le, shift=0.15 * UP), rt=0.3); self.son("tic")
        qd = question(["Quel département ?"], 30).move_to([3.0, 0.2, 0])
        self.at(W(1, 2, "quel") - 0.3, FadeIn(qd, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(1, 2, "deux") - 0.4, FadeIn(an, shift=0.15 * UP), rt=0.3)
        self.at(W(1, 2, "économie") - 0.45, FadeOut(qd), FadeIn(d5, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(1, 2, "recherche") - 0.3, d5.animate(rate_func=there_and_back).scale(1.06), mc.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.4)
        # 2.1 — ce n'est pas le Parlement qui l'a décidé
        self.vider(S(2, 1) - 0.4, garder=(mc, lmc), rt=0.3)
        v1 = carte_icone(hemicycle(0.42), "", 3.9, 2.9, 24, lignes=["Le Parlement"]).move_to([0.5, 0.35, 0])
        v2 = carte_icone(manif(3, 0.8, "neutre", 1), "", 3.9, 2.9, 24, lignes=["Son parti"]).move_to([4.7, 0.35, 0])
        self.at(S(2, 1) - 0.02, entre(v1), rt=0.3); self.son("plop")
        n1 = pastille_non(v1, 0.34); self.at(W(2, 1, "pas") + 0.25, FadeIn(n1, scale=0.5), rt=0.25); self.son("thud", 0.5)
        # 2.2 — ce n'est pas son parti non plus
        self.at(S(2, 2) - 0.02, entre(v2), rt=0.3); self.son("plop")
        n2 = pastille_non(v2, 0.34); self.at(W(2, 2, "parti") - 0.1, FadeIn(n2, scale=0.5), rt=0.25); self.son("thud", 0.5)
        # 2.3 — et lui-même n'avait pas le droit de refuser
        pr = bandeau("Pas le droit de refuser", 28).move_to([2.9, -2.2, 0])
        self.at(S(2, 3) + 0.1, mc.animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.35); humeur(mc, "perplexe")
        self.at(W(2, 3, "droit") - 0.4, FadeIn(pr, shift=0.15 * UP), rt=0.3); self.son("thud", 0.6)
        # 3.1 — qui décide, alors ?
        self.vider(S(3, 1) - 0.4, rt=0.3)
        q = question(["Qui décide, alors ?"], 44).move_to([0, 0.3, 0])
        self.at(S(3, 1) - 0.02, FadeIn(q, scale=0.85), rt=0.35); self.son("ding")
        # 3.2 — le Conseil fédéral lui-même
        self.at(S(3, 2) - 0.35, q.animate.scale(0.55).move_to([0, 2.75, 0]), rt=0.3)
        co = au_pied(conseil(1.45, "content"), 0, -1.0); lco = sous(co, "Le Conseil fédéral", 24)
        self.at(S(3, 2) - 0.02, LaggedStart(*[entre(b) for b in co], lag_ratio=0.06), rt=0.5); self.son("plop")
        self.at(W(3, 2, "même") - 0.2, FadeIn(lco, shift=0.15 * UP), rt=0.25)
        # 3.3 — sept personnes dirigent chacune un département, mais elles décident ensemble
        ds = VGroup(*[VGroup(Circle(0.36, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), ic_dep(k, 0.4)).move_to([co[k].get_x(), -1.75, 0]) for k in range(7)], bandeau("Sept départements", 24).move_to([0, -2.6, 0]))
        self.at(S(3, 3) + 0.2, FadeOut(lco), LaggedStart(*[FadeIn(d, shift=0.15 * UP) for d in ds], lag_ratio=0.07), rt=0.7); self.son("hop")
        en = puce("Mais elles décident ensemble", 28).move_to([0, 1.55, 0])
        self.at(W(3, 3, "mais") - 0.3, FadeOut(q), FadeIn(en, scale=0.85), *[b.animate(rate_func=there_and_back).shift(0.12 * UP) for b in co], rt=0.4); self.son("ding")
        # 3.4 — au point de devoir parfois défendre une décision contre laquelle elles ont voté
        self.at(S(3, 4) - 0.35, FadeOut(ds), FadeOut(en), rt=0.3)
        bn = bulle_mot("Non", CREME, 22).next_to(co[2], UP, buff=0.12); humeur(co[2], "perplexe")
        self.at(S(3, 4) + 0.2, FadeIn(bn, scale=0.6), rt=0.25); self.son("tic")
        df = bandeau("…et pourtant, elle défend la décision", 26).move_to([0, 2.4, 0])
        self.at(W(3, 4, "défendre") - 0.3, FadeIn(df, shift=0.15 * DOWN), rt=0.3); self.son("plop")
        self.sursaut(W(3, 4, "voté") - 0.2, co[2], h=0.14)
        # 3.5 — comment est-ce possible ?
        q2 = question(["Comment est-ce possible ?"], 40).move_to([0, 2.3, 0])
        self.at(S(3, 5) - 0.1, FadeOut(df), FadeOut(bn), FadeIn(q2, scale=0.85), rt=0.35); self.son("ding")
        self.at(E(3, 5) + 0.25, FadeOut(VGroup(q2, co), shift=0.2 * UP), rt=0.3)
        self.wait(0.15); self.logo()
        # 4.1 — bienvenue sur L'étude du droit
        bv = T("Bienvenue !", 64, WHITE).move_to([0, 0.3, 0])
        self.at(S(4, 1) - 0.02, FadeIn(bv, scale=0.8), rt=0.35)
        # 5.1 — dans la vidéo sur l'élection du Conseil fédéral, nous avons vu comment ses membres sont choisis
        self.vider(S(5, 1) - 0.4, rt=0.3)
        ecr = RoundedRectangle(corner_radius=0.2, width=5.6, height=3.6, fill_color=ROUGE_4, fill_opacity=1, stroke_color=CREME, stroke_width=4).move_to([-3.6, 0.1, 0])
        hv = hemicycle(0.5).move_to(ecr.get_center() + [-1.1, 0.35, 0]); uv = urne(0.9).move_to(ecr.get_center() + [1.4, 0.3, 0])
        tv = T("L'élection du Conseil fédéral", 20, CREME).move_to(ecr.get_bottom() + [0, 0.45, 0]); lv = puce("Déjà vu", 24).next_to(ecr, UP, buff=0.15)
        self.at(S(5, 1) - 0.02, FadeIn(VGroup(ecr, hv, uv, tv), scale=0.9), rt=0.35); self.son("plop")
        self.at(W(5, 1, "vu") - 0.3, FadeIn(lv, shift=0.15 * DOWN), rt=0.25)
        # 5.2 — aujourd'hui, nous regardons la suite : comment le gouvernement travaille, une fois élu
        tb = table7(3.6, 0.2, 0.85, "content", 2.3, 0.95); lt = puce("Aujourd'hui", 24).move_to([3.6, 2.35, 0]); ct = bandeau("Comment il travaille", 26).move_to([3.6, -2.2, 0])
        fs = fl(ecr.get_right() + [0.2, 0, 0], [1.0, 0.1, 0], AMBRE, 8)
        self.at(S(5, 2) - 0.02, GrowArrow(fs), FadeIn(lt, shift=0.15 * DOWN), rt=0.3); self.son("hop")
        self.at(W(5, 2, "suite") - 0.3, FadeIn(tb.t), LaggedStart(*[entre(b) for b in tb.m], lag_ratio=0.05), rt=0.5); self.son("plop")
        self.at(W(5, 2, "travaille") - 0.4, FadeIn(ct, shift=0.15 * UP), rt=0.3); self.son("ding")
        self.fin()
