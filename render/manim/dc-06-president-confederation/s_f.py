from commun6 import *


class Ff(CF):
    L0, L1 = 34, 40

    def construct(self):
        self.debut(2); self.lieu0("salle"); self.chap(3, "Chef de l'État ?", lieu=None)
        # 34.1 — voici le piège classique
        pg = VGroup(panneau_danger(0.9), puce("Le piège classique", 36)).arrange(RIGHT, buff=0.3).move_to([0, 2.5, 0])
        self.at(S(34, 1) - 0.02, FadeIn(pg, scale=0.85), rt=0.3); self.son("thud", 0.6)
        # 34.2 — le mot président fait penser à un chef d'État
        ct = au_pied(cit(2, 2.0, "perplexe"), -4.6, -2.4); bp = bulle_pensee("Président = chef d'État ?", 28).move_to([-1.9, 0.75, 0])
        ro = au_pied(roi(2.0), 2.6, -2.05); pa = au_pied(president_ailleurs(2.0), 5.0, -2.05); nro = nomme(ro, "Un roi", 22); npa = nomme(pa, "Un président", 22); ail = bandeau("Ailleurs : une seule personne", 22).move_to([3.8, 0.35, 0])
        self.at(S(34, 2) - 0.02, entre(ct), rt=0.3)
        self.at(W(34, 2, "penser") - 0.4, FadeIn(bp, scale=0.7), rt=0.3); self.son("plop")
        self.at(W(34, 2, "chef") - 0.3, entre(ro), entre(pa), FadeIn(nro), FadeIn(npa), FadeIn(ail, shift=0.15 * DOWN), rt=0.35); self.son("hop", 0.7)
        # 34.3 — en Suisse, ce n'est pas le cas
        dr = drapeau_ch(1.2).move_to([-1.9, -1.3, 0]); xb = coche(False, 0.55).move_to(bp.get_corner(UR) + [0.1, 0.1, 0])
        self.at(S(34, 3) - 0.02, FadeIn(dr, shift=0.2 * DOWN), rt=0.3)
        self.at(W(34, 3, "pas") - 0.3, FadeIn(xb, scale=2), ct.animate(rate_func=there_and_back).shift(0.1 * DOWN), VGroup(ro, pa, nro, npa, ail).animate.set_opacity(0.35), rt=0.3); self.son("thud", 0.6)
        # 35.1 — le chef de l'État, c'est le Conseil fédéral tout entier
        self.vider(S(35, 1) - 0.4, rt=0.3, lieu="palais")
        cd = RoundedRectangle(corner_radius=0.25, width=10.6, height=3.7, fill_color=ROUGE_3, fill_opacity=0.75, stroke_color=CREME, stroke_width=3).move_to([-1.2, -0.75, 0])
        co = au_pied(conseil(1.9, "content"), -1.2, -2.35); tc = ligne_coche(True, "Le chef de l'État : le Conseil fédéral tout entier", None, 28).move_to([0, 2.3, 0])
        self.at(S(35, 1) - 0.02, FadeIn(cd), LaggedStart(*[entre(b) for b in co], lag_ratio=0.05), rt=0.4); self.son("hop")
        self.at(W(35, 1, "Conseil") - 0.4, FadeIn(tc, shift=0.2 * DOWN), *[b.animate(rate_func=there_and_back).shift(0.14 * UP) for b in co], rt=0.4); self.son("ding")
        # 35.2 — quand un chef d'État étranger est reçu en visite officielle, c'est le Conseil fédéral qui l'accueille
        vi = au_pied(president_ailleurs(1.9), 6.6, -2.35); va = valise(0.8)
        self.at(S(35, 2) - 0.02, cd.animate.set_opacity(0), tc.animate.scale(0.75).move_to([-2.4, 2.6, 0]), rt=0.3)
        self.at(W(35, 2, "étranger") - 0.6, FadeIn(vi), vi.animate.shift(1.3 * LEFT), rt=0.6); self.son("hop", 0.6)
        lvi = bandeau("Un chef d'État étranger", 20).move_to([5.0, 0.35, 0]); va.move_to(vi.get_right() + [0.35, -0.55, 0])
        self.play(FadeIn(lvi), FadeIn(va), run_time=0.25)
        self.at(W(35, 2, "accueille") - 0.5, *[b.animate(rate_func=there_and_back).shift(0.18 * UP) for b in co], rt=0.4); self.son("joie", 0.6)
        # 36.1 — le président n'est pas non plus un chef de gouvernement
        self.vider(S(36, 1) - 0.4, rt=0.3, lieu=None)
        p36 = pres_a(president(1.9), -5.2, -2.4); t36 = ligne_coche(False, "Un chef de gouvernement", None, 32).move_to([1.2, 2.4, 0])
        self.at(S(36, 1) - 0.02, FadeIn(p36, shift=0.3 * UP), rt=0.3)
        self.at(W(36, 1, "pas") - 0.3, FadeIn(t36, shift=0.2 * DOWN), rt=0.3); self.son("thud", 0.6)
        # 36.2 — il ne nomme pas ses collègues, et il ne dirige pas leurs départements
        v1 = vignette(-0.8, False, "Nommer ses collègues", None, 4.9, 3.4, -0.85, 20); g1 = groupe(3, 1.1, "content", 1).move_to([-0.8, -1.4, 0])
        v2 = vignette(4.25, False, "Diriger leurs départements", None, 4.9, 3.4, -0.85, 20); g2 = VGroup(depc(4, 18), depc(2, 18), depc(6, 18)).arrange(DOWN, buff=0.18).move_to([4.25, -1.3, 0])
        self.at(W(36, 2, "nomme") - 0.4, FadeIn(v1, shift=0.15 * UP), FadeIn(g1), rt=0.35); self.son("plop")
        self.at(W(36, 2, "dirige") - 0.4, FadeIn(v2, shift=0.15 * UP), FadeIn(g2), rt=0.35); self.son("plop", 0.7)
        # 37.1 — c'est pourquoi on dit de lui qu'il est primus inter pares : le premier parmi ses pairs
        self.vider(S(37, 1) - 0.4, rt=0.3, lieu="salle")
        c37 = au_pied(conseil(1.8, "content"), 0, -2.4); ceindre(c37[0]); i37 = sur(insigne("Présidence", 18), c37[0])
        self.at(S(37, 1) - 0.02, LaggedStart(*[entre(b) for b in c37], lag_ratio=0.05), FadeIn(i37), rt=0.4); self.son("hop")
        pi = puce("Primus inter pares", 46).move_to([0, 2.3, 0]); tr = bandeau("Le premier parmi ses pairs", 30).move_to([0, 1.2, 0])
        self.at(W(37, 1, "primus") - 0.4, FadeIn(pi, scale=0.85), rt=0.35); self.son("ding")
        self.at(W(37, 1, "premier") - 0.4, FadeIn(tr, shift=0.15 * UP), c37[0].animate.shift(0.35 * DOWN + 0.0 * LEFT), i37.animate.shift(0.35 * DOWN), rt=0.4); self.son("plop")
        # 38.1 — autre particularité
        self.vider(S(38, 1) - 0.35, rt=0.3, lieu="alpes")
        t38 = puce("Autre particularité", 34).move_to([0, 2.7, 0]); p38 = pres_a(president(1.9), -5.0, -2.4); v38 = valise(1.0).move_to([-3.9, -1.9, 0])
        self.at(S(38, 1) - 0.02, FadeIn(t38, scale=0.85), FadeIn(p38, shift=0.3 * UP), FadeIn(v38), rt=0.3); self.son("plop")
        # 38.2 — du point de vue suisse, le président ne part pas en visite d'État, mais en visite présidentielle
        l1 = ligne_coche(False, "En visite d'État", None, 32); l2 = ligne_coche(True, "En visite présidentielle", None, 32)
        VGroup(l1, l2).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([1.8, 0.9, 0])
        self.at(W(38, 2, "État") - 0.6, FadeIn(l1, shift=0.2 * LEFT), rt=0.3); self.son("thud", 0.5)
        self.at(W(38, 2, "présidentielle") - 0.6, FadeIn(l2, shift=0.2 * LEFT), rt=0.3); self.son("ding", 0.5)
        # 38.3 — et ces voyages officiels à l'étranger ne sont devenus la règle que depuis les années 1990
        fr = frise_delai(-1.4, 5.2, -1.6, "Années 1990", "Aujourd'hui", 22); lr = bandeau("Des voyages devenus la règle", 22).move_to([1.9, -0.95, 0])
        self.at(W(38, 3, "voyages") - 0.4, FadeIn(fr.axe), FadeIn(fr.dep), rt=0.3)
        self.at(W(38, 3, "règle") - 0.4, Create(fr.plein), FadeIn(fr.arr), FadeIn(lr), rt=0.5); self.son("tic")
        # 39.1 — bien avant cela, un déplacement est resté dans les mémoires
        self.vider(S(39, 1) - 0.4, rt=0.3)
        t39 = puce("Un déplacement resté dans les mémoires", 30).move_to([0, 2.7, 0]); tn = tunnel(1.25).move_to([3.6, -0.6, 0])
        self.at(S(39, 1) - 0.02, FadeIn(t39, scale=0.85), FadeIn(tn, shift=0.2 * UP), rt=0.4); self.son("plop")
        # 39.2 — en 1906, le Conseil fédéral se rend en corps à Domodossola, en Italie, pour l'inauguration du tunnel du Simplon
        d06 = carton("1906", 50).move_to([-5.3, 1.5, 0]); c39 = au_pied(conseil(1.2, "content"), -4.0, -2.4)
        self.at(W(39, 2, "mille") - 0.3, FadeIn(d06, scale=0.7), rt=0.3); self.son("tic")
        self.at(W(39, 2, "Conseil") - 0.3, FadeIn(c39), c39.animate.shift(1.5 * RIGHT), rt=1.0); self.son("hop", 0.6)
        pn = panneau("Domodossola", 1.0, 20).move_to([6.0, 1.3, 0]) if False else bandeau("Domodossola (Italie)", 22).move_to([4.6, 1.55, 0])
        self.at(W(39, 2, "Domodossola") - 0.5, FadeIn(pn, shift=0.15 * DOWN), rt=0.3); self.son("plop")
        ls = bandeau("Inauguration du tunnel du Simplon", 22).move_to([3.6, -2.6, 0])
        self.at(W(39, 2, "tunnel") - 0.6, FadeIn(ls, shift=0.15 * UP), *[b.animate(rate_func=there_and_back).shift(0.14 * UP) for b in c39], rt=0.4); self.son("ding", 0.5)
        self.fin()
