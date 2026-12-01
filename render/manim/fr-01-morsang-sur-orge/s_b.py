from base import *


class B(Sec25):
    L0, L1 = 4, 8

    def construct(self):
        self.debut(0); self.chapitre(0, "Les faits", 1)
        # 4.1 — 1991, Morsang-sur-Orge, dans l'Essonne, au sud de Paris
        cal = date_fr("Année", "1991").scale(0.85).move_to([-6.0, 2.4, 0])
        self.at(W(4, 1, "mille") - 0.3, FadeIn(cal, shift=0.3 * DOWN), rt=0.4); self.son("ding", 0.5)
        ca = reperes(carte_france(0.55)).move_to([-2.6, -0.55, 0]); lch = T("Suisse", 18, CREME, False).next_to(ca.ch, RIGHT, buff=0.08)
        self.at(W(4, 1, "mor") - 0.6, FadeIn(ca, shift=0.2 * UP), FadeIn(lch), rt=0.45)
        pp = ca.paris.get_center()
        et = Star(5, outer_radius=0.13, inner_radius=0.06, fill_color=ROUGE, fill_opacity=1, stroke_width=0).move_to(pp)
        # loupe sur la région parisienne : Paris en haut, Morsang-sur-Orge au sud (coordonnées réelles, échelle agrandie)
        zc = np.array([3.9, -0.3, 0]); R_ = 2.4
        rond = Circle(R_, fill_color=CREME, fill_opacity=1, stroke_color=CREME, stroke_width=6).move_to(zc)
        # Paris → Morsang-sur-Orge : presque plein sud (coordonnées réelles), distance agrandie dans la loupe
        d = projette(*MORSANG, 1.0) - projette(*PARIS, 1.0); d = d / np.linalg.norm(d)
        p1 = zc + 0.75 * UP; p2 = p1 + 1.6 * d
        sp_ = Star(5, outer_radius=0.24, inner_radius=0.11, fill_color=ROUGE, fill_opacity=1, stroke_width=0).move_to(p1)
        lp_ = T("Paris", 26, ENCRE).next_to(sp_, UP, buff=0.12)
        dm_ = Dot(p2, radius=0.16, color=BLEU_FR); lm_ = T("Morsang-sur-Orge", 22, ENCRE).next_to(dm_, DOWN, buff=0.15)
        le = T("Essonne", 20, BLEU_3, False).next_to(lm_, DOWN, buff=0.12)
        fl = Arrow(p1 + 0.25 * DOWN, p2 + 0.22 * UP, color=ENCRE, buff=0.02, stroke_width=5, max_tip_length_to_length_ratio=0.25)
        ls = T("au sud", 20, ENCRE, False).next_to(fl, RIGHT, buff=0.15)
        lien = DashedLine(pp, rond.point_at_angle(PI * 0.95), color=CREME, stroke_width=3, dash_length=0.1)
        self.at(W(4, 1, "mor") - 0.2, FadeIn(et, scale=3), Create(lien), FadeIn(rond, scale=0.3), rt=0.5)
        self.play(FadeIn(sp_, scale=2), FadeIn(lp_), FadeIn(dm_, scale=2), FadeIn(lm_), run_time=0.4); self.son("plop")
        self.at(W(4, 1, "Essonne") - 0.3, FadeIn(le, shift=0.1 * UP), rt=0.3)
        self.at(W(4, 1, "sud") - 0.3, GrowArrow(fl), FadeIn(ls), Indicate(dm_, color=ROUGE_FR, scale_factor=1.6), rt=0.5)
        # 4.2 — une discothèque, l'Embassy Club ; une attraction ; des spectateurs (rien de l'attraction elle-même)
        self.vider(S(4, 2) - 0.35, rt=0.35)
        di = discotheque(1.35).move_to([-3.4, 1.15, 0])
        self.at(S(4, 2), FadeIn(di, shift=0.3 * UP), rt=0.45); self.son("joie", 0.6)
        af = affiche(1.0).move_to([5.3, 1.45, 0]); la = bandeau("Une attraction", 22).next_to(af, DOWN, buff=0.15)
        self.at(W(4, 2, "attraction") - 0.3, FadeIn(af, shift=0.2 * DOWN), FadeIn(la), rt=0.4); self.son("plop")
        pa = participant(1.45, "neutre").move_to([-0.9, -1.5, 0]); lpa = bandeau("Une personne de petite taille", 20).next_to(pa, DOWN, buff=0.15)
        self.at(W(4, 2, "personne") - 0.3, FadeIn(pa, shift=0.2 * UP), FadeIn(lpa), rt=0.4)
        # le lancer lui-même (demande de l'autrice, 1er décembre 2026) : des spectateurs projettent le participant, casqué, vers un tapis
        sp = spectateurs(4, 1.5).move_to([-4.3, -1.35, 0]); lsp = bandeau("Des spectateurs", 20).next_to(sp, DOWN, buff=0.15)
        tp = tapis(2.6).move_to([3.3, -2.2, 0])
        self.at(W(4, 2, "doit") - 0.3, LaggedStart(*[FadeIn(b, shift=0.3 * RIGHT) for b in sp], lag_ratio=0.1), FadeIn(tp, shift=0.2 * UP), rt=0.5); self.son("hop", 0.5)
        pa.clear_updaters(); humeur(pa, "content")
        bras = VGroup(*[Line(b[1].get_center() + [0.2, -0.45, 0], b[1].get_center() + [0.65, 0.05, 0], color=ENCRE, stroke_width=8).set_cap_style(CapStyleType.ROUND) for b in sp[3:]])
        self.at(W(4, 2, "projetée") - 0.2, pa.animate.shift(0.5 * LEFT + 0.25 * UP), FadeOut(lpa), rt=0.25)
        cq = casque(0.52).move_to(pa[1].get_top() + 0.03 * UP); self.add(cq)
        vol = VGroup(pa, cq); A_ = vol.get_center(); Bz = np.array([3.2, -1.22, 0]); C_ = np.array([1.0, 4.3, 0]); vol.ang = 0.0
        tr = DashedVMobject(VMobject(stroke_color=CREME, stroke_width=5).set_points_smoothly([(1 - t) ** 2 * A_ + 2 * t * (1 - t) * C_ + t ** 2 * Bz for t in np.linspace(0.06, 0.9, 24)]), num_dashes=18, dashed_ratio=0.55).set_opacity(0.8)

        def voler(m, a):
            p = (1 - a) ** 2 * A_ + 2 * a * (1 - a) * C_ + a ** 2 * Bz; g = -TAU * a          # un tour complet : il retombe debout
            m.rotate(g - m.ang); m.ang = g; m.move_to(p)
        self.add(bras); self.son("hop", 0.7)
        self.play(UpdateFromAlphaFunc(vol, voler, rate_func=linear), Create(tr, rate_func=linear), Succession(Wait(0.7), FadeIn(lsp, run_time=0.3)), run_time=1.5); self.son("thud", 0.35)
        self.play(vol.animate(rate_func=there_and_back).shift(0.16 * UP), FadeOut(bras), run_time=0.3)
        bv = bulle(["Bravo !"], 22).move_to([-1.35, -0.85, 0])
        for b in sp: humeur(b, "content")
        self.play(FadeIn(bv, scale=0.5), *[b.animate(rate_func=there_and_back).shift(0.14 * UP) for b in sp], run_time=0.35); self.son("joie", 0.5)
        # 5.1 — la personne concernée : nommée une seule fois
        self.vider(S(5, 1) - 0.35, rt=0.35)
        pa = participant(1.75, "neutre").move_to([-2.6, -0.85, 0])
        nm = puce("Manuel Wackenheim", 34).move_to([-2.6, 1.55, 0])
        self.at(S(5, 1), FadeIn(pa, shift=0.3 * UP), rt=0.4)
        self.at(W(5, 1, "Manuel") - 0.3, FadeIn(nm, scale=1.2), rt=0.4); self.son("ding", 0.5)
        # 5.2 — il participe contre rémunération : l'organisateur lui remet contrat et argent
        og = organisateur(1.95, "content").move_to([3.4, -0.7, 0]); lo = bandeau("La société organisatrice", 20).next_to(og, DOWN, buff=0.15)
        self.at(S(5, 2) - 0.05, FadeIn(og, shift=0.3 * LEFT), FadeIn(lo), rt=0.4)
        ct = contrat(0.95).move_to(main_de(og, -1) + 0.3 * UP); self.add(ct)
        self.at(W(5, 2, "participe") - 0.2, donner(ct, main_de(pa, 1) + [1.0, 0.35, 0], 0.5, 0.55), rt=0.55); self.son("hop", 0.5)
        pc = piece_fr(0.75).move_to(main_de(og, -1)); self.add(pc)
        self.at(W(5, 2, "rémunération") - 0.4, donner(pc, main_de(pa, 1) + [1.0, -0.95, 0], 0.4, 0.5), rt=0.5); self.son("ding", 0.4)
        lr = bandeau("Contre rémunération", 22).move_to([-0.45, -2.45, 0])
        self.play(FadeIn(lr, shift=0.1 * UP), run_time=0.3)
        # 5.3 — pas de contrainte contre sa volonté
        self.jusqua(S(5, 3) - 0.3)
        ch = chaine(1.4).move_to([0.5, 1.55, 0]); xc = coche(False, 0.42).move_to(ch.get_right() + 0.45 * RIGHT)
        self.play(FadeOut(nm, shift=0.3 * UP), FadeOut(lr), run_time=0.3)
        bu = bulle(["J'accepte"], 24).next_to(pa, UP, buff=0.3).shift(1.1 * LEFT)
        self.at(W(5, 3, "essentielle") - 0.3, FadeIn(bu, scale=0.5), rt=0.35); self.son("plop")
        self.at(W(5, 3, "contrainte") - 0.4, FadeIn(ch, shift=0.2 * DOWN), rt=0.35)
        self.play(FadeIn(xc, scale=2), ch.animate.set_opacity(0.45), run_time=0.35); self.son("thud", 0.6)
        lv = bandeau("Pas de contrainte contre sa volonté", 22).move_to([0.5, 2.45, 0])
        self.at(W(5, 3, "volonté") - 0.4, FadeIn(lv, shift=0.1 * UP), rt=0.35)
        humeur(pa, "content")
        # 6.1 — des mesures de sécurité : casque et tapis
        self.vider(S(6, 1) - 0.35, garder=(pa, og), rt=0.35)
        cq = casque(1.05).move_to(main_de(og, -1) + 0.3 * UP); self.add(cq)
        self.at(W(6, 1, "mesures") - 0.3, donner(cq, pa[1].get_top() + 0.33 * UP, 0.6, 0.6), rt=0.6); self.son("hop", 0.5)
        tp = tapis(3.0).move_to([-2.6, -2.05, 0]); lm = bandeau("Des mesures de sécurité", 22).move_to([0.4, 1.6, 0])
        self.at(W(6, 1, "protéger") - 0.4, FadeIn(tp, shift=0.2 * UP), FadeIn(lm, shift=0.1 * DOWN), rt=0.4); self.son("plop")
        # 6.2 — accepté + précautions = admissible ?
        self.jusqua(S(6, 2) - 0.3)
        self.play(*[FadeOut(x, shift=0.3 * UP) for x in (pa, og, cq, tp, lm)], run_time=0.35)
        def bloc(ic, txt):
            return VGroup(ic, T(txt, 24)).arrange(DOWN, buff=0.25)
        b1 = bloc(contrat(1.2), "Accepté"); b2 = bloc(casque(1.4), "Organisé avec précautions")
        b3 = VGroup(VGroup(Circle(0.75, fill_color=AMBRE, fill_opacity=1, stroke_width=0), T("?", 64, ENCRE)), T("Juridiquement admissible", 24)).arrange(DOWN, buff=0.25)
        plus = T("+", 64); egal = T("=", 64)
        eq = VGroup(b1, plus, b2, egal, b3).arrange(RIGHT, buff=0.45).move_to([0, 0.1, 0])
        self.at(S(6, 2), FadeIn(b1, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(W(6, 2, "précautions") - 0.4, FadeIn(plus), FadeIn(b2, shift=0.2 * UP), rt=0.35); self.son("plop")
        self.at(W(6, 2, "suffit") - 0.3, FadeIn(egal), FadeIn(b3, scale=0.5), rt=0.4); self.son("ding", 0.5)
        self.at(W(6, 2, "admissible") - 0.2, Indicate(b3[0], color=AMBRE, scale_factor=1.15), rt=0.5)
        # 7.1 — 25 octobre 1991 : le maire prend un arrêté interdisant le spectacle du jour même
        self.vider(S(7, 1) - 0.4, rt=0.35)
        cal = date_fr("25 octobre", "1991").scale(0.85).move_to([-6.0, 2.35, 0])
        mi = mairie(1.05).move_to([-3.4, 0.55, 0]); mr = maire(1.85, "decide").move_to([-0.9, -0.75, 0])
        self.at(S(7, 1) - 0.05, FadeIn(cal, shift=0.3 * DOWN), FadeIn(mi, shift=0.2 * UP), rt=0.4); self.son("ding", 0.6)
        self.at(W(7, 1, "maire") - 0.3, FadeIn(mr, shift=0.2 * UP), rt=0.4)
        af = affiche(1.05).move_to([4.6, 1.0, 0]); lj = bandeau("Le jour même", 20).next_to(af, DOWN, buff=0.15)
        ar = decision("INTERDIT", False, "ARRÊTÉ DU MAIRE", 1.0).move_to(main_de(mr, 1) + [1.7, 1.0, 0])
        self.at(W(7, 1, "arrêt") - 0.3, FadeIn(ar, scale=0.4), rt=0.35); self.son("thud", 0.6)
        self.at(W(7, 1, "spectacle") - 0.3, FadeIn(af, shift=0.2 * LEFT), rt=0.35)
        self.play(donner(ar, af.get_center() + 3.0 * LEFT + 0.2 * DOWN, 0.4, 0.5))
        tq = tampon("INTERDIT", 26).rotate(-0.1)
        self.at(W(7, 1, "jour") - 0.3, *tamponner(self, tq, af.get_center() + 0.1 * DOWN, mr), FadeIn(lj), rt=0.35); self.son("thud", 0.8)
        # 7.2 — il se fonde sur ses pouvoirs de police municipale
        ip = insigne_police(1.25).move_to([0.4, -2.35, 0])
        self.at(W(7, 2, "pouvoirs") - 0.4, FadeIn(ip, shift=0.2 * UP), rt=0.4); self.son("plop")
        bq = baguette(mr, ip.get_top() + 0.1 * UP + 0.4 * LEFT)
        self.play(Create(bq), Indicate(ip[0], color=OR_S, scale_factor=1.25), run_time=0.5)
        self.fin()
