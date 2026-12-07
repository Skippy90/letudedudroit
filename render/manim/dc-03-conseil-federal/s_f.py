from briques import *
from temps import E, M

X0, LB = -2.6, 7.0     # origine et longueur des barres ; 240 suffrages valables sur toute la longueur


def ligne(k, lettre, y):
    """Un candidat et sa barre de voix. g.p (le candidat), g.fond, g.barre, g.nb ; g.val : voix affichées."""
    p = membre(k, 1.05, "content").move_to([X0 - 2.6, y + 0.05, 0])
    lt = VGroup(Circle(0.3, fill_color=CREME, fill_opacity=1, stroke_width=0), T(lettre, 28, ROUGE)).move_to([X0 - 1.5, y, 0])
    fond = Rectangle(width=LB, height=0.56, fill_color=ROUGE_4, fill_opacity=0.75, stroke_width=0).move_to([X0 + LB / 2, y, 0])
    b = Rectangle(width=0.04, height=0.56, fill_color=COUL_CF[k], fill_opacity=1, stroke_width=0).move_to([X0 + 0.02, y, 0])
    nb = T("0", 30, CREME).move_to([X0 + LB + 0.75, y, 0])
    g = VGroup(p, lt, fond, b, nb); g.p, g.lt, g.fond, g.barre, g.nb, g.y = p, lt, fond, b, nb, y; return g


def voix(g, n):
    """Animations : la barre s'étire jusqu'à n voix, le nombre change."""
    w = max(0.04, LB * n / 240); cible = g.barre.copy().stretch_to_fit_width(w).move_to([X0 + w / 2, g.y, 0])
    return [Transform(g.barre, cible), Transform(g.nb, T(str(n), 30, CREME).move_to(g.nb.get_center()))]


class Ff(CF):
    L0, L1 = 55, 65

    def construct(self):
        self.debut(2); self.poser_parcours(2, (0, 1), rt=0.2)
        # 55.1 — prenons un exemple fictif pour comprendre
        ex = puce("Un exemple fictif", 40).move_to([0, 0.3, 0])
        self.at(S(55, 1) - 0.02, FadeIn(ex, scale=0.8), rt=0.35); self.son("plop")
        # 56.1 — trois personnes sont en lice : les candidats A, B et C
        self.at(S(56, 1) - 0.4, ex.animate.scale(0.6).move_to([-5.0, 2.3, 0]), rt=0.35)
        la, lb, lc = ligne(0, "A", 0.9), ligne(1, "B", -0.2), ligne(2, "C", -1.3)
        for g, m in ((la, "a"), (lb, "b"), (lc, "c")):
            pass
        self.at(W(56, 1, "candidats") - 0.3, LaggedStart(*[AnimationGroup(entre(g.p), FadeIn(g.lt, scale=0.5)) for g in (la, lb, lc)], lag_ratio=0.35), rt=1.1); self.son("hop")
        # 56.2 — au premier tour, deux cent quarante suffrages valables sont exprimés
        tr = puce("1er tour", 28).move_to([0.9, 2.35, 0]); sv = bandeau("240 suffrages valables", 24).move_to([4.6, 2.35, 0])
        xs = X0 + LB * 121 / 240
        se = DashedLine([xs, -1.85, 0], [xs, 1.45, 0], color=AMBRE, stroke_width=6); st = T("121 : majorité absolue", 20, AMBRE).move_to([xs, -2.2, 0])
        self.at(S(56, 2) - 0.02, FadeIn(tr, scale=0.85), *[FadeIn(g.fond) for g in (la, lb, lc)], *[FadeIn(g.nb) for g in (la, lb, lc)], *[FadeIn(g.barre) for g in (la, lb, lc)], rt=0.35); self.son("plop")
        self.at(W(56, 2, "deux") - 0.4, FadeIn(sv, shift=0.15 * DOWN), FadeIn(se), FadeIn(st), rt=0.35); self.son("tic")
        # 57.1 — A obtient cent deux voix, B huitante-sept, C cinquante et une
        self.at(W(57, 1, "obtient") + 0.1, *voix(la, 102), rt=0.6); self.son("hop")
        self.at(W(57, 1, "quatre") - 0.4, *voix(lb, 87), rt=0.6); self.son("hop")
        self.at(W(57, 1, "cinquante") - 0.4, *voix(lc, 51), rt=0.6); self.son("hop")
        # 58.1 — personne n'atteint les cent vingt et une voix nécessaires
        pn = bandeau("Personne n'atteint 121 voix", 24).move_to([4.7, -2.68, 0])
        self.at(W(58, 1, "cent") - 0.5, st.animate(rate_func=there_and_back).scale(1.15), FadeIn(pn, shift=0.15 * UP), rt=0.4); self.son("thud", 0.5)
        # 58.2 — il faut donc organiser un deuxième tour
        t2 = puce("2e tour", 28).move_to(tr)
        self.at(W(58, 2, "deuxième") - 0.4, FadeOut(tr, shift=0.3 * UP), FadeIn(t2, shift=0.3 * UP), FadeOut(pn), *voix(la, 0), *voix(lb, 0), *voix(lc, 0), rt=0.45); self.son("hop")
        # 59.1 — cette fois, A obtient cent douze voix, B cent dix-neuf et C seulement neuf
        self.at(W(59, 1, "cent") - 0.4, *voix(la, 112), rt=0.6); self.son("hop")
        self.at(W(59, 1, "cent", 2) - 0.4, *voix(lb, 119), rt=0.6); self.son("hop")
        self.at(W(59, 1, "seulement") - 0.3, *voix(lc, 9), rt=0.5); self.son("hop")
        # 60.1 — aucun candidat n'a encore atteint la majorité absolue
        self.at(W(60, 1, "majorité") - 0.5, st.animate(rate_func=there_and_back).scale(1.15), rt=0.4); self.son("tic")
        # 60.2 — mais C, qui a obtenu moins de dix voix au deuxième tour, est éliminé
        m10 = bandeau("Moins de 10 voix", 22).move_to([X0 + 2.0, lc.y, 0]); np_ = bandeau("Plus de vote possible pour C", 22).move_to([X0 + 3.0, lc.y, 0]); xc = barre_x(VGroup(lc.p, lc.lt), 8)
        self.at(W(60, 2, "moins") - 0.4, FadeIn(m10, shift=0.2 * LEFT), rt=0.3); self.son("tic")
        self.at(W(60, 2, "éliminé") - 0.4, Create(xc), VGroup(lc.fond, lc.barre, lc.nb).animate.set_opacity(0.3), rt=0.35); self.son("thud", 0.6); humeur(lc.p, "triste")
        # 61.1 — au troisième tour, les parlementaires ne peuvent donc plus voter pour lui
        t3 = puce("3e tour", 28).move_to(tr)
        self.at(W(61, 1, "troisième") - 0.4, FadeOut(t2, shift=0.3 * UP), FadeIn(t3, shift=0.3 * UP), FadeOut(m10), *voix(la, 0), *voix(lb, 0), VGroup(lc.p, lc.lt).animate.set_opacity(0.35), rt=0.45); self.son("hop")
        self.at(W(61, 1, "plus") - 0.4, FadeIn(np_, shift=0.2 * LEFT), rt=0.3); self.son("tic")
        # 61.2 — les suffrages se répartissent entre les candidats encore en lice
        r1 = fl([X0 + 6.2, lc.y + 0.35, 0], [X0 + 6.2, lb.y - 0.35, 0], AMBRE, 7); r2 = fl([X0 + 6.6, lc.y + 0.35, 0], [X0 + 6.6, la.y - 0.35, 0], AMBRE, 7)
        self.at(W(61, 2, "répartissent") - 0.4, FadeOut(np_), GrowArrow(r1), GrowArrow(r2), rt=0.5); self.son("hop", 0.6)
        # 62.1 — A obtient cent vingt-huit voix et B cent douze
        self.at(W(62, 1, "cent") - 0.4, FadeOut(VGroup(r1, r2)), *voix(la, 128), rt=0.7); self.son("hop")
        self.at(W(62, 1, "cent", 2) - 0.4, *voix(lb, 112), rt=0.6); self.son("hop")
        # 63.1 — le candidat A dépasse la majorité absolue
        self.at(W(63, 1, "dépasse") - 0.3, la.barre.animate(rate_func=there_and_back).stretch(1.25, 1), st.animate(rate_func=there_and_back).scale(1.15), rt=0.45); self.son("ding")
        # 63.2 — il est élu conseiller fédéral
        el = puce("Élu", 30).move_to([X0 + LB + 2.0, la.y, 0]); mq = self.rl.marque(2)
        self.at(S(63, 2) - 0.02, FadeIn(el, scale=0.7), la.p.animate(rate_func=there_and_back).shift(0.2 * UP), FadeIn(mq, scale=3), *self.rl.aller(3), rt=0.4); self.son("joie", 0.7)
        # 64.1 — l'élection dépend des suffrages valables exprimés à chaque tour
        self.vid(S(64, 1) - 0.4)
        vg = vignette(-3.65, True, "Les suffrages valables", "exprimés à chaque tour", 6.9, 4.3, -0.75, 24)
        bv = VGroup(*[petit_bulletin(1.7) for _ in range(5)]).arrange(RIGHT, buff=0.2).move_to([-3.65, -1.3, 0]); ck = VGroup(*[coche(True, 0.14).move_to(b.get_corner(UR)) for b in bv])
        self.at(S(64, 1) + 0.1, FadeIn(vg.f), FadeIn(bv), rt=0.3); self.son("plop")
        self.at(W(64, 1, "suffrages") - 0.5, FadeIn(vg.t, shift=0.15 * DOWN), FadeIn(ck), rt=0.35); self.son("ding")
        # 64.2 — elle ne dépend pas simplement du nombre de personnes présentes dans la salle
        vd = vignette(3.65, False, "Le nombre de personnes", "présentes dans la salle", 6.9, 4.3, -0.75, 24)
        hm = hemicycle(0.62); hm.move_to([3.65, -1.5, 0])
        self.at(S(64, 2) - 0.02, FadeIn(vd.f), FadeIn(hm, scale=0.9), rt=0.3); self.son("plop")
        self.at(W(64, 2, "pas") - 0.3, FadeIn(vd.t, shift=0.15 * DOWN), rt=0.3); self.son("thud", 0.5)
        self.fin()
