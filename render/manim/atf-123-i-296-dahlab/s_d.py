from base import *
from s_c import tetiere


def etat(e=1.0):
    return VGroup(tribunal(2.4).scale(0.8 * e), drapeau_ch(1.3 * e)).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)


class D1(Sec25):
    L0, L1 = 25, 29

    def construct(self):
        self.debut(2); self.chapitre(2, "Le raisonnement", 3)
        # 25 — deuxième question : la neutralité n'exclut pas la religion et ne lui est pas hostile
        tt = tetiere("2 · La neutralité de l'État")
        self.at(S(25, 1) - 0.05, FadeIn(tt, shift=0.2 * RIGHT), rt=0.35); self.son("ding", 0.5)
        et = etat(1.1).move_to([-4.4, -0.3, 0]); let = sous(et, "L'État neutre", 24)
        self.at(W(25, 2, "neutralité") - 0.4, FadeIn(et, shift=0.2 * UP), FadeIn(let), rt=0.4)
        n1 = ligne_coche(False, "Exclure tout élément religieux", None, 28); n2 = ligne_coche(False, "Être hostile aux convictions", None, 28)
        VGroup(n1, n2).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([2.6, 0.3, 0])
        self.at(W(25, 3, "exclut") - 0.5, FadeIn(n1, shift=0.3 * LEFT), rt=0.4); self.son("thud", 0.5)
        self.at(W(25, 3, "hostile") - 0.5, FadeIn(n2, shift=0.3 * LEFT), rt=0.4); self.son("thud", 0.4)
        # 26 — vivre ensemble, sans favoriser ni défavoriser une confession
        self.vider(S(26, 1) - 0.4, garder=(tt,), rt=0.35)
        gens = spectateurs(6, 2.0).move_to([0, -0.9, 0]); humeur(gens, "content", 2.0)
        self.at(W(26, 1, "personnes") - 0.4, LaggedStart(*[FadeIn(b, shift=0.25 * UP) for b in gens], lag_ratio=0.1), rt=0.6); self.son("hop", 0.5)
        lv = tuile("Des croyances différentes, ensemble", CREME, 7.8, 0.8, 26).move_to([1.0, 1.75, 0])
        self.at(W(26, 1, "vivre") - 0.4, FadeIn(lv, shift=0.2 * DOWN), *[b.animate(rate_func=there_and_back).shift(0.15 * UP) for b in gens], rt=0.4); self.son("plop")
        nf = bandeau("Ni favoriser, ni défavoriser une confession", 23).next_to(gens, DOWN, buff=0.25)
        self.at(W(26, 1, "favorisent") - 0.4, FadeIn(nf, shift=0.1 * UP), rt=0.3)
        # 27 — l'école publique : obligation scolaire, et l'enseignant représente l'État
        self.vider(S(27, 1) - 0.4, garder=(tt,), rt=0.35)
        ec = ecole(1.2).move_to([4.3, 1.1, 0])
        self.at(S(27, 1), FadeIn(ec, shift=0.2 * UP), rt=0.4)
        enf = enfants(5, 1.1).move_to([3.9, -1.6, 0]); lob = tuile("Obligation scolaire", AMBRE, 3.8, 0.7, 24).next_to(enf, UP, buff=0.3)
        self.at(W(27, 2, "enfants") - 0.3, LaggedStart(*[FadeIn(b, shift=0.2 * UP) for b in enf], lag_ratio=0.1), rt=0.5); self.son("hop", 0.5)
        self.at(W(27, 2, "obligation") - 0.3, FadeOut(ec), FadeIn(lob, shift=0.15 * DOWN), rt=0.35); self.son("plop")
        ins = institutrice(2.2, "content").move_to([-3.6, -1.0, 0]); tb = tableau_noir(1.0).move_to([-0.4, -0.3, 0])
        cl = VGroup(bras_tendu(ins, 1), main_levee(enf[1], 1.1, -1), main_levee(enf[3], 1.1, -1))
        self.at(W(27, 3, "enseignant") - 0.4, FadeIn(ins, shift=0.3 * RIGHT), FadeIn(tb), FadeIn(cl), rt=0.4)
        re = VGroup(bandeau("Elle représente l'État", 23).next_to(ins, UP, buff=0.25), drapeau_ch(1.3).next_to(ins, LEFT, buff=0.35, aligned_edge=DOWN))
        self.at(W(27, 3, "représente") - 0.4, FadeIn(re, shift=0.2 * DOWN), rt=0.4); self.son("ding", 0.5)
        # 28.1 — ne pas utiliser sa position pour influencer les convictions de ses élèves
        f = fl(ins.get_right() + [0.3, -0.5, 0], enf.get_left() + [-0.3, 0.1, 0], AMBRE)
        self.at(S(28, 1) - 0.1, FadeOut(tb), FadeOut(re), FadeOut(lob), FadeOut(cl), rt=0.25)
        li = bandeau("Influencer leurs convictions", 22).next_to(f, UP, buff=0.2); x_ = coche(False, 0.34).move_to(f.get_center())
        self.at(W(28, 1, "influencer") - 0.5, GrowArrow(f), FadeIn(li), rt=0.4)
        self.play(FadeIn(x_, scale=2), run_time=0.25); self.son("thud", 0.5)
        # 28.2 à 28.4 — jusqu'où ? un discours ? ou un symbole suffit-il ?
        self.vider(S(28, 2) - 0.4, garder=(tt,), rt=0.35)
        q = question(["Jusqu'où va cette exigence ?"], 34).move_to([2.9, 2.7, 0])
        self.at(S(28, 2), FadeIn(q, scale=0.85), rt=0.4); self.son("ding", 0.5)
        vA = vignette(-3.45, None, "Un discours religieux ?", None, l=6.3, h=3.6, y=-0.75, taille=26); vB = vignette(3.45, None, "Ou le simple port", "d'un symbole ?", l=6.3, h=3.6, y=-0.75, taille=26)
        iA = institutrice(1.6, "neutre", avec=False).move_to([-4.6, -1.35, 0]); bA = bulle(["Je crois que…"], 22).next_to(iA, RIGHT, buff=0.5).shift(0.3 * UP)
        self.at(W(28, 3, "discours") - 0.6, FadeIn(vA, shift=0.2 * UP), FadeIn(iA), rt=0.4)
        self.play(FadeIn(bA, scale=0.5), run_time=0.3); self.son("plop")
        iB = institutrice(1.6, "neutre").move_to([3.45, -1.5, 0]); aB = Circle(0.4, color=AMBRE, stroke_width=6).move_to(iB[1].get_center() + 0.03 * UP)
        self.at(W(28, 4, "symbole") - 0.7, FadeIn(vB, shift=0.2 * UP), FadeIn(iB), rt=0.4)
        self.play(Create(aB), run_time=0.35); self.son("plop")
        self.fin()


class D2(Sec25):
    L0, L1 = 29, 36

    def construct(self):
        self.debut(2)
        # 29 — troisième question : le foulard, un symbole religieux fort
        tt = tetiere("3 · Le foulard")
        self.at(S(29, 1) - 0.05, FadeIn(tt, shift=0.2 * RIGHT), rt=0.35); self.son("ding", 0.5)
        ins = institutrice(2.6, "neutre").move_to([-1.2, -0.7, 0]); js = juges(3, 1.5, "neutre").move_to([4.9, -1.1, 0]); ljs = sous(js, "Tribunal fédéral", 20)
        self.at(W(29, 2, "juges") - 0.4, FadeIn(js, shift=0.3 * LEFT), FadeIn(ljs), FadeIn(ins, shift=0.2 * UP), rt=0.4)
        an = Circle(0.62, color=AMBRE, stroke_width=7).move_to(ins[1].get_center() + 0.04 * UP)
        sf = tuile("Symbole religieux fort", AMBRE, 4.6, 0.8, 26).move_to([2.6, 1.7, 0])
        self.at(W(29, 2, "symbole") - 0.5, Create(an), FadeIn(sf, shift=0.2 * DOWN), FadeIn(baguette(js[0], an.get_right() + [0.15, 0, 0])), rt=0.45)   # un juge désigne le foulard; self.son("thud", 0.5)
        # 30 — aucun prosélytisme reproché, ni parents ni élèves ne se sont plaints
        self.vider(S(30, 1) - 0.4, garder=(tt,), rt=0.35)
        ins2 = institutrice(2.2, "content").move_to([-5.0, -0.8, 0])
        self.at(S(30, 1), FadeIn(ins2, shift=0.2 * UP), rt=0.35)
        self.sursaut(S(30, 1) + 2.3, ins2)
        cs = VGroup(*[ligne_coche(True, a, None, 28) for a in ("Aucun prosélytisme reproché", "Aucune plainte des parents", "Aucune plainte des élèves")]).arrange(DOWN, buff=0.42, aligned_edge=LEFT).move_to([1.9, 0.1, 0])
        self.at(W(30, 1, "prosélytisme") - 0.8, FadeIn(cs[0], shift=0.3 * LEFT), rt=0.4); self.son("ding", 0.5)
        pr30 = parents(1.25, "content").move_to([6.1, cs[1].get_y() + 0.1, 0]); en30 = enfants(3, 0.95).move_to([6.1, cs[2].get_y() - 0.75, 0])
        self.at(W(30, 2, "parents") - 0.3, FadeIn(cs[1], shift=0.3 * LEFT), FadeIn(pr30, shift=0.2 * LEFT), rt=0.35); self.son("ding", 0.4)
        self.at(W(30, 2, "élèves") - 0.3, FadeIn(cs[2], shift=0.3 * LEFT), FadeIn(en30, shift=0.2 * LEFT), rt=0.35); self.son("ding", 0.4)
        nm = bandeau("Pas de comportement missionnaire", 22).next_to(cs, DOWN, buff=0.4)
        self.at(W(30, 3, "comportement") - 0.5, FadeIn(nm, shift=0.1 * UP), rt=0.3)
        # 31 — un risque : l'influence sur de jeunes élèves, particulièrement influençables
        self.vider(S(31, 1) - 0.4, garder=(tt, ins2), rt=0.35)
        enf = enfants(5, 1.25, "surpris").move_to([3.6, -1.2, 0]); len_ = sous(enf, "De jeunes enfants, influençables", 21)
        f = DashedLine(ins2.get_right() + [0.35, 0.5, 0], enf.get_left() + [-0.35, 0.3, 0], color=AMBRE, stroke_width=7, dash_length=0.2).add_tip(tip_length=0.3)
        rq = VGroup(VGroup(Circle(0.33, fill_color=AMBRE, fill_opacity=1, stroke_width=0), T("?", 28, ENCRE)), T("Un risque d'influence", 28)).arrange(RIGHT, buff=0.25).move_to([-0.2, 1.5, 0])
        self.at(W(31, 1, "risque") - 0.4, FadeIn(rq, scale=1.15), rt=0.4); self.son("thud", 0.5)
        self.at(W(31, 1, "influence") - 0.5, Create(f), LaggedStart(*[FadeIn(b, shift=0.2 * UP) for b in enf], lag_ratio=0.1), rt=0.6)
        self.at(W(31, 2, "enfants") - 0.2, FadeIn(len_, shift=0.1 * UP), rt=0.3); self.son("plop")
        # 32 — l'argument de l'égalité entre les femmes et les hommes
        self.vider(S(32, 1) - 0.4, garder=(tt,), rt=0.35)
        js2 = juges(3, 1.5, "neutre").move_to([-5.0, -1.0, 0]); ljs2 = sous(js2, "Tribunal fédéral", 20)
        fe = candidat(1.9, 1, "neutre", femme=True); ho = candidat(1.9, 3, "neutre", femme=False); eg = T("=", 64)
        duo = VGroup(fe, eg, ho).arrange(RIGHT, buff=0.5).move_to([2.2, -0.9, 0])
        self.at(S(32, 1), FadeIn(js2, shift=0.2 * UP), FadeIn(ljs2), rt=0.4)
        te = tuile("Égalité entre les femmes et les hommes", CREME, 7.2, 0.8, 25).move_to([2.2, 1.75, 0]); vf = bandeau("« valeur fondamentale »", 21).next_to(te, DOWN, buff=0.15)
        self.at(W(32, 2, "égalité") - 0.6, FadeIn(duo, shift=0.2 * UP), FadeIn(te, shift=0.2 * DOWN), rt=0.45); self.son("plop")
        dc = bandeau("Foulard : « difficilement conciliable », selon le Tribunal", 21).next_to(duo, DOWN, buff=0.3)
        self.at(W(32, 2, "difficilement") - 0.3, FadeIn(dc, shift=0.1 * UP), rt=0.3)
        self.at(W(32, 2, "valeur") - 0.3, FadeIn(vf, shift=0.1 * DOWN), rt=0.3)
        # 33 — une portée symbolique donnée à la tenue ; une paix confessionnelle fragile
        self.vider(S(33, 1) - 0.4, garder=(tt,), rt=0.35)
        ins3 = institutrice(2.2, "neutre").move_to([-4.4, -0.7, 0]); ps = tuile("Une portée symbolique\ndonnée à la tenue", AMBRE, 4.4, 1.15, 23).next_to(ins3, RIGHT, buff=0.5).shift(0.6 * UP)
        self.at(S(33, 1), FadeIn(ins3, shift=0.2 * UP), rt=0.35)
        self.sursaut(S(33, 1) + 2.3, ins3)
        self.at(W(33, 1, "portée") - 0.4, FadeIn(ps, shift=0.2 * LEFT), rt=0.4); self.son("plop")
        ec = ecole(1.0).move_to([4.6, 0.9, 0]); pc = tuile("Paix confessionnelle", CREME, 4.0, 0.7, 24).next_to(ec, DOWN, buff=0.2); fr = bandeau("jugée fragile", 21).next_to(pc, DOWN, buff=0.12)
        self.at(W(33, 2, "paix") - 0.5, FadeIn(ec, shift=0.2 * UP), FadeIn(pc), rt=0.4)
        self.at(W(33, 2, "fragile") - 0.3, FadeIn(fr, shift=0.1 * UP), pc.animate.rotate(-0.05), rt=0.3); self.son("plop", 0.8)
        # 34 — une alternative difficile ; interdit seulement pendant l'enseignement ; proportionnée
        self.vider(S(34, 1) - 0.4, garder=(tt,), rt=0.35)
        ins4 = institutrice(2.0, "triste").move_to([0, -1.1, 0])
        aG = tuile("Renoncer\nau foulard", CREME, 3.0, 1.1, 23).move_to([-4.2, -0.9, 0]); aD = tuile("Risquer de ne plus\nenseigner", CREME, 3.6, 1.1, 23).move_to([4.2, -0.9, 0])
        al = bandeau("Une alternative difficile", 24).move_to([0, 1.6, 0])
        self.at(S(34, 1), FadeIn(ins4, shift=0.2 * UP), rt=0.35)
        self.at(W(34, 1, "alternative") - 0.5, FadeIn(al, shift=0.2 * DOWN), FadeIn(aG, shift=0.3 * RIGHT), FadeIn(aD, shift=0.3 * LEFT), GrowArrow(fl(ins4.get_left() + [-0.2, 0.2, 0], aG.get_right() + [0.15, 0, 0], CREME)), GrowArrow(fl(ins4.get_right() + [0.2, 0.2, 0], aD.get_left() + [-0.15, 0, 0], CREME)), rt=0.45); self.son("plop")
        self.vider(S(34, 2) - 0.35, garder=(tt,), rt=0.3)
        vA = vignette(-3.45, False, "En classe", "foulard interdit", l=6.3, h=3.9, y=-0.45, taille=26); vB = vignette(3.45, True, "Hors de l'enseignement", "aucune limite", l=6.3, h=3.9, y=-0.45, taille=26)
        iA = institutrice(1.6, "triste", avec=False).move_to([-4.5, -1.2, 0]); tA = tableau_noir(0.85).move_to([-2.4, -1.0, 0])
        iB = institutrice(1.6, "content").move_to([2.6, -1.2, 0]); mB = maison(0, 0, 1.5, 1.0).move_to([4.6, -1.2, 0])
        self.at(S(34, 2), FadeIn(vA, shift=0.2 * UP), FadeIn(iA), FadeIn(tA), rt=0.4)
        self.at(W(34, 2, "pendant") - 0.2, FadeIn(vB, shift=0.2 * UP), FadeIn(iB), FadeIn(mB), rt=0.4); self.son("plop")
        pr = ligne_coche(True, "3 · Proportionnée", None, 32).move_to([1.6, 2.6, 0])
        self.at(W(34, 3, "proportionnée") - 0.5, FadeIn(pr, scale=1.2), rt=0.4); self.son("ding", 0.6)
        # 35 — 12 novembre 1997 : recours rejeté, interdiction confirmée
        self.vider(S(35, 1) - 0.4, rt=0.35)
        cal = date_fr("12 novembre", "1997").scale(0.9).move_to([-5.9, 2.3, 0])
        tf = tribunal(2.4).move_to([-3.6, -0.6, 0]); ltf = sous(tf, "Tribunal fédéral", 22)
        self.at(S(35, 1), FadeIn(cal, shift=0.3 * DOWN), FadeIn(tf), FadeIn(ltf), rt=0.4); self.son("ding", 0.5)
        ar = arret_tf("Recours rejeté", False).scale(1.35).move_to([2.6, 0.7, 0])
        self.at(W(35, 1, "rejeté") - 0.5, FadeIn(ar, scale=1.3), rt=0.35); self.son("thud", 0.7)
        cf = tuile("L'interdiction est confirmée", CREME, 5.6, 0.8, 26).move_to([2.6, -1.3, 0])
        self.at(W(35, 2, "confirme") - 0.4, FadeIn(cf, shift=0.2 * UP), rt=0.4); self.son("plop")
        self.fin()
