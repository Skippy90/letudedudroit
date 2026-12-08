from briques import *
from temps import E, M


class A(CF):
    L0, L1 = 1, 8

    def logo(self, duree=2.7):
        """Le logo de la chaîne avec sa marque sonore : trois étages, puis le toit. Se joue tout de suite, en temps de vidéo."""
        sy = symbole(0.9).move_to([0, 0.95, 0]); nom = T("L’étude du droit", 60, WHITE).move_to([0, -1.55, 0])
        self.son("marque", 1.0)
        for k in (2, 1, 0): self.play(FadeIn(sy.etages[k], shift=0.25 * UP), run_time=0.11)
        self.play(Create(sy.toit), FadeIn(nom, shift=0.15 * UP), run_time=0.35)
        self.wait(duree - 0.68 - 0.3); self.play(FadeOut(VGroup(sy, nom), shift=0.2 * UP), run_time=0.3)

    def construct(self):
        self.debut()
        # 1.1 — sept personnes dirigent le gouvernement suisse (la scène est là dès le premier mot)
        pal = palais_ch(2.6).move_to([0, 2.2, 0])
        co = au_pied(conseil(1.7, "content"), 0, -1.7)
        self.add(pal); self.play(LaggedStart(*[FadeIn(b, shift=0.4 * UP) for b in co], lag_ratio=0.08), run_time=0.5); self.son("souffle", 1.0)
        lco = sous(co, "Le Conseil fédéral", 24); n7 = VGroup(Circle(0.5, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=4), T("7", 44, ENCRE)).move_to([5.6, 0.4, 0])
        self.at(W(1, 1, "dirige") - 0.3, FadeIn(lco, shift=0.15 * UP), FadeIn(n7, scale=0.5), rt=0.3); self.son("ding", 0.6)
        # 1.2 — vous n'avez élu directement aucune d'entre elles
        self.at(S(1, 2) - 0.3, FadeOut(VGroup(pal, n7, lco)), co.animate.scale(0.62).move_to([3.2, 1.3, 0]), rt=0.4)
        vous = au_pied(trio(1.5, "content"), -4.6, -2.3); lv = sous(vous, "Vous", 24)
        ur = urne(1.1).move_to([-1.4, -1.5, 0])
        self.at(W(1, 2, "particularité") - 0.5, entre(vous), FadeIn(lv), rt=0.3); self.son("hop")
        self.at(W(1, 2, "élu") - 0.5, FadeIn(ur, scale=0.7), glisser_bulletins(ur, list(vous)), rt=0.8); self.son("plop")
        lc = lien_casse(ur.get_right() + [0.3, 0.3, 0], co.get_bottom() + [-0.6, -0.25, 0])
        la = puce("Pas d'élection directe", 28).move_to([3.4, -1.7, 0])
        self.at(W(1, 2, "aucune") - 0.4, Create(lc), FadeIn(la, shift=0.15 * UP), rt=0.4); self.son("thud", 0.6)
        humeur(vous, "perplexe")
        # 2.1 — ce sont 246 parlementaires qui choisissent les membres du Conseil fédéral, lors d'un scrutin secret organisé à Berne
        self.vider(S(2, 1) - 0.4, rt=0.3)
        hm = hemicycle(1.25); hm.move_to([-3.3, -0.7, 0])
        self.at(S(2, 1) - 0.05, FadeIn(hm, scale=0.9), rt=0.25); self.son("plop")
        self.jusqua(W(2, 1, "deux") - 0.3)
        nb = compteur_anime(self, [-3.3, 1.75, 0], 0, 246, 0.9, 54); lp = T("parlementaires", 24, CREME).next_to(nb, RIGHT, buff=0.25); self.play(FadeIn(lp), run_time=0.2); self.son("ding")
        c7 = conseil(0.95, "content").move_to([3.6, 1.2, 0]); f7 = fleche([-0.4, 0.2, 0], c7.get_left() + [-0.3, -0.1, 0])
        self.at(W(2, 1, "choisissent") - 0.4, GrowArrow(f7), LaggedStart(*[entre(b) for b in c7], lag_ratio=0.06), rt=0.5); self.son("hop")
        ur = urne(1.2).move_to([2.6, -1.6, 0]); cd = cadenas(0.9).move_to([4.0, -1.5, 0]); ls = bandeau("Scrutin secret", 24).move_to([3.3, -2.65, 0])
        self.at(W(2, 1, "scrutin") - 0.45, FadeIn(ur, scale=0.7), FadeIn(cd, scale=0.5), FadeIn(ls, shift=0.15 * UP), rt=0.35); self.son("plop")
        lb = puce("À Berne", 26).move_to([5.9, -1.5, 0])
        self.at(W(2, 1, "berne") - 0.4, FadeIn(lb, scale=0.8), rt=0.3); self.son("tic")
        # 3.1 — et le plus surprenant ?
        self.vider(S(3, 1) - 0.4, rt=0.3)
        q = question(["Et le plus surprenant ?"], 44).move_to([0, 0.3, 0])
        self.at(S(3, 1) - 0.02, FadeIn(q, scale=0.85), rt=0.35); self.son("ding")
        # 3.2 à 3.4 — pas nécessaire : être parlementaire, appartenir à un parti, avoir présenté sa candidature
        self.at(S(3, 2) - 0.35, q.animate.scale(0.6).move_to([0, 2.75, 0]), rt=0.3)
        tn = bandeau("Pour devenir conseiller fédéral, pas nécessaire :", 24).move_to([0, 1.75, 0])
        cand = VGroup(feuille("Candidature", ["Je me présente"], 0.42))
        ks = [carte_icone(ic_parlement(0.9), "", 4.1, 3.0, 24, lignes=["Être parlementaire"]), carte_icone(manif(3, 0.85, "content", 1), "", 4.1, 3.0, 24, lignes=["Appartenir à un parti"]),
              carte_icone(cand, "", 4.1, 3.0, 24, lignes=["Avoir présenté", "sa candidature"])]
        for k, x in enumerate((-4.5, 0, 4.5)): ks[k].move_to([x, -0.95, 0])
        bx = [barre_x(k_.ic, 8) for k_ in ks]
        self.at(S(3, 2) - 0.02, FadeIn(tn, shift=0.15 * DOWN), rt=0.3)
        self.at(W(3, 2, "nécessaire") - 0.5, entre(ks[0]), rt=0.3); self.son("plop")
        self.at(W(3, 2, "parlementaire") - 0.2, Create(bx[0]), rt=0.3); self.son("tic")
        self.at(S(3, 3) - 0.02, entre(ks[1]), rt=0.3); self.son("plop")
        self.at(W(3, 3, "parti") - 0.2, Create(bx[1]), rt=0.3); self.son("tic")
        self.at(S(3, 4) - 0.02, entre(ks[2]), rt=0.3); self.son("plop")
        self.at(W(3, 4, "candidature") - 0.3, Create(bx[2]), rt=0.3); self.son("tic")
        # 4.1 — en théorie, une personne qui remplit les conditions constitutionnelles peut donc être élue au gouvernement
        self.vider(S(4, 1) - 0.4, rt=0.3)
        pe = au_pied(cit(3, 2.0, "content"), -5.0, -2.15); lpe = sous(pe, "Une personne", 22)
        cs = constit(None, 0.62).move_to([-2.4, 0.9, 0]); ck = coche(True, 0.32).move_to(cs.get_corner(UR) + [0.1, 0.05, 0]); lcs = bandeau("Conditions remplies", 22).move_to([-2.4, -0.5, 0])
        sg = sieges(7, 0.7, 0.18).move_to([3.3, -0.2, 0]); c6 = conseil(1.0, "content", 0.3, 6)
        for k in range(6): c6[k].move_to(sg[k].get_center() + 0.12 * UP)
        lsg = sous(sg, "Le gouvernement", 22)
        self.at(S(4, 1) - 0.02, entre(pe), FadeIn(lpe), FadeIn(sg, shift=0.2 * UP), FadeIn(c6), FadeIn(lsg), rt=0.35); self.son("plop")
        self.at(W(4, 1, "conditions") - 0.5, entre(cs), rt=0.3); self.son("plop")
        self.at(W(4, 1, "constitutionnelles") + 0.2, FadeIn(ck, scale=2.5), FadeIn(lcs), rt=0.3); self.son("ding")
        self.bring_to_front(pe)   # la personne passe devant le siège : sans cela elle disparaît derrière le dossier
        self.at(W(4, 1, "élu") - 0.5, FadeOut(lpe), pe.animate(path_arc=-0.5).scale(0.5).move_to(sg[6].get_center() + 0.12 * UP), rt=0.8); self.son("hop")
        self.play(sg[6].animate(rate_func=there_and_back).scale(1.12), run_time=0.3); self.son("joie", 0.6)
        # 4.2 — même sans avoir fait campagne pour cette fonction
        mg = megaphone(1.3).move_to([-4.6, -1.4, 0]); bm = barre_x(mg, 9); lm = bandeau("Sans campagne", 24).move_to([-4.6, -2.55, 0])
        self.at(S(4, 2) + 0.15, FadeIn(mg, scale=0.6), rt=0.25); self.son("plop")
        self.at(W(4, 2, "sans") - 0.2, Create(bm), FadeIn(lm, shift=0.15 * UP), rt=0.3); self.son("tic")
        # 5.1 à 5.3 — trois questions
        self.vider(S(5, 1) - 0.4, rt=0.3)
        q1 = question(["Qui choisit vraiment le gouvernement ?"], 34, 10.4).move_to([0, 1.7, 0])
        q2 = question(["Comment se déroule l'élection ?"], 34, 10.4).move_to([0, -0.1, 0])
        q3 = question(["Pourquoi les partis se partagent-ils", "les sept sièges ?"], 34, 10.4).move_to([0, -2.05, 0])
        self.at(S(5, 1) + 0.1, FadeIn(q1, scale=0.85), rt=0.35); self.son("plop")
        self.at(S(5, 2) - 0.02, FadeIn(q2, scale=0.85), rt=0.35); self.son("plop")
        self.at(S(5, 3) + 0.2, FadeIn(q3, scale=0.85), rt=0.35); self.son("ding")
        self.sursaut(W(5, 3, "sept") - 0.1, q3, h=0.1)
        # 6.1 — nous allons suivre le parcours d'une élection, de la désignation des candidats jusqu'à leur entrée en fonction
        self.vider(S(6, 1) - 0.4, rt=0.3)
        tp = puce("Le parcours d'une élection", 34).move_to([0, 2.5, 0])
        xs = [-5.4, -1.8, 1.8, 5.4]
        sm = VGroup(membre(2, 1.1, "content"), constit(None, 0.3)).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
        e4 = [carte_icone(groupe(3, 0.95, "content", 1), "", 3.2, 2.9, 22, lignes=["Les candidats"]), carte_icone(VGroup(urne(0.9), cadenas(0.5)).arrange(RIGHT, buff=0.15), "", 3.2, 2.9, 22, lignes=["Le scrutin"]),
              carte_icone(VGroup(siege(0.7), coche(True, 0.25)).arrange(RIGHT, buff=0.15), "", 3.2, 2.9, 22, lignes=["L'élection"]), carte_icone(sm, "", 3.2, 2.9, 22, lignes=["L'entrée en fonction"])]
        for k in range(4): e4[k].move_to([xs[k], -0.5, 0])
        fs = [fl(e4[k].get_right() + [0.05, 0, 0], e4[k + 1].get_left() + [-0.05, 0, 0], AMBRE, 7) for k in range(3)]
        self.at(S(6, 1) + 0.1, FadeIn(tp, scale=0.85), rt=0.35); self.son("plop")
        self.at(W(6, 1, "désignation") - 0.5, entre(e4[0]), rt=0.3); self.son("plop")
        self.at(W(6, 1, "jusqu") - 0.6, GrowArrow(fs[0]), entre(e4[1]), rt=0.3); self.son("hop", 0.6)
        self.play(GrowArrow(fs[1]), entre(e4[2]), run_time=0.3)
        self.at(W(6, 1, "entrée") - 0.5, GrowArrow(fs[2]), entre(e4[3]), rt=0.3); self.son("ding")
        # le logo et la marque sonore, entre l'accroche et « Bienvenue »
        self.vider(E(6, 1) + 0.35, rt=0.3)
        self.wait(0.15); self.logo()
        # 7.1 — bienvenue
        tt = puce("Comment est élu le Conseil fédéral ?", 40).move_to([0, 1.9, 0])
        cf7 = au_pied(conseil(1.5, "content"), 0, -1.9)
        self.at(S(7, 1) - 0.02, FadeIn(tt, scale=0.85), LaggedStart(*[entre(b) for b in cf7], lag_ratio=0.06), rt=0.5)
        self.sursaut(E(7, 1) - 0.2, *cf7, h=0.1)
        self.fin()
