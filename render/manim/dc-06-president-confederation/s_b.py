from commun6 import *


class Bb(CF):
    L0, L1 = 6, 12

    def construct(self):
        self.debut(0); self.lieu0(None)   # l'hémicycle, les cartons et les barres occupent l'écran : fond nu
        # 6.1 — le président de la Confédération est élu par l'Assemblée fédérale : les deux chambres du Parlement, réunies
        hm = hemicycle(1.25); hm.move_to([-3.0, 0.5, 0]); lh = bandeau("L'Assemblée fédérale", 24).next_to(hm, UP, buff=0.3)
        pr = pres_a(president(2.0), 4.6, -2.4)
        self.add(hm); self.play(FadeIn(lh, shift=0.15 * DOWN), run_time=0.3); self.son("plop")
        fe = fl(hm.get_right() + [0.25, 0, 0], pr.i.get_left() + [-0.25, 0.05, 0], AMBRE, 9)
        self.at(W(6, 1, "élu") - 0.4, FadeIn(pr, shift=0.3 * UP), GrowArrow(fe), rt=0.4); self.son("ding", 0.6)
        cn = carton(["200", "Conseil national"], 40, fond=CREME).move_to([-4.9, -2.1, 0]); ce = carton(["46", "Conseil des États"], 40, fond=AMBRE, texte=ENCRE).move_to([-1.1, -2.1, 0])
        self.at(W(6, 1, "deux") - 0.4, FadeIn(cn, shift=0.2 * UP), hm.cn.animate(rate_func=there_and_back).set_opacity(0.5), rt=0.4); self.son("plop")
        self.at(W(6, 1, "réunies") - 0.5, FadeIn(ce, shift=0.2 * UP), hm.ce.animate(rate_func=there_and_back).scale(1.15), rt=0.4); self.son("plop", 0.7)
        a6 = article("Art. 176 Cst.", 24).move_to([4.6, 2.6, 0]); self.play(FadeIn(a6, shift=0.15 * DOWN), run_time=0.3)
        # 7.1 — il est forcément choisi parmi les sept membres du Conseil fédéral
        self.vider(S(7, 1) - 0.4, rt=0.3)
        cd = RoundedRectangle(corner_radius=0.25, width=9.6, height=3.9, fill_color=ROUGE_3, fill_opacity=0.75, stroke_color=CREME, stroke_width=3).move_to([-1.6, -0.7, 0])
        tc = puce("Le Conseil fédéral : sept membres", 28).move_to(cd.get_top())
        co = au_pied(conseil(1.75, "content"), -1.6, -2.3)
        self.at(S(7, 1) - 0.02, FadeIn(cd), FadeIn(tc), LaggedStart(*[entre(b) for b in co], lag_ratio=0.06), rt=0.45); self.son("hop")
        self.at(W(7, 1, "sept") - 0.3, *[b.animate(rate_func=there_and_back).shift(0.14 * UP) for b in co], rt=0.4); self.son("ding", 0.5)
        # 7.2 — impossible d'élire quelqu'un d'autre
        ex = au_pied(cit(3, 1.75, "perplexe"), 5.2, -2.1); lx = sous(ex, "Quelqu'un d'autre", 22); px = coche(False, 0.45).move_to(ex.get_top() + [0.45, 0.35, 0])
        self.at(S(7, 2) - 0.02, entre(ex, LEFT), FadeIn(lx), rt=0.3); self.son("plop")
        self.at(W(7, 2, "élire") - 0.2, FadeIn(px, scale=2), ex.animate(rate_func=there_and_back).shift(0.1 * DOWN), rt=0.3); self.son("thud", 0.6)
        # 8.1 — l'élection a lieu chaque année en décembre, pendant la session d'hiver
        self.vider(S(8, 1) - 0.4, rt=0.3)
        cal = carton(["Décembre", "chaque année"], 50).move_to([-4.2, 0.7, 0]); sh = bandeau("La session d'hiver", 26).next_to(cal, DOWN, buff=0.4)
        hm8 = hemicycle(0.9); hm8.move_to([2.8, 1.2, 0])
        self.at(S(8, 1) - 0.02, FadeIn(hm8, shift=0.2 * DOWN), rt=0.3)
        self.at(W(8, 1, "décembre") - 0.5, FadeIn(cal, shift=0.2 * DOWN), rt=0.3); self.son("tic")
        self.at(W(8, 1, "session") - 0.4, FadeIn(sh, shift=0.15 * UP), rt=0.3); self.son("plop", 0.7)
        # 8.2 — le vote est secret
        ur = urne(1.3).move_to([1.2, -1.6, 0]); bu = petit_bulletin(1.4).move_to([1.2, 0.1, 0]); cdn = cadenas(0.9).move_to([2.6, -1.5, 0]); ls = bandeau("Vote secret", 24).move_to([4.6, -1.5, 0])
        self.at(S(8, 2) - 0.02, FadeIn(ur, shift=0.2 * UP), FadeIn(bu, scale=0.6), rt=0.3)
        self.at(W(8, 2, "secret") - 0.35, bu.animate.move_to(ur.get_top() + [0, -0.15, 0]).set_opacity(0), FadeIn(cdn, scale=0.5), FadeIn(ls), rt=0.4); self.son("plop")
        # 8.3 — il faut plus de la moitié des bulletins valables
        self.vider(S(8, 3) - 0.35, rt=0.3)
        L = 9.0; fond = Rectangle(width=L, height=0.9, fill_color=ROUGE_4, fill_opacity=0.8, stroke_color=CREME, stroke_width=3).move_to([0, 0.2, 0])
        plein = Rectangle(width=0.05, height=0.9, fill_color=CREME, fill_opacity=1, stroke_width=0).align_to(fond, LEFT).set_y(0.2)
        tb = puce("Les bulletins valables", 30).move_to([0, 1.7, 0]); mi = DashedLine([0, -0.55, 0], [0, 0.95, 0], color=AMBRE, stroke_width=6); lm = bandeau("La moitié", 24).move_to([0, -1.0, 0])
        self.at(S(8, 3) - 0.02, FadeIn(fond), FadeIn(tb, scale=0.85), rt=0.3)
        self.at(W(8, 3, "moitié") - 0.6, Create(mi), FadeIn(lm), rt=0.3); self.son("tic")
        cible = Rectangle(width=L * 0.58, height=0.9, fill_color=CREME, fill_opacity=1, stroke_width=0).align_to(fond, LEFT).set_y(0.2)
        ok = ligne_coche(True, "Plus de la moitié : élu", None, 30).move_to([0, -2.1, 0])
        self.at(W(8, 3, "bulletins") - 0.1, Transform(plein, cible), FadeIn(ok, shift=0.15 * UP), rt=0.6); self.son("ding", 0.6)
        # 9.1 — le mandat dure un an
        self.vider(S(9, 1) - 0.4, rt=0.3)
        p9 = pres_a(president(2.2), -4.6, -2.5); an = carton("1 an", 56).move_to([-1.3, 1.2, 0])
        self.at(S(9, 1) - 0.02, FadeIn(p9, shift=0.3 * UP), rt=0.3)
        self.at(W(9, 1, "an") - 0.4, FadeIn(an, scale=0.7), rt=0.3); self.son("tic")
        # 9.2 — et l'article 176 de la Constitution interdit de l'enchaîner
        a9 = article("Art. 176 Cst.", 28).move_to([3.4, 2.3, 0])
        y1 = carton("2027", 40).move_to([2.0, 0.3, 0]); y2 = carton("2028", 40).move_to([4.8, 0.3, 0]); c1 = coche(True, 0.36).move_to(y1.get_corner(UR)); c2 = coche(False, 0.36).move_to(y2.get_corner(UR))
        self.at(W(9, 2, "article") - 0.4, FadeIn(a9, shift=0.2 * DOWN), rt=0.3); self.son("ding", 0.6)
        self.at(W(9, 2, "enchaîner") - 0.6, FadeIn(y1, shift=0.2 * UP), FadeIn(c1), FadeIn(y2, shift=0.2 * UP), rt=0.35); self.son("plop")
        # 9.3 — le président ne peut pas être réélu pour l'année suivante
        l9 = bandeau("Pas réélu pour l'année suivante", 24).move_to([3.4, -1.1, 0])
        self.at(W(9, 3, "réélu") - 0.4, FadeIn(c2, scale=2), y2.animate.set_opacity(0.55), FadeIn(l9, shift=0.15 * UP), rt=0.35); self.son("thud", 0.6)
        # 10.1 — le même jour, le Parlement élit un vice-président du Conseil fédéral
        self.vider(S(10, 1) - 0.4, rt=0.3)
        p10 = pres_a(president(2.0), -4.2, -2.4); vp = au_pied(membre(1, 2.0, "content"), -0.6, -2.4); iv = sur(insigne("Vice-présidence", 20), vp, 0.5)
        hm10 = hemicycle(0.8); hm10.move_to([4.6, 1.5, 0])
        self.at(S(10, 1) - 0.02, FadeIn(p10), FadeIn(hm10, shift=0.2 * DOWN), entre(vp), rt=0.35); self.son("hop")
        fv = fl(hm10.get_left() + [-0.2, -0.2, 0], iv.get_right() + [0.25, 0.1, 0], AMBRE, 8)
        self.at(W(10, 1, "vice") - 0.4, FadeIn(iv, shift=0.2 * DOWN), GrowArrow(fv), vp.animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.4); self.son("ding", 0.6)
        # 10.2 — là aussi, pour un an
        an2 = carton("1 an", 40).move_to([-0.6, 2.3, 0])
        self.at(W(10, 2, "an") - 0.45, FadeIn(an2, scale=0.7), rt=0.3); self.son("tic")
        # 10.3 — et le président sortant ne peut pas prendre cette place
        so = au_pied(membre(5, 2.0, "neutre"), 4.3, -2.1); lso = sous(so, "Le président sortant", 22)
        self.at(S(10, 3) - 0.02, FadeOut(VGroup(hm10, fv)), entre(so, LEFT), FadeIn(lso), rt=0.35); self.son("plop")
        fs = fl(so.get_left() + [-0.3, 0.9, 0], iv.get_right() + [0.3, -0.1, 0], CREME, 7); xs = coche(False, 0.4).move_to(fs.get_center())
        self.at(W(10, 3, "pas") - 0.3, GrowArrow(fs), rt=0.3)
        self.at(W(10, 3, "place") - 0.4, FadeIn(xs, scale=2), so.animate(rate_func=there_and_back).shift(0.1 * DOWN), rt=0.3); self.son("thud", 0.6)
        # 11.1 — nous avons détaillé ce scrutin dans la vidéo sur l'élection du Conseil fédéral
        self.vider(S(11, 1) - 0.4, rt=0.3, lieu=None)
        ec = ecran(2.2).move_to([-3.4, 0.1, 0]); lv = puce("L'élection du Conseil fédéral", 30).move_to([2.2, 0.6, 0]); sv = bandeau("Le scrutin en détail : une autre vidéo", 22).move_to([2.2, -0.5, 0])
        self.at(S(11, 1) - 0.02, FadeIn(ec, scale=0.8), rt=0.3); self.son("plop")
        self.at(W(11, 1, "vidéo") - 0.4, FadeIn(lv, shift=0.2 * LEFT), FadeIn(sv, shift=0.2 * LEFT), ec.animate(rate_func=there_and_back).scale(1.06), rt=0.4); self.son("ding", 0.5)
        self.fin()
