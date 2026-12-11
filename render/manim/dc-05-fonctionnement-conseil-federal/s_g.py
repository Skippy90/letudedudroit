from commun5 import *
from s_f import insigne


class G(CF):
    L0, L1 = 44, 49

    def construct(self):
        self.debut(3); self.chap(4, "Le président")
        # 44.1 — et le président de la Confédération ?
        co = au_pied(conseil(1.5, "content"), 0, -2.3); ins = insigne("Présidence", 20).move_to(co[3].get_top() + [0, 0.5, 0])
        q = question(["Et le président", "de la Confédération ?"], 36).move_to([0, 1.9, 0])
        self.at(S(44, 1) - 0.02, LaggedStart(*[entre(b) for b in co], lag_ratio=0.04), FadeIn(q, scale=0.85), rt=0.4); self.son("plop")
        self.at(W(44, 1, "confédération") - 0.2, FadeIn(ins, shift=0.2 * DOWN), co[3].animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.35); self.son("ding")
        # 44.2 — dans la vidéo sur l'élection du Conseil fédéral, nous avons vu qu'il est élu pour un an
        an = VGroup(RoundedRectangle(corner_radius=0.1, width=1.9, height=1.3, fill_color=CREME, fill_opacity=1, stroke_width=0), T("1 an", 40, ROUGE)).move_to([4.9, 1.9, 0])
        dv = bandeau("Vu dans la vidéo sur l'élection", 20).move_to([-4.2, 2.55, 0])
        self.at(S(44, 2) - 0.3, q.animate.scale(0.6).move_to([-4.2, 1.6, 0]), FadeIn(dv), rt=0.3)
        self.at(W(44, 2, "an") - 0.5, FadeIn(an, scale=0.7), rt=0.3); self.son("tic")
        # 45.1 — son rôle : il dirige le Conseil fédéral
        self.vider(S(45, 1) - 0.4, rt=0.3)
        tb = table7(-3.2, 0.0, 0.95, "content", 2.7, 1.1); ip = insigne("Présidence", 18).move_to(tb.m[3].get_top() + [0, 0.42, 0])
        tr = puce("Son rôle", 30).move_to([3.6, 2.5, 0]); a25 = article("Art. 25 LOGA", 22).move_to([-3.2, -2.6, 0])
        self.at(S(45, 1) - 0.02, FadeIn(tb.t), FadeIn(tb.m, shift=0.15 * UP), FadeIn(ip), FadeIn(tr, scale=0.85), rt=0.35); self.son("plop")
        ls = ["Il dirige le Conseil fédéral", "Il prépare les délibérations", "Il établit la liste des objets", "Il cherche à concilier"]
        tu = VGroup(*[tuile(s, CREME, 5.4, 0.68, 21) for s in ls]).arrange(DOWN, buff=0.22).move_to([3.6, 0.2, 0])
        self.at(W(45, 1, "dirige") - 0.3, FadeIn(tu[0], shift=0.2 * LEFT), FadeIn(a25), rt=0.28); self.son("plop", 0.7)
        # 45.2 à 45.4 — il prépare les délibérations ; il établit la liste des objets à examiner ; il cherche à concilier les points de vue
        for k, (p, m) in enumerate(((2, "prépare"), (3, "liste"), (4, "concilier")), 1):
            self.at(W(45, p, m) - 0.35, FadeIn(tu[k], shift=0.2 * LEFT), rt=0.28); self.son("plop", 0.7)
        self.sursaut(W(45, 4, "vue") - 0.2, tb.m[3], h=0.14)
        # 46.1 — il représente aussi le Conseil fédéral, en Suisse et à l'étranger
        self.vider(S(46, 1) - 0.4, rt=0.3)
        pr = au_pied(membre(3, 2.0, "content"), 0, -2.4); ip2 = insigne("Présidence", 20).move_to(pr.get_top() + [0, 0.45, 0])
        ch = VGroup(drapeau_ch(0.9), T("En Suisse", 24, CREME)).arrange(DOWN, buff=0.2).move_to([-4.4, 0.2, 0])
        et = VGroup(passeport(1.0), T("À l'étranger", 24, CREME)).arrange(DOWN, buff=0.2).move_to([4.4, 0.2, 0])
        rp_ = puce("Il représente le Conseil fédéral", 28).move_to([0, 2.6, 0]); a28 = article("Art. 28 LOGA", 22).move_to([5.4, -2.6, 0])
        self.at(S(46, 1) - 0.02, entre(pr), FadeIn(ip2), FadeIn(rp_, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(46, 1, "conseil") - 0.3, FadeIn(a28), pr.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.3)
        self.at(W(46, 1, "suisse") - 0.4, FadeIn(ch, shift=0.2 * RIGHT), rt=0.3); self.son("tic")
        self.at(W(46, 1, "étranger") - 0.5, FadeIn(et, shift=0.2 * LEFT), rt=0.3); self.son("tic")
        # 47.1 — il dispose aussi de compétences exceptionnelles, notamment en cas d'urgence
        ur = VGroup(RoundedRectangle(corner_radius=0.14, width=4.6, height=0.9, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=3), T("En cas d'urgence", 26, ENCRE)).move_to([0, 1.5, 0])
        self.at(S(47, 1) - 0.3, FadeOut(VGroup(ch, et, rp_, a28)), rt=0.25)
        ce = puce("Des compétences exceptionnelles", 26).move_to([0, 2.6, 0])
        self.at(W(47, 1, "compétences") - 0.4, FadeIn(ce, scale=0.85), rt=0.3); self.son("plop")
        self.at(W(47, 1, "urgence") - 0.5, FadeIn(ur, scale=0.8), pr.animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.35); self.son("thud", 0.6)
        # 48.1 — pour le reste, il demeure un membre du collège, et il continue de diriger son propre département
        self.vider(S(48, 1) - 0.4, rt=0.3)
        tb2 = table7(-3.4, 0.2, 0.9, "content", 2.5, 1.0); mc = bandeau("Un membre du collège", 22).move_to([-3.4, -2.3, 0])
        self.at(S(48, 1) - 0.02, FadeIn(tb2.t), FadeIn(tb2.m, shift=0.15 * UP), rt=0.35); self.son("plop")
        self.at(W(48, 1, "membre") - 0.3, FadeIn(mc, shift=0.15 * UP), tb2.m[3].animate(rate_func=there_and_back).shift(0.14 * UP), rt=0.3)
        p2 = au_pied(membre(3, 1.5, "content"), 2.6, -1.6); d0 = dep(3, 3.6, 1.1, 20).move_to([4.5, 1.2, 0]); sd = bandeau("Son propre département", 22).move_to([4.1, -2.3, 0])
        self.at(W(48, 1, "continue") - 0.3, entre(p2), FadeIn(d0, shift=0.2 * DOWN), rt=0.3); self.son("hop")
        self.at(W(48, 1, "département") - 0.4, FadeIn(sd, shift=0.15 * UP), rt=0.25)
        # 48.2 — il n'est pas un chef de gouvernement
        self.vider(S(48, 2) - 0.4, rt=0.3)
        cg = VGroup(T("Chef de gouvernement", 40, CREME)); cg.move_to([0, 1.2, 0]); bc = Line(cg.get_left() + [-0.15, 0, 0], cg.get_right() + [0.15, 0, 0], color=CREME, stroke_width=8)
        self.at(S(48, 2) - 0.02, FadeIn(cg, scale=0.85), rt=0.3)
        self.at(W(48, 2, "pas") + 0.2, Create(bc), rt=0.3); self.son("thud", 0.6)
        # 48.3 — une vidéo sur le président de la Confédération, à venir, lui est consacrée
        ecr = RoundedRectangle(corner_radius=0.2, width=6.2, height=1.9, fill_color=ROUGE_4, fill_opacity=1, stroke_color=CREME, stroke_width=4).move_to([0, -1.3, 0])
        tv = VGroup(T("Vidéo à venir", 20, AMBRE), T("Le président de la Confédération", 24, CREME)).arrange(DOWN, buff=0.15).move_to(ecr)
        self.at(S(48, 3) - 0.02, FadeIn(VGroup(ecr, tv), shift=0.2 * UP), rt=0.35); self.son("ding")
        self.fin()
