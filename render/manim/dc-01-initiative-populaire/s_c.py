from briques import *


class C1(Ini):
    L0, L1 = 14, 19

    def construct(self):
        self.debut(0); self.chap(1, "Les signatures")
        # 14.1 — le comité d'initiative
        co = groupe(5, 1.6, "content").move_to([-2.9, -0.5, 0]); lc = sous(co, "Le comité d'initiative", 24)
        self.at(S(14, 1) - 0.05, LaggedStart(*[entre(b) for b in co], lag_ratio=0.12), FadeIn(lc), rt=0.6); self.son("hop")
        # 14.2 — entre 7 et 27 personnes, qui ont toutes le droit de vote
        nb = puce("7 à 27 personnes", 38).move_to([3.6, 1.6, 0]); dv = ligne_coche(True, "Toutes ont le droit de vote", None, 26).move_to([3.6, 0.35, 0])
        ar = article("Art. 68 de la loi sur les droits politiques", 20).move_to([3.6, -0.75, 0])
        self.at(W(14, 2, "sept") - 0.35, FadeIn(nb, scale=0.8), rt=0.35); self.son("ding")
        self.at(W(14, 2, "toutes") - 0.3, entre(dv, LEFT), FadeIn(ar), rt=0.35); self.saut(*co)
        # 14.3 — le comité prépare la proposition et les listes de signatures
        self.at(S(14, 3) - 0.35, FadeOut(nb), FadeOut(dv), FadeOut(ar), rt=0.3)
        pr = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.68).move_to([3.0, 1.2, 0]); li = liste_sig(0.85, 5, 0).move_to([5.2, -1.0, 0])
        lp = sous(pr, "La proposition", 22); ll = sous(li, "Les listes", 22)
        self.ap(W(14, 3, "proposition") - 0.35, pr, lp, d=LEFT, rt=0.3, son="plop")
        self.ap(W(14, 3, "listes") - 0.35, li, ll, d=LEFT, rt=0.3, son="plop")
        # 15.1 — il ne suffit pas de rédiger et de récolter tout de suite
        self.vider(S(15, 1) - 0.4, rt=0.3)
        p2 = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.7).move_to([-4.6, 0.2, 0]); l2 = liste_sig(1.0, 5, 0).move_to([4.6, 0.2, 0])
        self.ap(W(15, 1, "rédiger") - 0.4, p2, rt=0.3, son="plop")
        fx = fleche(p2.get_right() + [0.3, 0, 0], l2.get_left() + [-0.3, 0, 0], CREME)
        self.at(W(15, 1, "immédiatement") - 0.6, GrowArrow(fx), entre(l2, LEFT), rt=0.4)
        st = VGroup(sablier(1.1), puce("Pas tout de suite", 30)).arrange(DOWN, buff=0.25).move_to([0, 0.3, 0]); bx = croix(Square(0.9).move_to(fx), ENCRE, 9)
        self.at(W(15, 1, "récolter") - 0.3, FadeIn(st[1], scale=0.8), Create(bx), fx.animate.set_opacity(0.4), rt=0.35); self.son("tic")
        st[0].next_to(st[1], DOWN, buff=0.5); self.play(entre(st[0]), run_time=0.3)
        # 16.1 — avant la récolte, la liste est soumise à la Chancellerie fédérale
        self.vider(S(16, 1) - 0.4, rt=0.3)
        ch = batiment("Chancellerie fédérale", 1.5, 24).move_to([4.4, 0.0, 0]); l3 = liste_sig(0.9, 5, 0).move_to([-4.8, 0.0, 0])
        self.ap(S(16, 1) - 0.05, l3, rt=0.3)
        self.ap(W(16, 1, "Chancellerie") - 0.9, ch, d=LEFT, rt=0.35, son="plop")
        self.play(donner(l3, [0.6, 0.1, 0], -0.5, 0.7)); self.son("hop")
        # 16.2 — un examen préliminaire formel
        lp_ = loupe(1.15).move_to(l3.get_center() + [0.6, 0.5, 0]); ef = puce("Examen préliminaire : formel", 30).move_to([0, 2.7, 0])
        self.at(S(16, 2) - 0.05, FadeIn(ef, scale=0.85), FadeIn(lp_, scale=0.5), rt=0.35); self.son("ding")
        # 16.3 — la forme de la liste, le titre, la concordance des traductions
        self.at(S(16, 3) - 0.35, VGroup(ch).animate.scale(0.7).move_to([5.6, 1.2, 0]), VGroup(l3, lp_).animate.shift(4.9 * LEFT), rt=0.4)
        cs = VGroup(ligne_coche(True, "La forme de la liste", None, 27), ligne_coche(True, "Le titre", None, 27), ligne_coche(True, "La concordance des traductions", None, 27),
                    ligne_coche(False, "La validité sur le fond", None, 27)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0.4, -0.35, 0])
        for k, m in enumerate(("forme", "titre", "concordance")):
            self.at(W(16, 3, m) - 0.3, entre(cs[k], RIGHT), lp_.animate(rate_func=there_and_back).shift(0.15 * (DOWN if k % 2 else UP)), rt=0.3); self.son("ding", 0.4)
        # 16.4 — pas de contrôle de la validité sur le fond
        self.at(W(16, 4, "contrôle") - 0.4, entre(cs[3], RIGHT), rt=0.35); self.son("tic")
        ar = article("Art. 69 de la loi sur les droits politiques", 20).move_to([0.9, -2.45, 0])
        self.at(W(16, 4, "fond") - 0.4, FadeIn(ar), rt=0.3)
        # 17.1 — le titre et le texte sont publiés dans la Feuille fédérale
        self.vider(S(17, 1) - 0.4, rt=0.3)
        jo = feuille("Feuille fédérale", ["Initiative populaire", "Titre et texte"], 0.85).move_to([-3.9, 0.0, 0]); lj = sous(jo, "Publication du titre et du texte", 22)
        self.ap(W(17, 1, "publiés") - 0.6, jo, rt=0.35, son="plop"); self.play(FadeIn(lj), run_time=0.3)
        # 17.2 — la publication fait partir le délai
        y = -0.1; x0, x1 = 0.2, 6.3
        axe = Line([x0, y, 0], [x1, y, 0], color=CREME, stroke_width=8).set_opacity(0.4); dep = VGroup(Circle(0.16, fill_color=AMBRE, fill_opacity=1, stroke_width=0).move_to([x0, y, 0]), bandeau("Publication", 20).move_to([x0 + 0.6, y - 0.55, 0]))
        sb = sablier(0.95).move_to([x0 + 0.1, y + 1.0, 0])
        self.at(S(17, 2) - 0.05, FadeIn(dep, scale=0.6), rt=0.3)
        self.at(W(17, 2, "début") - 0.3, Create(axe), entre(sb), rt=0.4); self.son("tic")
        self.sursaut(W(17, 2, "récolte"), sb)
        # 18.1 — dix-huit mois pour réunir au moins 100 000 signatures valables
        pl = Line([x0, y, 0], [x0 + 0.01, y, 0], color=AMBRE, stroke_width=8); fin_ = VGroup(Circle(0.16, fill_color=CREME, fill_opacity=1, stroke_width=0).move_to([x1, y, 0]), puce("18 mois", 28).move_to([x1 - 0.5, y - 0.6, 0]))
        self.at(W(18, 1, "dix") - 0.35, FadeIn(fin_, scale=0.8), rt=0.3); self.son("ding")
        self.add(pl); self.play(pl.animate.put_start_and_end_on([x0, y, 0], [x1, y, 0]), sb.animate.move_to([x1 - 0.1, y + 1.0, 0]), run_time=1.3)
        n100 = puce("Au moins 100 000 signatures valables", 28).move_to([3.3, 2.5, 0])
        self.at(W(18, 1, "réunir") - 0.1, FadeIn(n100, scale=0.85), rt=0.35); self.son("plop")
        ar2 = article("Art. 139 de la Constitution", 20).move_to([3.3, -2.3, 0])
        self.play(FadeIn(ar2), run_time=0.3)
        self.fin()


class C2(Ini):
    L0, L1 = 19, 24

    def construct(self):
        self.debut(1)
        # 19.1 — la signature de n'importe quel habitant ne suffit pas
        tq = puce("Qui peut signer ?", 40).move_to([0, 2.6, 0])
        hb = groupe(5, 1.7, "neutre").move_to([0, -0.2, 0]); lh = sous(hb, "Les habitants", 22)
        self.at(S(19, 1) - 0.05, FadeIn(tq, scale=0.85), rt=0.35); self.son("thud", 0.4)
        self.at(W(19, 1, "signature") - 0.3, LaggedStart(*[entre(b) for b in hb], lag_ratio=0.1), FadeIn(lh), rt=0.6)
        self.sursaut(W(19, 1, "suffit") - 0.1, tq)
        # 19.2 — seules les personnes qui ont le droit de vote fédéral
        ar = article("Art. 136 de la Constitution", 20).move_to([0, -2.45, 0])
        dv = puce("Le droit de vote au niveau fédéral", 28).move_to([0, 1.55, 0])
        self.at(W(19, 2, "droit") - 0.4, FadeIn(dv, shift=0.15 * DOWN), FadeIn(ar), rt=0.35); self.son("ding")
        cks = VGroup(*[coche(True, 0.24).next_to(hb[k], UP, buff=0.08) for k in (0, 1, 2, 4)])
        self.at(W(19, 2, "signer") - 0.4, LaggedStart(*[FadeIn(c, scale=0.4) for c in cks], lag_ratio=0.15), rt=0.5); humeur(VGroup(*[hb[k] for k in (0, 1, 2, 4)]), "content")
        # 20.1 — une personne étrangère domiciliée en Suisse ne peut pas signer valablement
        self.vider(S(20, 1) - 0.4, rt=0.3)
        pe = cit(3, 2.1, "neutre").move_to([-4.8, -0.35, 0]); pm = permis(1.15).next_to(pe, RIGHT, buff=0.35).shift(0.9 * UP); lpe = sous(pe, "Domiciliée en Suisse", 22)
        li = liste_sig(1.15, 5, 3).move_to([3.3, -0.1, 0])
        self.ap(S(20, 1) - 0.05, pe, lpe, rt=0.35)
        self.at(W(20, 1, "étrangère") - 0.3, FadeIn(pm, scale=0.6), rt=0.3); self.son("plop")
        self.ap(W(20, 1, "signer") - 0.6, li, d=LEFT, rt=0.3)
        sg = li.sig[3]; sg.set_opacity(1).set_color("#9A9A9A")
        ba = Line(sg.get_left() + 0.1 * LEFT, sg.get_right() + 0.1 * RIGHT, color=ROUGE, stroke_width=6)
        nv = bandeau("Signature non valable", 24).next_to(li, DOWN, buff=0.2)
        self.at(W(20, 1, "valablement") - 0.3, FadeIn(sg), rt=0.25); self.play(Create(ba), FadeIn(nv), run_time=0.3); self.son("tic")
        ma = bandeau("Même après de nombreuses années", 22).next_to(pm, UP, buff=0.25)
        self.at(W(20, 1, "même") - 0.2, FadeIn(ma, shift=0.1 * UP), rt=0.3)
        sv = bandeau("Sans droit de vote fédéral", 22).next_to(lpe, DOWN, buff=0.12)
        self.play(FadeIn(sv), run_time=0.3)
        # 21.1 — chaque signature est attestée par un service désigné par le droit cantonal
        self.vider(S(21, 1) - 0.4, rt=0.3)
        l2 = liste_sig(1.0, 5, 5).move_to([-5.0, 0.2, 0]); gu = guichet(1.7, "Service compétent", "neutre").move_to([0.6, 0.25, 0]); lg = sous(gu, "Désigné par le droit cantonal", 22)
        self.ap(S(21, 1) - 0.05, l2, rt=0.3)
        self.ap(W(21, 1, "service") - 0.4, gu, lg, d=LEFT, rt=0.35, son="plop")
        self.at(W(21, 1, "confirme") - 0.7, donner(l2, [-2.9, 0.0, 0], -0.4, 0.6), rt=0.6)
        ta = tampon("ATTESTÉ", 26).move_to(l2.get_center() + [0.15, -0.5, 0])
        self.at(W(21, 1, "droit", 2) - 0.3, FadeIn(ta, scale=1.8), rt=0.2); self.son("thud", 0.6)
        ar = article("Art. 62 et 70 de la loi sur les droits politiques", 20).move_to([0, -2.45, 0]); self.play(FadeIn(ar), run_time=0.3)
        # 21.2 — normalement avant le dépôt
        av = puce("Avant le dépôt", 30).move_to([-2.6, 2.6, 0])
        self.at(W(21, 2, "avant") - 0.4, FadeIn(av, scale=0.85), rt=0.3); self.son("ding")
        # 21.3 — après le dépôt, la Chancellerie fédérale fait le décompte final
        ch = batiment("Chancellerie fédérale", 1.2, 22).move_to([5.4, 0.9, 0])
        self.ap(S(21, 3) - 0.05, ch, d=LEFT, rt=0.35)
        self.at(W(21, 3, "Chancellerie") - 0.2, VGroup(l2, ta).animate(path_arc=-0.5).scale(0.6).move_to(ch.b.get_left() + [-0.85, 0.0, 0]), rt=0.6); self.son("hop")
        dc = puce("Le décompte final", 28).next_to(ch, UP, buff=0.3)
        self.at(W(21, 3, "décompte") - 0.3, FadeIn(dc, scale=0.85), rt=0.3)
        # 22.1 — 100 000 signatures valables dans le délai : l'initiative a abouti
        self.vider(S(22, 1) - 0.4, rt=0.3)
        ts = VGroup(*[liste_sig(0.55, 5, 5) for _ in range(5)]).arrange(RIGHT, buff=-0.55).move_to([-4.3, 0.1, 0])
        n = puce("100 000 signatures valables", 30).next_to(ts, DOWN, buff=0.3)
        self.at(W(22, 1, "cent") - 0.4, LaggedStart(*[entre(t) for t in ts], lag_ratio=0.12), rt=0.5); self.play(FadeIn(n, scale=0.85), run_time=0.3); self.son("plop")
        dl = VGroup(sablier(0.8), bandeau("Dans les 18 mois", 22)).arrange(RIGHT, buff=0.2).next_to(ts, UP, buff=0.35)
        self.at(W(22, 1, "délai") - 0.4, FadeIn(dl), rt=0.3)
        ch2 = batiment("Chancellerie fédérale", 1.25, 22).move_to([1.2, 0.2, 0]); ini = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.7).move_to([5.1, 0.3, 0])
        self.ap(W(22, 1, "Chancellerie") - 0.4, ch2, ini, d=LEFT, rt=0.35)
        tb = tampon("ABOUTIE", 34).move_to(ini.get_center() + [0, -0.35, 0])
        self.at(W(22, 1, "abouti") - 0.25, FadeIn(tb, scale=1.8), rt=0.2); self.son("thud", 0.7)
        ar2 = article("Art. 72 de la loi sur les droits politiques", 20).move_to([0, -2.45, 0]); self.play(FadeIn(ar2), run_time=0.3)
        # 23.1 — pas encore automatiquement soumise au vote
        self.at(S(23, 1) - 0.35, *[FadeOut(m) for m in (ts, n, dl, ch2, ar2)], VGroup(ini, tb).animate.move_to([-4.2, 0.2, 0]), rt=0.4)
        ur = urne(1.5).move_to([4.2, 0.1, 0]); fv = fleche(ini.get_right() + [0.4, 0, 0], ur.get_left() + [-0.4, 0, 0], CREME)
        self.at(W(23, 1, "texte") - 0.5, GrowArrow(fv), entre(ur, LEFT), rt=0.4)
        pe2 = puce("Pas encore", 40).move_to([0.2, 1.5, 0]); qm = T("?", 80, AMBRE).move_to(fv.get_center() + 0.75 * DOWN)
        self.at(W(23, 1, "automatiquement") - 0.3, FadeIn(pe2, scale=0.8), FadeIn(qm, scale=0.5), ur.animate.set_opacity(0.45), rt=0.35); self.son("tic")
        self.fin()
