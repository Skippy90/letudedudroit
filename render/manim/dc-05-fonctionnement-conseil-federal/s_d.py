from commun5 import *


def rond(k, r=0.36, h=0.42):
    return VGroup(Circle(r, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), ic_dep(k, h))


class D(CF):
    L0, L1 = 18, 30

    def construct(self):
        self.debut(1); self.chap(2, "La répartition")
        # 18.1 — reste une question : qui reçoit quel département ?
        q = question(["Qui reçoit", "quel département ?"], 42).move_to([0, 0.3, 0])
        r18 = VGroup(*[VGroup(Circle(0.42, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=3), ic_dep(k, 0.46)) for k in range(7)]).arrange(RIGHT, buff=0.3).move_to([0, -1.7, 0])
        self.at(S(18, 1) - 0.02, LaggedStart(*[FadeIn(b, shift=0.15 * UP) for b in r18], lag_ratio=0.05), rt=0.4); self.son("plop")
        self.at(W(18, 1, "qui") - 0.4, FadeIn(q, scale=0.85), rt=0.35); self.son("ding")
        # 19.1 — ce n'est pas le Parlement qui décide
        self.at(S(19, 1) - 0.4, q.animate.scale(0.5).move_to([0, 2.75, 0]), FadeOut(r18), rt=0.3)
        v1 = carte_icone(hemicycle(0.5), "", 4.4, 3.0, 24, lignes=["Le Parlement"]).move_to([-4.3, 0.1, 0])
        self.at(S(19, 1) - 0.02, entre(v1), rt=0.3); self.son("plop")
        n1 = pastille_non(v1, 0.34); self.at(W(19, 1, "pas") + 0.3, FadeIn(n1, scale=0.5), rt=0.25); self.son("thud", 0.5)
        # 19.2 — le Parlement élit les membres du gouvernement
        co = conseil(0.9, "content").move_to([2.9, 0.9, 0]); fe = fl(v1.get_right() + [0.15, 0.5, 0], co.get_left() + [-0.2, 0, 0], AMBRE, 7)
        le = sous(co, "Il élit les membres", 20)
        self.at(W(19, 2, "élit") - 0.3, GrowArrow(fe), LaggedStart(*[entre(b) for b in co], lag_ratio=0.05), FadeIn(le), rt=0.5); self.son("hop")
        # 19.3 — il n'élit pas un chef des finances, ni une cheffe de la justice
        e1 = depc(4, 20).move_to([1.6, -1.45, 0]); e2 = depc(2, 20).move_to([4.5, -1.45, 0])
        b1 = Line(e1.get_left() + [-0.1, 0, 0], e1.get_right() + [0.1, 0, 0], color=ROUGE_2, stroke_width=7); b2 = Line(e2.get_left() + [-0.1, 0, 0], e2.get_right() + [0.1, 0, 0], color=ROUGE_2, stroke_width=7)
        self.at(W(19, 3, "finances") - 0.5, FadeIn(e1, shift=0.15 * UP), rt=0.25); self.at(W(19, 3, "finances") - 0.05, Create(b1), rt=0.2); self.son("tic")
        self.at(W(19, 3, "justice") - 0.5, FadeIn(e2, shift=0.15 * UP), rt=0.25); self.at(W(19, 3, "justice") - 0.05, Create(b2), rt=0.2); self.son("tic")
        # 20.1 — ce ne sont pas non plus les partis politiques
        self.vid(S(20, 1) - 0.4, q, rt=0.3)
        v2 = carte_icone(manif(3, 0.85, "neutre", 1), "", 4.4, 3.0, 24, lignes=["Les partis"]).move_to([-4.3, 0.1, 0])
        self.at(S(20, 1) - 0.02, entre(v2), rt=0.3); self.son("plop")
        n2 = pastille_non(v2, 0.34); self.at(W(20, 1, "partis") - 0.2, FadeIn(n2, scale=0.5), rt=0.25); self.son("thud", 0.5)
        # 20.2 — l'article 35 de la loi sur l'organisation du gouvernement est clair : le Conseil fédéral répartit lui-même les départements
        a35 = article("Art. 35 al. 3 LOGA", 26).move_to([2.9, 1.75, 0])
        self.at(W(20, 2, "article") - 0.4, FadeIn(a35, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        c2 = au_pied(conseil(1.05, "content"), 2.9, -1.3); rs = VGroup(*[rond(k, 0.3, 0.34).move_to([c2[k].get_x(), -1.85, 0]) for k in range(7)])
        self.at(W(20, 2, "conseil") - 0.4, LaggedStart(*[entre(b) for b in c2], lag_ratio=0.05), rt=0.45); self.son("plop")
        self.at(W(20, 2, "répartit") - 0.35, LaggedStart(*[FadeIn(r, shift=0.2 * UP) for r in rs], lag_ratio=0.07), rt=0.42); self.son("hop")
        lm = bandeau("Le Conseil fédéral lui-même", 24).move_to([2.9, -2.7, 0])
        self.at(W(20, 2, "même") - 0.3, FadeIn(lm, shift=0.15 * UP), rt=0.25)
        # 21.1 — quand ? ; 21.2 — après chaque renouvellement intégral, et après chaque élection d'un nouveau membre
        self.vider(S(21, 1) - 0.4, rt=0.3)
        qq = question(["Quand ?"], 40).move_to([0, 2.5, 0])
        self.at(S(21, 1) - 0.02, FadeIn(qq, scale=0.85), rt=0.3); self.son("ding")
        k1 = carte_icone(sieges(7, 0.36, 0.08), "", 5.4, 2.5, 23, lignes=["Après chaque", "renouvellement intégral"]).move_to([-3.3, 0.2, 0])
        k2 = carte_icone(VGroup(membre(6, 0.95, "content"), siege(0.55)).arrange(RIGHT, buff=0.3), "", 5.4, 2.5, 23, lignes=["Après l'élection", "d'un nouveau membre"]).move_to([3.3, 0.2, 0])
        self.at(W(21, 2, "renouvellement") - 0.5, entre(k1), rt=0.3); self.son("plop")
        self.at(W(21, 2, "élection") - 0.5, entre(k2), rt=0.3); self.son("plop")
        # 21.3 — c'est le Conseil fédéral, dans sa nouvelle composition, qui procède à la répartition
        nc = bandeau("Le Conseil fédéral, dans sa nouvelle composition", 24).move_to([0, -2.3, 0])
        self.at(W(21, 3, "nouvelle") - 0.5, FadeIn(nc, shift=0.15 * UP), rt=0.3); self.son("tic")
        # 22.1 — comment ? ; 22.2 — les membres s'expriment par ordre d'ancienneté
        self.vider(S(22, 1) - 0.4, rt=0.3)
        qc = question(["Comment ?"], 40).move_to([0, 2.5, 0])
        self.at(S(22, 1) - 0.02, FadeIn(qc, scale=0.85), rt=0.3); self.son("ding")
        xs = [-5.4 + 1.8 * k for k in range(7)]
        fi = VGroup(*[au_pied(membre(k, 1.25, "content"), xs[k], -1.6) for k in range(7)])
        nu = VGroup(*[VGroup(Circle(0.26, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), T(str(k + 1), 22, ENCRE)).move_to([xs[k], -2.2, 0]) for k in range(7)])
        self.at(S(22, 2) - 0.02, LaggedStart(*[entre(b) for b in fi], lag_ratio=0.05), rt=0.45); self.son("plop")
        fo = fl([-5.4, -2.68, 0], [5.4, -2.68, 0], CREME, 5); lo = puce("Par ordre d'ancienneté", 26).move_to([0, 1.5, 0])
        self.at(W(22, 2, "ordre") - 0.4, LaggedStart(*[FadeIn(n, scale=0.5) for n in nu], lag_ratio=0.08), GrowArrow(fo), FadeIn(lo), rt=0.7); self.son("hop")
        # 22.3 — celui qui siège depuis le plus longtemps dit en premier ce qu'il souhaite : garder son département, ou en changer
        self.at(S(22, 3) - 0.3, FadeOut(qc), lo.animate.move_to([3.6, 2.6, 0]), rt=0.25)
        b1 = bulle_mot("Je garde le mien", CREME, 20).move_to([-4.3, 0.75, 0])
        self.at(W(22, 3, "premier") - 0.5, fi[0].animate(rate_func=there_and_back).shift(0.18 * UP), nu[0].animate(rate_func=there_and_back).scale(1.3), rt=0.4); self.son("tic")
        self.at(W(22, 3, "garder") - 0.4, FadeIn(b1, scale=0.7), rt=0.25); self.son("plop")
        b2 = bulle_mot("Je change", CREME, 20).move_to([-2.4, 1.5, 0])
        self.at(W(22, 3, "changer") - 0.5, FadeIn(b2, scale=0.7), fi[1].animate(rate_func=there_and_back).shift(0.18 * UP), rt=0.3); self.son("plop")
        # 22.4 — le nouvel élu s'exprime en dernier
        dn = puce("Le nouvel élu : en dernier", 24).move_to([3.6, 1.2, 0])
        self.at(S(22, 4) - 0.02, FadeOut(VGroup(b1, b2, lo)), FadeIn(dn, shift=0.15 * DOWN), fi[6].animate(rate_func=there_and_back).shift(0.18 * UP), nu[6].animate(rate_func=there_and_back).scale(1.3), rt=0.4); self.son("ding")
        # 23.1 — l'ancienneté ne dépend pas de l'âge ; 23.2 — elle dépend de la date de la première élection au Conseil fédéral
        ag = VGroup(T("L'âge", 26, CREME)); ag.move_to([-3.6, 2.2, 0]); ba = Line(ag.get_left() + [-0.1, 0, 0], ag.get_right() + [0.1, 0, 0], color=CREME, stroke_width=6)
        self.at(S(23, 1) - 0.3, FadeOut(dn), rt=0.25)
        self.at(W(23, 1, "âge") - 0.4, FadeIn(ag, shift=0.15 * DOWN), rt=0.25); self.at(W(23, 1, "âge") + 0.1, Create(ba), rt=0.2); self.son("thud", 0.5)
        pe = puce("La date de la première élection", 26).move_to([2.2, 2.2, 0])
        self.at(W(23, 2, "date") - 0.4, FadeIn(pe, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        a1 = article("Art. 1 Org CF", 22).move_to([2.2, 1.3, 0]); self.at(W(23, 2, "première") + 0.2, FadeIn(a1), rt=0.25)
        # 24.1 — attention : l'ancienneté donne un ordre de parole, pas un droit
        self.at(S(24, 1) - 0.35, FadeOut(VGroup(ag, ba, pe, a1)), rt=0.25)
        at_ = puce("Attention", 30).move_to([0, 2.6, 0]); op = VGroup(coche(True, 0.28), T("Un ordre de parole", 26, CREME)).arrange(RIGHT, buff=0.2).move_to([-3.3, 1.45, 0])
        pd = VGroup(coche(False, 0.28), T("Pas un droit", 26, CREME)).arrange(RIGHT, buff=0.2).move_to([3.3, 1.45, 0])
        self.at(S(24, 1) - 0.02, FadeIn(at_, scale=0.8), rt=0.25); self.son("thud", 0.5)
        self.at(W(24, 1, "ordre") - 0.4, FadeIn(op, shift=0.15 * UP), rt=0.25); self.son("tic")
        self.at(W(24, 1, "droit") - 0.5, FadeIn(pd, shift=0.15 * UP), rt=0.25); self.son("tic")
        # 24.2 — la répartition reste une décision du collège ; 24.3 — faute d'accord, le collège peut voter
        dc = bandeau("Une décision du collège", 26).move_to([0, 0.55, 0])
        self.at(W(24, 2, "décision") - 0.4, FadeIn(dc, scale=0.85), *[b.animate(rate_func=there_and_back).shift(0.1 * UP) for b in fi], rt=0.4); self.son("plop")
        ur = urne(0.9).move_to([5.9, 0.55, 0]); pv = T("Il peut voter", 22, CREME).next_to(ur, LEFT, buff=0.25)
        self.at(W(24, 3, "voter") - 0.5, dc.animate.shift(2.6 * LEFT), FadeIn(ur, scale=0.7), FadeIn(pv), rt=0.3); self.son("hop")
        # 25.1 — autre règle, plus surprenante ; 25.2 — chaque membre est tenu d'accepter le département attribué ; 25.3 — il ne peut pas le refuser
        self.vider(S(25, 1) - 0.4, rt=0.3)
        ar = puce("Autre règle", 30).move_to([0, 2.6, 0])
        self.at(S(25, 1) - 0.02, FadeIn(ar, scale=0.85), rt=0.3); self.son("plop")
        m = au_pied(membre(4, 2.1, "neutre"), -2.6, -2.5); dd = dep(3, 6.2, 1.5, 26).move_to([3.0, 1.0, 0])
        self.at(S(25, 2) - 0.02, entre(m), rt=0.3)
        self.at(W(25, 2, "accepter") - 0.5, FadeIn(dd, shift=0.3 * DOWN), rt=0.3); self.son("hop")
        self.at(W(25, 2, "attribué") - 0.5, dd.animate.move_to([1.2, -0.4, 0]).scale(0.85), rt=0.5); humeur(m, "perplexe")
        a2 = article("Art. 35 al. 3 LOGA", 24).move_to([4.6, -2.5, 0]); self.play(FadeIn(a2), run_time=0.2)
        rf = bulle_mot("Je refuse", CREME, 22).move_to([-4.6, 1.0, 0]); br = Line(rf.get_left() + [-0.1, 0.05, 0], rf.get_right() + [0.1, 0.05, 0], color=ROUGE_2, stroke_width=8)
        self.at(S(25, 3) - 0.02, FadeIn(rf, scale=0.7), rt=0.25); self.son("tic")
        self.at(W(25, 3, "refuser") - 0.3, Create(br), rt=0.25); self.son("thud", 0.6)
        # 26.1 — et rien n'est figé ; 26.2 — le Conseil fédéral peut modifier la répartition des départements en tout temps
        self.vider(S(26, 1) - 0.4, rt=0.3)
        rn = puce("Rien n'est figé", 30).move_to([0, 2.6, 0])
        self.at(S(26, 1) - 0.02, FadeIn(rn, scale=0.85), rt=0.3); self.son("plop")
        ma = au_pied(membre(1, 1.7, "content"), -3.0, -2.5); mb = au_pied(membre(5, 1.7, "content"), 3.0, -2.5)
        da_ = dep(1, 3.4, 1.1, 20).move_to([-3.0, 1.0, 0]); db = dep(4, 3.4, 1.1, 20).move_to([3.0, 1.0, 0])
        self.at(S(26, 2) - 0.02, entre(ma), entre(mb), FadeIn(da_), FadeIn(db), rt=0.35)
        self.at(W(26, 2, "modifier") - 0.3, da_.animate(path_arc=-1.2).move_to([3.0, 1.0, 0]), db.animate(path_arc=-1.2).move_to([-3.0, 1.0, 0]), rt=0.8); self.son("hop")
        tt = bandeau("En tout temps", 24).move_to([0, -0.2, 0]); a4 = article("Art. 35 al. 4 LOGA", 22).move_to([0, -1.1, 0])
        self.at(W(26, 2, "tout") - 0.3, FadeIn(tt, scale=0.85), FadeIn(a4), rt=0.3); self.son("ding")
        # 27.1 — revenons à l'exemple du début ; 27.2 — le 9 décembre 2026, l'Assemblée fédérale élit Marco Chiesa
        self.vider(S(27, 1) - 0.4, rt=0.3)
        ex = puce("L'exemple du début", 30).move_to([0, 2.6, 0])
        self.at(S(27, 1) - 0.02, FadeIn(ex, scale=0.85), rt=0.3); self.son("plop")
        hm = hemicycle(0.7); hm.move_to([-4.6, 0.6, 0]); d9 = bandeau("9 décembre 2026", 22).next_to(hm, DOWN, buff=0.2)
        mc = au_pied(membre(6, 1.6, "content"), -1.2, -0.6); lmc = nomme(mc, "Marco Chiesa", 20)
        self.at(W(27, 2, "décembre") - 0.5, FadeIn(hm, scale=0.9), FadeIn(d9), rt=0.3); self.son("tic")
        self.at(W(27, 2, "fédérale") + 0.45, entre(mc), FadeIn(lmc), rt=0.3); self.son("ding")
        # 27.3 — dès le lendemain, le gouvernement, dans sa nouvelle composition, répartit les départements
        d10 = puce("Le lendemain", 22).move_to([3.4, 1.55, 0]); r7 = VGroup(*[rond(k, 0.33, 0.38) for k in range(7)]).arrange(RIGHT, buff=0.14).move_to([3.4, 0.5, 0])
        self.at(S(27, 3) - 0.02, FadeIn(d10, shift=0.15 * DOWN), rt=0.25); self.son("tic")
        self.at(W(27, 3, "répartit") - 0.4, LaggedStart(*[FadeIn(r, scale=0.6) for r in r7], lag_ratio=0.07), rt=0.6); self.son("hop")
        # 28.1 — résultat : les six membres déjà en place gardent leur département
        self.vid(S(28, 1) - 0.4, ex, rt=0.3)
        xs2 = [-5.4 + 1.8 * k for k in range(7)]; ordre = [0, 1, 2, 3, 4, 6, 5]   # le nouvel élu reçoit l'économie (carte 5)
        m7 = VGroup(*[au_pied(membre(k, 1.2, "content"), xs2[k], -1.9) for k in range(7)])
        r7b = VGroup(*[rond(ordre[k], 0.36, 0.42).move_to([xs2[k], 0.25, 0]) for k in range(7)])
        self.at(S(28, 1) - 0.02, LaggedStart(*[entre(b) for b in m7[:6]], lag_ratio=0.05), rt=0.4); self.son("plop")
        self.at(W(28, 1, "place") + 0.1, LaggedStart(*[FadeIn(r, shift=0.2 * DOWN) for r in r7b[:6]], lag_ratio=0.06), rt=0.5); self.son("hop")
        g6 = bandeau("Six départements inchangés", 22).move_to([-0.9, 1.3, 0]); self.play(FadeIn(g6), run_time=0.2)
        # 28.2 — le nouvel élu reprend celui qui se libère
        l6 = nomme(m7[6], "Marco Chiesa", 17); d5 = depc(5, 18).move_to([xs2[6], 1.05, 0])
        self.at(S(28, 2) - 0.02, entre(m7[6]), FadeIn(l6), rt=0.3); self.son("plop")
        self.at(W(28, 2, "reprend") - 0.2, FadeIn(r7b[6], shift=0.2 * DOWN), FadeIn(d5, shift=0.15 * DOWN), rt=0.3); self.son("ding")
        # 28.3 — cette répartition vaut dès le premier janvier 2027
        v27 = VGroup(RoundedRectangle(corner_radius=0.12, width=4.4, height=0.8, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5), T("Dès le 1er janvier 2027", 24, ENCRE)).move_to([-1.8, -2.55, 0])
        self.at(W(28, 3, "dès") - 0.1, FadeIn(v27, shift=0.15 * UP), rt=0.3); self.son("tic")
        # 29.1 — chaque chef de département a aussi un suppléant, choisi parmi les autres membres
        self.at(S(29, 1) - 0.35, FadeOut(VGroup(g6, v27, d5, l6, ex)), rt=0.25)
        # Le suppléant est celui du chef de département (art. 22 al. 1 LOGA : « le suppléant de chaque chef de département », désigné « en son sein ») :
        # un autre membre du collège, qui garde son propre département. L'autrice ne comprenait pas l'image (12 décembre 2026) : on montre un chef,
        # son département, et le collègue qui est son suppléant, la flèche allant du suppléant au département de l'autre.
        su = puce("Un suppléant par chef de département", 26).move_to([0, 2.5, 0])
        an = Circle(0.52, color=AMBRE, stroke_width=7).move_to(r7b[1]); lc = sous(m7[1], "Chef de département", 17); ls = sous(m7[2], "Son suppléant", 17); ls.set_y(lc.get_y())
        ecart = 0.3 - (ls.get_left()[0] - lc.get_right()[0])   # les deux étiquettes sur une ligne, séparées de 0,3 : on les écarte d'autant qu'il faut
        if ecart > 0: lc.shift(ecart / 2 * LEFT); ls.shift(ecart / 2 * RIGHT)
        arc = CurvedArrow(m7[2].get_top() + [-0.22, 0.12, 0], r7b[1].get_right() + [0.14, -0.12, 0], angle=-0.55, color=AMBRE, stroke_width=7)
        self.at(W(29, 1, "chef") - 0.25, Create(an), FadeIn(lc, shift=0.1 * UP), m7[1].animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35); self.son("plop")
        self.at(W(29, 1, "suppléant") - 0.4, FadeIn(su, scale=0.85), FadeIn(ls, shift=0.1 * UP), m7[2].animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.3); self.son("plop")
        self.at(W(29, 1, "choisi") - 0.3, Create(arc), m7[1].animate.set_opacity(0.45), rt=0.45); self.son("hop")
        # 29.2 — et lors de sa première séance ordinaire, le Conseil fédéral confirme formellement la répartition
        tv = tampon_vert("Confirmé", 26).move_to([3.6, 1.3, 0]); ps = bandeau("Première séance ordinaire", 22).move_to([3.6, 2.5, 0])
        self.at(W(29, 2, "première") - 0.4, FadeOut(su), FadeOut(arc), FadeOut(an), FadeOut(lc), FadeOut(ls), m7[1].animate.set_opacity(1), FadeIn(ps, shift=0.15 * DOWN), rt=0.3); self.son("tic")
        self.at(W(29, 2, "confirme") - 0.3, FadeIn(tv, scale=1.6), rt=0.25); self.son("thud", 0.7)
        self.fin()
