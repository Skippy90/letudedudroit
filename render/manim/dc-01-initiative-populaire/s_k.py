from briques import *


class K1(Ini):
    L0, L1 = 76, 83

    def construct(self):
        self.debut(4)
        # 76 — une question
        tq = puce("À vous de jouer", 46).move_to([0, 0.3, 0])
        self.at(S(76, 1) - 0.05, FadeIn(tq, scale=0.7), rt=0.35); self.son("thud", 0.5)
        # 77 — un comité, une initiative, 120 000 signatures valables
        self.at(S(77, 1) - 0.4, tq.animate.scale(0.55).move_to([0, 2.8, 0]), rt=0.35)
        cm = groupe(4, 1.35).move_to([-5.0, 0.4, 0]); lc = sous(cm, "Le comité", 22)
        ini = feuille("Initiative populaire", ["Proposition A", "Proposition B"], 0.75).move_to([-0.7, 0.55, 0])
        self.ap(S(77, 1) - 0.05, cm, lc, rt=0.3); self.ap(W(77, 1, "initiative") - 0.4, ini, d=LEFT, rt=0.3, son="plop")
        sg = VGroup(liste_sig(0.6, 5, 5), puce("120 000 signatures valables", 20)).arrange(DOWN, buff=0.2).move_to([4.6, 0.4, 0])
        self.ap(W(77, 2, "signatures") - 0.8, sg, d=LEFT, rt=0.35, son="ding")
        # 78 — deux propositions indépendantes
        ce = cercle(ini.corps, AMBRE, 0.2); si = bandeau("Deux propositions sans lien entre elles", 24).move_to([-0.7, -1.75, 0])
        self.at(W(78, 1, "deux") - 0.3, Create(ce), rt=0.3); self.son("tic")
        self.at(W(78, 1, "indépendantes") - 0.4, FadeIn(si, shift=0.15 * UP), ini.corps[0].animate.shift(0.12 * UP), ini.corps[1].animate.shift(0.12 * DOWN), rt=0.35)
        # 79 — le vote est-il obligatoire ?
        self.vider(S(79, 1) - 0.4, garder=(tq,), rt=0.3)
        q1 = question(["120 000 signatures :", "le vote est-il obligatoire ?"], 34, 8.6).move_to([0, 1.0, 0])
        self.at(S(79, 1) + 0.3, FadeIn(q1, scale=0.85), rt=0.4); self.son("plop")
        self.sursaut(W(79, 1, "soumettre"), q1)
        # 80 — quelle autorité décide de la validité ?
        q2 = question(["Quelle autorité décide", "de la validité ?"], 34, 8.6).move_to([0, -1.25, 0])
        self.at(S(80, 1) + 0.3, FadeIn(q2, scale=0.85), rt=0.4); self.son("ding")
        self.sursaut(W(80, 1, "validité") - 0.2, q2)
        # 81 — la réponse en commentaire, la correction dans la description
        self.vider(S(81, 1) - 0.4, rt=0.3)
        bu = VGroup(RoundedRectangle(corner_radius=0.3, width=6.4, height=1.4, fill_color=CREME, fill_opacity=1, stroke_width=0), T("Votre réponse en commentaire", 30, ROUGE)).move_to([0, 1.2, 0])
        qu = Polygon(bu[0].get_bottom() + [-1.6, 0.02, 0], bu[0].get_bottom() + [-0.9, 0.02, 0], bu[0].get_bottom() + [-1.7, -0.5, 0], fill_color=CREME, fill_opacity=1, stroke_width=0)
        self.at(S(81, 1) - 0.05, FadeIn(VGroup(bu, qu), scale=0.8), rt=0.35); self.son("plop")
        ds = VGroup(fl([0, 0.5, 0], [0, -0.3, 0], AMBRE), bandeau("Correction et références dans la description", 26)).arrange(DOWN, buff=0.2).move_to([0, -1.2, 0])
        self.at(W(81, 2, "correction") - 0.4, FadeIn(ds, shift=0.2 * DOWN), rt=0.35); self.son("ding", 0.4)
        # 82.1 — pouce, abonnement, cloche
        self.vider(S(82, 1) - 0.4, rt=0.3)
        mc = puce("Cette vidéo vous a aidé ?", 36).move_to([0, 2.4, 0])
        ics = [pouce(0.95, pastille=True), bouton_abo(1.25), cloche(1.5)]      # des icônes, pas du texte (demande de l'autrice) ; dessins de la chaîne
        for i, x in zip(ics, (-4.4, 0.0, 4.4)): i.move_to([x, 0.35, 0])
        act = VGroup(*[VGroup(i, bandeau(n, 24).move_to([i.get_x(), -1.35, 0])) for i, n in zip(ics, ("Un pouce bleu", "S'abonner", "Activer la cloche"))])
        self.at(S(82, 1) + 0.2, FadeIn(mc, scale=0.85), rt=0.35)
        for k, m in enumerate(("pouce", "abonner", "cloche")):
            self.ap(W(82, 1, m) - 0.4, act[k], rt=0.3, son="plop")
        self.sursaut(W(82, 1, "prochaines"), *act)
        # 82.2 — les fiches de révision
        self.vider(S(82, 2) - 0.4, rt=0.3)
        tf = puce("Nos fiches de révision", 38).move_to([0, 2.4, 0])
        fs = VGroup(feuille("Fiche", ["Les articles", "essentiels"], 0.72), feuille("Fiche", ["Les schémas"], 0.72), feuille("Fiche", ["Les cas pratiques", "corrigés"], 0.72)).arrange(RIGHT, buff=0.5).move_to([0, 0.1, 0])
        self.at(W(82, 2, "fiches") - 0.5, FadeIn(tf, scale=0.85), rt=0.35); self.son("ding")
        for k, m in enumerate(("articles", "schémas", "cas")):
            self.ap(W(82, 2, m) - 0.4, fs[k], rt=0.3, son="plop")
        # 82.3 — le lien est dans la description
        ld = VGroup(bandeau("Le lien est dans la description", 28), fl([0, 0.3, 0], [0, -0.45, 0], AMBRE)).arrange(DOWN, buff=0.15).move_to([0, -2.0, 0])
        self.at(S(82, 3) - 0.05, FadeIn(ld, shift=0.2 * DOWN), rt=0.35)
        # 82.4 — vos questions en commentaire, et le partage
        self.vider(S(82, 4) - 0.4, rt=0.3)
        a = tuile("Vos questions en commentaire", CREME, 6.4, 1.2, 28).move_to([-3.5, 0.3, 0]); b = tuile("Partager la vidéo", CREME, 6.4, 1.2, 28).move_to([3.5, 0.3, 0])
        self.ap(W(82, 4, "questions") - 0.5, a, rt=0.3, son="plop"); self.ap(W(82, 4, "partager") - 0.4, b, d=LEFT, rt=0.3, son="plop")
        g2 = groupe(2, 1.3, "content", 1).next_to(b, DOWN, buff=0.4)
        self.at(W(82, 4, "quelqu") - 0.3, entre(g2), rt=0.3)
        # 82.5 — à bientôt
        self.vider(S(82, 5) - 0.4, rt=0.3)
        sy = symbole(0.8).move_to([0, 1.15, 0]); nom = T("L’étude du droit", 60, WHITE).move_to([0, -1.2, 0])
        self.at(S(82, 5) - 0.05, FadeIn(sy, scale=0.8), FadeIn(nom, shift=0.15 * UP), rt=0.4); self.son("marque", 1.0)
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
