from commun6 import *


class H(CF):
    L0, L1 = 49, 64

    def construct(self):
        self.debut(4); self.lieu0("archives"); self.chap(5, "À retenir", lieu=None)
        # 49.1 — retenons maintenant cinq éléments essentiels
        t = puce("Cinq choses à retenir", 38).move_to([0, 2.75, 0])
        self.at(S(49, 1) - 0.02, FadeIn(t, scale=0.85), rt=0.35); self.son("plop")
        # 50 à 54 — les cinq éléments, une ligne chacun
        L = [("Un membre du Conseil fédéral", "élu par le Parlement, pour un an"), ("Pas réélu l'année suivante", "la présidence revient à chacun, à tour de rôle"), ("Il dirige et représente le Conseil fédéral", "mais il garde son département"),
             ("Il décide seul dans quelques cas", "ses décisions d'urgence sont soumises au collège"), ("Ni chef de l'État, ni chef du gouvernement", "le premier parmi ses pairs")]
        rows = VGroup()
        for k, (a, b) in enumerate(L):
            n = VGroup(Circle(0.3, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 28, ROUGE))
            tx = VGroup(T(a, 26), T(b, 20, CREME, False)).arrange(DOWN, buff=0.07, aligned_edge=LEFT)
            rows.add(VGroup(n, tx).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.27, aligned_edge=LEFT).scale(1.06).move_to([0, -0.42, 0])
        for k in range(5):
            l = 50 + k
            self.at(S(l, 1) - 0.02, FadeIn(rows[k][0], scale=0.5), FadeIn(rows[k][1][0], shift=0.2 * LEFT), rt=0.3); self.son("plop", 0.8)
            self.at((S(l, 2) - 0.02) if NB[l] > 1 else (P(l, 1, 0.6)), FadeIn(rows[k][1][1], shift=0.15 * LEFT), rt=0.3)
        self.sursaut(E(54, 2) - 0.4, *[r[0] for r in rows])
        # 55.1 — terminons par un petit cas pratique
        self.vider(S(55, 1) - 0.4, rt=0.3, lieu="nuit")
        cp = puce("À vous de jouer", 44).move_to([0, 0.4, 0])
        self.at(S(55, 1) - 0.02, FadeIn(cp, scale=0.85), rt=0.35); self.son("ding", 0.6)
        # 55.2 — une nuit, une crise grave éclate
        lu = lune(1.2).move_to([5.4, 2.2, 0]); cr = VGroup(panneau_danger(1.2), bandeau("Une crise grave", 24)).arrange(DOWN, buff=0.2).move_to([-0.2, 0.6, 0])
        self.at(S(55, 2) - 0.3, cp.animate.scale(0.6).move_to([-4.9, 2.75, 0]), rt=0.3)   # la lune est dans la fenêtre du décor
        self.at(W(55, 2, "crise") - 0.4, FadeIn(cr, scale=0.6), rt=0.3); self.son("thud", 0.6)
        # 55.3 — le président de la Confédération tente de réunir le Conseil fédéral
        p = pres_a(president(1.9, "decide"), -4.9, -2.2); sg = sieges(6, 0.75, 0.2).move_to([3.0, -1.2, 0])
        self.at(S(55, 3) - 0.02, FadeIn(p, shift=0.12 * UP), cr.animate.scale(0.7).move_to([-1.9, 2.2, 0]), rt=0.35); self.son("hop")
        self.at(W(55, 3, "réunir") - 0.4, FadeIn(sg, shift=0.2 * UP), rt=0.3); self.son("plop")
        # 55.4 — c'est impossible : ses collègues sont injoignables
        qm = VGroup(*[T("?", 32, AMBRE).move_to(s_.get_center() + [0, 0.25, 0]) for s_ in sg]); li = bandeau("Injoignables", 24).next_to(sg, DOWN, buff=0.25)
        self.at(W(55, 4, "injoignables") - 0.6, LaggedStart(*[FadeIn(q_, scale=2) for q_ in qm], lag_ratio=0.06), FadeIn(li), rt=0.45); self.son("tic")
        # 56.1 — il prend alors, seul, une décision qui revient normalement au gouvernement tout entier
        dc = decision("Décision", True, "LE PRÉSIDENT, SEUL", 1.2).move_to([-2.0, -0.4, 0])
        self.at(W(56, 1, "décision") - 0.4, FadeIn(dc, scale=1.12), p.p.animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.35); self.son("thud")
        # 57.1 — le lendemain, un conseiller fédéral proteste
        self.vider(S(57, 1) - 0.4, garder=(cp,), rt=0.3, lieu="salle")
        le = puce("Le lendemain", 28).move_to([4.6, 2.75, 0]); p2 = pres_a(president(1.9, "neutre"), -4.9, -2.4); d2 = decision("Décision", True, "LE PRÉSIDENT, SEUL", 1.0).move_to([-1.9, 0.7, 0])
        cf = au_pied(membre(4, 1.9, "decide"), 3.6, -2.4)
        self.at(S(57, 1) - 0.02, FadeIn(le), FadeIn(p2), FadeIn(d2), rt=0.3)
        self.at(W(57, 1, "conseiller") - 0.4, entre(cf, LEFT), rt=0.3); self.son("hop")
        # 57.2 — selon lui, cette décision ne vaut rien : en Suisse, le gouvernement décide en collège
        b1 = bulle(["« Cette décision", "ne vaut rien. »"], 22).move_to(cf.get_top() + [-0.3, 0.75, 0])
        self.at(W(57, 2, "décision") - 0.5, FadeIn(b1, scale=0.7), cf.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35); self.son("plop")
        b2 = bandeau("« Le gouvernement décide en collège. »", 22).move_to([2.0, -2.85, 0]) if False else bandeau("« En Suisse, le gouvernement décide en collège. »", 22).move_to([0.6, 1.9, 0])
        self.at(W(57, 2, "collège") - 0.9, FadeIn(b2, shift=0.15 * UP), rt=0.3)
        # 58.1 — question : a-t-il raison ?  58.2 — et que doit faire le président, une fois le collège réuni ?
        self.vider(S(58, 1) - 0.4, garder=(cp,), rt=0.3, lieu=None)
        q1 = question(["A-t-il raison ?"], 44).move_to([0, 1.2, 0]); q2 = question(["Que doit faire le président,", "une fois le collège réuni ?"], 36).move_to([0, -1.1, 0])
        self.at(W(58, 1, "raison") - 0.5, FadeIn(q1, scale=0.85), rt=0.35); self.son("ding", 0.6)
        self.at(S(58, 2) - 0.02, FadeIn(q2, scale=0.85), rt=0.35); self.son("ding", 0.6)
        # 59.1 — écrivez votre réponse en commentaire (formule de fin reprise de l'enregistrement de l'article 36 ; le renvoi à la description s'affiche)
        self.vider(S(59, 1) - 0.4, rt=0.3)
        bc = bulle(["Votre réponse en commentaire"], 30).move_to([0, 1.5, 0])
        d2 = VGroup(bandeau("La correction", 24), bandeau("Les références juridiques", 24)).arrange(RIGHT, buff=0.35).move_to([0, -0.6, 0])
        dd = VGroup(fl([0, 0.3, 0], [0, -0.4, 0], AMBRE), puce("Dans la description", 26)).arrange(DOWN, buff=0.15).move_to([0, -2.0, 0])
        self.at(S(59, 1) - 0.02, FadeIn(bc, scale=0.8), rt=0.3); self.son("plop")
        self.at(S(59, 1) + 0.45, FadeIn(d2, shift=0.15 * UP), rt=0.25); self.son("tic")
        self.at(S(59, 1) + 0.9, FadeIn(dd, shift=0.2 * DOWN), rt=0.25)
        # 60.1 — pouce, abonnement, cloche
        self.vider(S(60, 1) - 0.4, rt=0.3)
        ics = [pouce(1.45), bouton_abo(1.25), cloche(1.5)]
        for i, x in zip(ics, (-4.4, 0.0, 4.4)): i.move_to([x, 0.5, 0])
        act = VGroup(*[VGroup(i, bandeau(n, 24).move_to([i.get_x(), -1.2, 0])) for i, n in zip(ics, ("Un pouce bleu", "S'abonner", "Activer la cloche"))])
        self.at(S(60, 1) - 0.02, FadeIn(act[0], shift=0.2 * UP), rt=0.3); self.son("plop")
        for k, m in ((1, "abonner"), (2, "cloche")):
            self.ap(W(60, 1, m) - 0.4, act[k], rt=0.3, son="plop")
        self.sursaut(W(60, 1, "prochaines"), *act)
        # 61.1 — les fiches de révision ; 61.2 et 61.3 — les articles essentiels, les schémas, les cas pratiques corrigés
        self.vider(S(61, 1) - 0.4, rt=0.3)
        tf = puce("Nos fiches de révision", 38).move_to([0, 2.4, 0])
        fs = VGroup(feuille("Fiche", ["Les articles", "essentiels"], 0.72), feuille("Fiche", ["Les schémas"], 0.72), feuille("Fiche", ["Les cas pratiques", "corrigés"], 0.72)).arrange(RIGHT, buff=0.5).move_to([0, 0.1, 0])
        etu = cit(1, 1.3, "content").move_to([-6.0, -2.1, 0]); liv = livres(0.75, "Droit suisse").next_to(etu, RIGHT, buff=0.2).align_to(etu, DOWN)
        self.at(S(61, 1) + 0.1, entre(etu), entre(liv), rt=0.3)
        self.at(W(61, 1, "fiches") - 0.5, FadeIn(tf, scale=0.85), rt=0.35); self.son("ding")
        for k, (ph, m) in enumerate(((2, "articles"), (2, "schémas"), (3, "cas"))):
            self.ap(W(61, ph, m) - 0.4, fs[k], rt=0.3, son="plop")
        # 61.4 — le lien est dans la description
        ld = VGroup(bandeau("Le lien est dans la description", 28), fl([0, 0.3, 0], [0, -0.45, 0], AMBRE)).arrange(DOWN, buff=0.15).move_to([0, -2.0, 0])
        self.at(S(61, 4) - 0.02, FadeIn(ld, shift=0.2 * DOWN), rt=0.35)
        # 62.1 — partager la vidéo
        self.vider(S(62, 1) - 0.4, rt=0.3)
        b = tuile("Partager la vidéo", CREME, 6.4, 1.2, 30).move_to([0, 1.2, 0]); g2 = groupe(2, 1.5, "content", 1).move_to([0, -1.0, 0])
        self.at(S(62, 1) - 0.02, entre(g2[0]), rt=0.3); self.son("hop", 0.6)
        self.ap(W(62, 1, "partager") - 0.4, b, rt=0.3, son="plop")
        self.at(W(62, 1, "quelqu") - 0.3, entre(g2[1]), rt=0.3)
        # 63.1 — à bientôt
        self.vider(S(63, 1) - 0.4, rt=0.3)
        sy = symbole(0.8).move_to([0, 1.15, 0]); nom = T("L’étude du droit", 60, WHITE).move_to([0, -1.2, 0])
        self.at(S(63, 1) - 0.02, FadeIn(sy, scale=0.8), FadeIn(nom, shift=0.15 * UP), rt=0.4); self.son("marque", 1.0)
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
