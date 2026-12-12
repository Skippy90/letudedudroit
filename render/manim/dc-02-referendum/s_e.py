from briques import *
from temps import E, M


class E1(Ini):
    L0, L1 = 42, 48

    def construct(self):
        self.debut(2)
        # 42.1 — notre exemple : le Parlement vient d'adopter une loi fédérale
        tt = parcours(0)
        pa = ic_parlement(1.3).move_to([-5.0, 0.2, 0]); lo = la_loi(0.75).move_to([-0.9, 0.2, 0])
        self.at(S(42, 1) - 0.02, FadeIn(tt, shift=0.2 * DOWN), rt=0.35)
        f1 = fleche(pa.get_right() + [0.2, 0, 0], lo.get_left() + [-0.2, 0, 0])
        self.at(W(42, 1, "Parlement") - 0.4, entre(pa), rt=0.3); self.at(W(42, 1, "loi") - 0.4, GrowArrow(f1), entre(lo, LEFT), rt=0.35); self.son("plop")
        # 43.1 — le texte est publié dans la Feuille fédérale
        jo = feuille_federale(("Loi fédérale", "Texte adopté"), 0.8).move_to([3.6, 0.0, 0])
        f2 = fleche(lo.get_right() + [0.2, 0, 0], jo.get_left() + [-0.2, 0, 0])
        self.at(W(43, 1, "publié") - 0.5, GrowArrow(f2), entre(jo, LEFT), *tt.aller(1), rt=0.35); self.son("plop")
        # 43.2 — la publication fait courir le délai de 100 jours
        self.at(S(43, 2) - 0.4, FadeOut(VGroup(pa, f1, lo, f2)), jo.animate.scale(0.7).move_to([-5.4, 0.2, 0]), rt=0.4)
        fr = frise_delai(-3.2, 5.6, 0.0, "Publication", "100 jours", 22); sb = sablier(1.0).move_to([1.2, 1.2, 0])
        self.at(W(43, 2, "courir") - 0.4, FadeIn(fr.dep, scale=0.7), Create(fr.axe), entre(sb), rt=0.4); self.son("tic")
        self.at(P(43, 2, 0.7), Create(fr.plein), FadeIn(fr.arr, scale=0.7), rt=0.8); self.son("hop", 0.6)
        ar = article("Art. 141 al. 1 de la Constitution", 20).move_to([1.2, -1.8, 0]); self.play(FadeIn(ar), run_time=0.3)
        # 44.1 — organiser une récolte de signatures
        self.vider(S(44, 1) - 0.4, garder=(tt,), rt=0.3)
        ci = trio(1.45, "decide").move_to([-5.0, -0.4, 0]); l1 = liste_sig(1.0, 5, 0).move_to([-0.9, -0.2, 0])
        self.at(S(44, 1) - 0.02, LaggedStart(*[entre(b) for b in ci], lag_ratio=0.12), *tt.aller(2), rt=0.4)
        self.ap(W(44, 1, "récolte") - 0.4, l1, d=LEFT, rt=0.3, son="plop")
        st_ = stylo(1.0).move_to(l1.get_center() + [-0.9, 0.5, 0])
        self.at(W(44, 1, "signatures") - 0.9, *self.marche(list(ci), [[-4.4, -0.4, 0], [-3.6, -0.4, 0], [-2.8, -0.4, 0]]), FadeIn(st_), rt=0.5)
        self.play(tracer_signatures(l1, [0, 1, 2]), st_.animate.shift(0.9 * DOWN + 0.5 * RIGHT), run_time=0.8); self.son("hop", 0.6)
        # 45.1 — au moins 50 000 signatures valables de citoyens ayant le droit de vote fédéral
        n1 = puce("Au moins 50 000", 34).move_to([3.9, 1.0, 0]); lmin = None; v1 = ligne_coche(True, "Signatures valables", None, 24).move_to([3.9, -0.1, 0])
        v2 = ligne_coche(True, "Droit de vote fédéral", None, 24).move_to([3.9, -0.9, 0]); v2.align_to(v1, LEFT)
        self.at(W(45, 1, "cinquante") - 0.5, tracer_signatures(l1, [3, 4]), FadeOut(st_), rt=0.4)
        c_ = compteur_anime(self, [3.9, 1.0, 0], 0, 50000, 0.7, 40); self.remove(c_); self.add(n1); self.son("ding")
        self.at(W(45, 1, "valables") - 0.3, entre(v1, LEFT), rt=0.25); self.at(W(45, 1, "droit") - 0.3, entre(v2, LEFT), rt=0.25)
        # 46.1 — chaque signature respecte les exigences légales
        self.at(S(46, 1) - 0.35, FadeOut(VGroup(ci, n1, v1, v2)), l1.animate.move_to([-4.8, -0.2, 0]), rt=0.35)
        lp = loupe(1.0).move_to(l1.get_center() + [0.5, 0.4, 0]); ex = bandeau("Les exigences légales", 22).next_to(l1, DOWN, buff=0.2)
        self.at(W(46, 1, "exigences") - 0.5, FadeIn(lp, scale=0.5), FadeIn(ex), rt=0.3); self.son("tic")
        # 46.2 — un service désigné par le droit cantonal atteste la qualité d'électeur
        sv = batiment("Service désigné par le canton", 1.15, 20).move_to([0.2, -0.05, 0])
        at_ = VGroup(tampon("ATTESTÉ", 26), bandeau("Qualité d'électeur", 22)).arrange(DOWN, buff=0.25).move_to([4.9, 0.0, 0])
        self.ap(W(46, 2, "service") - 0.4, sv, d=LEFT, rt=0.3, son="plop")
        self.at(W(46, 2, "atteste") - 0.35, FadeIn(at_[0], scale=1.6), rt=0.2); self.son("thud", 0.6); self.at(W(46, 2, "droit") - 0.3, FadeIn(at_[1], shift=0.1 * UP), rt=0.25)
        ar2 = article("Art. 62 de la loi sur les droits politiques", 20).move_to([2.6, -2.45, 0]); self.play(FadeIn(ar2), run_time=0.3)
        # 47.1 — les listes attestées sont déposées à la Chancellerie fédérale avant la fin du délai
        self.vider(S(47, 1) - 0.4, garder=(tt,), rt=0.3)
        pl = VGroup(*[liste_sig(0.55, 5, 5) for _ in range(3)]); [p.shift(0.18 * k * RIGHT + 0.12 * k * DOWN) for k, p in enumerate(pl)]; pl.move_to([-5.0, 0.0, 0])
        ta = tampon("ATTESTÉ", 20).move_to(pl.get_center() + [0.1, -0.2, 0])
        ch = batiment("Chancellerie fédérale", 1.4, 22).move_to([4.6, 0.0, 0])
        self.at(S(47, 1) - 0.02, entre(pl), *tt.aller(3), rt=0.3); self.at(W(47, 1, "attestations") - 0.4, FadeIn(ta, scale=1.5), rt=0.2); self.son("tic")
        self.ap(W(47, 1, "Chancellerie") - 0.9, ch, d=LEFT, rt=0.35, son="plop")
        por = cit(2, 1.3, "content").next_to(pl, LEFT, buff=0.15); self.play(entre(por), run_time=0.2)
        self.play(VGroup(pl, ta).animate.move_to([1.6, 0.0, 0]), *self.marche([por], [[0.3, -0.25, 0]]), run_time=0.8); self.son("hop")
        av = VGroup(sablier(0.7), bandeau("Avant la fin du délai", 22)).arrange(RIGHT, buff=0.2).move_to([0, -2.3, 0])
        self.at(W(47, 1, "avant") - 0.3, FadeIn(av, shift=0.15 * UP), rt=0.3); self.son("tic")
        ar3 = article("Art. 59a de la loi sur les droits politiques", 20).move_to([0, 1.9, 0]); self.play(FadeIn(ar3), run_time=0.3)
        self.fin()


class E2(Ini):
    L0, L1 = 48, 53

    def construct(self):
        self.debut(2)
        pc = parcours(3); self.add(pc)
        # 48.1 — la Chancellerie contrôle : le nombre de signatures valables est-il suffisant ?
        ch = batiment("Chancellerie fédérale", 1.25, 22).move_to([-5.0, 0.3, 0])
        pl = liste_sig(0.9, 5, 5).move_to([-0.9, 0.3, 0]); lp = loupe(1.1).move_to(pl.get_center() + [0.5, 0.4, 0])
        cf = puce("Contrôle final", 30).move_to([-4.9, 1.8, 0])
        cp = VGroup(T("Signatures valables", 24, CREME, False), compteur(50000, 44)).arrange(DOWN, buff=0.2).move_to([4.2, 0.6, 0]); nb_ = cp[1]; cp.remove(nb_); q = T("Assez ?", 30, AMBRE).next_to(nb_, DOWN, buff=0.3)
        self.ap(S(48, 1) - 0.02, ch, pl, rt=0.3)
        self.at(W(48, 1, "contrôle") - 0.4, FadeIn(cf, scale=0.8), FadeIn(lp, scale=0.5), rt=0.3); self.son("tic")
        self.at(W(48, 1, "nombre") - 0.5, FadeIn(cp, shift=0.15 * UP), lp.animate(rate_func=there_and_back).shift(0.3 * DOWN), rt=0.3)
        c_ = compteur_anime(self, nb_.get_center(), 0, 50000, 0.8, 44); self.remove(c_); cp.add(nb_); self.add(nb_)
        self.at(W(48, 1, "suffisant") - 0.3, FadeIn(q, scale=0.8), rt=0.25); self.son("plop")
        # 49.1 — elle constate officiellement l'aboutissement
        ab = VGroup(RoundedRectangle(corner_radius=0.1, width=4.6, height=1.0, color=VERT_OK, stroke_width=7, fill_color=CREME, fill_opacity=1), T("ABOUTI", 40, VERT_OK)).rotate(-0.08).move_to([4.2, -0.3, 0])
        self.at(W(49, 1, "conditions") - 0.3, FadeOut(q), cp.animate.shift(0.6 * UP), rt=0.3)
        self.at(W(49, 1, "aboutissement") - 0.4, FadeIn(ab, scale=1.7), rt=0.25); self.son("thud", 0.7)
        ar = article("Art. 66 de la loi sur les droits politiques", 20).move_to([2.2, -2.4, 0]); self.play(FadeIn(ar), run_time=0.3)
        # 50.1 — le Conseil fédéral ordonne la votation
        self.vider(S(50, 1) - 0.4, garder=(pc,), rt=0.3)
        cfd = batiment("Conseil fédéral", 1.4, 22, ic_gouvernement(1.0)).move_to([-4.6, 0.2, 0]); ur = urne(1.5).move_to([4.3, 0.4, 0]); lu = sous(ur, "Votation populaire", 22)
        fa = fleche(cfd.get_right() + [0.3, 0.2, 0], ur.get_left() + [-0.4, 0, 0]); od = bandeau("ordonne", 22).next_to(fa, UP, buff=0.12)
        ac = la_loi(0.5).next_to(fa, DOWN, buff=0.25)
        self.ap(W(50, 1, "Conseil") - 0.4, cfd, rt=0.3, son="plop")
        self.at(W(50, 1, "ordonne") - 0.35, GrowArrow(fa), FadeIn(od), rt=0.3); self.at(W(50, 1, "votation") - 0.4, entre(ur, LEFT), FadeIn(lu), *pc.aller(4), rt=0.3); self.son("hop")
        self.at(W(50, 1, "acte") - 0.3, entre(ac), rt=0.3)
        ar2 = article("Art. 59c de la loi sur les droits politiques", 20).move_to([0, -2.6, 0]); self.play(FadeIn(ar2), run_time=0.3)
        # 51.1 — et si les signatures manquent, ou si personne ne demande le référendum ?
        self.vider(S(51, 1) - 0.4, garder=(pc,), rt=0.3); self.play(*pc.aller(3), run_time=0.25)
        a = VGroup(liste_sig(0.7, 5, 2), bandeau("Pas assez de signatures", 22)).arrange(DOWN, buff=0.2).move_to([-5.2, -0.75, 0])
        b = VGroup(sablier(1.1), bandeau("Aucune demande dans le délai", 22)).arrange(DOWN, buff=0.3).move_to([0.0, -0.75, 0]); b.align_to(a, DOWN)
        qq = question(["Et si le référendum n'aboutit pas ?"], 30, 8.6).move_to([0, 1.65, 0])
        pi = VGroup(*[T("?", 60, AMBRE) for _ in range(2)]); pi[0].next_to(a[0], RIGHT, buff=0.25); pi[1].next_to(b[0], RIGHT, buff=0.3)
        self.at(S(51, 1) - 0.02, FadeIn(qq, scale=0.85), rt=0.35); self.son("plop")
        self.ap(W(51, 1, "insuffisantes") - 0.6, a, rt=0.3, son="tic"); self.play(FadeIn(pi[0], scale=0.5), run_time=0.2)
        self.ap(W(51, 1, "aucun") - 0.3, b, rt=0.3, son="tic"); self.play(FadeIn(pi[1], scale=0.5), run_time=0.2)
        self.sursaut(E(51, 1) - 0.5, qq, *pi)
        # 51.2 — la loi peut entrer en vigueur, sans votation
        lo = la_loi(0.6).move_to([5.0, -0.35, 0]); ev = VGroup(coche(True, 0.28), bandeau("Entrée en vigueur", 22)).arrange(RIGHT, buff=0.15).next_to(lo, DOWN, buff=0.25)
        self.at(W(51, 2, "loi") - 0.4, entre(lo, LEFT), FadeOut(pi), rt=0.3); self.at(W(51, 2, "vigueur") - 0.4, FadeIn(ev, shift=0.1 * UP), *pc.aller(5), rt=0.3); self.son("ding")
        sv = bandeau("Sans votation populaire", 22).next_to(ev, DOWN, buff=0.2); self.at(W(51, 2, "sans") - 0.3, FadeIn(sv, shift=0.1 * UP), rt=0.25)
        # 52.1 — un moyen pour les citoyens de demander que le peuple tranche
        self.vider(S(52, 1) - 0.4, rt=0.3)
        ci = trio(1.5, "content").move_to([-4.7, -0.1, 0]); lci = sous(ci, "Les citoyens demandent", 22)
        u = urne(1.5).move_to([4.5, 0.1, 0]); lu2 = sous(u, "Le peuple tranche", 22); d = la_loi(0.6).move_to([0, 0.1, 0])
        self.at(W(52, 1, "citoyens") - 0.5, LaggedStart(*[entre(b) for b in ci], lag_ratio=0.1), FadeIn(lci), entre(d), rt=0.45); self.son("plop")
        f1 = fleche(ci.get_right() + [0.2, 0, 0], d.get_left() + [-0.2, 0, 0]); f2 = fleche(d.get_right() + [0.2, 0, 0], u.get_left() + [-0.35, 0, 0])
        self.at(W(52, 1, "peuple") - 0.5, GrowArrow(f1), GrowArrow(f2), entre(u, LEFT), FadeIn(lu2), rt=0.4); self.son("hop")
        self.fin()
