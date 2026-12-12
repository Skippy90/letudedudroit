from briques import *
from temps import E, M


class K1(Ini):
    L0, L1 = 95, 107

    def construct(self):
        self.debut(4)
        # 95.1 — un petit cas pratique
        tq = puce("À vous de jouer", 46).move_to([0, 0.3, 0])
        self.at(S(95, 1) - 0.02, FadeIn(tq, scale=0.7), rt=0.35); self.son("thud", 0.5)
        # 96.1 — le Parlement adopte deux projets
        self.at(S(96, 1) - 0.4, tq.animate.scale(0.55).move_to([0, 2.85, 0]), rt=0.35)
        pa = ic_parlement(1.0).move_to([0, 1.55, 0])
        p1 = VGroup(loi_f("Loi", "fédérale", 0.62), puce("Projet 1", 24)).arrange(DOWN, buff=0.2).move_to([-4.3, -0.2, 0])
        p2 = VGroup(constit(None, 0.62), puce("Projet 2", 24)).arrange(DOWN, buff=0.2).move_to([4.3, -0.2, 0])
        self.ap(W(96, 1, "Parlement") - 0.3, pa, rt=0.3)
        # 97.1 / 97.2 — une loi fédérale ; la Constitution
        self.ap(W(97, 1, "loi") - 0.6, p1, d=RIGHT, rt=0.3, son="plop")
        self.ap(W(97, 2, "Constitution") - 0.6, p2, d=LEFT, rt=0.3, son="plop")
        # 98.1 — des citoyens veulent un vote sur les deux
        ci = groupe(4, 1.1, "decide").move_to([0, -0.9, 0]); lci = sous(ci, "Un groupe de citoyens", 20)
        self.at(W(98, 1, "citoyens") - 0.5, FadeOut(pa), LaggedStart(*[entre(b) for b in ci], lag_ratio=0.1), FadeIn(lci), rt=0.45); self.son("hop")
        self.sursaut(W(98, 1, "deux"), p1, p2)
        # 99.1 — projet 1 : 60 000 signatures valables, dans le délai
        s1 = VGroup(liste_sig(0.42, 5, 5), T("60 000 signatures", 22), T("valables, dans le délai", 18, CREME, False))
        s1[1].next_to(s1[0], RIGHT, buff=0.2).shift(0.15 * UP); s1[2].next_to(s1[1], DOWN, buff=0.1, aligned_edge=LEFT); s1.move_to([-4.3, -2.25, 0])
        self.at(W(99, 1, "soixante") - 0.4, FadeIn(s1, shift=0.15 * UP), p1.animate.shift(0.45 * UP), rt=0.35); self.son("ding")
        # 100.1 — projet 2 : aucune signature
        s2 = VGroup(liste_sig(0.42, 5, 0), T("Aucune signature", 22)).arrange(RIGHT, buff=0.2).move_to([4.3, -2.25, 0])
        self.at(W(100, 1, "aucune") - 0.4, FadeIn(s2, shift=0.15 * UP), p2.animate.shift(0.45 * UP), rt=0.35); self.son("tic")
        # 101.1 — les deux projets peuvent-ils être soumis au vote ?
        self.vider(S(101, 1) - 0.4, garder=(tq,), rt=0.3)
        q1 = question(["Les deux projets peuvent-ils", "être soumis au vote ?"], 34, 8.6).move_to([0, 1.0, 0])
        self.at(S(101, 1) + 0.3, FadeIn(q1, scale=0.85), rt=0.4); self.son("plop")
        # 101.2 — quelle majorité pour chacun ?
        q2 = question(["Quelle majorité", "pour chacun ?"], 34, 8.6).move_to([0, -1.25, 0])
        self.at(S(101, 2) + 0.2, FadeIn(q2, scale=0.85), rt=0.4); self.son("ding")
        self.sursaut(W(101, 2, "chacun") - 0.2, q2)
        # 102 — la réponse en commentaire, la correction dans la description
        self.vider(S(102, 1) - 0.4, rt=0.3)
        bu = VGroup(RoundedRectangle(corner_radius=0.3, width=6.4, height=1.4, fill_color=CREME, fill_opacity=1, stroke_width=0), T("Votre réponse en commentaire", 30, ROUGE)).move_to([0, 1.2, 0])
        qu = Polygon(bu[0].get_bottom() + [-1.6, 0.02, 0], bu[0].get_bottom() + [-0.9, 0.02, 0], bu[0].get_bottom() + [-1.7, -0.5, 0], fill_color=CREME, fill_opacity=1, stroke_width=0)
        self.at(S(102, 1) - 0.02, FadeIn(VGroup(bu, qu), scale=0.8), rt=0.35); self.son("plop")
        ds = VGroup(fl([0, 0.5, 0], [0, -0.3, 0], AMBRE), bandeau("Correction et références dans la description", 26)).arrange(DOWN, buff=0.2).move_to([0, -1.2, 0])
        self.at(W(102, 2, "correction") - 0.4, FadeIn(ds, shift=0.2 * DOWN), rt=0.35); self.son("ding", 0.4)
        # 103.1 — pouce, abonnement, cloche (le pouce sans pastille, demande de l'autrice)
        self.vider(S(103, 1) - 0.4, rt=0.3)
        mc = puce("Cette vidéo vous a aidé ?", 36).move_to([0, 2.4, 0])
        ics = [pouce(1.45), bouton_abo(1.25), cloche(1.5)]
        for i, x in zip(ics, (-4.4, 0.0, 4.4)): i.move_to([x, 0.35, 0])
        act = VGroup(*[VGroup(i, bandeau(n, 24).move_to([i.get_x(), -1.35, 0])) for i, n in zip(ics, ("Un pouce bleu", "S'abonner", "Activer la cloche"))])
        self.at(S(103, 1) + 0.2, FadeIn(mc, scale=0.85), rt=0.35)
        for k, m in enumerate(("pouce", "abonner", "cloche")):
            self.ap(W(103, 1, m) - 0.4, act[k], rt=0.3, son="plop")
        self.sursaut(W(103, 1, "prochaines"), *act)
        # 104.1 — les fiches de révision
        self.vider(S(104, 1) - 0.4, rt=0.3)
        tf = puce("Nos fiches de révision", 38).move_to([0, 2.4, 0])
        fs = VGroup(feuille("Fiche", ["Les articles", "essentiels"], 0.72), feuille("Fiche", ["Les schémas"], 0.72), feuille("Fiche", ["Les cas pratiques", "corrigés"], 0.72)).arrange(RIGHT, buff=0.5).move_to([0, 0.1, 0])
        etu = cit(1, 1.3, "content").move_to([-6.0, -2.1, 0]); liv = livres(0.75, "Droit suisse").next_to(etu, RIGHT, buff=0.2).align_to(etu, DOWN)
        self.at(S(104, 1) + 0.1, entre(etu), entre(liv), rt=0.3)
        self.at(W(104, 1, "fiches") - 0.5, FadeIn(tf, scale=0.85), rt=0.35); self.son("ding")
        for k, m in enumerate(("articles", "schémas", "cas")):
            self.ap(W(104, 1, m) - 0.4, fs[k], rt=0.3, son="plop")
        # 104.2 — le lien est dans la description
        ld = VGroup(bandeau("Le lien est dans la description", 28), fl([0, 0.3, 0], [0, -0.45, 0], AMBRE)).arrange(DOWN, buff=0.15).move_to([0, -2.0, 0])
        self.at(S(104, 2) - 0.02, FadeIn(ld, shift=0.2 * DOWN), rt=0.35)
        # 105.1 — partager la vidéo
        self.vider(S(105, 1) - 0.4, rt=0.3)
        b = tuile("Partager la vidéo", CREME, 6.4, 1.2, 30).move_to([0, 1.2, 0]); g2 = groupe(2, 1.5, "content", 1).move_to([0, -1.0, 0])
        self.ap(W(105, 1, "partager") - 0.4, b, rt=0.3, son="plop")
        self.at(W(105, 1, "quelqu") - 0.3, entre(g2), rt=0.3)
        # 106.1 — à bientôt
        self.vider(S(106, 1) - 0.4, rt=0.3)
        sy = symbole(0.8).move_to([0, 1.15, 0]); nom = T("L’étude du droit", 60, WHITE).move_to([0, -1.2, 0])
        self.at(S(106, 1) - 0.02, FadeIn(sy, scale=0.8), FadeIn(nom, shift=0.15 * UP), rt=0.4); self.son("marque", 1.0)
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
