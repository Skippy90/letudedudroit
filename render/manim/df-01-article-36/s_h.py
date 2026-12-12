from briques import *
from temps import E, M


def dit(lignes, taille=28, l=None):
    """Ce que l'on entend souvent : une bulle de parole, texte entre guillemets."""
    t = VGroup(*[T(x, taille, ENCRE) for x in lignes]).arrange(DOWN, buff=0.14)
    f = RoundedRectangle(corner_radius=0.3, width=(l or t.width + 0.9), height=t.height + 0.7, fill_color=CREME, fill_opacity=1, stroke_width=0)
    q = Polygon(f.get_corner(DL) + [0.7, 0.02, 0], f.get_corner(DL) + [1.4, 0.02, 0], f.get_corner(DL) + [0.5, -0.5, 0], fill_color=CREME, fill_opacity=1, stroke_width=0)
    g = VGroup(q, f, t); g.f = f; return g


def titre_piege(n):
    return VGroup(panneau_danger(0.7), puce(f"Piège {n}", 30)).arrange(RIGHT, buff=0.3).move_to([0, 2.15, 0])


class H(A36):
    L0, L1 = 38, 41

    def construct(self):
        self.debut(4); self.chap(5, "À retenir"); self.poser_rail(None, ("ok", "ok", "non", "neutre"), rt=0.2)
        # 38.1 — premier piège : « c'est un droit fondamental, donc on ne peut jamais le restreindre »
        tp = titre_piege(1); et = au_pied(cit(1, 1.7, "content"), -5.3, -2.6)
        b1 = dit(["« C'est un droit fondamental :", "on ne peut jamais le restreindre. »"], 28).move_to([0.6, -0.1, 0])
        self.at(S(38, 1) - 0.02, FadeIn(tp, scale=0.85), entre(et), rt=0.35); self.son("tic")
        self.at(W(38, 1, "droit") - 0.5, FadeIn(b1, scale=0.85), rt=0.35); self.son("plop")
        self.sursaut(W(38, 1, "jamais") - 0.15, b1, h=0.1)
        # 38.2 — c'est faux pour les droits susceptibles de limitations
        fx = tampon("FAUX", 54).move_to([5.3, 1.4, 0])
        self.at(W(38, 2, "faux") - 0.35, FadeIn(fx, scale=2.0), rt=0.3); self.son("thud"); humeur(et, "perplexe")
        r1 = VGroup(constit(None, 0.36), bandeau("Les droits susceptibles de limitations : art. 36", 24)).arrange(RIGHT, buff=0.3).move_to([1.0, -2.2, 0])
        for m in r1.get_family(): m.clear_updaters()
        self.at(W(38, 2, "droits") - 0.4, FadeIn(r1, shift=0.15 * UP), rt=0.35); self.son("ding")
        # 39.1 — deuxième piège : « il y a une loi et un intérêt public, donc l'interdiction est légale »
        self.vid(S(39, 1) - 0.4)
        tp = titre_piege(2); et = au_pied(cit(2, 1.7, "content"), -5.3, -2.6)
        b2 = dit(["« Une loi et un intérêt public :", "l'interdiction est donc légale. »"], 28).move_to([0.6, -0.1, 0])
        self.at(S(39, 1) - 0.02, FadeIn(tp, scale=0.85), entre(et), rt=0.35); self.son("tic")
        self.at(W(39, 2, "loi") - 0.6, FadeIn(b2, scale=0.85), *[c.animate(rate_func=there_and_back).shift(0.1 * DOWN) for c in self.rl.cartes[:2]], rt=0.35); self.son("plop")
        self.sursaut(W(39, 2, "légale") - 0.2, b2, h=0.1)
        # 39.2 — faux également : il reste la proportionnalité et le noyau intangible
        fx = tampon("FAUX", 54).move_to([5.3, 1.4, 0])
        self.at(W(39, 3, "faux") - 0.3, FadeIn(fx, scale=2.0), rt=0.3); self.son("thud"); humeur(et, "perplexe")
        ir = bandeau("Il reste :", 24).move_to([-3.3, -2.2, 0])
        k3 = VGroup(balance(0.2), puce("La proportionnalité", 22)).arrange(RIGHT, buff=0.2).move_to([0.1, -2.2, 0]); k4 = VGroup(noyau_droit(0.22), puce("Le noyau intangible", 22)).arrange(RIGHT, buff=0.2).move_to([4.6, -2.2, 0])
        self.at(W(39, 3, "reste") - 0.4, FadeIn(ir), rt=0.25)
        self.at(W(39, 3, "proportionnalité") - 0.45, FadeIn(k3, shift=0.15 * UP), self.rl.cartes[2].animate(rate_func=there_and_back).shift(0.1 * DOWN), rt=0.35); self.son("ding")
        self.at(W(39, 3, "noyau") - 0.45, FadeIn(k4, shift=0.15 * UP), self.rl.cartes[3].animate(rate_func=there_and_back).shift(0.1 * DOWN), rt=0.35); self.son("ding")
        # 40.1 — troisième piège : confondre l'aptitude et la nécessité
        self.vid(S(40, 1) - 0.4, rt=0.2)
        tp = titre_piege(3)
        ka = carte_icone(cible(1.5), "", 4.2, 3.3, 26, lignes=["L'aptitude", "la mesure atteint son but"]).move_to([-3.4, -0.9, 0])
        kn = carte_icone(echelle_mesures(1.6), "", 4.2, 3.3, 26, lignes=["La nécessité", "aucune mesure plus douce ne suffit"]).move_to([3.4, -0.9, 0])
        ne = VGroup(Circle(0.5, fill_color=CREME, fill_opacity=1, stroke_width=0), T("≠", 44, ROUGE)).move_to([0, -0.9, 0])
        self.at(S(40, 1) + 0.2, FadeIn(tp, scale=0.85), rt=0.3); self.son("tic")
        self.at(W(40, 1, "aptitude") - 0.5, entre(ka), rt=0.3); self.son("plop")
        self.at(W(40, 1, "nécessité") - 0.5, entre(kn), FadeIn(ne, scale=0.5), rt=0.3); self.son("plop")
        # 40.2 — une interdiction totale peut être efficace sans être nécessaire, si une mesure moins restrictive suffit
        self.vid(S(40, 2) - 0.4, tp)
        it = interdit(1.9).move_to([-4.7, -0.6, 0]); li = sous(it, "Une interdiction totale", 22)
        e1 = ligne_coche(True, "Efficace", None, 34); e2 = ligne_coche(False, "Nécessaire", None, 34)
        VGroup(e1, e2).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([-0.6, -0.45, 0])
        ec = echelle_mesures(1.7).move_to([4.5, -0.4, 0]); ls = VGroup(T("Une mesure moins", 20, CREME), T("restrictive suffit", 20, CREME)).arrange(DOWN, buff=0.08).next_to(ec, DOWN, buff=0.25)
        self.at(S(40, 2) - 0.02, FadeIn(it, scale=0.8), FadeIn(li), rt=0.3); self.son("plop")
        self.at(W(40, 2, "efficace") - 0.4, FadeIn(e1, shift=0.2 * RIGHT), rt=0.3); self.son("ding")
        self.at(W(40, 2, "sans") - 0.2, FadeIn(e2, shift=0.2 * RIGHT), rt=0.3); self.son("thud", 0.5)
        self.at(W(40, 2, "mesure") - 0.45, FadeIn(ec[0], shift=0.2 * UP), rt=0.3); self.son("plop")
        self.at(W(40, 2, "suffit") - 0.5, Create(ec[1]), FadeIn(ls), ec[0][0].animate(rate_func=there_and_back).shift(0.1 * UP), rt=0.4); self.son("ding")
        self.fin()
