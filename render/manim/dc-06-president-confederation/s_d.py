from commun6 import *


class D(CF):
    L0, L1 = 18, 27

    def construct(self):
        self.debut(0); self.lieu0("hemicycle"); self.chap(1, "Ses tâches", lieu="salle")
        # 18.1 — première tâche : il dirige le Conseil fédéral
        tb = table7(-3.3, -1.3, 1.0, "content", 2.8, 1.15); ceindre(tb.m[0]); ip = sur(insigne("Présidence", 18), tb.m[0])
        tr = puce("1. Diriger le Conseil fédéral", 30).move_to([3.4, 2.5, 0]); a25 = article("Art. 25 LOGA", 22).move_to([-3.3, 1.6, 0])
        self.at(S(18, 1) - 0.02, FadeIn(tb.t), FadeIn(tb.m, shift=0.15 * UP), FadeIn(ip), FadeIn(tr, scale=0.85), rt=0.35); self.son("plop")
        self.at(W(18, 1, "dirige") - 0.3, tb.m[0].animate(rate_func=there_and_back).shift(0.14 * UP), FadeIn(a25), rt=0.35); self.son("ding", 0.5)
        # 18.2 — il prépare les délibérations, il établit la liste des objets à examiner, et il dirige les séances
        ls = ["Il prépare les délibérations", "Il établit la liste des objets", "Il dirige les séances"]
        tu = VGroup(*[tuile(s, CREME, 5.6, 0.75, 23) for s in ls]).arrange(DOWN, buff=0.25).move_to([3.4, 0.4, 0])
        for k, m in enumerate(("prépare", "liste", "séances")):
            self.at(W(18, 2, m) - 0.4, FadeIn(tu[k], shift=0.2 * LEFT), rt=0.28); self.son("plop", 0.7)
        # 19.1 — il cherche aussi à concilier les points de vue
        t4 = tuile("Il cherche à concilier", CREME, 5.6, 0.75, 23).next_to(tu, DOWN, buff=0.25)
        bo = bulle_mot("Oui", VERT, 20, 1).move_to(tb.m[2].get_top() + [0.1, 0.45, 0]); bn = bulle_mot("Non", CREME, 20, -1).move_to(tb.m[5].get_top() + [-0.1, 0.45, 0])
        self.at(S(19, 1) - 0.02, FadeIn(bo, scale=0.6), FadeIn(bn, scale=0.6), rt=0.3); self.son("plop")
        self.at(W(19, 1, "concilier") - 0.4, FadeIn(t4, shift=0.2 * LEFT), tb.m[0].animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.3); self.son("ding", 0.5)
        # 19.2 — et il peut charger un collègue de présenter un dossier dans un certain délai
        self.at(S(19, 2) - 0.3, FadeOut(VGroup(bo, bn, tu, t4)), rt=0.3)
        # le dossier est posé sur la table, devant le président, puis glisse devant le collègue : jamais sur un personnage
        ds = dossier(0.8).move_to(tb.m[0].get_center() + [1.2, -0.62, 0]); ds.set_z_index(6); hg = horloge(3, 1.1).move_to([2.4, 0.9, 0]); ld = bandeau("Un dossier, un délai", 24).move_to([3.9, -0.6, 0])
        self.at(W(19, 2, "charger") - 0.3, FadeIn(ds, scale=0.5), rt=0.25)
        self.at(W(19, 2, "collègue") - 0.3, donner(ds, [tb.m[4].get_x(), tb.m[4].get_bottom()[1] - 0.62, 0], -0.25, 0.6), tb.m[4].animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.6); self.son("hop", 0.6)
        self.at(W(19, 2, "délai") - 0.5, FadeIn(hg, scale=0.6), FadeIn(ld, shift=0.15 * UP), rt=0.3); self.son("tic")
        # 20.1 — lors des votes, il vote comme les autres
        self.vider(S(20, 1) - 0.4, rt=0.3)
        co = au_pied(conseil(1.75, "content"), 0, -2.3); ceindre(co[0]); i2 = sur(insigne("Présidence", 18), co[0], 1.15)
        tv = puce("Les votes", 30).move_to([-5.2, 2.7, 0]); a19 = article("Art. 19 LOGA", 22).move_to([5.0, 2.7, 0])
        mots = ["Oui", "Oui", "Oui", "Non", "Non", "Non", "—"]
        vs = VGroup(*[vote(co[k].get_top() + [0, 0.45, 0], mots[k], 20) for k in range(7)])
        self.at(S(20, 1) - 0.02, LaggedStart(*[entre(b) for b in co], lag_ratio=0.05), FadeIn(tv), FadeIn(i2), rt=0.4); self.son("hop")
        self.at(W(20, 1, "vote", 2) - 0.2, LaggedStart(*[FadeIn(v, scale=0.5) for v in vs], lag_ratio=0.06), FadeIn(a19), rt=0.5); self.son("plop")
        # 20.2 — mais en cas d'égalité, sa voix compte double
        eg = carton("3 – 3", 44).move_to([0, 2.2, 0]); x2 = carton("× 2", 34, fond=AMBRE, texte=ENCRE).next_to(vs[0], LEFT, buff=0.15)
        self.at(W(20, 2, "égalité") - 0.5, FadeIn(eg, scale=0.7), co[6].animate.set_opacity(0.45), rt=0.3); self.son("tic")
        self.at(W(20, 2, "double") - 0.5, FadeIn(x2, scale=1.8), vs[0].animate(rate_func=there_and_back).scale(1.25), co[0].animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.35); self.son("ding")
        # 20.3 — sauf lorsqu'il s'agit de nominations
        sn = VGroup(coche(False, 0.3), bandeau("Sauf pour les nominations", 24)).arrange(RIGHT, buff=0.2).move_to([3.6, 1.6, 0])
        self.at(W(20, 3, "nominations") - 0.6, FadeIn(sn, shift=0.2 * LEFT), rt=0.3); self.son("thud", 0.5)
        # 21.1 — deuxième tâche : il représente le Conseil fédéral, en Suisse et à l'étranger
        self.vider(S(21, 1) - 0.4, rt=0.3, lieu="palais")
        t2 = puce("2. Représenter le Conseil fédéral", 30).move_to([0, 2.7, 0]); p21 = pres_a(president(2.0), -5.0, -2.4)
        c1 = carte_icone(carte_ch(2.6), "En Suisse", 4.2, 3.2, 26).move_to([-0.7, -0.4, 0]); c2 = carte_icone(VGroup(passeport(1.0), valise(0.9)).arrange(RIGHT, buff=0.3), "À l'étranger", 4.2, 3.2, 26).move_to([4.1, -0.4, 0])
        self.at(S(21, 1) - 0.02, FadeIn(t2, scale=0.85), FadeIn(p21, shift=0.3 * UP), rt=0.35); self.son("plop")
        self.at(W(21, 1, "Suisse") - 0.5, entre(c1), rt=0.3); self.son("plop")
        self.at(W(21, 1, "étranger") - 0.5, entre(c2), rt=0.3); self.son("ding", 0.5)
        # 22.1 — il représente aussi le gouvernement devant le Parlement
        self.vider(S(22, 1) - 0.4, garder=(t2,), rt=0.3, lieu="hemicycle")
        p22 = pres_a(president(1.9), -4.9, -2.4); hm = hemicycle(1.0); hm.move_to([3.2, 0.8, 0]); lh = bandeau("Le Parlement", 22).next_to(hm, DOWN, buff=0.15)
        bp = bulle_parole(1.0).move_to(p22.p.get_right() + [0.85, 0.55, 0])
        self.at(S(22, 1) - 0.02, FadeIn(p22, shift=0.3 * UP), FadeIn(hm, shift=0.2 * DOWN), FadeIn(lh), rt=0.35); self.son("hop")
        self.at(W(22, 1, "Parlement") - 0.5, FadeIn(bp, scale=0.5), rt=0.3); self.son("plop")
        # 22.2 — c'est le cas lors des débats sur le programme de la législature et sur les objectifs annuels
        f1 = carton(["Programme", "de la législature"], 32).move_to([1.2, -1.9, 0]); f2 = carton(["Objectifs", "annuels"], 32).move_to([5.0, -1.9, 0])
        self.at(W(22, 2, "programme") - 0.5, entre(f1), rt=0.3); self.son("plop")
        self.at(W(22, 2, "objectifs") - 0.5, entre(f2), rt=0.3); self.son("plop", 0.7)
        # 23.1 — il est encore chargé des relations avec les cantons, pour les questions générales d'intérêt commun
        self.vider(S(23, 1) - 0.4, garder=(t2,), rt=0.3, lieu="alpes")
        p23 = pres_a(president(1.9), -4.9, -2.4); cc = carte_ch(5.6).move_to([2.4, -0.3, 0]); lc = bandeau("Les cantons", 24).move_to([2.4, -2.5, 0])
        self.at(S(23, 1) - 0.02, FadeIn(p23, shift=0.3 * UP), FadeIn(cc, scale=0.9), rt=0.4); self.son("plop")
        fc = fl(p23.p.get_right() + [0.3, 0.4, 0], cc.get_left() + [0.3, 0.2, 0], AMBRE, 8)
        self.at(W(23, 1, "cantons") - 0.5, GrowArrow(fc), FadeIn(lc), rt=0.35); self.son("ding", 0.5)
        li = bandeau("Questions générales d'intérêt commun", 22).move_to([2.4, 2.0, 0])
        self.at(W(23, 1, "questions") - 0.4, FadeIn(li, shift=0.15 * DOWN), rt=0.3)
        # 24.1 — s'y ajoutent des traditions
        self.vider(S(24, 1) - 0.4, rt=0.3, lieu="palais")
        t3 = puce("Les traditions", 34).move_to([0, 2.7, 0]); p24 = pres_a(president(1.9), -5.2, -2.4)
        self.at(S(24, 1) - 0.02, FadeIn(t3, scale=0.85), FadeIn(p24, shift=0.3 * UP), rt=0.35); self.son("plop")
        # 24.2 — le président prononce les allocutions du Nouvel An et du premier août
        d1 = date_fr("1er janvier", "Nouvel An").scale(0.95).move_to([-1.6, 0.9, 0]) if False else carton(["1er janvier", "Nouvel An"], 34).move_to([-1.3, 0.9, 0]); d2 = carton(["1er août", "Fête nationale"], 34).move_to([2.6, 0.9, 0])
        b24 = bulle_parole(0.9).move_to(p24.p.get_right() + [0.8, 0.5, 0])
        self.at(W(24, 2, "allocutions") - 0.4, FadeIn(b24, scale=0.5), rt=0.3)
        self.at(W(24, 2, "Nouvel") - 0.45, FadeIn(d1, scale=0.8), rt=0.3); self.son("tic")
        self.at(W(24, 2, "août") - 0.6, FadeIn(d2, scale=0.8), rt=0.3); self.son("tic")
        # 24.3 — et il reçoit le corps diplomatique au Palais fédéral
        pf = palais_ch(1.5).move_to([5.3, -1.2, 0]); cdp = au_pied(groupe(3, 1.3, "content", 3), 1.6, -2.4); lcd = sous(cdp, "Le corps diplomatique", 20, 0.1) if False else bandeau("Le corps diplomatique", 20).move_to([1.6, -0.75, 0])
        self.at(S(24, 3) - 0.02, FadeIn(pf, shift=0.2 * DOWN), rt=0.3)
        self.at(W(24, 3, "corps") - 0.4, LaggedStart(*[entre(b, LEFT) for b in cdp], lag_ratio=0.1), FadeIn(lcd), rt=0.4); self.son("hop")
        # 25.1 — pendant ce temps, il garde son département
        self.vider(S(25, 1) - 0.4, rt=0.3, lieu="bureau")
        p25 = pres_a(president(2.2), 0, -2.1); d0 = dep(0, 4.4, 1.5, 24).move_to([4.2, -0.6, 0])
        self.at(S(25, 1) - 0.02, FadeIn(p25, shift=0.3 * UP), rt=0.3)
        self.at(W(25, 1, "département") - 0.5, FadeIn(d0, shift=0.3 * LEFT), rt=0.35); self.son("plop")
        # 25.2 — Ignazio Cassis reste chef des affaires étrangères
        n25 = nomme(p25.p, "Ignazio Cassis", 22)
        self.at(S(25, 2) - 0.02, FadeIn(n25), d0.animate(rate_func=there_and_back).scale(1.08), rt=0.35); self.son("tic")
        # 25.3 — une année de présidence, ce sont donc deux fonctions à la fois
        fp = carton(["Présider", "le Conseil fédéral"], 30).move_to([-4.2, -0.6, 0]); deux = carton("2 fonctions", 44, fond=AMBRE, texte=ENCRE).move_to([0, 2.4, 0])
        self.at(W(25, 3, "présidence") - 0.4, FadeIn(fp, shift=0.3 * RIGHT), rt=0.3); self.son("plop")
        self.at(W(25, 3, "deux") - 0.4, FadeIn(deux, scale=0.7), p25.p.animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.35); self.son("ding")
        # 26.1 — pour l'épauler, un service présidentiel existe depuis 2015
        self.vider(S(26, 1) - 0.4, rt=0.3)
        p26 = pres_a(president(1.9), -4.6, -2.4); sp = au_pied(VGroup(*[agent(1.5, "content", femme=(k == 1)) for k in range(3)]).arrange(RIGHT, buff=0.25), -0.6, -2.4)
        lsp = bandeau("Le service présidentiel", 22).move_to([-0.6, -0.4, 0]); d15 = carton("Depuis 2015", 34).move_to([-0.6, 0.6, 0])
        self.at(S(26, 1) - 0.02, FadeIn(p26, shift=0.3 * UP), rt=0.3)
        self.at(W(26, 1, "service") - 0.4, LaggedStart(*[entre(b) for b in sp], lag_ratio=0.1), FadeIn(lsp), rt=0.4); self.son("hop")
        self.at(W(26, 1, "deux") - 0.5, FadeIn(d15, scale=0.8), rt=0.3); self.son("tic")
        # 26.2 — il est rattaché à la Chancellerie fédérale
        ch = batiment("Chancellerie fédérale", 1.0, 22, icone=palais_ch(1.4)).move_to([4.6, 0.3, 0])
        fch = fl(lsp.get_right() + [0.2, 0, 0], ch.get_left() + [-0.2, -0.2, 0], AMBRE, 7)
        self.at(W(26, 2, "Chancellerie") - 0.5, FadeIn(ch, shift=0.2 * DOWN), GrowArrow(fch), rt=0.4); self.son("ding", 0.5)
        self.fin()
