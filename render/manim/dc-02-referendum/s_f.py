from briques import *
from s_c import remplir


class F1(Ini):
    L0, L1 = 53, 64

    def construct(self):
        self.debut(2); self.chap(3, "La votation")
        pc = parcours(3); self.add(pc)
        o53 = VGroup(pile_listes(3, 0.7), tampon_vert("ABOUTI", 34)).arrange(RIGHT, buff=0.6).move_to([0, 0.3, 0])
        self.at(S(53, 1) + 0.1, entre(o53[0]), rt=0.3); self.at(W(53, 1, "abouti") - 0.4, FadeIn(o53[1], scale=1.8), rt=0.25); self.son("thud", 0.6)
        self.at(S(54, 1) - 0.35, FadeOut(o53, shift=0.2 * UP), *pc.aller(4), rt=0.25)
        # 54.1 — les électeurs reçoivent les documents de votation et se prononcent sur l'acte
        el = groupe(4, 1.4, "neutre", 1).move_to([-4.8, -0.2, 0]); lel = sous(el, "Les électeurs", 22)
        en = enveloppe(1.2).move_to([-0.6, 0.9, 0]); len_ = sous(en, "Les documents de votation", 20)
        ac = la_loi(0.6).move_to([4.6, 0.6, 0]); u = urne(1.0).next_to(ac, DOWN, buff=0.3)
        self.at(W(54, 1, "électeurs") - 0.4, LaggedStart(*[entre(b) for b in el], lag_ratio=0.1), FadeIn(lel), rt=0.45)
        self.at(W(54, 1, "documents") - 0.4, entre(en, DOWN), FadeIn(len_), rt=0.3); self.son("plop")
        evs = VGroup(*[enveloppe(0.45).move_to(en) for _ in el]); self.add(evs)
        self.play(LaggedStart(*[e_.animate(path_arc=0.6).move_to(b.get_top() + 0.3 * UP) for e_, b in zip(evs, el)], lag_ratio=0.15), run_time=0.8); self.son("hop", 0.6)
        self.at(W(54, 1, "prononcer") - 0.4, entre(ac, LEFT), entre(u, LEFT), FadeOut(evs), rt=0.35); self.son("hop")
        self.play(glisser_bulletins(u, list(el), lag=0.12), run_time=1.0)
        # 55.1 — la question : acceptez-vous la modification ?
        self.vider(S(55, 1) - 0.4, garder=(pc,), rt=0.3)
        q = question(["Acceptez-vous", "la modification de la loi ?"], 32, 8.0).move_to([0, 1.25, 0])
        bs = VGroup(bulletin("OUI", 1.3), bulletin("NON", 1.3)).arrange(RIGHT, buff=1.2).move_to([0, -1.0, 0])
        self.at(W(55, 1, "question") - 0.3, FadeIn(q, scale=0.85), rt=0.35); self.son("plop")
        self.at(W(55, 1, "acceptent") - 0.4, entre(bs[0]), rt=0.25); self.at(W(55, 1, "non") - 0.3, entre(bs[1]), rt=0.25); self.son("tic")
        # 56.1 — majorité des suffrages valables favorable : accepté
        self.at(S(56, 1) - 0.4, FadeOut(q), bs[0].animate.move_to([-4.6, 1.0, 0]), bs[1].animate.set_opacity(0.35).move_to([-4.6, -1.3, 0]), rt=0.35)
        bo = barre_h(5.2, 0.7, VERT_OK).move_to([-2.9, 1.0, 0], aligned_edge=LEFT); lo = T("Majorité de oui", 28).next_to(bo, RIGHT, buff=0.25)
        ta = VGroup(RoundedRectangle(corner_radius=0.1, width=4.0, height=0.9, color=VERT_OK, stroke_width=7, fill_color=CREME, fill_opacity=1), T("ACCEPTÉ", 36, VERT_OK)).rotate(-0.06).move_to([4.6, -0.3, 0])
        self.at(W(56, 1, "majorité") - 0.3, GrowFromEdge(bo, LEFT), FadeIn(lo), rt=0.45); self.son("ding")
        self.at(W(56, 1, "accepté") - 0.3, FadeIn(ta, scale=1.7), *pc.aller(5), rt=0.25); self.son("thud", 0.6)
        # 57.1 — majorité de non : refusé, l'acte n'entre pas en vigueur
        bn = barre_h(5.2, 0.7, ROUGE_4).move_to([-2.9, -1.3, 0], aligned_edge=LEFT).set_stroke(CREME, 2); ln = T("Majorité de non", 28).next_to(bn, RIGHT, buff=0.25)
        tr = tampon("REFUSÉ", 34).move_to([4.6, -2.35, 0])
        self.at(S(57, 1) - 0.3, VGroup(bs[0], bo, lo, ta).animate.set_opacity(0.35), bs[1].animate.set_opacity(1), rt=0.3)
        self.at(W(57, 1, "rejette") - 0.4, GrowFromEdge(bn, LEFT), FadeIn(ln), rt=0.4); self.son("tic")
        self.at(W(57, 1, "refusé") - 0.3, FadeIn(tr, scale=1.7), *pc.aller(4), rt=0.25); self.son("thud", 0.6)
        pn_ = pastille_non(pc.st[5], 0.2); self.play(FadeIn(pn_, scale=1.8), run_time=0.2)
        nv = bandeau("Il n'entre pas en vigueur", 24).move_to([-1.0, -2.35, 0]); self.at(P(57, 1, 0.78), FadeIn(nv, shift=0.1 * UP), rt=0.3)
        # 58.1 — différence essentielle : au référendum facultatif, la majorité du peuple suffit
        self.vider(S(58, 1) - 0.4, rt=0.3)
        tt = puce("Référendum facultatif fédéral", 36).move_to([0, 2.7, 0])
        pe = groupe(6, 1.25, "content").move_to([-3.6, -0.1, 0]); sp = VGroup(coche(True, 0.36), puce("La majorité du peuple suffit", 28)).arrange(RIGHT, buff=0.2).next_to(pe, DOWN, buff=0.3)
        k58 = VGroup(constit(None, 0.5), T("≠", 54), loi_f("Loi", "", 0.5)).arrange(RIGHT, buff=0.4).move_to([0, 0.4, 0])
        self.at(S(58, 1) + 0.1, LaggedStart(*[FadeIn(m, scale=0.7) for m in k58], lag_ratio=0.3), rt=0.7); self.son("tic")
        self.at(W(58, 1, "référendum") - 0.5, FadeOut(k58), FadeIn(tt, scale=0.85), rt=0.35)
        self.at(W(58, 1, "majorité") - 0.4, LaggedStart(*[entre(b) for b in pe], lag_ratio=0.08), rt=0.4); self.at(W(58, 1, "suffit") - 0.3, FadeIn(sp, scale=0.85), rt=0.3); self.son("ding")
        # 59.1 — pas besoin de la majorité des cantons
        ca = carte_ch(4.2).move_to([3.9, 0.2, 0]); lca = bandeau("Majorité des cantons : pas nécessaire", 22).move_to([3.9, -1.75, 0])
        self.at(W(59, 1, "nécessaire") - 0.4, FadeIn(ca, scale=0.85), rt=0.3)
        bx = barre_x(Square(2.2).move_to(ca), 10); self.at(W(59, 1, "cantons") - 0.5, Create(bx), ca.animate.set_opacity(0.5), FadeIn(lca), rt=0.35); self.son("tic")
        ar = article("Art. 142 al. 1 de la Constitution", 20).move_to([0, -2.72, 0])
        # 60.1 — une loi acceptée par 52 % des votants mais rejetée dans une majorité de cantons
        self.vider(S(60, 1) - 0.4, rt=0.3)
        im = puce("Imaginons…", 34).move_to([0, 2.75, 0])
        L = 5.6; x0 = -6.4
        b1 = barre_h(L * 0.52, 0.65, VERT_OK).move_to([x0, 0.9, 0], aligned_edge=LEFT); b2 = barre_h(L * 0.48, 0.65, ROUGE_4).move_to([x0, 0.05, 0], aligned_edge=LEFT)
        p1 = T("52 % de oui", 30).next_to(b1, RIGHT, buff=0.2); lp = bandeau("Les votants", 22).move_to([x0 + 0.9, 1.75, 0])
        vx = carte_ch(4.1).move_to([3.7, 0.15, 0]); lc = bandeau("Une majorité de cantons : non", 22).move_to([3.7, 1.95, 0])
        OUI_ = [1, 2, 22, 25, 24, 10, 26, 21, 23, 12, 13]; NON_ = [n for n in vx.c if n not in OUI_]      # exemple fictif : 9 cantons et 2 demi-cantons disent oui (10 voix), les autres non (13 voix)
        self.at(S(60, 1) - 0.02, FadeIn(im, scale=0.85), rt=0.3)
        self.at(W(60, 1, "cinquante") - 0.4, FadeIn(lp), GrowFromEdge(b1, LEFT), GrowFromEdge(b2, LEFT), FadeIn(p1), rt=0.5); self.son("ding")
        self.at(W(60, 1, "rejetée") - 0.5, FadeIn(vx, scale=0.9), rt=0.3); self.play(colorer_cantons(vx, OUI_, NON_, 0.04), FadeIn(lc), run_time=0.9); self.son("hop", 0.6)
        fx_ = T("Exemple fictif", 16, CREME, False).set_opacity(0.85).next_to(vx, DOWN, buff=0.05); self.add(fx_)
        # 61.1 — au référendum facultatif : acceptée quand même
        r1 = VGroup(bandeau("Loi · référendum facultatif", 22), VGroup(RoundedRectangle(corner_radius=0.1, width=3.6, height=0.8, color=VERT_OK, stroke_width=6, fill_color=CREME, fill_opacity=1), T("ACCEPTÉE", 30, VERT_OK))).arrange(RIGHT, buff=0.3).move_to([-2.95, -1.25, 0])
        self.at(W(61, 1, "facultatif") - 0.5, FadeIn(r1[0], shift=0.15 * UP), rt=0.3)
        self.at(W(61, 1, "acceptée") - 0.3, FadeIn(r1[1], scale=1.5), rt=0.25); self.son("thud", 0.6)
        self.sursaut(W(61, 1, "seule"), b1, p1)
        # 62.1 — une révision de la Constitution, à la double majorité, pourrait échouer
        r2 = VGroup(bandeau("Constitution · double majorité", 22), tampon("REJETÉE", 28)).arrange(RIGHT, buff=0.3).move_to([-2.95, -2.3, 0])
        self.at(W(62, 1, "révision") - 0.4, FadeIn(r2[0], shift=0.15 * UP), rt=0.3)
        self.at(W(62, 1, "échouer") - 0.4, FadeIn(r2[1], scale=1.5), rt=0.25); self.son("thud", 0.6)
        # 63.1 — une distinction essentielle des droits politiques
        self.sursaut(P(63, 1, 0.3), r1, r2)
        self.sursaut(P(63, 1, 0.8), vx)
        self.fin()
