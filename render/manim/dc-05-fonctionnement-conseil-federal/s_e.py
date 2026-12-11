from commun5 import *


def decompte(o, n, a):
    """Le décompte d'un vote : trois pastilles avec leur nombre (les nombres sont ceux du script)."""
    def un(mot, k, c, tc=WHITE):
        return VGroup(RoundedRectangle(corner_radius=0.12, width=2.9, height=0.75, fill_color=c, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5), T(f"{mot} : {k}", 24, tc))
    return VGroup(un("Oui", o, VERT, ENCRE), un("Non", n, ROUGE_2), un("Abstention", a, GRIS, ENCRE)).arrange(RIGHT, buff=0.3)


class Ee(CF):
    L0, L1 = 30, 38

    def construct(self):
        self.debut(2); self.chap(3, "Décider ensemble")
        # 30.1 — passons au second principe : le Conseil fédéral décide en collège
        tb = table7(0, 0.1, 1.0, "content", 2.9, 1.15); tp = puce("Le collège décide", 32).move_to([0, 2.6, 0])
        self.at(S(30, 1) - 0.02, FadeIn(tp, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(30, 1, "collège") - 0.5, FadeIn(tb.t), LaggedStart(*[entre(b) for b in tb.m], lag_ratio=0.05), rt=0.5); self.son("hop")
        # 30.2 — chaque département prépare ses dossiers
        ds = VGroup(*[dossier(0.42).move_to(tb.m[k].get_center() + [0, 1.0, 0]) for k in range(7)])
        self.at(W(30, 2, "prépare") - 0.3, LaggedStart(*[FadeIn(d, shift=0.2 * DOWN) for d in ds], lag_ratio=0.06), rt=0.6); self.son("plop")
        # 30.3 — mais les affaires importantes sont tranchées par le collège
        gd = dossier(0.9).move_to([0, -0.35, 0]); ai = bandeau("Les affaires importantes", 24).move_to([0, -2.6, 0])
        self.at(W(30, 3, "importantes") - 0.5, FadeOut(ds), FadeIn(gd, scale=0.6), FadeIn(ai, shift=0.15 * UP), rt=0.35); self.son("ding")
        self.sursaut(W(30, 3, "collège") - 0.2, *tb.m, h=0.1)
        # 31.1 — le gouvernement se réunit, en règle générale, une fois par semaine
        self.at(S(31, 1) - 0.3, FadeOut(VGroup(ai, tp)), rt=0.25)
        sem = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.62, height=0.62, fill_color=CREME if k != 2 else AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2) for k in range(7)]).arrange(RIGHT, buff=0.1).move_to([-4.6, 2.5, 0])
        ls = T("Une fois par semaine", 22, CREME).next_to(sem, DOWN, buff=0.15)
        self.at(W(31, 1, "fois") - 0.5, FadeIn(sem, shift=0.15 * DOWN), FadeIn(ls), rt=0.3); self.son("tic")
        # 31.2 — le président de la Confédération dirige la séance
        ins = VGroup(RoundedRectangle(corner_radius=0.14, width=2.2, height=0.5, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), T("Présidence", 18, ENCRE)).move_to(tb.m[3].get_top() + [0, 0.45, 0])
        self.at(W(31, 2, "président") - 0.3, FadeIn(ins, shift=0.2 * DOWN), tb.m[3].animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35); self.son("plop")
        # 31.3 — et les délibérations ne sont pas publiques
        cd = cadenas(0.9).move_to([4.6, 2.4, 0]); lc = VGroup(T("Délibérations", 22, CREME), T("non publiques", 22, CREME)).arrange(DOWN, buff=0.06).move_to([4.6, 1.35, 0])
        self.at(W(31, 3, "pas") - 0.4, FadeIn(cd, scale=0.6), FadeIn(lc), rt=0.3); self.son("thud", 0.5)
        # 32.1 — avant d'être tranchée par le Conseil fédéral, une affaire est soumise à ses membres
        self.vider(S(32, 1) - 0.4, rt=0.3)
        src = au_pied(membre(0, 1.5, "content"), -5.2, -1.6); af = feuille("Proposition", ["Une affaire"], 0.5).move_to([-3.4, 0.3, 0])
        six = VGroup(*[membre(k, 1.0, "neutre") for k in range(1, 7)]).arrange(RIGHT, buff=0.3, aligned_edge=DOWN).move_to([2.6, -1.6, 0])
        self.at(S(32, 1) - 0.02, entre(src), FadeIn(af, scale=0.8), FadeIn(six, shift=0.15 * UP), rt=0.35); self.son("plop")
        cop = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.34, height=0.44, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2).move_to(af) for _ in range(6)])
        self.at(W(32, 1, "soumise") - 0.4, LaggedStart(*[c.animate.move_to(six[k].get_top() + [0, 0.5, 0]) for k, c in enumerate(cop)], lag_ratio=0.08), rt=0.8); self.son("hop")
        # 32.2 — c'est la procédure de co-rapport
        cr = puce("Le co-rapport", 32).move_to([1.5, 2.5, 0]); a15 = article("Art. 15 LOGA", 22).move_to([5.3, 2.5, 0])
        self.at(W(32, 2, "co") - 0.4, FadeIn(cr, scale=0.85), FadeIn(a15), rt=0.3); self.son("ding"); humeur(six, "content")
        # 32.3 — elle prépare la décision ; 32.4 — le collège peut ensuite se concentrer sur l'essentiel (coupe de voix : reprise de l'autrice)
        es = bandeau("Le collège se concentre sur l'essentiel", 24).move_to([1.6, 1.3, 0])
        self.at(S(32, 3) - 0.02, LaggedStart(*[c.animate(rate_func=there_and_back).shift(0.12 * UP) for c in cop], lag_ratio=0.08), rt=0.5)
        self.at(S(32, 4) + 0.1, FadeIn(es, shift=0.15 * UP), rt=0.3); self.son("tic")
        # 33.1 — pour décider valablement, quatre membres au moins doivent être présents
        self.vider(S(33, 1) - 0.4, rt=0.3)
        xs = [-5.4 + 1.8 * k for k in range(7)]
        m7 = VGroup(*[au_pied(membre(k, 1.3, "content"), xs[k], -1.6) for k in range(7)])
        q4 = VGroup(T("4", 76, AMBRE), T("présents au moins", 26, CREME)).arrange(RIGHT, buff=0.3).move_to([0, 2.3, 0]); a19 = article("Art. 19 LOGA", 22).move_to([5.6, 2.5, 0])
        self.at(S(33, 1) - 0.02, LaggedStart(*[entre(b) for b in m7], lag_ratio=0.04), rt=0.4); self.son("plop")
        self.at(W(33, 1, "quatre") - 0.4, FadeIn(q4, scale=0.8), FadeIn(a19), *[m.animate.set_opacity(0.3) for m in m7[4:]], rt=0.35); self.son("ding")
        # 34.1 — la décision se prend à la majorité des voix ; 34.2 — l'abstention est permise ; 34.3 — au moins trois voix
        self.at(S(34, 1) - 0.35, FadeOut(q4), *[m.animate.set_opacity(1) for m in m7[4:]], rt=0.3)
        r1 = tuile("À la majorité des voix", CREME, 4.6, 0.72, 23).move_to([-4.3, 2.3, 0]); r2 = tuile("Abstention permise", CREME, 3.9, 0.72, 23).move_to([0.3, 2.3, 0])
        r3 = VGroup(RoundedRectangle(corner_radius=0.12, width=4.0, height=0.72, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5), T("Au moins 3 voix", 24, ENCRE)).move_to([-1.9, 1.3, 0])
        self.at(W(34, 1, "majorité") - 0.4, FadeIn(r1, shift=0.15 * DOWN), rt=0.3); self.son("plop")
        self.at(W(34, 2, "abstention") - 0.3, FadeIn(r2, shift=0.15 * DOWN), rt=0.3); self.son("plop")
        self.at(W(34, 3, "trois") - 0.5, FadeIn(r3, scale=0.8), rt=0.3); self.son("thud", 0.6)
        # 35 — un exemple : sept présents ; trois oui, deux non, deux abstentions ; acceptée par trois voix contre deux
        self.at(S(35, 1) - 0.35, FadeOut(VGroup(r1, r2, a19)), r3.animate.scale(0.8).move_to([5.3, 2.55, 0]), rt=0.3)
        ex = puce("Exemple fictif", 26).move_to([-5.2, 2.55, 0])
        self.at(S(35, 1) - 0.02, FadeIn(ex, scale=0.85), rt=0.25); self.son("tic")
        self.sursaut(W(35, 2, "sept") - 0.2, *m7, h=0.1)
        vs = [vote(m7[k].get_top() + [0, 0.45, 0], w) for k, w in enumerate(("Oui", "Oui", "Oui", "Non", "Non", "—", "—"))]
        self.at(S(35, 3) - 0.3, LaggedStart(*[FadeIn(v, shift=0.2 * UP) for v in vs[:3]], lag_ratio=0.1), rt=0.35); self.son("plop")
        self.at(W(35, 3, "deux") - 0.3, LaggedStart(*[FadeIn(v, shift=0.2 * UP) for v in vs[3:5]], lag_ratio=0.1), rt=0.3); self.son("plop")
        self.at(P(35, 3, 0.68) - 0.2, LaggedStart(*[FadeIn(v, shift=0.2 * UP) for v in vs[5:]], lag_ratio=0.1), rt=0.35); self.son("plop")
        dc = decompte(3, 2, 2).move_to([0, 1.35, 0]); ok = tampon_vert("Acceptée", 26).move_to([0, 2.5, 0])
        self.at(S(35, 4) - 0.02, FadeIn(dc, shift=0.15 * DOWN), rt=0.3)
        self.at(W(35, 4, "acceptée") - 0.3, FadeIn(ok, scale=1.6), rt=0.25); self.son("ding")
        # 36 — autre exemple : quatre présents ; deux oui, un non, une abstention ; deux voix seulement : aucune décision
        self.at(S(36, 1) - 0.35, FadeOut(VGroup(dc, ok, *vs)), rt=0.3)
        self.at(W(36, 2, "quatre") - 0.4, *[FadeOut(m, shift=0.3 * DOWN) for m in m7[4:]], rt=0.35); self.son("hop")
        v2 = [vote(m7[k].get_top() + [0, 0.45, 0], w) for k, w in enumerate(("Oui", "Oui", "Non", "—"))]
        self.at(S(36, 3) - 0.3, LaggedStart(*[FadeIn(v, shift=0.2 * UP) for v in v2[:2]], lag_ratio=0.1), rt=0.3); self.son("plop")
        self.at(W(36, 3, "non") - 0.4, FadeIn(v2[2], shift=0.2 * UP), rt=0.25); self.son("plop")
        self.at(P(36, 3, 0.72) - 0.1, FadeIn(v2[3], shift=0.2 * UP), rt=0.25); self.son("plop")
        d2 = decompte(2, 1, 1).move_to([1.2, 1.35, 0])
        self.at(S(36, 4) - 0.02, FadeIn(d2, shift=0.15 * DOWN), rt=0.3)
        self.at(W(36, 4, "deux") - 0.3, d2[0].animate(rate_func=there_and_back).scale(1.15), rt=0.4); self.son("tic")
        no = VGroup(RoundedRectangle(corner_radius=0.12, width=5.2, height=0.85, fill_color=CREME, fill_opacity=1, stroke_color=ROUGE_2, stroke_width=5), T("Aucune décision", 28, ROUGE)).move_to([3.4, -0.9, 0])
        self.at(W(36, 5, "trois") - 0.3, r3.animate(rate_func=there_and_back).scale(1.2), rt=0.4); self.son("thud", 0.6)
        self.at(W(36, 5, "aucune") - 0.3, FadeIn(no, scale=1.3), rt=0.25); self.son("thud")
        # 37.1 — et en cas d'égalité ? ; 37.2 — le président vote comme les autres
        self.vider(S(37, 1) - 0.4, rt=0.3)
        qe = question(["Et en cas d'égalité ?"], 38).move_to([0, 2.5, 0])
        self.at(S(37, 1) - 0.02, FadeIn(qe, scale=0.85), rt=0.3); self.son("ding")
        xs6 = [-4.5 + 1.8 * k for k in range(6)]
        m6 = VGroup(*[au_pied(membre(q, 1.3, "content"), xs6[k], -1.9) for k, q in enumerate((3, 0, 1, 2, 4, 5))])
        ip = VGroup(RoundedRectangle(corner_radius=0.14, width=2.0, height=0.46, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), T("Président", 17, ENCRE)).move_to([xs6[0], -2.3, 0])
        v6 = [vote(m6[k].get_top() + [0, 0.45, 0], w) for k, w in enumerate(("Oui", "Oui", "Oui", "Non", "Non", "Non"))]
        self.at(S(37, 2) - 0.02, LaggedStart(*[entre(b) for b in m6], lag_ratio=0.04), FadeIn(ip), rt=0.4); self.son("plop")
        self.at(W(37, 2, "vote") - 0.2, LaggedStart(*[FadeIn(v, shift=0.2 * UP) for v in v6], lag_ratio=0.06), rt=0.5); self.son("hop")
        # 37.3 — mais si les voix sont à égalité, la sienne compte double ; 37.4 — sauf lorsqu'il s'agit de nominations
        eg = bandeau("3 contre 3", 26).move_to([2.6, 1.55, 0]); x2 = VGroup(Circle(0.42, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=3), T("×2", 26, ENCRE)).move_to(v6[0].get_center() + [0, 0.8, 0])
        self.at(W(37, 3, "égalité") - 0.4, FadeIn(eg, scale=0.85), rt=0.3); self.son("tic")
        self.at(W(37, 3, "double") - 0.4, FadeIn(x2, scale=0.5), m6[0].animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.35); self.son("ding")
        sf = bandeau("Sauf pour les nominations", 24).move_to([2.6, 0.8, 0])
        self.at(W(37, 4, "nominations") - 0.6, FadeIn(sf, shift=0.15 * UP), rt=0.3); self.son("tic")
        self.fin()
