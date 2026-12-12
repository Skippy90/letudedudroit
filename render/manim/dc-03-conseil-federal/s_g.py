from briques import *
from temps import E, M

PARTIS = ["UDC", "PS", "PLR", "Le Centre"]; COUL_P = [MENTHE, AMBRE, LILAS, CIEL]   # couleurs neutres : aucune n'est celle d'un parti


def rang(parts, e=0.8, y=0.0, noms=None):
    """Sept sièges groupés par force politique (couleurs neutres). g.gr[k] : le groupe ; g.et[k] : son étiquette."""
    g = VGroup(); g.gr = []; g.et = []; x = 0.0
    for k, n in enumerate(parts):
        ss = VGroup()
        for i in range(n):
            s_ = siege(e); p = bonhomme(1.3 * e, COUL_P[k], femme=((k + i) % 2 == 1)); p.h = 1.3 * e; visage(p, 1.3 * e, "content"); p.move_to(s_.get_center() + 0.18 * e * UP)
            ss.add(VGroup(s_, p))
        ss.arrange(RIGHT, buff=0.12 * e); ss.move_to([x + ss.width / 2, y, 0]); x += ss.width + 1.0 * e; g.gr.append(ss); g.add(ss)
        et = puce((noms[k] + " : " if noms else "") + str(n), 22).next_to(ss, DOWN, buff=0.25); g.et.append(et)
    dx = -g.get_center()[0]; g.shift(dx * RIGHT)
    for et in g.et: et.shift(dx * RIGHT)
    return g


class G(CF):
    L0, L1 = 65, 76

    def construct(self):
        self.debut(2); self.chap(3, "Les partis")
        # 65.1 — jusqu'ici, nous avons parlé des règles juridiques de l'élection
        cs = constit(None, 0.8).move_to([-1.3, 0.1, 0]); lo = loi_f("Loi", "", 0.72).move_to([1.3, 0.1, 0]); lr = puce("Les règles juridiques", 30).move_to([0, -2.1, 0])
        self.at(S(65, 1) - 0.02, entre(cs), entre(lo), rt=0.3); self.son("plop")
        self.at(W(65, 1, "règles") - 0.4, FadeIn(lr, shift=0.15 * UP), rt=0.3); self.son("ding")
        # 66.1 — en pratique, un autre élément joue un rôle majeur : la répartition des sièges entre les partis
        self.vider(S(66, 1) - 0.4, rt=0.3)
        sg = sieges(7, 0.9, 0.28).move_to([0, 1.2, 0]); tp = bandeau("En pratique", 24).move_to([0, 2.6, 0])
        ps = VGroup(*[manif(2, 0.85, "content", k, "Parti") for k in range(4)]).arrange(RIGHT, buff=0.9); au_pied(ps, 0, -2.6)
        self.at(S(66, 1) - 0.02, FadeIn(tp, shift=0.15 * DOWN), FadeIn(sg, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(W(66, 1, "répartition") - 0.5, LaggedStart(*[entre(p_) for p_ in ps], lag_ratio=0.12), rt=0.6); self.son("hop")
        fs = VGroup(*[fl(ps[k].get_top() + [0, 0.1, 0], sg[min(6, 2 * k)].get_bottom() + [0.3, -0.12, 0], AMBRE, 6) for k in range(4)])
        self.at(W(66, 1, "partis") - 0.4, LaggedStart(*[GrowArrow(f) for f in fs], lag_ratio=0.12), rt=0.6); self.son("ding")
        # 67.1 — cette répartition est traditionnellement associée à ce que l'on appelle la formule magique
        fm = puce("La formule magique", 44).move_to([0, -0.35, 0])
        self.at(W(67, 1, "formule") - 0.6, FadeOut(VGroup(ps, fs, tp)), FadeIn(fm, scale=0.8), rt=0.4); self.son("ding")
        self.sursaut(W(67, 1, "magique") - 0.1, *sg, h=0.1)
        # 68.1 — la formule apparaît en 1959
        self.vider(S(68, 1) - 0.4, rt=0.3)
        an = date_fr("Année", "1959").scale(0.95).move_to([-5.6, 1.5, 0])
        self.at(S(68, 1) - 0.02, entre(an, DOWN), rt=0.3); self.son("tic")
        # 68.2 — les quatre principaux partis de l'époque se répartissent les sept sièges : deux, deux, deux, un
        r59 = rang((2, 2, 2, 1), 0.85, -0.3); r59.shift(0.9 * RIGHT)
        for et in r59.et: et.shift(0.9 * RIGHT)
        t59 = bandeau("Quatre partis, sept sièges", 24).move_to([1.0, 2.3, 0])
        for g_ in r59.gr: g_.set_opacity(0.3)
        self.at(S(68, 2) - 0.02, FadeIn(t59, shift=0.15 * DOWN), rt=0.3)
        self.at(W(68, 2, "sept") - 0.4, LaggedStart(*[FadeIn(g_, shift=0.2 * UP) for g_ in r59.gr], lag_ratio=0.1), rt=0.5); self.son("hop", 0.6)
        for k, (m, n_) in enumerate((("deux", 1), ("deux", 2), ("deux", 3), ("un", 1))):
            t = W(68, 2, m, n_) if m == "deux" else E(68, 2) - 0.5
            self.at(t - 0.3, r59.gr[k].animate.set_opacity(1), FadeIn(r59.et[k], scale=0.6), rt=0.3); self.son("plop")
        # 69.1 — cette répartition a évolué avec les rapports de force politiques
        ev = bandeau("Une répartition qui évolue", 24).move_to([1.0, -2.68, 0])
        self.at(S(69, 1) + 0.2, FadeIn(ev, shift=0.15 * UP), r59.gr[0].animate(rate_func=there_and_back).shift(0.15 * UP), r59.gr[3].animate(rate_func=there_and_back).shift(0.15 * DOWN), rt=0.6); self.son("souffle", 0.6)
        self.at(W(69, 1, "rapports") - 0.2, r59.gr[1].animate(rate_func=there_and_back).shift(0.15 * DOWN), r59.gr[2].animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.6)
        # 70.1 / 70.2 — depuis 2015 : deux sièges à l'UDC, deux au PS, deux au PLR, un au Centre (l'ancien PDC)
        self.vider(S(70, 1) - 0.4, rt=0.3)
        a15 = date_fr("Depuis", "2015").scale(0.95).move_to([-5.6, 1.5, 0])
        r15 = rang((2, 2, 2, 1), 0.85, -0.3, PARTIS); r15.shift(0.9 * RIGHT)
        for et in r15.et: et.shift(0.9 * RIGHT)
        for g_ in r15.gr: g_.set_opacity(0.3)
        self.at(S(70, 1) - 0.02, entre(a15, DOWN), FadeIn(VGroup(*r15.gr), shift=0.2 * UP), rt=0.35); self.son("tic")
        self.at(W(70, 1, "union") - 0.6, r15.gr[0].animate.set_opacity(1), FadeIn(r15.et[0], scale=0.6), rt=0.3); self.son("plop")
        self.at(W(70, 1, "socialiste") - 0.6, r15.gr[1].animate.set_opacity(1), FadeIn(r15.et[1], scale=0.6), rt=0.3); self.son("plop")
        self.at(W(70, 2, "libéral") - 0.6, r15.gr[2].animate.set_opacity(1), FadeIn(r15.et[2], scale=0.6), rt=0.3); self.son("plop")
        self.at(W(70, 2, "centre") - 0.5, r15.gr[3].animate.set_opacity(1), FadeIn(r15.et[3], scale=0.6), rt=0.3); self.son("plop")
        apd = bandeau("l'ancien PDC", 20).next_to(r15.et[3], DOWN, buff=0.15)
        self.at(W(70, 2, "ancien") - 0.3, FadeIn(apd, shift=0.1 * UP), rt=0.3)
        # 71.1 — mais attention : la formule magique n'est pas une disposition de la Constitution
        self.vider(S(71, 1) - 0.4, rt=0.3)
        at = VGroup(panneau_danger(0.7), puce("Attention", 28)).arrange(RIGHT, buff=0.3).move_to([0, 2.55, 0])
        cs = constit(None, 0.95).move_to([-4.2, -0.3, 0]); fm = puce("La formule magique", 32).move_to([3.0, -0.3, 0])
        lk = lien_casse(cs.get_right() + [0.3, 0, 0], fm.get_left() + [-0.3, 0, 0]); pc = bandeau("Pas dans la Constitution", 26).move_to([0.5, -2.3, 0])
        self.at(S(71, 1) - 0.02, FadeIn(at, scale=0.85), rt=0.3); self.son("tic")
        self.at(W(71, 1, "formule") - 0.5, FadeIn(fm, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(71, 1, "constitution") - 0.6, entre(cs), Create(lk), FadeIn(pc, shift=0.15 * UP), rt=0.4); self.son("thud", 0.6)
        # 72.1 — aucun article n'oblige le Parlement à attribuer les sièges à ces quatre partis selon cette répartition
        self.vider(S(72, 1) - 0.4, rt=0.3)
        ar = article("Art. … ?", 30).move_to([-4.3, 0.6, 0]); xa = barre_x(ar, 9); la_ = sous(ar, "Aucun article ne l'impose", 22)
        hm = hemicycle(1.0); hm.move_to([3.2, -0.6, 0]); lh = sous(hm, "Le Parlement reste libre", 22)
        self.at(S(72, 1) - 0.02, FadeIn(ar, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(72, 1, "oblige") - 0.3, Create(xa), FadeIn(la_), rt=0.3); self.son("thud", 0.5)
        self.at(W(72, 1, "parlement") - 0.4, FadeIn(hm, scale=0.9), FadeIn(lh), rt=0.4); self.son("ding")
        # 73.1 — une pratique politique : un gouvernement représentatif de plusieurs forces politiques
        self.vider(S(73, 1) - 0.4, rt=0.3)
        pp = puce("Une pratique politique", 36).move_to([0, 2.2, 0]); r = rang((2, 2, 2, 1), 0.85, -0.6)
        for g_ in r.gr: g_.set_opacity(0.3)
        self.at(S(73, 1) - 0.02, FadeIn(VGroup(*r.gr), shift=0.2 * UP), rt=0.3)
        self.at(W(73, 1, "pratique") - 0.5, FadeIn(pp, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(73, 1, "gouvernement") - 0.5, LaggedStart(*[g_.animate.set_opacity(1) for g_ in r.gr], lag_ratio=0.15), rt=0.7); self.son("hop")
        # 74.1 — c'est ce qu'on appelle la concordance
        cc = puce("La concordance", 40).move_to([0, 2.2, 0])
        self.at(W(74, 1, "concordance") - 0.5, FadeOut(pp, shift=0.2 * UP), FadeIn(cc, scale=0.85), rt=0.35); self.son("ding")
        # 74.2 — dans d'autres systèmes, la majorité gouverne seule face à une opposition parlementaire
        self.vider(S(74, 2) - 0.4, garder=(cc,), rt=0.3)
        self.play(cc.animate.scale(0.65).move_to([0, 2.75, 0]), run_time=0.25)
        va = vignette(-3.65, None, "Dans d'autres systèmes", None, 6.9, 4.3, -0.75, 24); va.t.become(bandeau("Dans d'autres systèmes", 24).move_to(va.t))
        mj = VGroup(*[bonhomme(0.95, COUL_P[0], femme=(i % 2 == 1)) for i in range(5)]).arrange(RIGHT, buff=0.15, aligned_edge=DOWN).move_to([-5.0, -1.2, 0])
        op = VGroup(*[bonhomme(0.95, COUL_P[1], femme=(i % 2 == 0)) for i in range(3)]).arrange(RIGHT, buff=0.15, aligned_edge=DOWN).move_to([-1.9, -1.2, 0])
        for b in (*mj, *op): b.h = 0.95; visage(b, 0.95, "neutre")
        lmj = T("la majorité gouverne", 18, CREME).next_to(mj, DOWN, buff=0.2); lop = T("l'opposition", 18, CREME).next_to(op, DOWN, buff=0.2)
        self.at(S(74, 2) + 0.2, FadeIn(va.f), FadeIn(va.t), rt=0.3)
        self.at(W(74, 2, "majorité") - 0.4, FadeIn(mj, shift=0.2 * UP), FadeIn(lmj), rt=0.3); self.son("plop")
        self.at(W(74, 2, "opposition") - 0.5, FadeIn(op, shift=0.2 * UP), FadeIn(lop), rt=0.3); self.son("plop")
        # 74.3 — en Suisse, plusieurs grands partis participent ensemble à l'exécutif
        vb = vignette(3.65, None, "En Suisse", None, 6.9, 4.3, -0.75, 24); vb.t.become(bandeau("En Suisse", 24).move_to(vb.t))
        ens = VGroup(*[bonhomme(0.95, COUL_P[k], femme=(i % 2 == 1)) for i, k in enumerate((0, 0, 1, 1, 2, 2, 3))]).arrange(RIGHT, buff=0.15, aligned_edge=DOWN).move_to([3.65, -1.2, 0])
        for b in ens: b.h = 0.95; visage(b, 0.95, "content")
        len_ = T("plusieurs partis gouvernent ensemble", 18, CREME).next_to(ens, DOWN, buff=0.2)
        self.at(S(74, 3) - 0.02, FadeIn(vb.f), FadeIn(vb.t), rt=0.3)
        self.at(W(74, 3, "plusieurs") - 0.4, LaggedStart(*[entre(b) for b in ens], lag_ratio=0.06), FadeIn(len_), rt=0.5); self.son("ding")
        # 75.1 — la formule magique éclaire la pratique, mais ne remplace jamais les règles constitutionnelles et légales du scrutin
        self.vider(S(75, 1) - 0.4, rt=0.3)
        k1 = carte_icone(rang((2, 2, 2, 1), 0.42, 0), "", 6.2, 3.4, 24, lignes=["La formule magique", "une pratique politique"]).move_to([-3.5, -0.4, 0])
        k2 = carte_icone(VGroup(constit(None, 0.5), loi_f("Loi", "", 0.45)).arrange(RIGHT, buff=0.3), "", 6.2, 3.4, 24, lignes=["Les règles du scrutin", "la Constitution et la loi"]).move_to([3.5, -0.4, 0])
        self.at(S(75, 1) - 0.02, entre(k1), rt=0.3); self.son("plop")
        nr = puce("ne remplace jamais", 26).move_to([0, 2.1, 0])
        self.at(W(75, 1, "remplace") - 0.6, FadeIn(nr, scale=0.85), rt=0.3); self.son("tic")
        self.at(W(75, 1, "règles") - 0.5, entre(k2), rt=0.3); self.son("ding")
        ck = coche(True, 0.32).move_to(k2.get_corner(UR) + [-0.15, -0.15, 0])
        self.at(E(75, 1) - 0.6, FadeIn(ck, scale=2.5), rt=0.3)
        self.fin()
