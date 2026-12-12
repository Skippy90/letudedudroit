from briques import *
from temps import E, M


def chambre(x, titre_, n, cols, couleur, nb):
    """La carte d'une chambre : son nom, ses sièges comptés. g.f, g.t, g.pts, g.nb."""
    f = RoundedRectangle(corner_radius=0.22, width=6.9, height=4.0, fill_color=ROUGE_3, fill_opacity=0.8, stroke_width=0).move_to([x, -0.85, 0])
    t = puce(titre_, 26).move_to([x, 0.7, 0]); pts = points(n, cols, couleur); pts.move_to([x, -0.75, 0])
    nbt = bandeau(nb, 24).move_to([x, -0.05 if n < 100 else 0.05, 0])
    if n >= 100: pts.move_to([x, -1.05, 0])
    g = VGroup(f, t, pts, nbt); g.f, g.t, g.pts, g.nb = f, t, pts, nbt; return g


class Bb(CF):
    L0, L1 = 8, 19

    def construct(self):
        self.debut(0)
        # 8.1 — il faut d'abord comprendre qui détient le pouvoir de l'élire
        q = question(["Qui élit le Conseil fédéral ?"], 42).move_to([0, 1.6, 0])
        sg = sieges(7, 0.95, 0.3).move_to([0, -1.1, 0]); qm = VGroup(*[T("?", 44, AMBRE).move_to(s_.get_center() + 0.3 * UP) for s_ in sg])
        self.at(S(8, 1) - 0.02, FadeIn(sg, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(W(8, 1, "qui") - 0.4, FadeIn(q, scale=0.85), LaggedStart(*[FadeIn(m, scale=0.4) for m in qm], lag_ratio=0.08), rt=0.5); self.son("ding")
        # 9.1 — le Parlement fédéral, appelé Assemblée fédérale, est composé de deux chambres
        self.vider(S(9, 1) - 0.4, rt=0.3)
        pal = palais_ch(2.6).move_to([0, 0.4, 0]); lpa = bandeau("Le Parlement fédéral", 26).next_to(pal, DOWN, buff=0.2); laf = puce("L'Assemblée fédérale", 30).next_to(pal, DOWN, buff=0.2)
        self.at(S(9, 1) - 0.02, entre(pal), FadeIn(lpa), rt=0.3); self.son("plop")
        self.at(W(9, 1, "assemblée") - 0.4, FadeOut(lpa), FadeIn(laf, scale=0.85), rt=0.3); self.son("ding")
        cn = chambre(-3.65, "Le Conseil national", 200, 25, CREME, "200 membres"); ce = chambre(3.65, "Le Conseil des États", 46, 23, AMBRE, "46 membres")
        self.at(W(9, 1, "deux") - 0.4, FadeOut(laf), pal.animate.scale(0.5).move_to([0, 2.45, 0]), FadeIn(cn.f), FadeIn(ce.f), rt=0.4); self.son("hop")
        # 10.1 / 10.2 — le Conseil national : deux cents membres, il représente le peuple suisse
        self.at(S(10, 1) - 0.02, FadeIn(cn.t, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(10, 1, "deux") - 0.4, LaggedStart(*[FadeIn(p_) for p_ in cn.pts], lag_ratio=0.004), FadeIn(cn.nb), rt=0.7); self.son("ding", 0.7)
        rp = VGroup(groupe(4, 0.75, "content", 1), T("représente le peuple", 22, CREME)).arrange(RIGHT, buff=0.3).move_to([-3.65, -2.3, 0])
        self.at(W(10, 2, "peuple") - 0.5, FadeIn(rp, shift=0.15 * UP), rt=0.3); self.son("plop")
        # 11.1 / 11.2 — le Conseil des États : quarante-six membres, il représente les cantons
        self.at(S(11, 1) - 0.02, FadeIn(ce.t, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(11, 1, "quarante") - 0.4, LaggedStart(*[FadeIn(p_) for p_ in ce.pts], lag_ratio=0.01), FadeIn(ce.nb), rt=0.6); self.son("ding", 0.7)
        rc = VGroup(carte_ch(1.5), T("représente les cantons", 22, CREME)).arrange(RIGHT, buff=0.3).move_to([3.65, -2.2, 0])
        self.at(W(11, 2, "canton") - 0.5, FadeIn(rc, shift=0.15 * UP), rt=0.3); self.son("plop")
        # 12.1 — habituellement, ces deux chambres délibèrent séparément
        mur = DashedLine([0, 1.1, 0], [0, -2.85, 0], color=CREME, stroke_width=7); ls = bandeau("Séparément", 24).move_to([0, -0.85, 0])
        self.at(W(12, 1, "séparément") - 0.6, Create(mur), FadeIn(ls, shift=0.15 * DOWN), rt=0.35); self.son("thud", 0.5)
        # 12.2 — mais pour certaines décisions, elles se réunissent en une seule assemblée
        hm = hemicycle(1.3); hm.move_to([0, -1.25, 0])
        self.at(S(12, 2) - 0.3, FadeOut(VGroup(mur, ls, rp, rc, cn.f, ce.f, cn.t, ce.t, cn.nb, ce.nb, pal, laf)), rt=0.35)
        self.at(W(12, 2, "réunissent") - 0.5, ReplacementTransform(cn.pts, hm.cn), ReplacementTransform(ce.pts, hm.ce), FadeIn(hm.trib), rt=1.1); self.son("souffle", 0.9)
        # 13.1 — on parle alors de l'Assemblée fédérale, Chambres réunies
        t13 = puce("L'Assemblée fédérale (Chambres réunies)", 30).move_to([0, 2.55, 0])
        self.at(W(13, 1, "assemblée") - 0.5, FadeIn(t13, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(13, 1, "chambre") - 0.3, hm.ce.animate(rate_func=there_and_back).shift(0.1 * UP), hm.cn.animate(rate_func=there_and_back).shift(0.1 * UP), rt=0.5)
        # 14.1 — c'est cette assemblée, composée de 246 parlementaires, qui élit les sept membres du Conseil fédéral
        self.at(S(14, 1) - 0.3, hm.animate.scale(0.82).move_to([-3.7, -1.3, 0]), rt=0.4)
        n246 = VGroup(T("200 + 46 =", 28, CREME), T("246", 60, AMBRE)).arrange(RIGHT, buff=0.3).move_to([-3.7, 1.4, 0])
        self.at(W(14, 1, "deux") - 0.4, FadeIn(n246, shift=0.15 * DOWN), rt=0.35); self.son("ding")
        c7 = au_pied(conseil(1.05, "content"), 4.0, -1.7); l7 = sous(c7, "Les sept membres du Conseil fédéral", 20)
        f7 = fl([-0.4, -1.1, 0], [1.4, -1.1, 0], AMBRE, 10); ur = urne(0.9).move_to([0.5, 0.0, 0])
        self.at(W(14, 1, "élit") - 0.45, GrowArrow(f7), FadeIn(ur, scale=0.7), rt=0.3); self.son("plop")
        self.at(W(14, 1, "sept") - 0.4, LaggedStart(*[entre(b) for b in c7], lag_ratio=0.07), FadeIn(l7), rt=0.6); self.son("hop")
        # 15.1 / 15.2 — article 168 de la Constitution ; l'article 175 précise la composition et le mode d'élection
        self.vider(S(15, 1) - 0.4, rt=0.3)
        cs = constit(None, 0.95).move_to([-4.6, -0.4, 0])
        a1 = article("Art. 168 Cst.", 28).move_to([1.6, 1.45, 0]); b1 = bandeau("L'Assemblée fédérale élit le Conseil fédéral", 24).next_to(a1, DOWN, buff=0.22)
        a2 = article("Art. 175 Cst.", 28).move_to([1.6, -1.05, 0]); b2 = bandeau("Composition et mode d'élection du gouvernement", 24).next_to(a2, DOWN, buff=0.22)
        self.at(S(15, 1) - 0.02, entre(cs), rt=0.3); self.son("plop")
        self.at(W(15, 1, "article") - 0.45, FadeIn(a1, shift=0.3 * LEFT), rt=0.3); self.son("ding")
        self.at(W(15, 1, "constitution") - 0.3, FadeIn(b1, shift=0.15 * UP), cs.animate(rate_func=there_and_back).scale(1.06), rt=0.35)
        self.at(W(15, 2, "article") - 0.4, FadeIn(a2, shift=0.3 * LEFT), rt=0.3); self.son("ding")
        self.at(W(15, 2, "composition") - 0.4, FadeIn(b2, shift=0.15 * UP), rt=0.3)
        # 16.1 à 16.3 — une élection indirecte : les citoyens élisent le Parlement, qui élit le gouvernement
        self.vider(S(16, 1) - 0.4, rt=0.3)
        ti = puce("Une élection indirecte", 34).move_to([0, 2.5, 0])
        ci = au_pied(trio(1.5, "content"), -5.4, -1.6); lci = sous(ci, "Les citoyens", 22)
        pa = ic_parlement(1.25).move_to([0, -0.9, 0]); lpa = bandeau("Le Parlement", 22).move_to([0, -2.1, 0])
        go = au_pied(conseil(0.85, "content"), 5.0, -1.6); lgo = sous(go, "Le gouvernement", 22)
        u1 = urne(0.7).move_to([-2.9, 0.35, 0]); u2 = urne(0.7).move_to([2.6, 0.35, 0])
        f1 = fl([-4.1, -0.8, 0], [-1.9, -0.8, 0], AMBRE, 9); f2 = fl([1.8, -0.8, 0], [3.2, -0.8, 0], AMBRE, 9)
        self.at(S(16, 1) - 0.02, entre(ci), FadeIn(lci), rt=0.3); self.son("plop")
        self.at(W(16, 1, "élection") - 0.4, FadeIn(ti, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(16, 2, "élisent") - 0.4, FadeIn(u1, scale=0.7), GrowArrow(f1), rt=0.3); self.son("hop")
        self.at(W(16, 2, "parlement") - 0.5, entre(pa), FadeIn(lpa), rt=0.3); self.son("plop")
        self.at(W(16, 3, "ensuite") - 0.5, FadeIn(u2, scale=0.7), GrowArrow(f2), rt=0.3); self.son("hop")
        self.at(W(16, 3, "gouvernement") - 0.5, LaggedStart(*[entre(b) for b in go], lag_ratio=0.06), FadeIn(lgo), rt=0.5); self.son("plop")
        # 17.1 — le Conseil fédéral n'est pas constitué automatiquement par le parti qui gagne les élections fédérales
        self.vider(S(17, 1) - 0.4, rt=0.3)
        at = VGroup(panneau_danger(0.7), puce("Une distinction importante", 28)).arrange(RIGHT, buff=0.3).move_to([0, 2.6, 0])
        self.at(S(17, 1) + 0.1, FadeIn(at, scale=0.85), rt=0.3); self.son("tic")
        vg = vignette(-3.65, False, "Le parti qui gagne les élections", "forme seul le gouvernement", 6.9, 4.4, -0.7, 22)
        un = VGroup(*[membre(1, 0.95, "content") for _ in range(7)]).arrange(RIGHT, buff=0.22, aligned_edge=DOWN); un.move_to([-3.65, -1.4, 0])
        self.at(W(17, 1, "conseil") - 0.4, FadeIn(vg.f), LaggedStart(*[entre(b) for b in un], lag_ratio=0.05), rt=0.5); self.son("plop")
        self.at(W(17, 1, "pas") - 0.3, FadeIn(vg.t, shift=0.15 * DOWN), rt=0.3); self.son("thud", 0.5)
        self.sursaut(W(17, 1, "gagne") - 0.2, *un, h=0.08)
        # 18.1 — plusieurs partis politiques participent traditionnellement au gouvernement
        vd = vignette(3.65, True, "Plusieurs partis", "participent au gouvernement", 6.9, 4.4, -0.7, 22)
        pl = VGroup(*[membre(k, 0.95, "content") for k in (0, 0, 1, 1, 2, 2, 3)]).arrange(RIGHT, buff=0.22, aligned_edge=DOWN); pl.move_to([3.65, -1.4, 0])
        self.at(S(18, 1) - 0.02, FadeIn(vd.f), LaggedStart(*[entre(b) for b in pl], lag_ratio=0.05), rt=0.5); self.son("plop")
        self.at(W(18, 1, "participent") - 0.4, FadeIn(vd.t, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        # 18.2 — nous verrons pourquoi lorsque nous aborderons la formule magique
        fm = bandeau("Pourquoi ? La formule magique, plus loin", 22).move_to([3.65, -2.5, 0])
        self.at(W(18, 2, "formule") - 0.5, FadeIn(fm, shift=0.15 * UP), *[b.animate(rate_func=there_and_back).shift(0.1 * UP) for b in pl], rt=0.4); self.son("tic")
        self.fin()
