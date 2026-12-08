from briques import *
from temps import E, M


def mini_non(icone, texte, l=3.3, h=2.5):
    """Une qualité qui n'est pas exigée : la carte, barrée d'un trait."""
    return carte_icone(icone, "", l, h, 20, lignes=texte)


def trait_non(c):
    """Le trait qui barre une carte, tracé une fois la carte à sa place."""
    c.x = Line(c.f.get_corner(DL) + [0.25, 0.25, 0], c.f.get_corner(UR) + [-0.25, -0.25, 0], color=CREME, stroke_width=8); return c.x


class C(CF):
    L0, L1 = 19, 30

    def construct(self):
        self.debut(0); self.chap(1, "Qui est éligible ?")
        # 19.1 — imaginons maintenant qu'un siège se libère au Conseil fédéral
        sg = sieges(7, 0.95, 0.3).move_to([0, -0.9, 0]); co = conseil(1.25, "content", 0.3)
        for k in range(7): co[k].move_to(sg[k].get_center() + 0.18 * UP)
        self.at(S(19, 1) - 0.02, FadeIn(sg, shift=0.2 * UP), FadeIn(co), rt=0.35); self.son("plop")
        cad = RoundedRectangle(corner_radius=0.2, width=1.25, height=1.9, color=AMBRE, stroke_width=6).move_to(sg[4].get_center() + 0.05 * UP)
        lv = puce("Un siège vacant", 28).move_to([sg[4].get_x(), 1.0, 0])
        self.at(W(19, 1, "siège") - 0.3, FadeOut(co[4], shift=0.9 * UP), rt=0.45); self.son("souffle", 0.7)
        self.at(W(19, 1, "libère") - 0.1, Create(cad), FadeIn(lv, shift=0.15 * DOWN), rt=0.35); self.son("ding")
        # 20.1 — qui a le droit de se présenter ?
        q = question(["Qui a le droit de se présenter ?"], 38).move_to([0, 2.45, 0])
        self.at(S(20, 1) - 0.02, FadeIn(q, scale=0.85), FadeOut(lv), rt=0.35); self.son("plop")
        # 21.1 — la réponse se trouve à l'article 143 de la Constitution
        self.vider(S(21, 1) - 0.4, rt=0.3)
        cs = constit(None, 0.9).move_to([-5.0, -0.2, 0]); a1 = article("Art. 143 Cst.", 30).move_to([-1.3, 1.6, 0])
        self.at(S(21, 1) - 0.02, entre(cs), rt=0.3); self.son("plop")
        self.at(W(21, 1, "article") - 0.4, FadeIn(a1, shift=0.3 * LEFT), rt=0.3); self.son("ding")
        # 21.2 — toute personne possédant le droit de vote fédéral est éligible au Conseil fédéral
        pe = au_pied(cit(2, 1.7, "content"), -1.9, -2.0); bu = petit_bulletin(2.2).move_to(main_de(pe) + [0.6, 0.5, 0]); ldv = sous(pe, "Le droit de vote fédéral", 22)
        fa = fl([0.6, -1.0, 0], [2.6, -1.0, 0], AMBRE, 10); s1 = siege(1.35).move_to([4.3, -0.9, 0]); le = puce("Éligible", 30).move_to([4.3, 0.75, 0])
        self.at(S(21, 2) - 0.02, entre(pe), rt=0.3); self.son("hop")
        self.at(W(21, 2, "droit") - 0.4, FadeIn(bu, scale=0.6), FadeIn(ldv), rt=0.3); self.son("plop")
        self.at(W(21, 2, "éligible") - 0.45, GrowArrow(fa), FadeIn(s1, scale=0.8), FadeIn(le, shift=0.15 * DOWN), rt=0.4); self.son("ding")
        # 22.1 — en pratique : la nationalité suisse, dix-huit ans au moins, les droits politiques fédéraux
        self.vider(S(22, 1) - 0.4, rt=0.3)
        tp = bandeau("En pratique, notamment", 24).move_to([0, 2.5, 0])
        cx = VGroup(RoundedRectangle(corner_radius=0.1, width=1.5, height=1.5, fill_color="#DA291C", fill_opacity=1, stroke_color=CREME, stroke_width=3), Rectangle(width=0.32, height=1.0, fill_color=WHITE, fill_opacity=1, stroke_width=0), Rectangle(width=1.0, height=0.32, fill_color=WHITE, fill_opacity=1, stroke_width=0))
        age = VGroup(T("18", 64, AMBRE), T("ans au moins", 20, CREME)).arrange(DOWN, buff=0.1)
        ks = [carte_icone(cx, "", 4.1, 3.3, 24, lignes=["La nationalité suisse"]), carte_icone(age, "", 4.1, 3.3, 24, lignes=["L'âge"]), carte_icone(VGroup(urne(1.0), coche(True, 0.25)).arrange(RIGHT, buff=0.2), "", 4.1, 3.3, 24, lignes=["Les droits politiques", "fédéraux"])]
        for k, x in enumerate((-4.5, 0, 4.5)): ks[k].move_to([x, -0.6, 0])
        self.at(S(22, 1) + 0.1, FadeIn(tp, shift=0.15 * DOWN), rt=0.3)
        self.at(W(22, 1, "nationalité") - 0.5, entre(ks[0]), rt=0.3); self.son("plop")
        self.at(W(22, 1, "dix") - 0.6, entre(ks[1]), rt=0.3); self.son("plop")
        self.at(W(22, 1, "droits") - 0.6, entre(ks[2]), rt=0.3); self.son("plop")
        # 23.1 — pas nécessaire : conseiller national, conseiller aux États, ministre cantonal, membre d'un gouvernement communal
        self.vider(S(23, 1) - 0.4, rt=0.3)
        tn = puce("Pas nécessaire", 32).move_to([0, 2.5, 0])
        ms = [mini_non(points(20, 10, CREME, 0.07, 0.22), ["Conseiller national"]), mini_non(points(10, 10, AMBRE, 0.07, 0.22), ["Conseiller aux États"]),
              mini_non(ic_gouvernement(0.75), ["Ministre cantonal"]), mini_non(hotel_de_ville(0.6), ["Membre d'un", "exécutif communal"])]
        for k, x in enumerate((-5.4, -1.8, 1.8, 5.4)): ms[k].move_to([x, -0.5, 0]); trait_non(ms[k])
        self.at(S(23, 1) + 0.1, FadeIn(tn, scale=0.85), rt=0.3); self.son("tic")
        for k, m in enumerate(("national", "états", "ministre", "communal")):
            self.at(W(23, 1, m) - (0.6 if k < 3 else 1.3), entre(ms[k]), rt=0.25); self.play(Create(ms[k].x), run_time=0.2); self.son("plop")
        # 24.1 — il n'est même pas nécessaire d'appartenir à un parti politique
        self.vider(S(24, 1) - 0.4, garder=(tn,), rt=0.3)
        mp = mini_non(manif(4, 1.2, "content", 1, "Parti"), ["Appartenir à un parti politique"], 6.4, 3.6); mp.move_to([0, -0.6, 0]); trait_non(mp)
        self.at(S(24, 1) + 0.1, entre(mp), rt=0.3); self.son("plop")
        self.at(W(24, 1, "parti") - 0.4, Create(mp.x), rt=0.3); self.son("thud", 0.5)
        # 25.1 — les partis présentent généralement des candidats
        self.vider(S(25, 1) - 0.4, rt=0.3)
        pt = au_pied(manif(4, 1.25, "content", 1, "Un parti"), -4.6, -2.2)
        c2 = VGroup(membre(4, 1.5, "content"), membre(5, 1.5, "content")).arrange(RIGHT, buff=0.5, aligned_edge=DOWN); au_pied(c2, 0.2, -2.2); lc2 = sous(c2, "Ses candidats", 22)
        self.at(S(25, 1) - 0.02, entre(pt), rt=0.3); self.son("plop")
        self.at(W(25, 1, "candidats") - 0.5, FadeIn(c2, shift=1.2 * RIGHT), FadeIn(lc2), rt=0.45); self.son("hop")
        # 25.2 — auditions, sélection, parfois plusieurs noms pour un même siège
        la = bandeau("Auditions", 22).move_to([0.2, 0.75, 0]); lp = loupe(1.1).move_to([1.9, -0.6, 0])
        self.at(W(25, 2, "auditions") - 0.45, FadeIn(la, shift=0.15 * DOWN), FadeIn(lp, scale=0.5), rt=0.3); self.son("tic")
        self.at(W(25, 2, "sélectionnent") - 0.3, lp.animate(rate_func=there_and_back).shift(1.6 * LEFT), rt=0.9)
        tk = feuille("Candidatures officielles", ["Candidat 1", "Candidat 2"], 0.85).move_to([4.6, 1.2, 0]); s1 = siege(0.9).move_to([4.6, -1.35, 0]); l1 = sous(s1, "Un même siège", 20)
        self.at(W(25, 2, "plusieurs") - 0.5, FadeOut(lp), entre(tk), rt=0.35); self.son("plop")
        self.at(W(25, 2, "siège") - 0.4, FadeIn(s1, scale=0.8), FadeIn(l1), GrowArrow(fl(tk.get_bottom() + [0, -0.1, 0], s1.get_top() + [0, 0.1, 0], AMBRE, 7)), rt=0.3); self.son("ding")
        # 26.1 — ces candidatures officielles ne limitent pas juridiquement le choix du Parlement
        self.vider(S(26, 1) - 0.4, rt=0.3)
        tk2 = feuille("Candidatures officielles", ["Candidat 1", "Candidat 2"], 0.8).move_to([-4.2, 0.2, 0]); hm = hemicycle(0.95); hm.move_to([3.4, -0.2, 0]); lh = sous(hm, "Le Parlement", 22)
        lk = lien_casse(tk2.get_right() + [0.2, 0, 0], hm.get_left() + [-0.2, 0, 0]); nl = puce("Le Parlement n'est pas lié", 28).move_to([0, -2.5, 0])
        self.at(S(26, 1) - 0.02, entre(tk2), FadeIn(hm, scale=0.9), FadeIn(lh), rt=0.35); self.son("plop")
        self.at(W(26, 1, "limitent") - 0.4, Create(lk), rt=0.35); self.son("thud", 0.5)
        self.at(W(26, 1, "choix") - 0.4, FadeIn(nl, shift=0.15 * UP), rt=0.3); self.son("ding")
        # 26.2 — durant les deux premiers tours, les parlementaires peuvent voter pour toute personne éligible
        self.vider(S(26, 2) - 0.4, rt=0.3)
        t1 = puce("1er tour", 26).move_to([-5.2, 1.6, 0]); t2 = puce("2e tour", 26).move_to([-5.2, 0.5, 0])
        bl = VGroup(RoundedRectangle(corner_radius=0.08, width=4.4, height=2.8, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=3), T("Bulletin de vote", 18, ENCRE, False).shift(1.0 * UP),
                    Line([-1.5, -0.2, 0], [1.5, -0.2, 0], color=ENCRE, stroke_width=3), VGroup(T("le nom de toute", 22, ROUGE), T("personne éligible", 22, ROUGE)).arrange(DOWN, buff=0.1).shift(0.72 * DOWN)).move_to([0.6, 0.6, 0])
        pl = au_pied(groupe(5, 1.0, "content", 0), 0.6, -2.7)
        self.at(S(26, 2) - 0.02, FadeIn(t1, shift=0.3 * RIGHT), rt=0.3); self.son("plop")
        self.at(W(26, 2, "premiers") - 0.2, FadeIn(t2, shift=0.3 * RIGHT), rt=0.3); self.son("plop")
        self.at(W(26, 2, "voter") - 0.5, FadeIn(bl, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(26, 2, "éligible") - 0.4, entre(pl), bl[3].animate(rate_func=there_and_back).scale(1.1), rt=0.4)
        # 27.1 — la Constitution prévoit cependant une exigence supplémentaire pour la composition du gouvernement
        self.vider(S(27, 1) - 0.4, rt=0.3)
        cs = constit(None, 0.9).move_to([-4.8, 0.0, 0]); pls = VGroup(Circle(0.5, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=4), T("+", 60, ENCRE)).move_to([-2.6, 0.0, 0])
        ex = puce("Une exigence de plus", 30).move_to([2.2, 1.3, 0]); c7 = au_pied(conseil(1.1, "content"), 2.2, -1.9); l7 = sous(c7, "La composition du gouvernement", 20)
        self.at(S(27, 1) - 0.02, entre(cs), rt=0.3); self.son("plop")
        self.at(W(27, 1, "exigence") - 0.4, FadeIn(pls, scale=0.5), FadeIn(ex, scale=0.85), rt=0.3); self.son("ding")
        self.at(W(27, 1, "composition") - 0.4, LaggedStart(*[entre(b) for b in c7], lag_ratio=0.06), FadeIn(l7), rt=0.5); self.son("hop")
        # 28.1 — article 175 alinéa 4 : régions et communautés linguistiques équitablement représentées
        self.vider(S(28, 1) - 0.4, rt=0.3)
        a4 = article("Art. 175 al. 4 Cst.", 28).move_to([0, 2.5, 0])
        ca = carte_ch(5.6).move_to([-3.4, -0.5, 0]); lr = bandeau("Les régions du pays", 22).move_to([-3.4, -2.6, 0])
        lg = VGroup(*[bulle_mot(m, CREME, 22) for m in ("Deutsch", "Français", "Italiano", "Rumantsch")]).arrange_in_grid(2, 2, buff=(0.4, 0.45)).move_to([3.7, 0.2, 0]); ll = bandeau("Les communautés linguistiques", 22).move_to([3.7, -1.5, 0])
        eq = puce("Représentées équitablement", 28).move_to([3.7, -2.5, 0])
        self.at(S(28, 1) - 0.02, FadeIn(a4, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        self.at(W(28, 1, "régions") - 0.5, FadeIn(ca, scale=0.9), FadeIn(lr), rt=0.4); self.son("plop")
        self.at(W(28, 1, "linguistiques") - 0.9, LaggedStart(*[FadeIn(b, scale=0.6) for b in lg], lag_ratio=0.15), FadeIn(ll), rt=0.6); self.son("hop")
        self.at(W(28, 1, "équitablement") - 0.4, FadeIn(eq, shift=0.15 * UP), rt=0.3); self.son("ding")
        # 29.1 — pas un nombre déterminé de sièges garanti à chaque canton ou à chaque langue
        self.vider(S(29, 1) - 0.4, garder=(a4,), rt=0.3)
        vg = vignette(-3.65, False, "Un nombre de sièges garanti", "par canton ou par langue", 6.9, 4.3, -0.75, 22)
        sq = sieges(4, 0.7, 0.25).move_to([-3.65, -1.3, 0]); nq = VGroup(*[T(n, 22, AMBRE).move_to(s_.get_center() + 0.2 * UP) for s_, n in zip(sq, ("2", "1", "3", "1"))])
        self.at(S(29, 1) - 0.02, FadeIn(vg.f), FadeIn(sq), rt=0.3); self.son("plop")
        self.at(W(29, 1, "nombre") - 0.4, FadeIn(nq, scale=0.6), rt=0.3)
        self.at(W(29, 1, "garanti") - 0.4, FadeIn(vg.t, shift=0.15 * DOWN), rt=0.3); self.son("thud", 0.5)
        # 29.2 — une représentation équitable, sans quotas précis
        vd = vignette(3.65, True, "Une représentation équitable,", "sans quotas précis", 6.9, 4.3, -0.75, 22)
        c7 = conseil(0.95, "content"); c7.move_to([3.65, -1.3, 0])
        self.at(S(29, 2) - 0.02, FadeIn(vd.f), LaggedStart(*[entre(b) for b in c7], lag_ratio=0.05), rt=0.45); self.son("plop")
        self.at(W(29, 2, "équitable") - 0.5, FadeIn(vd.t, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        self.sursaut(W(29, 2, "quotas") - 0.1, *c7, h=0.08)
        self.fin()
