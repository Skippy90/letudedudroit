from commun5 import *


def insigne(texte="Présidence", taille=18):
    t = T(texte, taille, ENCRE); return VGroup(RoundedRectangle(corner_radius=0.16, width=t.width + 0.4, height=t.height + 0.3, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), t)


class Ff(CF):
    L0, L1 = 38, 44

    def construct(self):
        self.debut(3)
        # 38.1 — une fois la décision prise, elle n'est plus celle d'une majorité
        xs = [-5.4 + 1.8 * k for k in range(7)]
        m7 = VGroup(*[au_pied(membre(k, 1.3, "content"), xs[k], -1.9) for k in range(7)])
        vs = VGroup(*[vote(m7[k].get_top() + [0, 0.45, 0], w) for k, w in enumerate(("Oui", "Oui", "Oui", "Oui", "Non", "Non", "Non"))])
        de = decision("Conseil fédéral", True, "DÉCISION", 1.0); de[4].set_stroke(ENCRE); de[5].set_color(ENCRE); de.scale(0.85).move_to([0, 2.0, 0])   # le modèle des décisions
        self.add(m7, vs); self.play(FadeIn(de, shift=0.3 * DOWN), run_time=0.4); self.son("plop")
        self.at(W(38, 1, "majorité") - 0.5, *[v.animate.set_opacity(0.35) for v in vs], rt=0.35); self.son("tic")
        # 38.2 — elle devient la décision du Conseil fédéral tout entier
        te = bandeau("La décision du Conseil fédéral tout entier", 26).move_to([0, 0.7, 0])
        self.at(W(38, 2, "tout") - 0.6, FadeOut(vs), FadeIn(te, scale=0.85), *[b.animate(rate_func=there_and_back).shift(0.12 * UP) for b in m7], rt=0.45); self.son("ding")
        # 39.1 — la loi le dit expressément : les membres du Conseil fédéral défendent les décisions prises par le collège
        a12 = article("Art. 12 al. 2 LOGA", 26).move_to([5.0, 2.4, 0])
        self.at(W(39, 1, "loi") - 0.3, FadeIn(a12, shift=0.15 * DOWN), rt=0.3); self.son("plop")
        df = puce("Ils défendent la décision", 26).move_to([-4.5, 2.5, 0])
        self.at(W(39, 1, "défendent") - 0.4, FadeIn(df, scale=0.85), rt=0.3); self.son("ding")
        # 39.2 — tous ; 39.3 — y compris ceux qui ont voté contre
        self.at(S(39, 2) - 0.05, LaggedStart(*[b.animate(rate_func=there_and_back).shift(0.2 * UP) for b in m7], lag_ratio=0.05), rt=0.5); self.son("hop")
        vc = VGroup(*[vote(m7[k].get_top() + [0, 0.45, 0], "Non") for k in (4, 5, 6)])
        self.at(W(39, 3, "contre") - 0.6, FadeIn(vc, shift=0.15 * UP), rt=0.3); self.son("tic")
        # 40.1 — imaginons une conseillère fédérale opposée à un projet ; 40.2 — elle est mise en minorité
        self.vider(S(40, 1) - 0.4, rt=0.3)
        ef = puce("Exemple fictif", 24).move_to([-5.3, 2.6, 0])
        cf_ = au_pied(membre(1, 2.1, "neutre"), -4.6, -2.4); pj = loi_f("Projet", "de loi", 0.5).move_to([-0.7, 0.5, 0]); bn = bulle_mot("Non", CREME, 24).move_to([-3.4, 1.3, 0])
        self.at(S(40, 1) - 0.02, entre(cf_), FadeIn(ef), rt=0.3); self.son("plop")
        self.at(W(40, 1, "opposée") - 0.4, FadeIn(pj, scale=0.8), FadeIn(bn, scale=0.7), rt=0.3); self.son("tic")
        dc = VGroup(vote(ORIGIN, "Oui"), T("× 4", 24, CREME), vote(ORIGIN, "Non"), T("× 3", 24, CREME)).arrange(RIGHT, buff=0.2).move_to([-0.9, -1.3, 0])
        mi = bandeau("Mise en minorité", 24).move_to([-0.9, -2.2, 0])
        self.at(S(40, 2) - 0.02, FadeIn(dc, shift=0.15 * UP), rt=0.3); self.at(W(40, 2, "minorité") - 0.4, FadeIn(mi, shift=0.15 * UP), rt=0.25); self.son("thud", 0.5); humeur(cf_, "triste")
        # 40.3 — devant le Parlement, puis devant la presse, c'est pourtant ce projet qu'elle défend, au nom du gouvernement
        hm = hemicycle(0.55); hm.move_to([3.2, 1.4, 0]); lp = sous(hm, "Le Parlement", 20)
        mic = VGroup(megaphone(0.7), megaphone(0.7)).arrange(RIGHT, buff=0.5).move_to([5.6, -1.4, 0]); lm = sous(mic, "La presse", 20)
        self.at(W(40, 3, "parlement") - 0.5, FadeOut(VGroup(bn, dc, mi)), FadeIn(hm, scale=0.9), FadeIn(lp), rt=0.3); self.son("plop")
        self.at(W(40, 3, "presse") - 0.5, FadeIn(mic, scale=0.8), FadeIn(lm), rt=0.3); self.son("plop")
        bd = bulle_mot("Le gouvernement propose…", CREME, 20).move_to([-1.9, 1.55, 0])
        self.at(W(40, 3, "défend") - 0.5, pj.animate.move_to([-2.9, -0.3, 0]), FadeIn(bd, scale=0.7), rt=0.35); self.son("ding"); humeur(cf_, "decide")
        # 41.1 — c'est le principe de collégialité ; 41.2 — le Conseil fédéral assume collégialement ses responsabilités
        self.vider(S(41, 1) - 0.4, rt=0.3)
        pc = puce("La collégialité", 40).move_to([0, 0.3, 0])
        self.at(S(41, 1) - 0.02, FadeIn(pc, scale=0.8), rt=0.35); self.son("ding")
        tb = table7(0, -0.6, 0.95, "content", 2.8, 1.1); a4 = article("Art. 4 LOGA", 22).move_to([5.4, 2.5, 0])
        self.at(S(41, 2) - 0.35, pc.animate.scale(0.7).move_to([0, 2.6, 0]), rt=0.3)
        self.at(S(41, 2) - 0.02, FadeIn(tb.t), FadeIn(tb.m, shift=0.15 * UP), FadeIn(a4), rt=0.35); self.son("plop")
        # 41.3 — en règle générale, aucun membre ne décide seul des affaires de grande importance
        se = bandeau("En règle générale, aucun membre ne décide seul", 24).move_to([0, -2.6, 0])
        self.at(W(41, 3, "aucun") - 0.5, FadeIn(se, shift=0.15 * UP), rt=0.3); self.son("thud", 0.5)
        # 42.1 — voici le piège classique ; 42.2 — on croit souvent qu'un conseiller fédéral décide seul dans son domaine
        self.vider(S(42, 1) - 0.4, rt=0.3)
        pg = puce("Le piège classique", 36).move_to([0, 0.3, 0])
        self.at(S(42, 1) - 0.02, FadeIn(pg, scale=0.8), rt=0.3); self.son("thud", 0.6)
        self.at(S(42, 2) - 0.35, pg.animate.scale(0.62).move_to([0, 2.75, 0]), rt=0.3)
        vg = vignette(-3.65, False, "Il décide seul", "dans son domaine", 6.9, 4.3, -0.75, 24)
        s1 = au_pied(membre(2, 1.5, "decide"), -3.65, -2.3)
        self.at(S(42, 2) - 0.02, FadeIn(vg.f), entre(s1), rt=0.35); self.son("plop")
        self.at(W(42, 2, "seul") - 0.4, FadeIn(vg.t, shift=0.15 * DOWN), rt=0.3); self.son("thud", 0.5)
        # 42.3 — en réalité, il porte deux casquettes : chef de son département, et membre d'un collège de sept personnes
        vd = vignette(3.65, True, "Deux casquettes", None, 6.9, 4.3, -0.75, 24)
        s2 = au_pied(membre(2, 1.3, "content"), 3.65, -2.3)
        c1 = tuile("Chef de département", CREME, 3.1, 0.6, 18).move_to([2.0, -0.5, 0]); c2 = tuile("Membre du collège", CREME, 2.9, 0.6, 18).move_to([5.3, -0.5, 0])
        self.at(S(42, 3) - 0.02, FadeIn(vd.f), entre(s2), rt=0.35); self.son("plop")
        self.at(W(42, 3, "deux") - 0.3, FadeIn(vd.t, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        self.at(W(42, 4, "chef") - 0.3, FadeIn(c1, shift=0.15 * UP), rt=0.25); self.son("tic")
        self.at(W(42, 4, "membre") - 0.3, FadeIn(c2, shift=0.15 * UP), rt=0.25); self.son("tic")
        # 43.1 — les affaires courantes peuvent être réglées dans les départements et dans leurs offices
        self.vider(S(43, 1) - 0.4, rt=0.3)
        g1 = VGroup(dossier(0.5), dossier(0.5), dossier(0.5)).arrange(RIGHT, buff=0.15)
        k1 = carte_icone(VGroup(g1, office(0.5)).arrange(RIGHT, buff=0.5), "", 6.0, 3.4, 23, lignes=["Affaires courantes :", "départements et offices"]).move_to([-3.5, 0.0, 0])
        self.at(S(43, 1) - 0.02, entre(k1), rt=0.35); self.son("plop")
        self.sursaut(W(43, 1, "départements") - 0.2, k1, h=0.1)
        # 43.2 — mais les affaires de grande importance, ou de portée politique, reviennent au collège
        tb2 = table7(0, 0, 0.55, "content", 1.5, 0.6)
        k2 = carte_icone(VGroup(dossier(0.9), tb2).arrange(RIGHT, buff=0.4), "", 6.0, 3.4, 23, lignes=["Grande importance, portée", "politique : le collège"]).move_to([3.5, 0.0, 0])
        self.at(S(43, 2) - 0.02, entre(k2), rt=0.35); self.son("plop")
        a13 = article("Art. 13 LOGA", 22).move_to([3.5, -2.45, 0])
        self.at(W(43, 2, "collège") - 0.4, FadeIn(a13), k2.animate(rate_func=there_and_back).shift(0.1 * UP), rt=0.35); self.son("ding")
        self.fin()
