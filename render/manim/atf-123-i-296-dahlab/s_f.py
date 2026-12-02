from base import *
import temps


class Ff(Sec25):
    L0, L1 = 47, 53

    def construct(self):
        self.debut(4); self.chapitre(4, "À retenir", 5)
        # 47 — des droits fondamentaux en tension
        t0 = tuile("La liberté de chacun", MENTHE, 4.4, 0.9, 26).move_to([0, 1.7, 0])
        t1 = tuile("Les droits d'autrui", CREME, 4.2, 0.9, 26).move_to([-3.8, -1.2, 0]); t2 = tuile("Les devoirs d'une\nfonction publique", CREME, 4.2, 1.2, 24).move_to([3.8, -1.2, 0])
        self.at(S(47, 1), FadeIn(t0, shift=0.2 * DOWN), rt=0.4); self.son("plop")
        self.sursaut(S(47, 1) + 2.2, t0)
        d1 = DoubleArrow(t0.get_bottom() + [-1.0, -0.15, 0], t1.get_top() + [0.6, 0.15, 0], buff=0, color=AMBRE, stroke_width=6, max_tip_length_to_length_ratio=0.12)
        d2 = DoubleArrow(t0.get_bottom() + [1.0, -0.15, 0], t2.get_top() + [-0.6, 0.15, 0], buff=0, color=AMBRE, stroke_width=6, max_tip_length_to_length_ratio=0.12)
        self.at(W(47, 2, "droits", 2) - 0.5, FadeIn(t1, shift=0.2 * UP), Create(d1), rt=0.45); self.son("plop", 0.8)
        self.at(W(47, 2, "obligations") - 0.5, FadeIn(t2, shift=0.2 * UP), Create(d2), rt=0.45); self.son("plop", 0.8)
        # 48 — ce que le Tribunal reconnaît, et la limite qu'il admet
        self.vider(S(48, 1) - 0.4, rt=0.35)
        ins = institutrice(2.2, "neutre").move_to([-5.2, -0.8, 0]); js = juges(3, 1.3, "neutre").move_to([5.6, -1.3, 0])
        self.at(S(48, 1), FadeIn(ins, shift=0.2 * UP), FadeIn(js, shift=0.2 * UP), rt=0.4)
        c1 = ligne_coche(True, "Sa liberté religieuse est reconnue", None, 26); c2 = ligne_coche(True, "L'importance du foulard pour elle aussi", None, 26)
        VGroup(c1, c2).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0.2, 1.6, 0])
        self.at(W(48, 1, "reconnaît") - 0.4, FadeIn(c1, shift=0.3 * LEFT), rt=0.35); self.son("ding", 0.5)
        self.at(W(48, 2, "importance") - 0.4, FadeIn(c2, shift=0.3 * LEFT), rt=0.35); self.son("ding", 0.4)
        lm = tuile("Mais elle peut être limitée :\nneutralité de l'école, protection des élèves", AMBRE, 6.8, 1.25, 23).move_to([-0.4, -1.0, 0])
        self.at(W(48, 3, "limitée") - 0.7, FadeIn(lm, shift=0.2 * UP), rt=0.4); self.son("thud", 0.5)
        # 49 — proportionnée sans préjudice concret démontré : un risque peut suffire
        self.vider(S(49, 1) - 0.4, rt=0.35)
        p1 = VGroup(coche(False, 0.36), tuile("Un préjudice concret démontré", GRIS, 6.0, 0.85, 25)).arrange(RIGHT, buff=0.3).move_to([0, 1.3, 0])
        p2 = VGroup(VGroup(Circle(0.36, fill_color=AMBRE, fill_opacity=1, stroke_width=0), T("!", 30, ENCRE)), tuile("Un risque, apprécié par le juge", AMBRE, 6.0, 0.85, 25)).arrange(RIGHT, buff=0.3).move_to([0, -0.6, 0])
        ps = bandeau("peut suffire, dans certaines circonstances", 22).next_to(p2, DOWN, buff=0.25)
        t49 = puce("Proportionnée, même sans préjudice démontré ?", 28).move_to([0, 2.75, 0])
        self.at(S(49, 1), FadeIn(t49, shift=0.2 * DOWN), rt=0.4); self.son("ding", 0.5)
        self.at(W(49, 1, "préjudice") - 0.6, FadeIn(p1, shift=0.2 * DOWN), rt=0.4); self.son("thud", 0.4)
        self.at(W(49, 1, "risque") - 0.5, FadeIn(p2, shift=0.2 * UP), rt=0.4); self.son("plop")
        self.at(W(49, 1, "suffire") - 0.4, FadeIn(ps, shift=0.1 * UP), rt=0.3)
        # 50 — la question ouverte : deux manières d'être neutre
        self.vider(S(50, 1) - 0.4, rt=0.35)
        q = question(["Un État neutre : jusque dans l'apparence de ceux qui le servent ?"], 28).move_to([0, 2.65, 0])
        self.at(S(50, 1), FadeIn(q, scale=0.85), rt=0.45); self.son("ding", 0.6)
        self.sursaut(S(50, 1) + 2.0, q, h=0.1)
        vA = vignette(-3.45, None, "Empêcher d'afficher", "ses convictions ?", l=6.3, h=3.7, y=-0.6, taille=25); vB = vignette(3.45, None, "Accepter des croyances", "visibles et différentes ?", l=6.3, h=3.7, y=-0.6, taille=25)
        gA = VGroup(*[institutrice(1.4, "neutre", avec=False), candidat(1.4, 3, "neutre", femme=False), candidat(1.4, 2, "neutre", femme=True)]).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).move_to([-3.45, -1.45, 0])
        iB = institutrice(1.4, "content"); hB = candidat(1.4, 3, "content", femme=False); fB = candidat(1.4, 2, "content", femme=True)
        gB = VGroup(iB, hB, fB).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).move_to([3.45, -1.45, 0])
        sB = Star(5, outer_radius=0.15, inner_radius=0.07, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2).move_to(hB[0].get_center() + [0, 0.18, 0])
        self.at(W(50, 2, "empêcher") - 0.8, FadeIn(vA, shift=0.2 * UP), FadeIn(gA), rt=0.45); self.son("plop")
        self.at(W(50, 3, "acceptant") - 0.8, FadeIn(vB, shift=0.2 * UP), FadeIn(gB), FadeIn(sB), rt=0.45); self.son("plop")
        # 51 — les deux affaires côte à côte ; concilier
        self.vider(S(51, 1) - 0.4, rt=0.35)
        iG = institutrice(1.9, "neutre").move_to([-6.1, 0.3, 0]); cG = VGroup(T("1997 · Genève", 26), T("L'enseignante : interdit en classe", 21, CREME, False)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(iG, RIGHT, buff=0.4)
        eS = eleve(1.9, "content").move_to([1.0, 0.3, 0]); cS = VGroup(T("2015 · St. Margrethen", 26), T("L'élève : autorisé", 21, CREME, False)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(eS, RIGHT, buff=0.4)
        self.at(S(51, 1), FadeIn(iG, shift=0.2 * UP), FadeIn(cG), rt=0.4); self.son("plop")
        self.at(S(51, 2), FadeIn(eS, shift=0.2 * UP), FadeIn(cS), rt=0.4); self.son("plop")
        k1 = tuile("Neutralité de l'institution", CREME, 5.0, 0.8, 24).move_to([-3.4, -1.9, 0]); k2 = tuile("Liberté des individus", MENTHE, 4.4, 0.8, 24).move_to([3.4, -1.9, 0]); kp = T("+", 44).move_to([0.1, -1.9, 0])
        self.at(W(51, 3, "neutralité") - 0.5, FadeIn(k1, shift=0.2 * UP), rt=0.35)
        self.at(W(51, 3, "liberté") - 0.4, FadeIn(kp, scale=1.5), FadeIn(k2, shift=0.2 * UP), rt=0.35); self.son("ding", 0.5)
        lc = bandeau("À concilier", 26).move_to([0.1, 2.6, 0])
        self.at(W(51, 3, "concilier") - 0.4, FadeIn(lc, scale=1.2), rt=0.35)
        # 52 — sortie (dite, ou muette si la séquence n'a pas été enregistrée)
        dit = 52 in NB; t0 = S(52, 1) if dit else temps.E(51) + 2.2
        self.vider(t0 - 0.4, rt=0.35)
        ref = puce("ATF 123 I 296", 44).move_to([0, 1.6, 0]); dt = bandeau("Liberté religieuse et neutralité de l'État · 12 novembre 1997", 22).next_to(ref, DOWN, buff=0.25)
        self.at(t0, FadeIn(ref, scale=1.2), rt=0.45); self.son("ding", 0.5)
        self.at(W(52, 1, "liberté") - 0.3 if dit else t0 + 0.8, FadeIn(dt, shift=0.1 * UP), rt=0.35)
        logo = T("L'étude du droit", 64).move_to([0, -1.0, 0]); sl = T("Les décisions qui ont façonné notre droit", 24, CREME, False).next_to(logo, DOWN, buff=0.3)
        self.at(S(52, 2) - 0.05 if dit else t0 + 1.8, FadeIn(logo, scale=0.8), rt=0.45); self.son("joie")
        self.at(W(52, 2, "décisions") - 0.3 if dit else t0 + 2.6, FadeIn(sl, shift=0.1 * UP), rt=0.35)
        self.fin()


class Fin(Sec25):
    """Écran de fin, muet, 15 s : ce qui est offert (script, fiche, licence), puis la place des éléments YouTube."""
    def construct(self):
        self.fond = Rectangle(width=17, height=10, stroke_width=0).set_fill(color=[ROUGE, ROUGE_2], opacity=1).set_sheen_direction(DOWN).move_to([0, -0.45, 0])
        self.add(self.fond); self.camera.frame.scale(1.1125).move_to([0, -0.45, 0])
        logo = T("L'étude du droit", 72).move_to([0, -0.1, 0]); self.add(logo)
        self.play(logo.animate.scale(0.5).move_to([0, 3.25, 0]), run_time=0.7)
        t = puce("Gratuit, pour aller plus loin", 30).move_to([0, 2.25, 0])

        def carte_(icone, a, b, c, x):
            f = RoundedRectangle(corner_radius=0.25, width=4.6, height=3.5, fill_color=ROUGE_3, fill_opacity=1, stroke_width=0).move_to([x, -0.35, 0])
            icone.move_to(f.get_center() + 0.85 * UP)
            tx = VGroup(T(a, 28), T(b, 20, CREME, False), T(c, 20, CREME, False)).arrange(DOWN, buff=0.14).move_to(f.get_center() + 0.8 * DOWN)
            return VGroup(f, icone, tx)
        cc = VGroup(RoundedRectangle(corner_radius=0.12, width=2.5, height=0.8, fill_color=CREME, fill_opacity=1, stroke_width=0), T("CC BY-SA 4.0", 26, ROUGE))
        c1 = carte_(dossier(1.5), "Le script complet", "et l'audit des sources,", "sur GitHub", -4.9)
        c2 = carte_(page("Fiche", ["Faits", "Réponse", "À retenir"], l=1.9, taille=13).scale(0.68), "La fiche du cours", "en PDF,", "sur letudedudroit.ch", 0)
        c3 = carte_(cc, "Un contenu libre", "à réutiliser en citant", "L'étude du droit", 4.9)
        liens = bandeau("Tous les liens sont dans la description", 24).move_to([0, -2.75, 0])
        self.play(FadeIn(t, shift=0.2 * DOWN), run_time=0.4)
        for c in (c1, c2, c3): self.play(FadeIn(c, shift=0.3 * UP), run_time=0.45); self.wait(0.75)
        self.play(FadeIn(liens, shift=0.15 * UP), run_time=0.4); self.wait(2.3)
        ligne = T("Script · Fiche · Licence CC BY-SA 4.0 : liens dans la description", 22, CREME, False).move_to([0, -3.2, 0])
        cad = RoundedRectangle(corner_radius=0.25, width=6.4, height=3.6, color=CREME, stroke_width=5).move_to([-3.3, -0.2, 0]); suiv = puce("Vidéo suivante", 26).move_to(cad.get_top())
        rond = Circle(1.25, color=CREME, stroke_width=5).move_to([3.6, 0.2, 0]); ab = bandeau("S'abonner", 24).next_to(rond, DOWN, buff=0.3)
        self.play(*[FadeOut(x, shift=0.3 * DOWN) for x in (c1, c2, c3, liens, t)], run_time=0.4)
        self.play(Create(cad), FadeIn(suiv), Create(rond), FadeIn(ab), FadeIn(ligne), run_time=0.9)
        self.wait(15.0 - self.renderer.time)
