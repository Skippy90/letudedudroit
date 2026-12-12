from commun5 import *


class I(CF):
    L0, L1 = 55, 63

    def construct(self):
        self.debut(5)
        # 55.1 — terminons par un petit cas pratique
        tq = puce("À vous de jouer", 46).move_to([0, 0.3, 0])
        self.at(S(55, 1) - 0.02, FadeIn(tq, scale=0.7), rt=0.35); self.son("thud", 0.5)
        # 55.2 — une nouvelle conseillère fédérale vient d'être élue
        self.at(S(55, 2) - 0.4, tq.animate.scale(0.5).move_to([-5.0, 2.7, 0]), rt=0.35)
        ef = puce("Cas fictif", 22).move_to([5.6, 2.7, 0])
        nc = au_pied(membre(1, 2.0, "content"), -4.4, -2.05); lnc = sous(nc, "Une nouvelle élue", 22)
        self.at(S(55, 2) - 0.02, entre(nc), FadeIn(lnc), FadeIn(ef), rt=0.3); self.son("plop")
        # 55.3 — elle annonce qu'elle veut diriger le Département des finances, et aucun autre
        d4 = dep(4, 3.6, 1.2, 22).move_to([-0.9, 1.3, 0]); bv = bulle_mot("Les finances, sinon rien", CREME, 20).move_to([-1.2, 0.05, 0])
        self.at(W(55, 3, "finances") - 0.5, FadeIn(d4, scale=0.85), rt=0.3); self.son("ding")
        self.at(W(55, 3, "aucun") - 0.4, FadeIn(bv, scale=0.7), rt=0.3); self.son("tic")
        # 56.1 — lors de la répartition, le collège lui attribue pourtant le département chargé de la défense
        tb = table7(4.9, 0.3, 0.75, "content", 2.0, 0.85); d3 = dep(3, 4.4, 1.2, 20).move_to([4.7, -2.0, 0])
        self.at(S(56, 1) - 0.02, FadeIn(tb.t), FadeIn(tb.m, shift=0.15 * UP), FadeOut(bv), rt=0.35); self.son("plop")
        self.at(W(56, 1, "attribue") - 0.3, FadeIn(d3, shift=0.2 * UP), rt=0.3); self.son("hop")
        self.at(W(56, 1, "défense") - 0.5, d3.animate.move_to([-0.6, -1.3, 0]), d4.animate.set_opacity(0.35), rt=0.5); humeur(nc, "perplexe")
        # 56.2 — elle proteste ; 56.3 — selon elle, le Parlement l'a élue pour son expérience des finances publiques
        bp = bulle_mot("Je proteste !", CREME, 22, cote=-1).move_to([-4.0, 0.7, 0])
        self.at(S(56, 2) - 0.02, FadeIn(bp, scale=0.7), nc.animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.3); self.son("thud", 0.5); humeur(nc, "decide")
        hm = hemicycle(0.38); hm.move_to([-1.0, 2.45, 0]); xp = bandeau("Élue pour son expérience des finances ?", 20).move_to([-1.0, 1.35, 0])
        self.at(W(56, 3, "parlement") - 0.4, FadeOut(bp), FadeOut(d4), FadeIn(hm, scale=0.9), rt=0.3)
        self.at(W(56, 3, "expérience") - 0.4, FadeIn(xp, shift=0.15 * UP), rt=0.3); self.son("tic")
        # 57.1 / 57.2 — peut-elle refuser le département attribué ? Et qui a le dernier mot sur la répartition ?
        self.vider(S(57, 1) - 0.4, garder=(tq, ef), rt=0.3)
        q1 = question(["Peut-elle refuser", "le département attribué ?"], 32, 7.0).move_to([0, 0.9, 0])
        q2 = question(["Qui a le dernier mot", "sur la répartition ?"], 32, 7.0).move_to([0, -1.5, 0])
        self.at(S(57, 1) + 0.2, FadeIn(q1, scale=0.85), rt=0.35); self.son("plop")
        self.at(S(57, 2) + 0.2, FadeIn(q2, scale=0.85), rt=0.35); self.son("ding")
        self.at(E(57, 2) + 0.3, q1.animate(rate_func=there_and_back).scale(1.06), q2.animate(rate_func=there_and_back).scale(1.06), rt=0.7)
        # 58 — la réponse en commentaire ; la correction et les dispositions légales dans la description
        self.vider(S(58, 1) - 0.4, rt=0.3)
        bu = VGroup(RoundedRectangle(corner_radius=0.3, width=7.4, height=1.4, fill_color=CREME, fill_opacity=1, stroke_width=0), T("Votre réponse en commentaire", 30, ROUGE)).move_to([0, 1.5, 0])
        qu = Polygon(bu[0].get_bottom() + [-1.6, 0.02, 0], bu[0].get_bottom() + [-0.9, 0.02, 0], bu[0].get_bottom() + [-1.7, -0.5, 0], fill_color=CREME, fill_opacity=1, stroke_width=0)
        self.at(S(58, 1) - 0.02, FadeIn(VGroup(bu, qu), scale=0.8), rt=0.35); self.son("plop")
        d2 = VGroup(bandeau("La correction", 24), bandeau("Les références juridiques", 24)).arrange(RIGHT, buff=0.35).move_to([0, -0.9, 0])
        dd = VGroup(fl([0, 0.3, 0], [0, -0.4, 0], AMBRE), puce("Dans la description", 26)).arrange(DOWN, buff=0.15).move_to([0, -2.2, 0])
        self.at(W(58, 2, "correction") - 0.4, FadeIn(d2[0], shift=0.15 * UP), rt=0.3); self.son("ding", 0.4)
        self.at(W(58, 2, "références") - 0.4, FadeIn(d2[1], shift=0.15 * UP), rt=0.3)
        self.at(W(58, 2, "description") - 0.4, FadeIn(dd, shift=0.2 * DOWN), rt=0.3); self.son("tic")
        # 59.1 — pouce, abonnement, cloche (le pouce sans pastille)
        self.vider(S(59, 1) - 0.4, rt=0.3)
        mc = puce("Cette vidéo vous a aidé ?", 36).move_to([0, 2.4, 0])
        ics = [pouce(1.45), bouton_abo(1.25), cloche(1.5)]
        for i, x in zip(ics, (-4.4, 0.0, 4.4)): i.move_to([x, 0.35, 0])
        act = VGroup(*[VGroup(i, bandeau(n, 24).move_to([i.get_x(), -1.35, 0])) for i, n in zip(ics, ("Un pouce bleu", "S'abonner", "Activer la cloche"))])
        self.at(S(59, 1) + 0.2, FadeIn(mc, scale=0.85), rt=0.35)
        for k, m in enumerate(("pouce", "abonner", "cloche")):
            self.ap(W(59, 1, m) - 0.4, act[k], rt=0.3, son="plop")
        self.sursaut(W(59, 1, "prochaines"), *act)
        # 60.1 — les fiches de révision
        self.vider(S(60, 1) - 0.4, rt=0.3)
        tf = puce("Nos fiches de révision", 38).move_to([0, 2.4, 0])
        fs = VGroup(feuille("Fiche", ["Les articles", "essentiels"], 0.72), feuille("Fiche", ["Les schémas"], 0.72), feuille("Fiche", ["Les cas pratiques", "corrigés"], 0.72)).arrange(RIGHT, buff=0.5).move_to([0, 0.1, 0])
        etu = cit(1, 1.3, "content").move_to([-6.0, -2.1, 0]); liv = livres(0.75, "Droit suisse").next_to(etu, RIGHT, buff=0.2).align_to(etu, DOWN)
        self.at(S(60, 1) + 0.1, entre(etu), entre(liv), rt=0.3)
        self.at(W(60, 1, "fiches") - 0.5, FadeIn(tf, scale=0.85), rt=0.35); self.son("ding")
        for k, m in enumerate(("articles", "schémas", "cas")):
            self.ap(W(60, 1, m) - 0.4, fs[k], rt=0.3, son="plop")
        # 60.2 — le lien est dans la description
        ld = VGroup(bandeau("Le lien est dans la description", 28), fl([0, 0.3, 0], [0, -0.45, 0], AMBRE)).arrange(DOWN, buff=0.15).move_to([0, -2.0, 0])
        self.at(S(60, 2) - 0.02, FadeIn(ld, shift=0.2 * DOWN), rt=0.35)
        # 61.1 — partager la vidéo
        self.vider(S(61, 1) - 0.4, rt=0.3)
        b = tuile("Partager la vidéo", CREME, 6.4, 1.2, 30).move_to([0, 1.2, 0]); g2 = groupe(2, 1.5, "content", 1).move_to([0, -1.0, 0])
        self.at(S(61, 1) - 0.02, entre(g2[0]), rt=0.3); self.son("hop", 0.6)
        self.ap(W(61, 1, "partager") - 0.4, b, rt=0.3, son="plop")
        self.at(W(61, 1, "quelqu") - 0.3, entre(g2[1]), rt=0.3)
        # 62.1 — à bientôt
        self.vider(S(62, 1) - 0.4, rt=0.3)
        sy = symbole(0.8).move_to([0, 1.15, 0]); nom = T("L’étude du droit", 60, WHITE).move_to([0, -1.2, 0])
        self.at(S(62, 1) - 0.02, FadeIn(sy, scale=0.8), FadeIn(nom, shift=0.15 * UP), rt=0.4); self.son("marque", 1.0)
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
