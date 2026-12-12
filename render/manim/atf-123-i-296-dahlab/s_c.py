from base import *


def tetiere(s):
    """Rappel de la question en cours, en haut à gauche, pendant toute une sous-partie."""
    return puce(s, 26).move_to([-7.0, 2.85, 0], aligned_edge=LEFT)


class C1(Sec25):
    L0, L1 = 15, 20

    def construct(self):
        self.debut(1); self.chapitre(1, "Le droit", 2)
        # 15 — croire et manifester : deux vignettes
        ti = puce("La liberté religieuse", 32).move_to([0, 2.75, 0])
        self.at(S(15, 1), FadeIn(ti, shift=0.2 * DOWN), rt=0.4); self.son("ding", 0.5)
        self.sursaut(S(15, 1) + 2.0, ti)
        vA = vignette(-3.45, True, "Croire", None, l=6.3, h=4.0, y=-0.35, taille=28); vB = vignette(3.45, True, "Manifester ses croyances", "dans certaines limites", l=6.3, h=4.0, y=-0.35, taille=26)
        pa = candidat(1.8, 2, "content").move_to([-4.4, -1.0, 0]); bp = bulle_pensee("Ma conviction", 22).move_to([-2.4, 0.2, 0])
        self.at(W(15, 2, "croire") - 0.5, FadeIn(vA, shift=0.2 * UP), FadeIn(pa), rt=0.4)
        self.play(FadeIn(bp, scale=0.5), run_time=0.3); self.son("plop")
        ins = institutrice(1.8, "neutre").move_to([2.2, -1.0, 0]); an = Circle(0.43, color=AMBRE, stroke_width=6).move_to(ins[1].get_center() + 0.03 * UP)
        lv = bandeau("Une pratique visible", 21).move_to([4.6, -0.9, 0])
        self.at(W(15, 3, "manifester") - 0.5, FadeIn(vB, shift=0.2 * UP), FadeIn(ins), rt=0.4)
        self.play(Create(an), FadeIn(lv, shift=0.2 * LEFT), run_time=0.35); self.son("plop")
        # 16.1 — en 1997 : art. 49 de l'ancienne Constitution, art. 9 de la Convention
        self.vider(S(16, 1) - 0.4, rt=0.35)
        an97 = puce("En 1997", 26).move_to([-3.3, 2.75, 0])
        c74 = constit_1874(0.8).move_to([-4.9, 0.75, 0]); a49 = sous(c74, "Art. 49", 22)
        tr = traite("Convention", "européenne", "9", embleme="balance").scale(0.8).move_to([-1.5, 0.75, 0]); a9 = sous(tr, "Art. 9", 22); lcc = tuile("Liberté de conscience et de croyance", CREME, 6.6, 0.75, 24).move_to([-3.2, -2.05, 0])
        self.at(S(16, 1), FadeIn(an97, shift=0.2 * DOWN), rt=0.3)
        self.at(W(16, 1, "article") - 0.4, FadeIn(c74, shift=0.2 * UP), FadeIn(a49), rt=0.4); self.son("plop")
        self.at(W(16, 1, "article", 2) - 0.4, FadeIn(tr, shift=0.2 * UP), FadeIn(a9), rt=0.4); self.son("plop", 0.8)
        self.play(FadeIn(lcc, shift=0.1 * UP), run_time=0.3)
        # 16.2 — aujourd'hui : art. 15 de la Constitution fédérale
        auj = puce("Aujourd'hui", 26).move_to([4.4, 2.75, 0]); c99 = constit("15").scale(0.8).move_to([4.4, 0.75, 0]); a15 = sous(c99, "Art. 15", 22)
        f = fl([0.4, 0.75, 0], [2.7, 0.75, 0], AMBRE)
        self.at(S(16, 2) - 0.05, FadeIn(auj, shift=0.2 * DOWN), GrowArrow(f), rt=0.35)
        self.at(W(16, 2, "article") - 0.4, FadeIn(c99, shift=0.2 * UP), FadeIn(a15), rt=0.4); self.son("ding", 0.5)
        # 17 — pas la même protection : croire est intouchable, manifester peut être restreint
        self.vider(S(17, 1) - 0.4, rt=0.35)
        vA = vignette(-3.45, True, "Croire", "L'État ne peut y contraindre", l=6.3, h=4.4, y=-0.1, taille=26)
        vB = vignette(3.45, None, "Manifester", "restrictions possibles", l=6.3, h=4.4, y=-0.1, taille=26)
        pm = puce("Pas la même protection", 30).move_to([0, 2.8, 0])
        self.at(S(17, 1), FadeIn(pm, shift=0.2 * DOWN), rt=0.4); self.son("ding", 0.5)
        vA.shift(0.35 * DOWN); vB.shift(0.35 * DOWN)
        pa = candidat(1.8, 2, "content").move_to([-4.6, -1.3, 0]); bp = bulle_pensee("Ma conviction", 22).move_to([-2.7, -0.5, 0]); cd = cadenas(0.9).move_to([-1.45, -1.8, 0])
        self.at(W(17, 2, "État") - 0.4, FadeIn(vA, shift=0.2 * UP), FadeIn(pa), FadeIn(bp), rt=0.4)
        self.at(W(17, 2, "contraindre") - 0.3, FadeIn(cd, scale=1.6), rt=0.3); self.son("thud", 0.5)
        ins = institutrice(1.8, "neutre").move_to([2.3, -1.3, 0]); bar = barriere(1.3).move_to([4.7, -1.6, 0])
        self.at(W(17, 3, "manifestations") - 0.4, FadeIn(vB, shift=0.2 * UP), FadeIn(ins), rt=0.4)
        self.at(W(17, 3, "conditions") + 0.45, FadeIn(bar, shift=0.2 * LEFT), rt=0.35); self.son("plop")
        # 18 — le conflit : deux intérêts sur la balance
        self.vider(S(18, 1) - 0.4, rt=0.35)
        gA = tuile("Sa liberté\nreligieuse", MENTHE, 2.3, 1.2, 26); gB = tuile("Neutralité\nde l'école", AMBRE, 2.3, 1.2, 26)
        bal = balance(1.55, gA, gB).move_to([0, 0.7, 0]); lb = bandeau("et liberté de conscience des élèves", 20).move_to([2.4, -2.25, 0])
        self.at(S(18, 1), FadeIn(bal[0]), FadeIn(bal.fleau), FadeIn(bal.pg[:2]), FadeIn(bal.pd[:2]), rt=0.4)
        ins2 = institutrice(1.7, "decide").move_to([-6.3, -1.2, 0]); l2 = sous(ins2, "L'institutrice", 19)
        self.at(W(18, 2, "institutrice") - 0.4, FadeIn(ins2, shift=0.3 * RIGHT), FadeIn(l2), rt=0.4)
        self.at(W(18, 2, "droit") - 0.3, FadeIn(gA, target_position=main_de(ins2), scale=0.3), FadeIn(bras_tendu(ins2, 1)), rt=0.5)   # elle pose son droit sur le plateau; self.son("plop")
        aut = agent(1.7, "decide").move_to([6.5, -0.2, 0]); l3 = sous(aut, "Les autorités", 19)
        self.at(W(18, 3, "autorités") - 0.4, FadeIn(aut, shift=0.3 * LEFT), FadeIn(l3), rt=0.4)
        self.at(W(18, 3, "neutralité") - 0.3, FadeIn(gB, target_position=main_de(aut, -1), scale=0.3), FadeIn(bras_tendu(aut, -1)), rt=0.5); self.son("plop")
        self.at(W(18, 3, "liberté") - 0.3, FadeIn(lb, shift=0.1 * UP), rt=0.3)
        # 19 — les 3 questions
        self.vider(S(19, 1) - 0.4, rt=0.35)
        js = juges(3, 1.6, "neutre").move_to([-4.6, -0.6, 0]); ljs = sous(js, "Tribunal fédéral", 22)
        tq = puce("L'interdiction…", 28).move_to([2.0, 2.3, 0])
        self.at(S(19, 1), FadeIn(js, shift=0.2 * UP), FadeIn(ljs), FadeIn(tq, shift=0.2 * DOWN), rt=0.45)
        qs = VGroup(*[ligne_coche(None, a, None, 30) for a in ("1 · Une base légale suffisante ?", "2 · Un intérêt public ?", "3 · Proportionnée ?")]).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([2.3, -0.3, 0])
        for k, (p_, m_) in enumerate(((2, "base"), (3, "intérêt"), (4, "proportionnée"))):
            self.at(W(19, p_, m_) - 0.6, FadeIn(qs[k], shift=0.3 * RIGHT), js[k].animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.4)   # chaque juge pose sa question; self.son("plop", 1.0 - 0.1 * k)
        self.fin()


class C2(Sec25):
    L0, L1 = 20, 25

    def construct(self):
        self.debut(1)
        # 20 — première question : aucune loi genevoise ne nomme le foulard
        tt = tetiere("1 · La base légale")
        self.at(S(20, 1) - 0.05, FadeIn(tt, shift=0.2 * RIGHT), rt=0.35); self.son("ding", 0.5)
        lg = texte_cantonal("Loi sur", "l'instruction publique", None, "Canton de Genève").scale(0.95).move_to([-3.6, -0.1, 0]); dg = drapeau_ge(1.4).next_to(lg, LEFT, buff=0.35, aligned_edge=DOWN)
        self.at(W(20, 2, "loi") - 0.5, FadeIn(lg, shift=0.2 * UP), FadeIn(dg), rt=0.4)
        lp = loupe(1.3).move_to(lg.get_center() + [0.3, -0.7, 0])
        self.at(W(20, 2, "interdit") - 0.4, FadeIn(lp, scale=0.6), rt=0.3)
        nf = ligne_coche(False, "Le mot « foulard »", "n'y figure pas", 28).move_to([2.9, 0.6, 0])
        self.at(W(20, 2, "foulard") - 0.4, FadeIn(nf, shift=0.2 * LEFT), lp.animate(rate_func=there_and_back).shift(0.4 * UP + 0.2 * LEFT), rt=0.5)   # la loupe parcourt la loi; self.son("thud", 0.5)
        ag = agent(1.8, "perplexe").move_to([2.0, -1.5, 0]); bq = bulle(["Sur quelle base ?"], 22).next_to(ag, RIGHT, buff=0.45)
        self.at(W(20, 3, "administration") - 0.4, FadeIn(ag, shift=0.2 * UP), rt=0.35)
        self.play(FadeIn(bq, scale=0.5), run_time=0.3); self.son("plop")
        # 21 — art. 6 de la loi genevoise sur l'instruction publique
        self.vider(S(21, 1) - 0.4, garder=(tt,), rt=0.35)
        js = juges(3, 1.35, "neutre").move_to([-5.3, -1.2, 0])
        self.at(S(21, 1), FadeIn(js, shift=0.2 * UP), rt=0.4)
        pl = tuile("Plusieurs dispositions", AMBRE, 4.6, 0.75, 25).move_to([1.6, 0.6, 0])
        self.at(W(21, 1, "plusieurs") - 0.3, FadeIn(pl, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(S(21, 2) - 0.3, FadeOut(pl), rt=0.25)
        p6 = page("Art. 6 · loi genevoise sur l'instruction publique", ["« L'enseignement public garantit le respect", "des convictions politiques et confessionnelles", "des élèves et des parents »"], l=8.6, taille=23).move_to([1.6, 0.6, 0])
        self.at(W(21, 2, "article") - 0.4, FadeIn(p6, shift=0.2 * UP), FadeIn(baguette(js[2], p6.get_left() + [-0.12, -0.2, 0])), rt=0.45)   # un juge montre l'article; self.son("plop")
        ca = cadre_autour(p6.corps[1], 0.08)
        self.at(W(21, 2, "confessionnelles") - 0.4, Create(ca), rt=0.4)
        # 22.1 — art. 120 al. 2 : les fonctionnaires doivent être laïques
        self.vider(S(22, 1) - 0.4, garder=(tt, js), rt=0.35)
        p120 = page("Art. 120, al. 2 · même loi", ["« Les fonctionnaires doivent être laïques »"], l=7.6, taille=24).move_to([1.6, 1.3, 0])
        self.at(W(22, 1, "article") - 0.3, FadeIn(p120, shift=0.2 * UP), FadeIn(baguette(js[2], p120.get_left() + [-0.12, -0.15, 0])), rt=0.4); self.son("plop")
        # 22.2 — art. 27 al. 3 de l'ancienne Constitution fédérale
        c74 = constit_1874(0.62).move_to([-1.6, -1.35, 0])
        p27 = page("Art. 27, al. 3 · Constitution de 1874", ["L'école publique doit pouvoir être fréquentée", "par les adhérents de toutes les confessions"], l=7.4, taille=21).scale(0.9).move_to([3.6, -1.35, 0])
        self.at(W(22, 2, "prolongent") - 0.4, FadeIn(c74, shift=0.2 * UP), rt=0.35)
        self.at(W(22, 2, "école") - 0.5, FadeIn(p27, shift=0.2 * LEFT), rt=0.4); self.son("plop", 0.8)
        # 23 — le statut de fonctionnaire, la séparation nette de l'Église et de l'État à Genève
        self.vider(S(23, 1) - 0.4, garder=(tt,), rt=0.35)
        ins = institutrice(1.9, "neutre").move_to([-4.6, -0.7, 0]); bf = tuile("Fonctionnaire", CREME, 3.0, 0.7, 24).next_to(ins, DOWN, buff=0.2)
        self.at(W(23, 1, "statut") - 0.4, FadeIn(ins, shift=0.2 * UP), rt=0.35)
        self.at(W(23, 1, "fonctionnaire") - 0.3, FadeIn(bf, shift=0.1 * UP), rt=0.3); self.son("plop")
        te = tuile("Église", CREME, 2.4, 0.9, 28).move_to([1.0, -0.2, 0]); ts = tuile("État", CREME, 2.4, 0.9, 28).move_to([5.0, -0.2, 0])
        sep = DashedLine([3.0, 0.7, 0], [3.0, -1.3, 0], color=AMBRE, stroke_width=7, dash_length=0.18)
        ls = bandeau("Une séparation nette", 23).move_to([3.0, -1.85, 0]); dgg = drapeau_nomme(drapeau_ge(1.4), "Genève", 20).move_to([3.4, 2.0, 0])
        self.at(W(23, 1, "cadre") - 0.4, FadeIn(dgg, shift=0.2 * DOWN), rt=0.3)
        self.at(W(23, 1, "séparation") - 0.4, FadeIn(te, shift=0.3 * RIGHT), FadeIn(ts, shift=0.3 * LEFT), Create(sep), rt=0.45); self.son("thud", 0.5)
        self.play(te.animate.shift(0.35 * LEFT), ts.animate.shift(0.35 * RIGHT), FadeIn(ls, shift=0.1 * UP), run_time=0.4)
        # 24 — base légale suffisante ; mais il reste à justifier la restriction
        self.vider(S(24, 1) - 0.4, garder=(tt,), rt=0.35)
        js2 = juges(3, 1.6, "decide").move_to([-4.6, -0.6, 0])
        self.at(S(24, 1), FadeIn(js2, shift=0.2 * UP), rt=0.4)
        self.sursaut(S(24, 1) + 2.4, js2)
        ok = ligne_coche(True, "1 · Base légale suffisante", "même si aucun texte ne nomme le foulard", 30).move_to([2.2, 1.4, 0])
        self.at(W(24, 2, "suffisante") - 0.5, FadeIn(ok, scale=1.15), *[b.animate(rate_func=there_and_back).shift(0.15 * UP) for b in js2], rt=0.4); self.son("ding", 0.6)
        r2 = ligne_coche(None, "2 · Un intérêt public ?", None, 28); r3 = ligne_coche(None, "3 · Proportionnée ?", None, 28)
        VGroup(r2, r3).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([1.4, -1.0, 0], aligned_edge=LEFT).align_to(ok, LEFT)
        self.at(W(24, 3, "suffit") - 0.6, FadeIn(r2, shift=0.3 * RIGHT), rt=0.35); self.son("plop")
        self.at(W(24, 3, "justifier") - 0.5, FadeIn(r3, shift=0.3 * RIGHT), rt=0.35); self.son("plop", 0.8)
        self.fin()
