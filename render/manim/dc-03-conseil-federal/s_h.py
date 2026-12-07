from briques import *
from temps import E, M


def nomme(k, nom, h=1.5, humeur_="neutre", femme=None):
    """Une personnalité publique : un bonhomme de la série, sans ressemblance, son nom dessous. g.p, g.n."""
    p = bonhomme(h, COUL_CF[k], femme=(k % 2 == 1) if femme is None else femme); p.h = h; visage(p, h, humeur_)
    n = bandeau(nom, 20).next_to(p, DOWN, buff=0.15); g = VGroup(p, n); g.p, g.n = p, n; return g


class H(CF):
    L0, L1 = 76, 83

    def construct(self):
        self.debut(3); self.chap(4, "Le mandat")
        # 76.1 — une fois élu, un conseiller fédéral exerce normalement son mandat pendant quatre ans
        s1 = siege(1.5).move_to([-4.6, -0.3, 0]); p1 = membre(0, 2.0, "content").move_to(s1.get_center() + 0.28 * UP)
        l4 = VGroup(*[VGroup(Rectangle(width=1.5, height=0.7, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 26, ROUGE)) for k in range(4)]).arrange(RIGHT, buff=0.1).move_to([2.4, -0.3, 0]); la = T("quatre ans", 26, CREME).next_to(l4, DOWN, buff=0.25)
        l1 = bandeau("Un conseiller fédéral", 22).move_to([-4.6, -2.2, 0])
        self.at(S(76, 1) - 0.02, FadeIn(s1, shift=0.2 * UP), entre(p1), FadeIn(l1), rt=0.35); self.son("plop")
        self.at(W(76, 1, "quatre") - 0.6, LaggedStart(*[FadeIn(c, shift=0.2 * RIGHT) for c in l4], lag_ratio=0.2), FadeIn(la), rt=0.7); self.son("ding")
        # 77.1 — le Parlement ne peut pas simplement le révoquer parce qu'il désapprouve une décision politique
        self.vider(S(77, 1) - 0.4, garder=(s1, p1, l1), rt=0.3)
        hm = hemicycle(0.9); hm.move_to([3.6, -0.5, 0]); lh = sous(hm, "Le Parlement", 22)
        fa = fl(hm.get_left() + [-0.2, 0.2, 0], s1.get_right() + [0.5, 0.2, 0], AMBRE, 9); it = interdit(0.8).move_to(fa.get_center() + 0.7 * UP)
        pr = puce("Pas de révocation politique", 28).move_to([0.6, 2.2, 0])
        self.at(S(77, 1) - 0.02, FadeIn(hm, scale=0.9), FadeIn(lh), rt=0.35); self.son("plop")
        self.at(W(77, 1, "révoquer") - 0.5, GrowArrow(fa), rt=0.3); self.son("hop", 0.6)
        self.at(W(77, 1, "désapprouve") - 0.6, FadeIn(it, scale=1.8), FadeIn(pr, shift=0.15 * DOWN), rt=0.3); self.son("thud", 0.6)
        # 78.1 — le système suisse ne prévoit pas de vote de défiance
        self.vider(S(78, 1) - 0.4, rt=0.3)
        vd = feuille("Vote de défiance", ["contre le gouvernement"], 0.95).move_to([-3.6, -0.2, 0]); xv = barre_x(vd, 10); nv = puce("Pas de vote de défiance", 30).move_to([-3.6, 2.2, 0])
        self.at(S(78, 1) - 0.02, entre(vd), rt=0.3); self.son("plop")
        self.at(W(78, 1, "pas") - 0.3, Create(xv), FadeIn(nv, shift=0.15 * DOWN), rt=0.3); self.son("thud", 0.6)
        # 78.2 — le Parlement ne peut pas renverser le gouvernement
        c7 = au_pied(conseil(1.0, "content"), 3.6, -1.6); l7 = sous(c7, "Le gouvernement reste en place", 20); pa = parapluie(1.0).move_to([3.6, 0.4, 0])
        self.at(S(78, 2) - 0.02, LaggedStart(*[entre(b) for b in c7], lag_ratio=0.06), rt=0.45); self.son("hop")
        self.at(W(78, 2, "renverser") - 0.5, FadeIn(pa, shift=0.3 * DOWN), FadeIn(l7), rt=0.35); self.son("ding")
        # 79.1 — en revanche, un conseiller fédéral peut ne pas être réélu à l'occasion du renouvellement intégral
        self.vider(S(79, 1) - 0.4, rt=0.3)
        s1 = siege(1.4).move_to([-3.8, -0.4, 0]); p1 = membre(0, 1.85, "neutre").move_to(s1.get_center() + 0.26 * UP)
        ur = urne(1.3).move_to([1.2, -0.5, 0]); qn = puce("Réélu… ou non", 30).move_to([4.6, -0.5, 0]); tr = bandeau("Au renouvellement intégral", 24).move_to([0, 2.3, 0])
        self.at(S(79, 1) - 0.02, FadeIn(s1, shift=0.2 * UP), entre(p1), rt=0.35); self.son("plop")
        self.at(W(79, 1, "réélu") - 0.5, FadeIn(ur, scale=0.8), FadeIn(qn, scale=0.85), rt=0.35); self.son("tic")
        self.at(W(79, 1, "renouvellement") - 0.4, FadeIn(tr, shift=0.15 * DOWN), rt=0.3)
        # 80.1 — c'est arrivé le douze décembre deux mille sept
        self.vider(S(80, 1) - 0.4, rt=0.3)
        dt = date_fr("12 décembre", "2007").move_to([-5.4, 1.4, 0])
        self.at(S(80, 1) - 0.02, entre(dt, DOWN), rt=0.3); self.son("tic")
        # 80.2 — Christoph Blocher, membre sortant du Conseil fédéral, n'a pas obtenu sa réélection
        s2 = siege(1.5).move_to([1.6, -0.6, 0]); cb = nomme(5, "Christoph Blocher", 1.7, "neutre", False); cb.move_to([-1.8, -0.9, 0])
        nr = bandeau("Membre sortant : non réélu", 24).move_to([1.6, 1.7, 0])
        self.at(S(80, 2) - 0.02, FadeIn(s2, shift=0.2 * UP), entre(cb), rt=0.35); self.son("plop")
        self.at(W(80, 2, "pas") - 0.4, FadeIn(nr, shift=0.15 * DOWN), cb.animate.shift(1.6 * LEFT), rt=0.5); self.son("thud", 0.5)
        # 80.3 — l'Assemblée fédérale a élu Eveline Widmer-Schlumpf à sa place
        ew = nomme(6, "Eveline Widmer-Schlumpf", 1.7, "neutre", True); ew.move_to([5.3, -0.9, 0])
        el = bandeau("Élue à sa place par l'Assemblée fédérale", 24).move_to([1.6, 1.7, 0])
        self.at(S(80, 3) - 0.02, entre(ew), rt=0.3); self.son("hop")
        self.at(W(80, 3, "élu") - 0.3, FadeOut(nr), FadeIn(el, shift=0.15 * DOWN), rt=0.3)
        self.at(W(80, 3, "place") - 0.5, ew.p.animate(path_arc=0.5).move_to(s2.get_center() + 0.28 * UP), ew.n.animate.next_to(s2, DOWN, buff=0.2), rt=0.7); self.son("ding")
        # 81.1 — un membre du Conseil fédéral peut également démissionner pendant son mandat
        self.vider(S(81, 1) - 0.4, rt=0.3)
        k1 = carte_icone(feuille("Démission", ["Je quitte ma fonction"], 0.5), "", 5.6, 3.4, 26, lignes=["La démission"]).move_to([-3.4, -0.4, 0])
        self.at(S(81, 1) - 0.02, entre(k1), rt=0.3); self.son("plop")
        # 81.2 — dans des circonstances exceptionnelles, l'Assemblée fédérale peut constater son incapacité à exercer sa fonction
        k2 = carte_icone(VGroup(hemicycle(0.42), feuille("Constat", ["Incapacité"], 0.42)).arrange(RIGHT, buff=0.3), "", 5.6, 3.4, 24, lignes=["L'incapacité constatée", "par l'Assemblée fédérale"]).move_to([3.4, -0.4, 0])
        ex = bandeau("Circonstances exceptionnelles", 24).move_to([3.4, 2.0, 0])
        self.at(S(81, 2) - 0.02, FadeIn(ex, shift=0.15 * DOWN), rt=0.3)
        self.at(W(81, 2, "constater") - 0.5, entre(k2), rt=0.3); self.son("plop")
        # 82.1 — l'article 140a de la loi sur le Parlement : incapacité manifeste, vraisemblablement durable, pas de démission dans un délai raisonnable
        self.vider(S(82, 1) - 0.4, rt=0.3)
        a1 = article("Art. 140a LParl", 30).move_to([0, 2.45, 0]); cs = puce("Des conditions strictes", 26).move_to([0, 1.45, 0])
        c3 = [carte_icone(panneau_danger(1.0), "", 4.2, 2.9, 22, lignes=["Une incapacité", "manifeste"]), carte_icone(sablier(1.0), "", 4.2, 2.9, 22, lignes=["Vraisemblablement", "durable"]), carte_icone(feuille("Démission", ["…"], 0.42), "", 4.2, 2.9, 22, lignes=["Pas de démission", "dans un délai raisonnable"])]
        for k, x in enumerate((-4.6, 0, 4.6)): c3[k].move_to([x, -1.0, 0])
        x3 = barre_x(c3[2].ic, 7)
        self.at(S(82, 1) - 0.02, FadeIn(a1, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        self.at(W(82, 1, "conditions") - 0.4, FadeIn(cs, scale=0.85), rt=0.3)
        self.at(W(82, 1, "incapacité") - 0.5, entre(c3[0]), rt=0.3); self.son("plop")
        self.at(W(82, 1, "durable") - 0.9, entre(c3[1]), rt=0.3); self.son("plop")
        self.at(W(82, 1, "absence") - 0.5, entre(c3[2]), Create(x3), rt=0.35); self.son("plop")
        # 82.2 — ce n'est donc pas un mécanisme permettant de destituer un conseiller fédéral pour des raisons politiques
        self.vider(S(82, 2) - 0.4, garder=(a1,), rt=0.3)
        vg = vignette(0, False, "Destituer un conseiller fédéral", "pour des raisons politiques", 8.4, 3.9, -0.7, 26)
        s3 = siege(1.1).move_to([-1.2, -1.3, 0]); p3 = membre(2, 1.45, "content").move_to(s3.get_center() + 0.2 * UP); pk = parapluie(0.7).move_to([1.6, -1.2, 0])
        self.at(S(82, 2) - 0.02, FadeIn(vg.f), FadeIn(s3), entre(p3), rt=0.35); self.son("plop")
        self.at(W(82, 2, "pas") - 0.3, FadeIn(vg.t, shift=0.15 * DOWN), rt=0.3); self.son("thud", 0.5)
        self.at(W(82, 2, "politiques") - 0.5, FadeIn(pk, shift=0.3 * DOWN), rt=0.3)
        self.fin()
