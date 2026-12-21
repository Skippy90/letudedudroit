from commun6 import *


class Ee(CF):
    L0, L1 = 27, 34

    def construct(self):
        self.debut(1); self.lieu0("bureau"); self.chap(2, "Décider seul ?", lieu="salle")
        # 27.1 — que peut-il décider seul ?
        q = question(["Que peut-il décider seul ?"], 42).move_to([0, 2.3, 0]); p = pres_a(president(2.0, "perplexe"), 0, -2.4)
        self.at(S(27, 1) - 0.02, FadeIn(q, scale=0.85), FadeIn(p, shift=0.3 * UP), rt=0.35); self.son("ding", 0.6)
        # 27.2 — en règle générale, les décisions appartiennent au collège
        self.vider(S(27, 2) - 0.35, rt=0.3)
        tb = table7(-3.2, -1.3, 1.0, "content", 2.8, 1.15); ceindre(tb.m[0]); ip = sur(insigne("Présidence", 18), tb.m[0]); dc = decision("Décision", True, "LE COLLÈGE", 1.2).move_to(tb.t.get_center() + [0, 0.15, 0])
        rg = ligne_coche(True, "La règle : le collège décide", None, 28).move_to([3.4, 1.6, 0])
        self.at(S(27, 2) - 0.02, FadeIn(tb.t), FadeIn(tb.m, shift=0.15 * UP), FadeIn(ip), rt=0.35); self.son("plop")
        self.at(W(27, 2, "décisions") - 0.4, FadeIn(dc, scale=1.5), FadeIn(rg, shift=0.2 * LEFT), *[m.animate(rate_func=there_and_back).shift(0.1 * UP) for m in tb.m], rt=0.4); self.son("thud", 0.5)
        # 27.3 — mais la loi donne au président quelques compétences pour agir seul
        lo = loi_f("Loi", "fédérale", 0.8).move_to([3.4, -0.4, 0]); ex = bandeau("Quelques exceptions : le président seul", 22).move_to([3.4, -2.6, 0])
        self.at(W(27, 3, "loi") - 0.4, entre(lo), rt=0.3); self.son("plop")
        self.at(W(27, 3, "seul") - 0.6, FadeIn(ex, shift=0.15 * UP), tb.m[0].animate(rate_func=there_and_back).shift(0.16 * UP), rt=0.35); self.son("ding", 0.5)
        # 28.1 — la principale, c'est l'urgence, à l'article 26 de la loi sur l'organisation du gouvernement
        self.vider(S(28, 1) - 0.4, rt=0.3, lieu="nuit")
        pd = panneau_danger(1.5).move_to([-4.6, 1.3, 0]); tu = puce("L'urgence", 40).move_to([-1.6, 1.3, 0]); a26 = article("Art. 26 LOGA", 28).move_to([2.0, 1.3, 0])
        p28 = pres_a(president(1.9, "decide"), -4.6, -2.5)
        self.at(S(28, 1) - 0.02, FadeIn(p28, shift=0.3 * UP), rt=0.3)
        self.at(W(28, 1, "urgence") - 0.45, FadeIn(pd, scale=0.5), FadeIn(tu, scale=0.85), rt=0.3); self.son("thud", 0.6)
        self.at(W(28, 1, "article") - 0.4, FadeIn(a26, shift=0.2 * DOWN), rt=0.3); self.son("ding", 0.5)
        # 28.2 — le président peut alors ordonner des mesures provisionnelles, c'est-à-dire des mesures provisoires
        mp = decision("Mesures provisionnelles", True, "LE PRÉSIDENT", 1.25).move_to([1.2, -0.9, 0]); eq = bandeau("c'est-à-dire : provisoires", 24).next_to(mp, DOWN, buff=0.35)
        self.at(W(28, 2, "mesures") - 0.45, FadeIn(mp, scale=1.5), p28.p.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35); self.son("thud", 0.5)
        self.at(W(28, 2, "provisoires") - 0.6, FadeIn(eq, shift=0.15 * UP), rt=0.3); self.son("tic")
        # 29.1 — et si le Conseil fédéral ne peut pas être réuni, le président décide à sa place
        self.vider(S(29, 1) - 0.4, rt=0.3)
        sg = sieges(6, 0.8, 0.22).move_to([2.6, -0.6, 0]); ls = bandeau("Le Conseil fédéral ne peut pas être réuni", 22).next_to(sg, DOWN, buff=0.3)
        qm = VGroup(*[T("?", 34, AMBRE).move_to(s_.get_center() + [0, 0.25, 0]) for s_ in sg])
        p29 = pres_a(president(1.9, "decide"), -4.9, -2.4)
        self.at(S(29, 1) - 0.02, FadeIn(p29, shift=0.3 * UP), FadeIn(sg, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(W(29, 1, "réuni") - 0.5, LaggedStart(*[FadeIn(q_, scale=2) for q_ in qm], lag_ratio=0.08), FadeIn(ls), rt=0.45); self.son("tic")
        d29 = decision("Décision", True, "LE PRÉSIDENT, SEUL", 1.15).move_to([-2.1, 1.3, 0])
        self.at(W(29, 1, "décide") - 0.4, FadeIn(d29, scale=1.5), p29.p.animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.35); self.son("thud")
        # 30.1 — mais il y a une contrepartie
        cp = puce("La contrepartie", 34).move_to([1.2, 2.6, 0])
        self.at(S(30, 1) - 0.02, FadeIn(cp, scale=0.85), rt=0.3); self.son("plop")
        # 30.2 — les décisions prises dans ces situations doivent ensuite être soumises à la ratification du Conseil fédéral
        co = au_pied(conseil(1.25, "neutre", n=6), 2.6, -1.25)
        self.at(S(30, 2) - 0.02, FadeOut(VGroup(sg, qm, ls)), LaggedStart(*[entre(b) for b in co], lag_ratio=0.06), rt=0.45); self.son("hop")
        self.at(W(30, 2, "soumises") - 0.4, d29.animate(path_arc=-0.5).scale(0.85).move_to([2.6, 0.95, 0]), rt=0.55); self.son("souffle", 0.6)
        rt_ = tampon_vert("Ratification", 24).move_to([2.6, -2.4, 0])
        self.at(W(30, 2, "ratification") - 0.5, FadeIn(rt_, scale=1.6), *[b.animate(rate_func=there_and_back).shift(0.1 * UP) for b in co], rt=0.35); self.son("thud")
        # 31.1 — le collège peut aussi lui confier une affaire importante qui relève d'un autre département
        self.vider(S(31, 1) - 0.4, rt=0.3, lieu="salle")
        c31 = au_pied(conseil(1.3, "content", n=6), 3.3, -2.3); p31 = pres_a(president(1.9), -4.6, -2.4)
        ds = dossier(1.1).move_to([3.3, 0.2, 0]); la = bandeau("Une affaire d'un autre département", 22).move_to([3.3, 1.1, 0])
        self.at(S(31, 1) - 0.02, FadeIn(p31, shift=0.3 * UP), LaggedStart(*[entre(b) for b in c31], lag_ratio=0.06), rt=0.4); self.son("hop")
        self.at(W(31, 1, "affaire") - 0.4, FadeIn(ds, scale=0.6), FadeIn(la, shift=0.15 * DOWN), rt=0.3); self.son("plop")
        self.at(W(31, 1, "département") - 0.5, donner(ds, main_de(p31.p) + [0.55, 0.2, 0], 0.6, 0.6), rt=0.6); self.son("hop", 0.6)
        # 31.2 — mais jamais au-delà de la fin de son année
        lim = carton(["Jamais au-delà", "de la fin de son année"], 34).move_to([-2.9, 2.3, 0]); sb = sablier(1.0).next_to(lim, LEFT, buff=0.3)
        self.at(W(31, 2, "jamais") - 0.3, FadeIn(lim, scale=0.8), FadeIn(sb, scale=0.6), rt=0.35); self.son("thud", 0.5)
        # 32.1 — l'inverse existe
        self.vider(S(32, 1) - 0.4, rt=0.3)
        ti = puce("L'inverse", 34).move_to([0, 2.7, 0])
        p32 = pres_a(president(1.9), -4.0, -2.4); d0 = dep(0, 3.6, 1.2, 20).move_to([-4.0, 1.4, 0])
        self.at(S(32, 1) - 0.02, FadeIn(ti, scale=0.85), FadeIn(p32, shift=0.3 * UP), rt=0.3); self.son("plop")
        # 32.2 — en situation extraordinaire, si l'affaire relève de son propre département, le collège peut confier la direction des débats au vice-président
        vp = au_pied(membre(1, 1.9, "content"), 3.6, -2.4); lvp = sur(insigne("Vice-présidence", 18), vp, 0.45)
        self.at(W(32, 2, "propre") - 0.5, FadeIn(d0, shift=0.2 * DOWN), rt=0.3); self.son("plop")
        self.at(W(32, 2, "collège") - 0.4, entre(vp), FadeIn(lvp), rt=0.3)
        dd = carton(["La direction", "des débats"], 30, fond=AMBRE, texte=ENCRE).move_to([-1.5, -0.4, 0])
        self.at(W(32, 2, "direction") - 0.4, FadeIn(dd, scale=0.8), rt=0.3)
        self.at(W(32, 2, "vice") - 0.5, dd.animate(path_arc=-0.5).move_to([1.0, -1.3, 0]), vp.animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.5); self.son("hop", 0.6)
        # 33.1 — et s'il est empêché ?
        self.vider(S(33, 1) - 0.4, rt=0.3)
        p33 = pres_a(president(1.9, "triste"), -3.2, -2.4); q33 = question(["Empêché ?"], 40).move_to([-3.2, 2.2, 0])
        self.at(S(33, 1) - 0.02, FadeIn(p33, shift=0.3 * UP), FadeIn(q33, scale=0.85), rt=0.3); self.son("tic")
        # 33.2 — le vice-président le remplace, et il assume alors toutes ses obligations
        v33 = au_pied(membre(1, 1.9, "decide"), 2.6, -2.4); lv = sous(v33, "Le vice-président", 22) if False else bandeau("Le vice-président", 22).move_to([2.6, 2.3, 0])
        self.at(W(33, 2, "vice") - 0.3, entre(v33, LEFT), FadeIn(lv), p33.p.animate.set_opacity(0.45), rt=0.35); self.son("hop")
        self.at(W(33, 2, "remplace") - 0.4, p33.i.animate(path_arc=-0.6).move_to(v33.get_top() + [0, 0.42, 0]), rt=0.5); self.son("ding", 0.6)
        ob = bandeau("Toutes ses obligations", 24).move_to([2.6, 1.55, 0]) if False else bandeau("Avec toutes ses obligations", 22).move_to([-0.3, -0.8, 0])
        self.at(W(33, 2, "obligations") - 0.6, FadeIn(ob, shift=0.15 * UP), v33.animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.35)
        self.fin()
