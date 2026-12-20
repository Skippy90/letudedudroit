from briques import *
from temps import E, M


class K1(A36):
    L0, L1 = 44, 50

    def construct(self):
        self.debut(5)
        # 44.1 — une question pour finir
        tq = puce("À vous de jouer", 46).move_to([0, 0.3, 0])
        self.at(S(44, 1) - 0.02, FadeIn(tq, scale=0.7), rt=0.35); self.son("thud", 0.5)
        # 44.2 — une ville invoque la sécurité pour interdire toute manifestation sur une place pendant six mois
        self.at(S(44, 2) - 0.4, tq.animate.scale(0.55).move_to([0, 3.2, 0]), rt=0.35)
        vi = batiment("La ville", 1.0, 22, icone=hotel_de_ville(1.15)).move_to([-5.0, 0.4, 0])
        self.at(S(44, 2) - 0.02, entre(vi), rt=0.3); self.son("plop")
        sc = VGroup(panneau_danger(0.8), bandeau("La sécurité", 22)).arrange(DOWN, buff=0.15).move_to([-1.9, 1.3, 0])
        self.at(W(44, 2, "sécurité") - 0.45, FadeIn(sc, scale=0.8), rt=0.3); self.son("tic")
        pla = RoundedRectangle(corner_radius=0.1, width=6.0, height=0.5, fill_color=GRIS, fill_opacity=1, stroke_width=0).move_to([1.6, -2.3, 0]); lpl = T("Une place", 18, CREME).next_to(pla, DOWN, buff=0.1)
        mm = au_pied(manif(4, 1.1, "decide", 1), 1.1, -2.05)
        it = interdit(1.25).move_to([3.4, 0.9, 0])
        self.at(W(44, 2, "interdire") - 0.4, FadeIn(it, scale=1.8), rt=0.3); self.son("thud", 0.6)
        self.at(W(44, 2, "manifestation") - 0.5, FadeIn(pla), FadeIn(lpl), entre(mm), rt=0.35); self.son("hop")
        cj = calendrier_jours(6, 1.0).move_to([5.9, 0.9, 0])
        self.at(W(44, 2, "six") - 0.4, FadeIn(cj, shift=0.2 * DOWN), mm.animate.set_opacity(0.5), rt=0.35); self.son("tic")
        # 44.3 — pourtant, un encadrement des horaires et du parcours pourrait suffire
        self.vider(S(44, 3) - 0.4, garder=(tq,), rt=0.3)
        ho = VGroup(horloge(14, 1.2), fl([0.9, 0, 0], [1.7, 0, 0], CREME, 5), horloge(17, 1.2).move_to([2.6, 0, 0]))
        pa_ = VGroup(chemin_pointille([[-1.3, -0.4, 0], [-0.5, 0.3, 0], [0.4, -0.2, 0], [1.3, 0.3, 0]]))
        k1 = carte_icone(ho, "Les horaires", 4.6, 3.2, 26).move_to([-2.9, -0.45, 0]); k2 = carte_icone(pa_, "Le parcours", 4.6, 3.2, 26).move_to([2.9, -0.45, 0])
        te = bandeau("Un encadrement", 24).move_to([0, 1.75, 0])
        self.at(S(44, 3) + 0.1, FadeIn(te, shift=0.15 * DOWN), rt=0.3)
        self.at(W(44, 3, "horaires") - 0.5, entre(k1), rt=0.3); self.son("plop")
        self.at(W(44, 3, "parcours") - 0.5, entre(k2), rt=0.3); self.son("plop")
        su = VGroup(coche(True, 0.26), puce("pourrait suffire", 26)).arrange(RIGHT, buff=0.2).move_to([0, -2.55, 0])
        self.at(W(44, 3, "pourrait") - 0.3, FadeIn(su, shift=0.15 * UP), rt=0.3); self.son("ding")
        # 44.4 — quel élément de l'article 36 pose surtout problème ?
        self.vider(S(44, 4) - 0.4, garder=(tq,), rt=0.3)
        q = question(["Quel élément de l'article 36", "pose surtout problème ?"], 38, 9.6).move_to([0, 1.15, 0])
        xs = [-5.25, -1.75, 1.75, 5.25]
        el = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.16, width=3.2, height=1.5, fill_color=ROUGE_3, fill_opacity=0.95, stroke_color=CREME, stroke_width=2.5), VGroup(T(n, 21, CREME), T("?", 30, AMBRE)).arrange(DOWN, buff=0.12)).move_to([xs[k], -1.5, 0]) for k, n in enumerate(COND)])
        self.at(S(44, 4) - 0.02, FadeIn(q, scale=0.85), rt=0.4); self.son("plop")
        self.at(W(44, 4, "article") - 0.3, LaggedStart(*[entre(e) for e in el], lag_ratio=0.15), rt=0.7); self.son("hop")
        self.at(W(44, 4, "problème") - 0.3, *[e.animate(rate_func=there_and_back).shift(0.12 * UP) for e in el], rt=0.4); self.son("ding")
        self.at(E(44, 4) + 0.5, LaggedStart(*[e[1][1].animate(rate_func=there_and_back).scale(1.5) for e in el], lag_ratio=0.2), rt=0.9)
        # 45 — la réponse en commentaire ; la correction, l'article 36 et l'arrêt dans la description
        self.vider(S(45, 1) - 0.4, rt=0.3)
        bu = VGroup(RoundedRectangle(corner_radius=0.3, width=6.4, height=1.4, fill_color=CREME, fill_opacity=1, stroke_width=0), T("Votre réponse en commentaire", 30, ROUGE)).move_to([0, 1.5, 0])
        qu = Polygon(bu[0].get_bottom() + [-1.6, 0.02, 0], bu[0].get_bottom() + [-0.9, 0.02, 0], bu[0].get_bottom() + [-1.7, -0.5, 0], fill_color=CREME, fill_opacity=1, stroke_width=0)
        self.at(S(45, 1) - 0.02, FadeIn(VGroup(bu, qu), scale=0.8), rt=0.35); self.son("plop")
        d3 = VGroup(bandeau("La correction", 24), bandeau("L'article 36 Cst.", 24), bandeau("L'arrêt du Tribunal fédéral", 24)).arrange(RIGHT, buff=0.35).move_to([0, -0.9, 0])
        dd = VGroup(fl([0, 0.3, 0], [0, -0.4, 0], AMBRE), puce("Dans la description", 26)).arrange(DOWN, buff=0.15).move_to([0, -2.2, 0])
        self.at(W(45, 2, "correction") - 0.4, FadeIn(d3[0], shift=0.15 * UP), rt=0.3); self.son("ding", 0.4)
        self.at(W(45, 2, "article") - 0.4, FadeIn(d3[1], shift=0.15 * UP), rt=0.3)
        self.at(W(45, 2, "arrêt") - 0.4, FadeIn(d3[2], shift=0.15 * UP), rt=0.3)
        self.at(W(45, 2, "description") - 0.4, FadeIn(dd, shift=0.2 * DOWN), rt=0.3); self.son("tic")
        # 46.1 — pouce, abonnement, cloche (le pouce sans pastille)
        self.vider(S(46, 1) - 0.4, rt=0.3)
        mc = puce("Cette vidéo vous a aidé ?", 36).move_to([0, 2.4, 0])
        ics = [pouce(1.45), bouton_abo(1.25), cloche(1.5)]
        for i, x in zip(ics, (-4.4, 0.0, 4.4)): i.move_to([x, 0.35, 0])
        act = VGroup(*[VGroup(i, bandeau(n, 24).move_to([i.get_x(), -1.35, 0])) for i, n in zip(ics, ("Un pouce bleu", "S'abonner", "Activer la cloche"))])
        self.at(S(46, 1) + 0.2, FadeIn(mc, scale=0.85), rt=0.35)
        for k, m in enumerate(("pouce", "abonner", "cloche")):
            self.ap(W(46, 1, m) - 0.4, act[k], rt=0.3, son="plop")
        self.sursaut(W(46, 1, "prochaines"), *act)
        # 47.1 — les fiches de révision
        self.vider(S(47, 1) - 0.4, rt=0.3)
        tf = puce("Nos fiches de révision", 38).move_to([0, 2.4, 0])
        fs = VGroup(feuille("Fiche", ["Les articles", "essentiels"], 0.72), feuille("Fiche", ["Les schémas"], 0.72), feuille("Fiche", ["Les cas pratiques", "corrigés"], 0.72)).arrange(RIGHT, buff=0.5).move_to([0, 0.1, 0])
        etu = cit(1, 1.3, "content").move_to([-6.0, -2.1, 0]); liv = livres(0.75, "Droit suisse").next_to(etu, RIGHT, buff=0.2).align_to(etu, DOWN)
        self.at(S(47, 1) + 0.1, entre(etu), entre(liv), rt=0.3)
        self.at(W(47, 1, "fiches") - 0.5, FadeIn(tf, scale=0.85), rt=0.35); self.son("ding")
        for k, (ph, m) in enumerate(((2, "articles"), (2, "schémas"), (3, "cas"))):   # la fin de la phrase a été relue : elle forme la phrase 47.3 du montage
            self.ap(W(47, ph, m) - 0.4, fs[k], rt=0.3, son="plop")
        # 47.4 — le lien est dans la description
        ld = VGroup(bandeau("Le lien est dans la description", 28), fl([0, 0.3, 0], [0, -0.45, 0], AMBRE)).arrange(DOWN, buff=0.15).move_to([0, -2.0, 0])
        self.at(S(47, 4) - 0.02, FadeIn(ld, shift=0.2 * DOWN), rt=0.35)
        # 48.1 — partager la vidéo
        self.vider(S(48, 1) - 0.4, rt=0.3)
        b = tuile("Partager la vidéo", CREME, 6.4, 1.2, 30).move_to([0, 1.2, 0]); g2 = groupe(2, 1.5, "content", 1).move_to([0, -1.0, 0])
        self.at(S(48, 1) - 0.02, entre(g2[0]), rt=0.3); self.son("hop", 0.6)
        self.ap(W(48, 1, "partager") - 0.4, b, rt=0.3, son="plop")
        self.at(W(48, 1, "quelqu") - 0.3, entre(g2[1]), rt=0.3)
        # 49.1 — à bientôt
        self.vider(S(49, 1) - 0.4, rt=0.3)
        sy = symbole(0.8).move_to([0, 1.15, 0]); nom = T("L’étude du droit", 60, WHITE).move_to([0, -1.2, 0])
        self.at(S(49, 1) - 0.02, FadeIn(sy, scale=0.8), FadeIn(nom, shift=0.15 * UP), rt=0.4); self.son("marque", 1.0)
        self.fin()


class Fin(Ini):
    """Écran de fin, muet, 15 s : ce qui est offert (script, fiche, licence), puis la place des éléments YouTube."""
    def construct(self):
        self.fond = Rectangle(width=17, height=10, stroke_width=0).set_fill(color=[ROUGE, ROUGE_2], opacity=1).set_sheen_direction(DOWN).move_to([0, -0.45, 0])
        self.add(self.fond); self.camera.frame.scale(1.1125).move_to([0, -0.45, 0])
        logo = T("L’étude du droit", 60, WHITE).move_to([0, -1.2, 0]); self.add(logo)
        self.play(logo.animate.scale(0.6).move_to([0, 3.25, 0]), run_time=0.7)
        t = puce("Pour aller plus loin", 30).move_to([0, 2.25, 0])

        def carte_(icone, a, b, c, x):
            f = RoundedRectangle(corner_radius=0.25, width=4.6, height=3.5, fill_color=ROUGE_3, fill_opacity=1, stroke_width=0).move_to([x, -0.35, 0])
            icone.move_to(f.get_center() + 0.85 * UP)
            tx = VGroup(T(a, 28), T(b, 20, CREME, False), T(c, 20, CREME, False)).arrange(DOWN, buff=0.14).move_to(f.get_center() + 0.8 * DOWN)
            return VGroup(f, icone, tx)
        cc = VGroup(RoundedRectangle(corner_radius=0.12, width=2.5, height=0.8, fill_color=CREME, fill_opacity=1, stroke_width=0), T("CC BY-SA 4.0", 26, ROUGE))
        c1 = carte_(dossier(1.5), "Le script complet", "et l'audit des sources,", "sur GitHub", -4.9)
        c2 = carte_(page("Fiche", ["Articles", "Schémas", "Cas pratiques"], l=1.9, taille=13).scale(0.68), "Les fiches de révision", "lien dans", "la description", 0)
        c3 = carte_(cc, "Un contenu libre", "à réutiliser en citant", "L'étude du droit", 4.9)
        liens = bandeau("Tous les liens sont dans la description", 24).move_to([0, -2.75, 0])
        self.play(FadeIn(t, shift=0.2 * DOWN), run_time=0.4)
        for c in (c1, c2, c3): self.play(FadeIn(c, shift=0.3 * UP), run_time=0.45); self.wait(0.75)
        self.play(FadeIn(liens, shift=0.15 * UP), run_time=0.4); self.wait(2.3)
        ligne = T("Script · Fiches · Licence CC BY-SA 4.0 : liens dans la description", 22, CREME, False).move_to([0, -3.2, 0])
        cad = RoundedRectangle(corner_radius=0.25, width=6.4, height=3.6, color=CREME, stroke_width=5).move_to([-3.3, -0.2, 0]); suiv = puce("Vidéo suivante", 26).move_to(cad.get_top())
        rond = Circle(1.25, color=CREME, stroke_width=5).move_to([3.6, 0.2, 0]); ab = bandeau("S'abonner", 24).next_to(rond, DOWN, buff=0.3)
        self.play(*[FadeOut(x, shift=0.3 * DOWN) for x in (c1, c2, c3, liens, t)], run_time=0.4)
        self.play(Create(cad), FadeIn(suiv), Create(rond), FadeIn(ab), FadeIn(ligne), run_time=0.9)
        self.wait(15.0 - self.renderer.time)
