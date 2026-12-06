from briques import *
from temps import E, M

A4 = ["L’essence des droits fondamentaux", "est inviolable."]
A10 = ["La torture et tout autre traitement", "ou peine cruels, inhumains ou", "dégradants sont interdits."]


class G(A36):
    L0, L1 = 35, 38

    def construct(self):
        self.debut(3); self.chap(4, "Essence"); self.poser_rail(3, ("ok", "ok", "non", None), rt=0.2)
        # 35.1 — quatrième exigence
        t4 = puce("Quatrième exigence", 40).move_to([0, 0.4, 0])
        self.at(S(35, 1) - 0.02, FadeIn(t4, scale=0.8), self.rl.cartes[3].animate(rate_func=there_and_back).shift(0.1 * DOWN), rt=0.35); self.son("plop")
        # 35.2 — l'essence des droits fondamentaux est inviolable
        al = alinea(4, A4, 26, 6.6).move_to([-3.5, -0.3, 0])
        ny = noyau_droit(1.25).move_to([3.9, -0.5, 0])
        self.at(S(35, 2) - 0.35, FadeOut(t4), rt=0.25)
        self.at(S(35, 2) - 0.02, entre(al), FadeIn(ny.cour, scale=0.8), FadeIn(ny.coeur, scale=0.8), rt=0.35); self.son("plop")
        self.at(W(35, 2, "inviolable") - 0.4, FadeIn(ny.cad, scale=2.2), Create(cadre_autour(al.corps[1], 0.1)), rt=0.35); self.son("thud", 0.6)
        # 35.3 — même fondée sur une loi et poursuivant un intérêt public, une mesure ne peut pas supprimer le noyau intangible
        self.vid(S(35, 3) - 0.4, ny)
        ny.generate_target(); ny.target.scale(1.25).move_to([3.6, -0.55, 0])
        me = decision("Mesure", False, "L'ÉTAT", 1.15).move_to([-5.0, 0.85, 0])
        c1 = ligne_coche(True, "Fondée sur une loi", None, 24); c2 = ligne_coche(True, "Un intérêt public", None, 24)
        VGroup(c1, c2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([-4.7, -1.35, 0])
        self.at(W(35, 3, "mesure") - 0.3, entre(me), MoveToTarget(ny), rt=0.3); self.son("plop")
        self.at(W(35, 3, "fondée") - 0.3, FadeIn(c1, shift=0.15 * RIGHT), rt=0.3); self.son("ding", 0.6)
        self.at(W(35, 3, "intérêt") - 0.4, FadeIn(c2, shift=0.15 * RIGHT), rt=0.3); self.son("ding", 0.6)
        bord = ny.coeur.get_left()
        fa = fl([-3.2, 0.85, 0], [ny.cour.get_left()[0] + 0.35, 0.2, 0], AMBRE, 10)   # le noyau est alors à sa place finale
        self.at(W(35, 3, "ne") - 0.3, GrowArrow(fa), ny.cour.animate.set_fill(opacity=0.45), rt=0.5); self.son("souffle", 0.6)
        stop = interdit(0.6).move_to(bord + [-0.55, 0.25, 0])
        self.at(W(35, 3, "supprimer") - 0.35, FadeIn(stop, scale=1.8), ny.coeur.animate(rate_func=there_and_back).scale(1.12), rt=0.35); self.son("thud", 0.6)
        ln = puce("Le noyau intangible", 26).move_to([3.6, 1.75, 0]); fn = fl(ln.get_bottom() + [0, -0.08, 0], ny.coeur.get_top() + [0, 0.1, 0], CREME, 5)
        self.at(W(35, 3, "noyau") - 0.4, FadeIn(ln, shift=0.15 * DOWN), GrowArrow(fn), rt=0.35); self.son("ding")
        # 36.1 — certaines garanties, comme l'interdiction de la torture, sont absolues
        self.vid(S(36, 1) - 0.4, rt=0.2)
        a10 = page("Art. 10 al. 3 Cst.", A10, l=6.6, taille=23).move_to([-3.2, -0.5, 0])
        cd = cadenas(2.4).move_to([3.4, -0.25, 0]); la = puce("Une garantie absolue", 30).move_to([3.4, -2.2, 0])
        lg = bandeau("Certaines garanties", 24).move_to([-3.2, 1.75, 0])
        self.at(S(36, 1) + 0.15, FadeIn(lg, shift=0.15 * DOWN), rt=0.3)
        self.at(W(36, 1, "interdiction") - 0.5, entre(a10), rt=0.35); self.son("plop")
        self.at(W(36, 1, "absolues") - 0.45, FadeIn(cd, scale=1.8), FadeIn(la, shift=0.15 * UP), rt=0.35); self.son("thud", 0.6)
        # 36.2 — pour les autres droits : distinguer les limitations possibles de ce qui ne peut jamais être sacrifié
        self.vid(S(36, 2) - 0.4)
        n2 = noyau_droit(1.5).move_to([0, -0.55, 0]); lo = bandeau("Les autres droits", 24).move_to([0, 2.1, 0])
        self.at(S(36, 2) - 0.02, FadeIn(n2, scale=0.85), FadeIn(lo, shift=0.15 * DOWN), rt=0.35); self.son("plop")
        l1 = VGroup(T("Limitations", 26, CREME), T("possibles", 26, CREME)).arrange(DOWN, buff=0.1).move_to([-5.2, 0.3, 0]); f1 = fl([-3.95, 0.3, 0], n2.cour.get_left() + [0.45, 0.35, 0], CREME, 6)
        l2 = VGroup(T("Jamais", 26, AMBRE), T("sacrifié", 26, AMBRE)).arrange(DOWN, buff=0.1).move_to([5.2, -0.9, 0]); f2 = fl([4.2, -0.9, 0], n2.coeur.get_right() + [0.12, -0.1, 0], AMBRE, 6)
        self.at(W(36, 2, "limitations") - 0.45, FadeIn(l1, shift=0.2 * RIGHT), GrowArrow(f1), n2.cour.animate.set_fill(opacity=0.5), rt=0.4); self.son("plop")
        self.at(W(36, 2, "jamais") - 0.4, FadeIn(l2, shift=0.2 * LEFT), GrowArrow(f2), n2.coeur.animate(rate_func=there_and_back).scale(1.15), rt=0.4); self.son("thud", 0.6)
        # 37.1 — dans notre affaire, la décision du Tribunal fédéral repose avant tout sur la proportionnalité
        self.vid(S(37, 1) - 0.4, rt=0.2)
        jj = au_pied(juges(3, 1.3, "neutre"), -5.2, -2.3); ljj = sous(jj, "Tribunal fédéral", 20)
        ar = arret_tf("Recours admis", True, 1.35).move_to([-0.6, 0.0, 0])
        self.at(S(37, 1) + 0.1, LaggedStart(*[entre(j) for j in jj], lag_ratio=0.12), FadeIn(ljj), rt=0.4); self.son("hop")
        self.at(W(37, 1, "décision") - 0.45, FadeIn(ar, scale=0.8), rt=0.3); self.son("plop")
        mo = puce("Le motif : la proportionnalité", 26).move_to([3.3, -1.7, 0]); fm = fl([2.2, 1.0, 0], [1.75, 2.75, 0], AMBRE, 8)
        self.at(W(37, 1, "proportionnalité") - 0.55, FadeIn(mo, shift=0.15 * UP), GrowArrow(fm), *self.rl.aller(2), rt=0.45); self.son("ding")
        # 37.2 — il ne constate pas une violation distincte de l'essence de la liberté de réunion
        mq = self.rl.marque(3, "neutre")
        ne = bandeau("Essence : pas de violation distincte constatée", 22).move_to([3.0, -2.5, 0])
        fe = fl([4.6, 1.0, 0], [5.25, 2.75, 0], CREME, 6)
        self.at(W(37, 2, "pas") - 0.3, FadeOut(fm), *self.rl.aller(3), rt=0.35)
        self.at(W(37, 2, "essence") - 0.55, FadeIn(mq, scale=3), FadeIn(ne, shift=0.15 * UP), GrowArrow(fe), rt=0.35); self.son("tic")
        self.sursaut(W(37, 2, "liberté") - 0.1, *jj, h=0.08)
        self.fin()
