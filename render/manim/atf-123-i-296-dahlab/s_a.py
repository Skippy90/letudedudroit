from base import *


class A(Sec25):
    L0, L1 = 1, 5

    def construct(self):
        self.debut()
        # 1.1 — Genève, années 1990
        cal = date_fr("Années", "1990").scale(0.85).move_to([-6.0, 2.35, 0])
        dg = drapeaux_ge_ch(1.5).move_to([-2.6, 2.0, 0])
        self.at(S(1, 1) - 0.05, FadeIn(dg, shift=0.3 * UP), FadeIn(cal, shift=0.3 * DOWN), rt=0.45); self.son("ding", 0.5)
        # 1.2 — une institutrice, de jeunes enfants, une école primaire publique
        ins = institutrice(2.1, "content").move_to([-3.1, -1.0, 0]); lins = sous(ins, "L'institutrice", 22)
        tb = tableau_noir(1.1).move_to([-5.75, -0.1, 0])
        enf = enfants(5, 1.05).move_to([0.6, -1.55, 0]); lenf = sous(enf, "De jeunes enfants", 22)
        bi = bras_tendu(ins, -1); mains = VGroup(main_levee(enf[1], 1.05), main_levee(enf[3], 1.05, -1))   # elle montre le tableau, des mains se lèvent
        ec = ecole(1.15, "ÉCOLE PRIMAIRE").move_to([3.9, 1.75, 0]); lec = sous(ec, "École publique", 22)
        self.at(W(1, 2, "institutrice") - 0.35, FadeIn(ins, shift=0.3 * UP), FadeIn(lins), FadeIn(tb, shift=0.2 * RIGHT), rt=0.45); self.son("plop")
        self.at(W(1, 2, "jeunes") - 0.3, LaggedStart(*[FadeIn(b, shift=0.25 * UP) for b in enf], lag_ratio=0.12), FadeIn(lenf), rt=0.6); self.son("hop", 0.5)
        self.at(W(1, 2, "école") - 0.3, FadeIn(ec, shift=0.2 * DOWN), FadeIn(lec), FadeIn(bi), FadeIn(mains, shift=0.1 * UP), rt=0.4)
        # 1.3 — elle porte le foulard islamique
        an = Circle(0.5, color=AMBRE, stroke_width=7).move_to(ins[1].get_center() + 0.03 * UP)
        lf = bandeau("Le foulard islamique", 24).next_to(an, RIGHT, buff=0.3)
        self.at(W(1, 3, "foulard") - 0.35, Create(an), FadeIn(lf, shift=0.2 * LEFT), rt=0.45); self.son("plop")
        # 2.1 — aucun prosélytisme reproché
        self.at(S(2, 1) - 0.35, FadeOut(cal), FadeOut(dg), FadeOut(ec), FadeOut(lec), FadeOut(an), FadeOut(lf), FadeOut(bi), FadeOut(mains), rt=0.3)
        c1 = ligne_coche(True, "Aucun prosélytisme reproché", None, 30).move_to([-6.6, 2.75, 0], aligned_edge=LEFT)
        self.at(W(2, 1, "prosélytisme") - 0.3, FadeIn(c1, shift=0.2 * RIGHT), rt=0.4); self.son("ding", 0.5)
        # 2.2 — aucun parent ne s'est plaint
        pr = parents(1.7, "content").move_to([5.3, -1.2, 0]); lpr = sous(pr, "Les parents", 22)
        c2 = ligne_coche(True, "Aucune plainte des parents", None, 30).next_to(c1, DOWN, buff=0.28, aligned_edge=LEFT)
        self.at(W(2, 2, "parent") - 0.35, FadeIn(pr, shift=0.3 * LEFT), FadeIn(lpr), rt=0.4)
        self.at(W(2, 2, "plaint") - 0.3, FadeIn(c2, shift=0.2 * RIGHT), *[b.animate(rate_func=there_and_back).shift(0.15 * UP) for b in pr], rt=0.4); self.son("ding", 0.5)
        # 2.3 — pourtant : l'ordre de retirer le foulard pendant les cours
        ag = agent(1.8, "decide").move_to([5.6, 2.2, 0]); lag = sous(ag, "Les autorités scolaires", 21, 0.12)
        self.at(W(2, 3, "autorités") - 0.4, FadeIn(ag, shift=0.3 * LEFT), FadeIn(lag), rt=0.4); self.son("thud", 0.4)
        lt = lettre(1.0, "ORDRE", ROUGE).move_to(main_de(ag, -1) + 0.3 * LEFT)
        self.at(W(2, 3, "ordonnent") - 0.3, FadeIn(lt, scale=0.4), FadeIn(bras_tendu(ag, -1)), rt=0.25)
        self.play(donner(lt, ins.get_right() + [0.95, 1.0, 0], 0.5, 0.6)); self.son("hop", 0.5)
        lo = bandeau("Retirer le foulard pendant les cours", 23).next_to(lt, RIGHT, buff=0.25)
        humeur(ins, "triste"); humeur(enf, "surpris")
        self.at(W(2, 3, "retirer") - 0.3, FadeIn(lo, shift=0.2 * LEFT), rt=0.35)
        # 3.1 — jusqu'au Tribunal fédéral, puis à Strasbourg
        self.vider(S(3, 1) - 0.4, rt=0.35)
        g1 = VGroup(ic_gouvernement(0.6), drapeau_ge(1.2)).arrange(RIGHT, buff=0.2, aligned_edge=DOWN).move_to([-4.9, -0.9, 0]); l1 = sous(g1, "Genève", 24)
        g2 = ic_tf(1.6).move_to([0.2, 0.3, 0]); l2 = sous(g2, "Tribunal fédéral", 24)
        g3 = cour(3.2).move_to([4.9, 1.7, 0]); l3 = VGroup(bandeau("Cour européenne des droits de l'homme", 20), T("Strasbourg", 18, CREME, False)).arrange(DOWN, buff=0.1).next_to(g3, DOWN, buff=0.15)
        self.at(S(3, 1) - 0.05, FadeIn(g1, shift=0.2 * UP), FadeIn(l1), rt=0.4)
        f1 = fl(g1.get_right() + [0.25, 0.3, 0], g2.get_left() + [-0.3, -0.15, 0], AMBRE)
        self.at(W(3, 1, "Tribunal") - 0.5, GrowArrow(f1), rt=0.3)
        self.play(FadeIn(g2, shift=0.2 * UP), FadeIn(l2), run_time=0.35); self.son("plop")
        f2 = fl(g2.get_right() + [0.3, 0.35, 0], g3.get_left() + [-0.3, -0.25, 0], AMBRE)
        self.at(W(3, 1, "Cour") - 0.5, GrowArrow(f2), rt=0.3)
        self.play(FadeIn(g3, shift=0.2 * UP), FadeIn(l3), run_time=0.35); self.son("plop")
        # 3.2 — la question fondamentale
        self.vider(S(3, 2) - 0.45, rt=0.35)
        ins2 = institutrice(2.3, "neutre").move_to([-3.6, -0.45, 0])
        et = VGroup(tribunal(2.4).scale(0.8), drapeau_ch(1.3)).arrange(RIGHT, buff=0.15, aligned_edge=DOWN).move_to([3.6, -0.45, 0]); let = sous(et, "L'État", 24)
        self.at(S(3, 2), FadeIn(ins2, shift=0.2 * UP), rt=0.4)
        lien = fl(ins2.get_right() + [0.35, 0, 0], et.get_left() + [-0.35, 0, 0], CREME, 5); ll = bandeau("travaille pour", 24).next_to(lien, UP, buff=0.12)
        self.at(W(3, 2, "travaille") - 0.4, GrowArrow(lien), FadeIn(ll), FadeIn(et, shift=0.2 * LEFT), FadeIn(let), rt=0.45); self.son("plop")
        q = question(["Au service de l'État,", "jusqu'où manifester ses convictions ?"], 36).move_to([0, 2.45, 0])
        self.at(W(3, 2, "jusqu") - 0.3, FadeIn(q, scale=0.85), rt=0.45); self.son("ding", 0.6)
        humeur(ins2, "perplexe")
        # 4.1 — neutralité de l'État, neutralité de l'apparence ?
        t1 = tuile("État neutre", CREME, 3.0, 0.75, 26).next_to(let, DOWN, buff=0.18)
        t2 = tuile("Apparence neutre ?", AMBRE, 3.9, 0.75, 26).move_to([ins2.get_x(), t1.get_y(), 0])
        self.at(W(4, 1, "neutralité") - 0.3, FadeOut(ll), FadeOut(lien), FadeIn(t1, shift=0.15 * UP), rt=0.4)
        f3 = fl(t1.get_left() + [-0.2, 0, 0], t2.get_right() + [0.2, 0, 0], AMBRE)
        self.at(W(4, 1, "apparence") - 0.4, GrowArrow(f3), FadeIn(t2, shift=0.15 * UP), rt=0.45); self.son("plop")
        # 4.2 — 12 novembre 1997, l'affaire Dahlab, ATF 123 I 296
        self.vider(S(4, 2) - 0.45, rt=0.35)
        cal2 = date_fr("12 novembre", "1997").move_to([-4.9, 1.4, 0])
        tf = tribunal(3.0).move_to([0.8, 1.45, 0]); ltf = sous(tf, "Tribunal fédéral", 24)
        self.at(S(4, 2), FadeIn(tf, shift=0.2 * UP), FadeIn(ltf), rt=0.4)
        self.at(W(4, 2, "douze") - 0.3, FadeIn(cal2, shift=0.3 * DOWN), rt=0.4); self.son("ding", 0.5)
        na = puce("L'affaire Dahlab", 46).move_to([0.8, -1.35, 0]); ref = bandeau("ATF 123 I 296", 30).next_to(na, DOWN, buff=0.2)
        self.at(W(4, 2, "affaire") - 0.3, FadeIn(na, scale=0.8), rt=0.4); self.son("thud", 0.5)
        self.at(W(4, 2, "ATF") - 0.3, FadeIn(ref, shift=0.15 * UP), rt=0.35)
        self.fin()
