from commun6 import *


class G(CF):
    L0, L1 = 40, 49

    def construct(self):
        self.debut(3); self.lieu0("alpes"); self.chap(4, "Salaire et records", lieu="bureau")
        # 40.1 — et combien gagne-t-il ?
        q = question(["Combien gagne-t-il ?"], 44).move_to([0, 2.4, 0]); co = au_pied(conseil(1.6, "content"), 0, -2.4); ceindre(co[0]); ip = sur(insigne("Présidence", 18), co[0])
        self.at(S(40, 1) - 0.02, FadeIn(q, scale=0.85), LaggedStart(*[entre(b) for b in co], lag_ratio=0.05), FadeIn(ip), rt=0.4); self.son("ding", 0.6)
        # 40.2 — le même traitement que ses six collègues : environ 478 000 francs brut par an, en 2026
        ps = VGroup(*[piece(0.7).move_to(co[k].get_top() + [0, 0.5 if k else 1.05, 0]) for k in range(7)])
        self.at(W(40, 2, "même") - 0.3, LaggedStart(*[FadeIn(x, scale=0.5) for x in ps], lag_ratio=0.06), rt=0.5); self.son("plop")
        tr = carton(["Environ 478 000 francs", "brut par an, en 2026"], 40).move_to([0, 2.3, 0])
        self.at(W(40, 2, "environ") - 0.3, FadeOut(q), FadeIn(tr, scale=0.85), rt=0.35); self.son("ding", 0.5)
        # 41.1 — s'y ajoute une indemnité présidentielle : douze mille francs pour l'année
        p2 = piece(0.7).move_to(ps[0].get_center() + [0.0, 0.0, 0]); ind = carton(["+ 12 000 francs", "l'indemnité présidentielle"], 34, fond=AMBRE, texte=ENCRE).move_to([-4.3, 1.9, 0])
        self.at(W(41, 1, "indemnité") - 0.4, tr.animate.scale(0.75).move_to([2.6, 2.5, 0]), FadeIn(p2, scale=0.5), rt=0.3)
        self.at(W(41, 1, "douze") - 0.4, p2.animate.shift(0.75 * LEFT + 0.1 * UP), FadeIn(ind, scale=0.8), co[0].animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.4); self.son("ding")
        # 42.1 — cette indemnité est prévue par la loi sur les traitements des magistrats
        self.vider(S(42, 1) - 0.4, garder=(ind,), rt=0.3)
        lo = loi_f("Loi", "fédérale", 0.95).move_to([-0.6, -0.9, 0]); ll = bandeau("Loi sur les traitements des magistrats", 22).move_to([-0.6, -2.6, 0])
        self.at(S(42, 1) - 0.02, ind.animate.move_to([-0.6, 2.0, 0]), rt=0.3)
        self.at(W(42, 1, "loi") - 0.4, entre(lo), FadeIn(ll), rt=0.3); self.son("plop")
        # 42.2 — son montant est fixé dans le budget de la Confédération
        bg = carton(["Le budget", "de la Confédération"], 34).move_to([4.5, -0.9, 0]); fb = fl(lo.get_right() + [0.3, 0, 0], bg.get_left() + [-0.2, 0, 0], AMBRE, 7)
        self.at(W(42, 2, "budget") - 0.5, FadeIn(bg, scale=0.8), GrowArrow(fb), rt=0.35); self.son("tic")
        # 43.1 — pour compléter cette vidéo sur le président de la Confédération, j'ai décidé de compiler pour vous quelques faits intéressants sur cette position
        self.vider(S(43, 1) - 0.4, rt=0.3, lieu="archives")
        tf = puce("Quelques faits", 46).move_to([0.6, 0.6, 0]); lp = loupe(1.6).move_to([-3.6, 0.5, 0]); lv = livres(1.1, "Histoire").move_to([4.6, -1.3, 0])
        self.at(S(43, 1) - 0.02, FadeIn(tf, scale=0.85), FadeIn(lp, scale=0.5), rt=0.35); self.son("plop")
        p43 = pres_a(president(1.6), -4.6, -2.5)
        self.at(W(43, 1, "Confédération") - 0.5, FadeIn(p43, shift=0.3 * UP), rt=0.3)
        self.at(W(43, 1, "compiler") - 0.4, FadeIn(lv, shift=0.2 * UP), lp.animate(rate_func=there_and_back).shift(0.3 * RIGHT), rt=0.5); self.son("hop", 0.6)
        self.at(W(43, 1, "faits") - 0.3, tf.animate(rate_func=there_and_back).scale(1.08), rt=0.4); self.son("ding", 0.5)
        self.sursaut(E(43, 1) - 0.5, p43.p)
        # 43.2 — le premier président de la Confédération s'appelait Jonas Furrer
        self.vider(S(43, 2) - 0.35, rt=0.3)
        t1 = puce("Le premier président", 32).move_to([0, 2.7, 0]); jf = au_pied(ceindre(membre(2, 2.1, "content")), -2.6, -1.9); njf = nomme(jf, "Jonas Furrer", 24); ij = sur(insigne("Présidence", 18), jf)
        self.at(S(43, 2) - 0.02, FadeIn(t1, scale=0.85), entre(jf), FadeIn(ij), rt=0.35); self.son("hop")
        self.at(W(43, 2, "Jonas") - 0.4, FadeIn(njf, shift=0.15 * UP), rt=0.3); self.son("plop")
        # 43.3 — c'était en 1848
        d48 = carton("1848", 64).move_to([2.6, 0.2, 0])
        self.at(W(43, 3, "mille") - 0.3, FadeIn(d48, scale=0.7), rt=0.3); self.son("tic")
        # 44.1 — le record appartient à Karl Schenk et à Emil Welti : six présidences chacun
        self.vider(S(44, 1) - 0.4, rt=0.3)
        t2 = puce("Le record", 32).move_to([0, 2.7, 0])
        ks = au_pied(ceindre(membre(6, 1.9, "content")), -3.2, -1.9); ew = au_pied(ceindre(membre(4, 1.9, "content")), 3.2, -1.9); nk = nomme(ks, "Karl Schenk", 22); ne = nomme(ew, "Emil Welti", 22)
        rk = presidences(6, 6, 0.85).move_to(ks.get_top() + [0, 0.85, 0]); re_ = presidences(6, 4, 0.85).move_to(ew.get_top() + [0, 0.85, 0])   # six petites présidences chacun, à la place des pastilles ambre
        self.at(S(44, 1) - 0.02, FadeIn(t2, scale=0.85), entre(ks), rt=0.3)
        self.at(W(44, 1, "Schenk") - 0.5, FadeIn(nk, shift=0.15 * UP), rt=0.3); self.son("plop")
        self.at(W(44, 1, "Welti") - 0.5, entre(ew), FadeIn(ne), rt=0.3); self.son("plop", 0.7)
        six = carton(["6 présidences", "chacun"], 32).move_to([0, -1.0, 0])
        self.at(W(44, 1, "six") - 0.4, LaggedStart(*[FadeIn(x, shift=0.15 * UP) for x in (*rk, *re_)], lag_ratio=0.04), FadeIn(six, scale=0.8), rt=0.6); self.son("ding")
        # 45.1 — à l'inverse, une vingtaine de conseillers fédéraux n'ont jamais été présidents
        self.vider(S(45, 1) - 0.4, rt=0.3)
        vg = VGroup(*[membre(k % 7, 0.95, "neutre") for k in range(20)]).arrange_in_grid(rows=2, buff=0.22).move_to([0, -0.9, 0])
        t3 = puce("Une vingtaine : jamais présidents", 32).move_to([0, 2.4, 0])
        self.at(S(45, 1) - 0.02, LaggedStart(*[FadeIn(b, shift=0.1 * UP) for b in vg], lag_ratio=0.02), rt=0.6); self.son("hop")
        self.at(W(45, 1, "jamais") - 0.4, FadeIn(t3, scale=0.85), rt=0.3); self.son("thud", 0.5)
        # 46.1 — un seul président est mort pendant son année : Wilhelm Hertenstein, en 1888
        self.vider(S(46, 1) - 0.4, rt=0.3)
        wh = carton(["Wilhelm Hertenstein", "mort pendant son année de présidence"], 36).move_to([-1.6, 0.9, 0]); d88 = carton("1888", 50).move_to([2.9, 0.9, 0])
        t46 = VGroup(sablier(0.7), puce("Pendant l'année de présidence", 32)).arrange(RIGHT, buff=0.3).move_to([0, 2.7, 0])
        self.at(S(46, 1) - 0.02, FadeIn(t46, scale=0.85), rt=0.3); self.son("hop")
        self.at(W(46, 1, "Wilhelm") - 0.5, FadeIn(wh, scale=0.9), rt=0.35); self.son("plop")
        self.at(W(46, 1, "mille") - 0.3, FadeIn(d88, scale=0.7), rt=0.3); self.son("tic")
        # 46.2 — et aucun n'a jamais démissionné en cours de mandat
        dm = carton(["0", "démission en cours de mandat"], 50).move_to([0, -1.7, 0])
        self.at(W(46, 2, "aucun") - 0.3, FadeIn(dm, scale=0.8), rt=0.35); self.son("ding", 0.5)
        # 47.1 — la première présidente s'appelle Ruth Dreifuss, en 1999
        self.vider(S(47, 1) - 0.4, rt=0.3)
        t4 = puce("La première présidente", 32).move_to([0, 2.7, 0]); rd = au_pied(ceindre(membre(3, 2.1, "content")), -3.6, -1.9); nrd = nomme(rd, "Ruth Dreifuss", 24); ir = sur(insigne("Présidence", 18), rd)
        d99 = carton("1999", 56).move_to([-0.6, 0.6, 0])
        self.at(S(47, 1) - 0.02, FadeIn(t4, scale=0.85), entre(rd), FadeIn(ir), rt=0.35); self.son("hop")
        self.at(W(47, 1, "Ruth") - 0.4, FadeIn(nrd, shift=0.15 * UP), rt=0.3); self.son("plop")
        self.at(W(47, 1, "mille") - 0.3, FadeIn(d99, scale=0.7), rt=0.3); self.son("tic")
        # 47.2 — au total, dix présidences ont été exercées par une femme
        r10 = presidences(10, h=0.66, femmes=True).move_to([2.2, -0.4, 0]); dix = carton(["10 présidences", "exercées par une femme"], 32).move_to([2.2, -1.65, 0])
        self.at(W(47, 2, "dix") - 0.4, LaggedStart(*[FadeIn(x, shift=0.15 * UP) for x in r10], lag_ratio=0.05), FadeIn(dix, scale=0.8), rt=0.6); self.son("ding")
        # 48.1 — autre curiosité : jusqu'en 1920, le président dirigeait le plus souvent les affaires étrangères
        self.vider(S(48, 1) - 0.4, rt=0.3)
        t5 = puce("Autre curiosité", 32).move_to([0, 2.7, 0]); d20 = carton("Jusqu'en 1920", 40).move_to([-4.3, 1.3, 0])
        p48 = pres_a(president(1.9), -4.3, -2.4); d0 = dep(0, 4.2, 1.4, 22).move_to([-0.4, -0.9, 0])
        self.at(S(48, 1) - 0.02, FadeIn(t5, scale=0.85), FadeIn(p48, shift=0.3 * UP), rt=0.3); self.son("plop")
        self.at(W(48, 1, "mille") - 0.5, FadeIn(d20, scale=0.8), rt=0.3); self.son("tic")
        self.at(W(48, 1, "affaires") - 0.5, FadeIn(d0, shift=0.3 * LEFT), rt=0.35); self.son("ding", 0.5)
        # 48.2 — des conseillers fédéraux changeaient donc de département d'une année à l'autre
        da = depc(4, 20).move_to([3.6, 0.9, 0]); db = depc(0, 20).move_to([3.6, -2.3, 0]); mv = membre(5, 1.2, "content").move_to([5.6, 0.9, 0])
        fch = fl([5.6, 0.1, 0], [5.6, -1.6, 0], AMBRE, 7)
        self.at(S(48, 2) - 0.02, FadeIn(da), FadeIn(db), FadeIn(mv), rt=0.3)
        self.at(W(48, 2, "changeaient") - 0.3, GrowArrow(fch), mv.animate.move_to([5.6, -2.3, 0]), rt=0.6); self.son("hop", 0.6)
        self.fin()
