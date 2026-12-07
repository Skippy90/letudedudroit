from briques import *
from temps import E, M


def colonne(x, titre_):
    f = RoundedRectangle(corner_radius=0.2, width=4.45, height=4.6, fill_color=ROUGE_3, fill_opacity=0.75, stroke_width=0).move_to([x, -0.65, 0])
    t = puce(titre_, 24).move_to([x, 1.25, 0]); return VGroup(f, t)


def regle(x, y, ok, a, b=None):
    g = ligne_coche(ok, a, b, 23); g.move_to([x, y, 0])
    if g.width > 4.1: g.scale_to_fit_width(4.1)
    return g


class Ee(CF):
    L0, L1 = 39, 55

    def construct(self):
        self.debut(2); self.poser_parcours(1, (0,), rt=0.2)
        # 39.1 — première particularité : les sept conseillers fédéraux ne sont pas élus sur une liste unique
        li = feuille("Liste unique", ["Sept noms", "en une seule fois"], 0.95).move_to([-3.2, -0.4, 0]); bx = barre_x(li, 10)
        pn = puce("Pas de liste unique", 30).move_to([3.4, -0.4, 0])
        self.at(S(39, 1) - 0.02, entre(li), rt=0.3); self.son("plop")
        self.at(W(39, 1, "pas") - 0.3, Create(bx), FadeIn(pn, scale=0.85), rt=0.35); self.son("thud", 0.6)
        # 40.1 — les sièges sont pourvus un par un
        self.vid(S(40, 1) - 0.4)
        sg = sieges(7, 0.95, 0.3).move_to([0, -0.9, 0]); cad = RoundedRectangle(corner_radius=0.2, width=1.25, height=1.9, color=AMBRE, stroke_width=6).move_to(sg[0].get_center() + 0.05 * UP)
        t1 = puce("Un siège après l'autre", 28).move_to([0, 2.05, 0])
        self.at(S(40, 1) - 0.02, FadeIn(sg, shift=0.2 * UP), Create(cad), rt=0.35); self.son("plop")
        self.at(W(40, 1, "un") - 0.2, cad.animate.move_to(sg[1].get_center() + 0.05 * UP), FadeIn(t1, scale=0.85), rt=0.35); self.son("tic")
        self.play(cad.animate.move_to(sg[2].get_center() + 0.05 * UP), run_time=0.35); self.son("tic")
        # 40.2 — au renouvellement intégral, les sortants qui se représentent passent d'abord, par ordre d'ancienneté
        co = conseil(1.25, "content", 0.3)
        for k in range(7): co[k].move_to(sg[k].get_center() + 0.18 * UP)
        num = VGroup(*[VGroup(Circle(0.24, fill_color=AMBRE, fill_opacity=1, stroke_width=0), T(str(k + 1), 20, ENCRE)).move_to(sg[k].get_center() + 1.35 * UP) for k in range(7)])
        la = bandeau("Les sortants d'abord, par ordre d'ancienneté", 24).move_to([0, -2.6, 0])
        self.at(W(40, 2, "sortants") - 0.5, cad.animate.move_to(sg[0].get_center() + 0.05 * UP), LaggedStart(*[FadeIn(b) for b in co], lag_ratio=0.05), FadeOut(t1), rt=0.5); self.son("hop")
        self.at(W(40, 2, "ordre") - 0.6, LaggedStart(*[FadeIn(n, scale=0.5) for n in num], lag_ratio=0.1), FadeIn(la, shift=0.15 * UP), rt=0.8); self.son("ding")
        # 41.1 — pour chaque siège, les parlementaires votent à bulletin secret
        self.vid(S(41, 1) - 0.4)
        pa = au_pied(groupe(6, 1.2, "content", 0), -3.9, -2.1); lpa = sous(pa, "Les parlementaires", 22)
        ur = urne(1.5).move_to([3.0, -0.9, 0]); cd = cadenas(1.0).move_to([5.0, -0.7, 0]); ls = puce("À bulletin secret", 28).move_to([3.6, 1.2, 0])
        self.at(S(41, 1) - 0.02, entre(pa), FadeIn(lpa), FadeIn(ur, scale=0.8), rt=0.35); self.son("plop")
        self.at(W(41, 1, "bulletin") - 0.5, glisser_bulletins(ur, list(pa), 1.3, 0.12), FadeIn(cd, scale=0.5), FadeIn(ls, scale=0.85), rt=1.2); self.son("ding")
        # 42.1 — les bulletins sont distribués, remplis puis déposés dans des urnes
        self.vid(S(42, 1) - 0.4)
        k3 = [carte_icone(VGroup(*[petit_bulletin(1.6) for _ in range(3)]).arrange(RIGHT, buff=0.15), "Distribués", 3.9, 2.9, 26), carte_icone(VGroup(petit_bulletin(2.2), stylo(0.9)).arrange(RIGHT, buff=0.1), "Remplis", 3.9, 2.9, 26), carte_icone(urne(1.2), "Déposés dans l'urne", 3.9, 2.9, 26)]
        for k, x in enumerate((-4.6, 0, 4.6)): k3[k].move_to([x, -0.2, 0])
        for k, m in enumerate(("distribués", "remplis", "déposés")):
            self.at((S(42, 1) - 0.02) if k == 0 else (W(42, 1, m) - 0.45), entre(k3[k]), rt=0.3); self.son("plop")
        # 42.2 — les voix sont ensuite comptées
        cp = bandeau("Les voix sont comptées", 26).move_to([0, -2.5, 0])
        self.at(S(42, 2) - 0.02, FadeIn(cp, shift=0.15 * UP), *[k_.animate(rate_func=there_and_back).shift(0.1 * UP) for k_ in k3], rt=0.4); self.son("tic")
        # 43.1 — pour être élue, une personne doit obtenir la majorité absolue des suffrages valables exprimés
        self.vid(S(43, 1) - 0.4)
        ma = puce("La majorité absolue", 44).move_to([0, 1.0, 0]); sv = bandeau("des suffrages valables exprimés", 30).move_to([0, -0.3, 0])
        pe = membre(2, 1.3, "content").move_to([-5.6, -1.3, 0]); s1 = siege(1.1).move_to([5.6, -1.2, 0])
        self.at(S(43, 1) - 0.02, entre(pe), FadeIn(s1, scale=0.8), *self.rl.aller(2), rt=0.35); self.son("plop")
        self.at(W(43, 1, "majorité") - 0.5, FadeIn(ma, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(43, 1, "suffrages") - 0.4, FadeIn(sv, shift=0.15 * UP), rt=0.3)
        # 44.1 — plus de la moitié des voix valables
        br = VGroup(Rectangle(width=8.0, height=0.7, fill_color=ROUGE_4, fill_opacity=0.8, stroke_color=CREME, stroke_width=2), Rectangle(width=4.25, height=0.7, fill_color=CREME, fill_opacity=1, stroke_width=0).shift(1.875 * LEFT)).move_to([0, -1.75, 0])
        mi = VGroup(DashedLine([0, -2.4, 0], [0, -1.1, 0], color=AMBRE, stroke_width=6), T("la moitié", 20, AMBRE).move_to([0, -2.7, 0]))
        self.at(W(44, 1, "plus") - 0.4, FadeIn(br[0]), FadeIn(mi), rt=0.3)
        self.at(W(44, 1, "moitié") - 0.4, GrowFromEdge(br[1], LEFT), rt=0.5); self.son("hop")
        # 45.1 / 45.2 — deux cent quarante suffrages valables : la majorité absolue est de cent vingt et une voix
        self.vid(S(45, 1) - 0.4)
        n240 = VGroup(T("240", 72, CREME), T("suffrages valables", 24, CREME)).arrange(DOWN, buff=0.15).move_to([-4.2, 0.6, 0])
        dv = VGroup(T("240 ÷ 2 = 120", 34, CREME), T("plus de la moitié :", 24, CREME), T("121 voix", 64, AMBRE)).arrange(DOWN, buff=0.3).move_to([2.9, -0.2, 0])
        u45 = urne(1.1).move_to([-4.2, -1.55, 0])
        self.at(S(45, 1) - 0.02, FadeIn(u45, scale=0.8), rt=0.3); self.son("plop")
        self.at(W(45, 1, "deux") - 0.3, FadeIn(n240, scale=0.8), rt=0.35); self.son("ding", 0.6)
        self.at(S(45, 2) - 0.02, FadeIn(dv[0], shift=0.15 * UP), rt=0.3)
        self.at(W(45, 2, "cent") - 0.4, FadeIn(dv[1]), FadeIn(dv[2], scale=0.7), rt=0.35); self.son("ding")
        # 46.1 — attention : le calcul ne repose pas automatiquement sur les 246 membres du Parlement
        self.vid(S(46, 1) - 0.4)
        at = VGroup(panneau_danger(0.7), puce("Attention", 28)).arrange(RIGHT, buff=0.3).move_to([0, 2.1, 0])
        n246 = VGroup(T("246", 64, CREME), T("membres du Parlement", 22, CREME)).arrange(DOWN, buff=0.12).move_to([-4.4, 0.0, 0]); b246 = barre_x(n246[0], 9)
        self.at(S(46, 1) - 0.02, FadeIn(at, scale=0.85), rt=0.3); self.son("tic")
        self.at(W(46, 1, "deux") - 0.4, FadeIn(n246, scale=0.8), rt=0.3); self.son("plop")
        self.play(Create(b246), run_time=0.3); self.son("thud", 0.5)
        # 46.2 — les bulletins blancs et les bulletins nuls ne sont pas pris en compte
        bb = VGroup(petit_bulletin(2.4), T("Blancs", 22, CREME)).arrange(DOWN, buff=0.2).move_to([0.6, -0.2, 0])
        nu = petit_bulletin(2.4); bn = VGroup(VGroup(nu, barre_x(nu, 5)), T("Nuls", 22, CREME)).arrange(DOWN, buff=0.2).move_to([2.8, -0.2, 0])
        pc = bandeau("Pas pris en compte", 24).move_to([1.7, -1.75, 0]); va = VGroup(coche(True, 0.3), T("Seuls les suffrages valables", 24, CREME)).arrange(RIGHT, buff=0.2).move_to([0.5, -2.6, 0])
        self.at(W(46, 2, "blancs") - 0.5, entre(bb), rt=0.3); self.son("plop")
        self.at(W(46, 2, "nuls") - 0.5, entre(bn), rt=0.3); self.son("plop")
        self.at(W(46, 2, "pas") - 0.3, FadeIn(pc, shift=0.15 * UP), bb.animate.set_opacity(0.5), bn.animate.set_opacity(0.5), rt=0.35); self.son("tic")
        self.play(FadeIn(va, shift=0.15 * UP), run_time=0.3); self.son("ding", 0.6)
        # 47.1 — si une personne atteint la majorité absolue dès le premier tour, elle est élue
        self.vid(S(47, 1) - 0.4)
        t1 = puce("1er tour", 26).move_to([-5.6, 2.0, 0])
        b1 = barre_voix("", 131, 240, 7.0); b1.move_to([0.6 - 3.5 + b1.width / 2 - 1.2, 0.3, 0]); x0 = b1.fond.get_left()[0]
        se = VGroup(DashedLine([x0 + 7.0 * 121 / 240, -0.5, 0], [x0 + 7.0 * 121 / 240, 1.1, 0], color=AMBRE, stroke_width=6), T("majorité absolue", 20, AMBRE).move_to([x0 + 7.0 * 121 / 240, 1.4, 0]))
        pe = membre(2, 1.2, "content").move_to([-5.6, 0.2, 0]); s1 = siege(1.0).move_to([5.9, -1.6, 0]); el = puce("Élue", 30).move_to([3.6, -1.6, 0])
        self.at(S(47, 1) - 0.02, FadeIn(t1, shift=0.3 * RIGHT), entre(pe), FadeIn(b1.fond), FadeIn(se), rt=0.35); self.son("plop")
        self.at(W(47, 1, "atteint") - 0.4, GrowFromEdge(b1.barre, LEFT), rt=0.7); self.son("hop")
        self.at(W(47, 1, "élu") - 0.5, FadeIn(el, scale=0.8), FadeIn(s1, scale=0.8), rt=0.3); self.son("joie", 0.6)
        # 48.1 — mais que se passe-t-il si personne n'obtient suffisamment de voix ?
        self.vid(S(48, 1) - 0.4)
        q = question(["Et si personne n'obtient", "assez de voix ?"], 40).move_to([0, 0.0, 0])
        self.at(S(48, 1) + 0.1, FadeIn(q, scale=0.85), rt=0.35); self.son("ding")
        # 49.1 — un deuxième tour est organisé ; 50 à 53 — les règles, tour par tour
        self.vid(S(49, 1) - 0.4)
        cols = [colonne(-4.7, "1er tour"), colonne(0, "2e tour"), colonne(4.7, "3e tour et suivants")]
        self.at(S(49, 1) - 0.02, FadeIn(cols[0]), rt=0.25)
        self.at(W(49, 1, "deuxième") - 0.3, FadeIn(cols[1], shift=0.3 * RIGHT), rt=0.3); self.son("hop")
        # 50.1 — aux deux premiers tours : vote pour n'importe quelle personne éligible
        r1 = [regle(x, 0.3, True, "Toute personne", "éligible") for x in (-4.7, 0)]
        self.at(W(50, 1, "voter") - 0.5, FadeIn(r1[0], shift=0.15 * UP), FadeIn(r1[1], shift=0.15 * UP), rt=0.35); self.son("ding")
        # 51.1 / 51.2 — dès le troisième tour, aucune nouvelle candidature
        r3 = regle(4.7, 0.3, False, "Aucune nouvelle", "candidature")
        self.at(W(51, 1, "troisième") - 0.4, FadeIn(cols[2], shift=0.3 * RIGHT), rt=0.3); self.son("hop")
        self.at(S(51, 2) - 0.02, FadeIn(r3, shift=0.15 * UP), rt=0.3); self.son("thud", 0.5)
        # 52.1 — dès le deuxième tour : moins de dix voix, éliminé
        r10 = [regle(x, -0.9, False, "Moins de 10 voix :", "éliminé") for x in (0, 4.7)]
        self.at(W(52, 1, "moins") - 0.5, FadeIn(r10[0], shift=0.15 * UP), FadeIn(r10[1], shift=0.15 * UP), rt=0.35); self.son("tic")
        # 53.1 — dès le troisième tour : le dernier est éliminé, sauf égalité au dernier rang
        rd = regle(4.7, -2.0, False, "Le dernier : éliminé", "sauf égalité au dernier rang")
        self.at(W(53, 1, "moins") - 0.6, FadeIn(rd, shift=0.15 * UP), rt=0.35); self.son("tic")
        self.sursaut(W(53, 1, "sauf") - 0.1, rd, h=0.08)
        # 54.1 — le scrutin se poursuit jusqu'à ce qu'une personne obtienne la majorité absolue
        self.vid(S(54, 1) - 0.4)
        tt = VGroup(*[puce(n, 28) for n in ("1er tour", "2e tour", "3e tour", "…")]).arrange(RIGHT, buff=0.85).move_to([-2.2, 0.1, 0])
        fs = VGroup(*[fl(tt[k].get_right() + [0.1, 0, 0], tt[k + 1].get_left() + [-0.1, 0, 0], AMBRE, 7) for k in range(3)])
        ob = VGroup(siege(1.1), puce("Majorité absolue", 26)).arrange(DOWN, buff=0.3).move_to([5.3, 0.1, 0]); fz = fl(tt[3].get_right() + [0.15, 0, 0], ob.get_left() + [-0.15, 0.3, 0], AMBRE, 9)
        self.at(S(54, 1) - 0.02, FadeIn(tt[0]), rt=0.25)
        self.play(LaggedStart(*[AnimationGroup(GrowArrow(fs[k]), FadeIn(tt[k + 1])) for k in range(3)], lag_ratio=0.6), run_time=1.3); self.son("hop")
        self.at(W(54, 1, "majorité") - 0.6, GrowArrow(fz), FadeIn(ob, scale=0.85), rt=0.4); self.son("ding")
        self.fin()
