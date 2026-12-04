from briques import *


class D1(Ini):
    L0, L1 = 24, 31

    def construct(self):
        self.debut(1); self.chap(2, "Le Parlement")
        # 24.1 — initiative aboutie : le Conseil fédéral prépare un message pour l'Assemblée fédérale
        ini = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.62).move_to([-5.2, 0.1, 0]); tb = tampon("ABOUTIE", 26).move_to(ini.get_center() + [0, -0.3, 0])
        cf = batiment("Conseil fédéral", 1.45, 24, ic_gouvernement(1.0)).move_to([-0.6, -0.1, 0]); af = batiment("Assemblée fédérale", 1.45, 24, ic_parlement(1.0)).move_to([5.0, -0.1, 0])
        self.ap(S(24, 1) - 0.05, ini, rt=0.3); self.at(W(24, 1, "aboutissement") - 0.3, FadeIn(tb, scale=1.7), rt=0.2); self.son("thud", 0.5)
        self.ap(W(24, 1, "Conseil") - 0.4, cf, rt=0.35, son="plop")
        ms = lettre(1.1, "MESSAGE", ENCRE).move_to(cf.b.get_right() + [0.6, 0.9, 0])
        self.at(W(24, 1, "message") - 0.35, FadeIn(ms, scale=0.5), rt=0.3); self.son("hop")
        self.ap(W(24, 1, "Assemblée") - 0.4, af, d=LEFT, rt=0.35)
        self.play(donner(ms, af.b.get_left() + [-0.7, 0.5, 0], -0.5, 0.6))
        # 25 — le contenu du message
        self.vider(S(25, 1) - 0.4, rt=0.3)
        m2 = lettre(2.1, "MESSAGE", ENCRE).move_to([-4.6, -0.1, 0]); lm = sous(m2, "Le message du Conseil fédéral", 22)
        pts = VGroup(*[ligne_coche(True, x, None, 28) for x in ("La proposition", "Ses conséquences juridiques", "Ses conséquences pratiques", "La position du Conseil fédéral")]).arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to([2.6, -0.1, 0])
        self.ap(S(25, 1) - 0.05, m2, lm, rt=0.35)
        for k, m in enumerate(("proposition", "juridiques", "pratiques")):
            self.at(W(25, 1, m) - 0.35, entre(pts[k], RIGHT), rt=0.3); self.son("ding", 0.4)
        self.at(W(25, 2, "position") - 0.4, entre(pts[3], RIGHT), rt=0.3); self.son("plop"); self.play(Create(cercle(pts[3], AMBRE, 0.12)), run_time=0.3)
        # 26.1 — le Parlement fédéral : Conseil national et Conseil des États
        self.vider(S(26, 1) - 0.4, rt=0.3)
        pa = ic_parlement(2.0).move_to([0, 1.2, 0]); lpa = puce("Le Parlement fédéral", 32).next_to(pa, DOWN, buff=0.2)
        cn = tuile("Conseil national", CREME, 4.4, 0.95, 28).move_to([-3.4, -1.9, 0]); ce = tuile("Conseil des États", CREME, 4.4, 0.95, 28).move_to([3.4, -1.9, 0])
        self.ap(W(26, 1, "Parlement") - 0.5, pa, rt=0.35, son="plop"); self.play(FadeIn(lpa, scale=0.85), run_time=0.3)
        la = Line(lpa.get_bottom() + [-0.6, -0.08, 0], cn.get_top() + [0, 0.08, 0], color=CREME, stroke_width=5); lb = Line(lpa.get_bottom() + [0.6, -0.08, 0], ce.get_top() + [0, 0.08, 0], color=CREME, stroke_width=5)
        self.at(W(26, 1, "national") - 0.5, Create(la), entre(cn), rt=0.35); self.son("ding", 0.4)
        self.at(W(26, 1, "États") - 0.6, Create(lb), entre(ce), rt=0.35); self.son("ding", 0.4)
        # 27 — d'abord la validité, ensuite la recommandation de vote
        self.vider(S(27, 1) - 0.4, rt=0.3)
        p2 = batiment("Le Parlement", 1.3, 24, ic_parlement(1.0)).move_to([0, 1.7, 0])
        vA = cadre(-3.6, "1. La validité", 6.2, 2.9, -1.35, 28); vB = cadre(3.6, "2. La recommandation", 6.2, 2.9, -1.35, 28)
        iA = VGroup(feuille("Initiative populaire", ["Art. …"], 0.5), loupe(0.95)).arrange(RIGHT, buff=0.3).move_to(vA.f.get_center() + 0.4 * DOWN)
        iB = VGroup(bulletin("OUI", 0.95), T("ou", 26, CREME, False), bulletin("NON", 0.95)).arrange(RIGHT, buff=0.3).move_to(vB.f.get_center() + 0.4 * DOWN)
        self.ap(S(27, 1) - 0.05, p2, rt=0.3)
        self.at(W(27, 1, "validité") - 0.5, FadeIn(vA, shift=0.2 * UP), FadeIn(iA), rt=0.35); self.son("plop")
        self.at(W(27, 2, "recommande") - 0.3, FadeIn(vB, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(W(27, 2, "accepter") - 0.3, entre(iB[0]), rt=0.25); self.at(W(27, 2, "rejeter") - 0.3, FadeIn(iB[1]), entre(iB[2]), rt=0.25)
        # 28 — deux questions distinctes
        self.vider(S(28, 1) - 0.4, rt=0.3)
        tq = puce("Deux questions", 40).move_to([0, 2.6, 0])
        q1 = question(["Juridiquement", "valable ?"], 36, 5.6).move_to([-3.5, 0.2, 0]); q2 = question(["Politiquement", "souhaitable ?"], 36, 5.6).move_to([3.5, 0.2, 0])
        i1 = loupe(1.2).next_to(q1, DOWN, buff=0.35); i2 = VGroup(bulletin("OUI", 0.8), bulletin("NON", 0.8)).arrange(RIGHT, buff=0.2).next_to(q2, DOWN, buff=0.35)
        self.at(W(28, 1, "deux") - 0.3, FadeIn(tq, scale=0.85), rt=0.35)
        self.at(W(28, 1, "juridiquement") - 0.6, FadeIn(q1, scale=0.85), entre(i1), rt=0.35); self.son("plop")
        self.at(S(28, 2) - 0.05, FadeIn(q2, scale=0.85), entre(i2), rt=0.35); self.son("plop")
        # 29.1 — valable, et pourtant combattue
        r1 = VGroup(coche(True, 0.3), T("Oui", 30)).arrange(RIGHT, buff=0.2).next_to(q1, UP, buff=0.2)
        self.at(W(29, 1, "valable") - 0.3, FadeOut(tq), FadeIn(r1, scale=0.7), rt=0.3); self.son("ding")
        op = VGroup(ic_gouvernement(0.75), ic_parlement(0.75)).arrange(RIGHT, buff=0.3).next_to(q2, UP, buff=0.15)
        self.at(W(29, 1, "combattue") - 0.3, entre(op, DOWN), i2[0].animate.set_opacity(0.3), i2[1].animate.scale(1.25), rt=0.35); self.son("tic")
        self.sursaut(W(29, 1, "majorité"), op[1])
        # 30.1 — à l'inverse : soutenue par 100 000 citoyens, et pourtant nulle
        self.vider(S(30, 1) - 0.4, rt=0.3)
        ct = groupe(5, 1.5, "content").move_to([-4.2, -0.2, 0]); n = puce("100 000 citoyens", 30).next_to(ct, DOWN, buff=0.25)
        i3 = feuille("Initiative populaire", ["Art. …", "Texte proposé"], 0.85).move_to([3.6, 0.0, 0])
        self.ap(W(30, 1, "soutenue") - 0.4, ct, rt=0.35); self.play(FadeIn(n, scale=0.85), entre(i3, LEFT), run_time=0.35); self.son("plop")
        tn = tampon("NULLE", 44).move_to(i3.get_center() + [0, -0.3, 0])
        self.at(W(30, 1, "nulle") - 0.3, FadeIn(tn, scale=1.8), rt=0.2); self.son("thud", 0.7); humeur(ct, "surpris")
        cv = bandeau("Si les conditions de validité ne sont pas remplies", 22).next_to(i3, DOWN, buff=0.3)
        self.at(W(30, 1, "conditions") - 0.4, FadeIn(cv, shift=0.1 * UP), rt=0.3)
        self.fin()
