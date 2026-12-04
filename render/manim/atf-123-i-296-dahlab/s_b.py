from base import *


def classe(x=0.0, y=0.0, n=5):
    tb = tableau_noir(1.0).move_to([x - 2.3, y + 0.75, 0]); enf = enfants(n, 0.95).move_to([x + 0.6, y - 0.55, 0], aligned_edge=DOWN).shift(0.0 * UP)
    return tb, enf


class B1(Sec25):
    L0, L1 = 5, 10

    def construct(self):
        self.debut(0); self.chapitre(0, "Les faits", 1)
        # 5.1 — 1989, l'école primaire de Châtelaine, canton de Genève
        cal = date_fr("Année", "1989").scale(0.9).move_to([-5.9, 2.3, 0])
        ec = ecole(1.2, "ÉCOLE DE CHÂTELAINE").move_to([-1.6, 1.6, 0]); dg = drapeau_nomme(drapeau_ge(1.5), "Genève", 22).next_to(ec, RIGHT, buff=0.35, aligned_edge=DOWN)
        self.at(W(5, 1, "mille") - 0.3, FadeIn(cal, shift=0.3 * DOWN), rt=0.4); self.son("ding", 0.5)
        self.at(W(5, 1, "école") - 0.3, FadeIn(ec, shift=0.2 * UP), rt=0.4)
        self.at(W(5, 1, "canton") - 0.3, FadeIn(dg, shift=0.2 * LEFT), rt=0.35)
        # 5.2 — une jeune institutrice y commence sa carrière
        ins = institutrice(2.0, "content", avec=False).move_to([-5.6, -1.2, 0]); lins = sous(ins, "L'institutrice", 22)
        self.at(W(5, 2, "institutrice") - 0.35, FadeIn(ins, shift=0.4 * RIGHT), rt=0.4); self.son("plop")
        self.play(ins.animate.move_to([-3.6, -1.2, 0]), run_time=0.6); lins.next_to(ins, DOWN, buff=0.15); self.play(FadeIn(lins), run_time=0.25)
        # 5.3 — septembre 1990 : nommée par le Conseil d'État genevois
        cal2 = date_fr("Septembre", "1990").scale(0.9).move_to(cal)
        gv = ic_gouvernement(0.62).move_to([5.0, -0.75, 0]); lgv = VGroup(bandeau("Conseil d'État genevois", 21), T("le gouvernement du canton", 17, CREME, False)).arrange(DOWN, buff=0.08).next_to(gv, DOWN, buff=0.12)
        self.at(W(5, 3, "septembre") - 0.3, FadeOut(cal, shift=0.2 * UP), FadeIn(cal2, shift=0.2 * UP), rt=0.35); self.son("ding", 0.4)
        self.at(W(5, 3, "Conseil") - 0.5, FadeIn(gv, shift=0.2 * LEFT), FadeIn(lgv), rt=0.4)
        nm = lettre(0.9, "NOMINATION", VERT_OK).move_to(gv.get_left() + [-0.6, -0.35, 0])
        self.at(W(5, 3, "nommée") - 0.2, FadeIn(nm, scale=0.4), rt=0.25)
        self.play(donner(nm, ins.get_right() + [0.85, -0.2, 0], 0.3, 0.6)); self.son("hop", 0.5)
        self.play(ins.animate(rate_func=there_and_back).shift(0.15 * UP), run_time=0.3)
        # 6.1 — catholique à l'origine, convertie à l'islam en mars 1991
        self.vider(S(6, 1) - 0.4, garder=(ins,), rt=0.35)
        self.play(ins.animate.move_to([-4.6, -0.75, 0]), run_time=0.4)
        cal3 = date_fr("Mars", "1991").scale(0.9).move_to([-5.9, 2.3, 0])
        ta = tuile("Catholique", CREME, 3.0, 0.8, 28).move_to([-0.6, 0.6, 0]); tb_ = tuile("Islam", AMBRE, 2.4, 0.8, 28).move_to([4.0, 0.6, 0])
        fc = fl(ta.get_right() + [0.2, 0, 0], tb_.get_left() + [-0.2, 0, 0], CREME); lc = bandeau("Conversion", 22).next_to(fc, UP, buff=0.12)
        self.at(W(6, 1, "catholique") - 0.3, FadeIn(ta, shift=0.2 * UP), rt=0.35)
        self.at(W(6, 1, "convertit") - 0.3, GrowArrow(fc), FadeIn(lc), FadeIn(tb_, shift=0.2 * LEFT), rt=0.45); self.son("plop")
        self.at(W(6, 1, "mars") - 0.3, FadeIn(cal3, shift=0.3 * DOWN), rt=0.35); self.son("ding", 0.4)
        # 6.2 — vêtements amples, foulard qui couvre les cheveux et le cou
        ins_f = institutrice(2.0, "content").move_to(ins); lfo = bandeau("Un foulard : cheveux et cou couverts", 22).move_to([1.6, -1.0, 0])
        self.at(W(6, 2, "foulard") - 0.4, FadeOut(ins), FadeIn(ins_f), rt=0.4); self.son("plop")
        flf = fl(lfo.get_left() + [-0.15, 0, 0], ins_f[1].get_center() + [0.55, -0.1, 0], AMBRE)
        self.at(W(6, 2, "cheveux") - 0.3, FadeIn(lfo, shift=0.2 * LEFT), GrowArrow(flf), rt=0.4)
        # 6.3 — aussi en classe
        self.vider(S(6, 3) - 0.35, garder=(ins_f,), rt=0.3)
        tb, enf = classe(1.2, -0.75)
        self.at(S(6, 3), ins_f.animate.move_to([-3.3, -0.75, 0]), FadeIn(tb, shift=0.2 * DOWN), LaggedStart(*[FadeIn(b, shift=0.2 * UP) for b in enf], lag_ratio=0.1), rt=0.6); self.son("hop", 0.5)
        lcl = bandeau("En classe aussi", 24).move_to([1.6, 1.9, 0]); bi = bras_tendu(ins_f, 1); mains = VGroup(main_levee(enf[1], 0.95), main_levee(enf[3], 0.95, -1))
        self.at(W(6, 3, "classe") - 0.3, FadeIn(lcl, shift=0.15 * DOWN), FadeIn(bi), FadeIn(mains, shift=0.1 * UP), rt=0.3)
        # 7.1 — plusieurs années sans conflit ouvert
        ans = VGroup(*[VGroup(tuile(a, CREME, 1.25, 0.6, 22), coche(True, 0.2)).arrange(DOWN, buff=0.1) for a in ("1991", "1992", "1993", "1994")]).arrange(RIGHT, buff=0.25).move_to([1.4, 2.25, 0])
        self.at(S(7, 1) - 0.1, FadeOut(lcl), FadeOut(mains), rt=0.2)
        self.at(W(7, 1, "plusieurs") - 0.2, LaggedStart(*[FadeIn(a, shift=0.15 * UP) for a in ans], lag_ratio=0.25), rt=1.1); self.son("tic", 0.5)
        lpc = bandeau("Aucun conflit ouvert", 22).next_to(ans, UP, buff=0.22)
        self.at(W(7, 1, "aucun") - 0.3, FadeIn(lpc, shift=0.2 * LEFT), rt=0.3)
        # 7.2 — mai 1995 : l'inspectrice scolaire informe la direction générale de l'enseignement primaire
        self.at(S(7, 2) - 0.3, FadeOut(ans), FadeOut(lpc), rt=0.3)
        cal4 = date_fr("Mai", "1995").scale(0.9).move_to([-5.9, 2.3, 0])
        self.at(W(7, 2, "mai") - 0.3, FadeIn(cal4, shift=0.3 * DOWN), rt=0.35); self.son("ding", 0.5)
        isp = agent(1.9, "neutre", femme=True, cheveu=(CHEVEUX[4], "chignon")).move_to([-6.2, -0.8, 0]); isp[0].set_fill(LILAS, 1); lisp = sous(isp, "L'inspectrice", 20)
        self.at(W(7, 2, "inspectrice") - 0.35, FadeIn(isp, shift=0.3 * RIGHT), FadeIn(lisp), rt=0.4); self.son("plop")
        dr = guichet(1.5, "Direction générale").move_to([4.6, 1.75, 0]); ldr = sous(dr, "Enseignement primaire", 19, 0.1)
        self.at(W(7, 2, "direction") - 0.4, FadeIn(dr, shift=0.2 * DOWN), FadeIn(ldr), rt=0.4)
        nt = lettre(0.8, "RAPPORT").move_to(isp.get_right() + [0.6, 0.9, 0])
        self.at(W(7, 2, "porte") - 0.5, FadeIn(nt, scale=0.4), FadeIn(bras_tendu(isp, 1)), rt=0.25)
        self.play(donner(nt, dr.get_left() + [-0.8, -0.35, 0], -0.5, 0.8)); self.son("hop", 0.5)
        lr = bandeau("« Porte régulièrement le foulard »", 20).next_to(nt, LEFT, buff=0.2)
        self.play(FadeIn(lr, shift=0.15 * RIGHT), run_time=0.3)
        # 8.1 — un dialogue s'engage
        self.vider(S(8, 1) - 0.4, rt=0.35)
        ins2 = institutrice(2.2, "neutre").move_to([-3.2, -0.9, 0]); l2 = sous(ins2, "L'institutrice", 22)
        dir_ = agent(2.2, "neutre", femme=True, cheveu=(CHEVEUX[2], "carre")).move_to([3.2, -0.9, 0]); ld = sous(dir_, "La directrice générale", 22)
        b1 = bulle(["…"], 34).next_to(ins2, UR, buff=0.05).shift(0.2 * DOWN); b2 = bulle(["…"], 34).flip().next_to(dir_, UL, buff=0.05).shift(0.2 * DOWN); b2[2].flip()
        self.at(S(8, 1), FadeIn(ins2, shift=0.3 * RIGHT), FadeIn(dir_, shift=0.3 * LEFT), FadeIn(l2), rt=0.4)
        self.play(FadeIn(b1, scale=0.5), run_time=0.25); self.son("plop"); self.play(FadeIn(b2, scale=0.5), run_time=0.25); self.son("plop", 0.8)
        # 8.2 — 27 juin 1996 : reçue par la directrice générale
        cal5 = date_fr("27 juin", "1996").scale(0.9).move_to([-5.9, 2.3, 0])
        self.at(W(8, 2, "vingt") - 0.3, FadeIn(cal5, shift=0.3 * DOWN), rt=0.35); self.son("ding", 0.5)
        self.at(W(8, 2, "directrice") - 0.3, FadeIn(ld, shift=0.1 * UP), rt=0.3)
        # 8.3 — 11 juillet : demande écrite de renoncer au foulard
        cal6 = date_fr("11 juillet", "1996").scale(0.9).move_to(cal5)
        self.at(W(8, 3, "onze") - 0.3, FadeOut(cal5, shift=0.2 * UP), FadeIn(cal6, shift=0.2 * UP), FadeOut(b1), FadeOut(b2), rt=0.35); self.son("ding", 0.4)
        le = lettre(1.05, "LETTRE").move_to(main_de(dir_, -1) + [-0.4, 0.2, 0])
        self.at(W(8, 3, "demande") - 0.3, FadeIn(le, scale=0.4), FadeIn(bras_tendu(dir_, -1)), rt=0.25)
        self.play(donner(le, ins2.get_right() + [0.95, 0.35, 0], 0.5, 0.6)); self.son("hop", 0.5)
        lre = bandeau("Renoncer au foulard en classe", 23).move_to([0.0, 1.75, 0])
        self.at(W(8, 3, "renoncer") - 0.3, FadeIn(lre, shift=0.15 * DOWN), rt=0.3); humeur(ins2, "perplexe")
        # 9.1 — pour les autorités : incompatible avec la neutralité confessionnelle de l'école publique genevoise
        tn = tuile("Neutralité confessionnelle\nde l'école publique", CREME, 4.6, 1.15, 23).move_to([4.2, 1.9, 0])
        self.at(S(9, 1) - 0.1, FadeOut(lre), rt=0.2)
        self.at(W(9, 1, "neutralité") - 0.4, FadeIn(tn, shift=0.2 * DOWN), rt=0.4); self.son("plop"); humeur(dir_, "decide")
        # 9.2 — l'institutrice conteste
        bc = bulle(["Je conteste."], 24).next_to(ins2, UR, buff=0.0).shift(0.15 * DOWN + 0.1 * RIGHT)
        self.at(S(9, 2) - 0.1, FadeOut(le), FadeIn(bc, scale=0.5), rt=0.3); self.son("plop"); humeur(ins2, "decide")
        # 9.3 — 21 août : elle demande une décision formelle
        cal7 = date_fr("21 août", "1996").scale(0.9).move_to(cal5)
        self.at(W(9, 3, "vingt") - 0.3, FadeOut(cal6, shift=0.2 * UP), FadeIn(cal7, shift=0.2 * UP), FadeOut(bc), rt=0.35); self.son("ding", 0.4)
        dm = demande(0.75, "Demande", "de décision formelle").move_to(ins2.get_right() + [0.9, 0.3, 0])
        self.at(W(9, 3, "demande") - 0.3, FadeIn(dm, scale=0.4), FadeIn(bras_tendu(ins2, 1)), rt=0.25)
        self.play(donner(dm, dir_.get_left() + [-0.95, 0.3, 0], -0.5, 0.6)); self.son("hop", 0.5)
        self.fin()


class B2(Sec25):
    L0, L1 = 10, 15

    def construct(self):
        self.debut(0)
        # 10.1 — 23 août 1996 : la direction générale confirme l'interdiction
        cal = date_fr("23 août", "1996").scale(0.9).move_to([-5.9, 2.3, 0])
        ins = institutrice(2.2, "neutre").move_to([-3.2, -0.9, 0]); dir_ = agent(2.2, "decide", femme=True, cheveu=(CHEVEUX[2], "carre")).move_to([3.6, -0.9, 0]); ld = sous(dir_, "La direction générale", 22)
        self.at(S(10, 1) - 0.05, FadeIn(cal, shift=0.3 * DOWN), FadeIn(ins), FadeIn(dir_), FadeIn(ld), rt=0.4); self.son("ding", 0.5)
        dc = decision("Foulard interdit en classe", False, "DÉCISION", 1.0).scale(1.15).move_to(main_de(dir_, -1) + [-0.9, 0.5, 0])
        self.at(W(10, 1, "confirme") - 0.4, FadeIn(dc, scale=0.4), FadeIn(bras_tendu(dir_, -1)), rt=0.3); self.son("thud", 0.6)
        self.play(donner(dc, [0.0, 1.5, 0], 0.4, 0.6)); humeur(ins, "triste")
        # 10.2 — exécutoire dès la rentrée, même en cas de recours
        t1 = tuile("Exécutoire dès la rentrée", CREME, 4.4, 0.75, 24).move_to([0.0, 0.1, 0]); t2 = tuile("même en cas de recours", AMBRE, 4.4, 0.75, 24).next_to(t1, DOWN, buff=0.15)
        self.at(W(10, 2, "exécutoire") - 0.3, FadeIn(t1, shift=0.15 * UP), rt=0.35); self.son("plop")
        self.at(W(10, 2, "même") - 0.3, FadeIn(t2, shift=0.15 * UP), rt=0.35); self.son("plop", 0.8)
        # 10.3 — 3 jours plus tard : recours au Conseil d'État genevois
        self.vider(S(10, 3) - 0.4, garder=(ins,), rt=0.35)
        cal2 = date_fr("26 août", "1996").scale(0.9).move_to([-5.9, 2.3, 0])
        gv = VGroup(ic_gouvernement(0.7), drapeau_ge(1.4)).arrange(RIGHT, buff=0.2, aligned_edge=DOWN).move_to([4.0, 0.2, 0]); lgv = sous(gv, "Conseil d'État genevois", 22)
        self.at(S(10, 3), FadeIn(cal2, shift=0.3 * DOWN), FadeIn(gv, shift=0.2 * LEFT), FadeIn(lgv), rt=0.4); self.son("ding", 0.5); humeur(ins, "decide")
        rc = lettre(1.0, "RECOURS", ROUGE).move_to(ins.get_right() + [0.9, 0.4, 0])
        self.at(W(10, 3, "saisit") - 0.4, FadeIn(rc, scale=0.4), FadeIn(bras_tendu(ins, 1)), rt=0.25)
        self.play(donner(rc, gv.get_left() + [-1.1, -0.1, 0], -0.5, 0.7)); self.son("hop", 0.5)
        # 11.1 — à la rentrée : chapeau, écharpe ou foulard en turban
        self.vider(S(11, 1) - 0.4, rt=0.35)
        cal3 = date_fr("Rentrée", "1996").scale(0.9).move_to([-5.9, 2.3, 0])
        ins2 = chapeau_echarpe(institutrice(2.2, "neutre", avec=False)).move_to([-4.3, -0.8, 0]); tb, enf = classe(1.3, -0.8)
        self.at(S(11, 1), FadeIn(cal3, shift=0.3 * DOWN), FadeIn(tb), LaggedStart(*[FadeIn(b, shift=0.2 * UP) for b in enf], lag_ratio=0.1), rt=0.5); self.son("ding", 0.5)
        self.at(W(11, 1, "adapter") - 0.4, FadeIn(ins2, shift=0.3 * RIGHT), FadeIn(VGroup(main_levee(enf[1], 0.95), main_levee(enf[3], 0.95, -1)), shift=0.1 * UP), rt=0.4); self.son("plop")
        lch = bandeau("Un chapeau, une écharpe", 22).next_to(ins2, UP, buff=0.2)
        self.at(W(11, 1, "chapeau") - 0.3, FadeIn(lch, shift=0.15 * DOWN), rt=0.3)
        # 11.2 — pour la direction, cela ne suffit pas
        dir2 = agent(2.0, "decide", femme=True, cheveu=(CHEVEUX[2], "carre")).move_to([5.9, -0.9, 0]); ld2 = sous(dir2, "La direction", 20)
        ns = ligne_coche(False, "Cela ne suffit pas", None, 28).move_to([2.3, 2.3, 0])
        self.at(W(11, 2, "direction") - 0.4, FadeIn(dir2, shift=0.3 * LEFT), FadeIn(ld2), rt=0.4)
        self.at(W(11, 2, "suffit") - 0.4, FadeIn(ns, scale=1.2), FadeIn(bras_tendu(dir2, -1)), rt=0.35); self.son("thud", 0.6); humeur(ins2, "triste")
        sr = bandeau("Strict respect de la décision", 22).next_to(ns, DOWN, buff=0.2)
        self.at(W(11, 2, "strict") - 0.3, FadeIn(sr, shift=0.1 * UP), rt=0.3)
        # 12 — dimension politique : résolution du Grand Conseil genevois, 10 octobre 1996
        self.vider(S(12, 1) - 0.4, rt=0.35)
        gc = VGroup(ic_parlement(1.4), drapeau_ge(1.3)).arrange(RIGHT, buff=0.25, aligned_edge=DOWN).move_to([-2.6, 1.45, 0])
        lgc = VGroup(bandeau("Grand Conseil genevois", 22), T("le parlement du canton", 17, CREME, False)).arrange(DOWN, buff=0.08).next_to(gc, DOWN, buff=0.12)
        self.at(S(12, 1), FadeIn(gc, shift=0.2 * UP), rt=0.4)
        cal4 = date_fr("10 octobre", "1996").scale(0.9).move_to([-5.9, 2.3, 0]).shift(0.0 * UP)
        gc_dx = 1.2; self.at(W(12, 2, "dix") - 0.3, FadeIn(cal4, shift=0.3 * DOWN), gc.animate.shift(gc_dx * RIGHT), rt=0.4); self.son("ding", 0.5)
        lgc.next_to(gc, DOWN, buff=0.12)
        self.at(W(12, 2, "Grand") - 0.3, FadeIn(lgc, shift=0.1 * UP), rt=0.3)
        rs = VGroup(lettre(1.15, "RÉSOLUTION"), ).move_to([3.9, 1.3, 0])
        self.at(W(12, 2, "résolution") - 0.3, FadeIn(rs, scale=0.5), rt=0.3); self.son("plop")
        r1 = tuile("L'école publique genevoise\nest une école laïque", CREME, 5.0, 1.15, 23).move_to([-1.4, -1.9, 0])
        r2 = tuile("Le gouvernement doit\nrester ferme", AMBRE, 4.0, 1.15, 23).move_to([3.9, -1.9, 0])
        self.at(W(12, 2, "gouvernement") - 1.0, FadeIn(r1, shift=0.15 * UP), rt=0.35)
        self.at(W(12, 2, "ferme") - 0.6, FadeIn(r2, shift=0.15 * UP), rt=0.35); self.son("plop", 0.8)
        # 13.1 — 16 octobre 1996 : le Conseil d'État rejette le recours
        self.vider(S(13, 1) - 0.4, rt=0.35)
        cal5 = date_fr("16 octobre", "1996").scale(0.9).move_to([-5.9, 2.3, 0])
        gv2 = VGroup(ic_gouvernement(0.6), drapeau_ge(1.3)).arrange(RIGHT, buff=0.2, aligned_edge=DOWN).move_to([-2.3, 1.75, 0]); lgv2 = sous(gv2, "Conseil d'État genevois", 21)
        self.at(S(13, 1), FadeIn(cal5, shift=0.3 * DOWN), FadeIn(gv2), FadeIn(lgv2), rt=0.4); self.son("ding", 0.5)
        ar = decision("Recours rejeté", False, "ARRÊTÉ", 1.0).scale(1.1).move_to([2.6, 1.9, 0])
        self.at(W(13, 1, "conseil") + 0.55, FadeIn(ar, scale=1.25), rt=0.3); self.son("thud", 0.6)
        # 13.2 — la presse s'empare de l'affaire
        j1 = journal(1.15).rotate(-0.07).move_to([-4.6, -1.3, 0]); j2 = journal(1.0, "L'HEBDO").rotate(0.08).move_to([-2.5, -1.55, 0])
        self.at(W(13, 2, "presse") - 0.3, FadeIn(j1, scale=0.6), rt=0.3); self.son("plop")
        self.play(FadeIn(j2, scale=0.6), run_time=0.25); self.son("plop", 0.8)
        # 13.3 — lettres anonymes hostiles, pétition d'un comité de soutien
        ev = VGroup(enveloppe(1.0), enveloppe(1.0).shift([0.35, -0.3, 0])).move_to([1.0, -1.25, 0]); lev = sous(ev, "Lettres anonymes : contre", 19)
        self.at(W(13, 3, "lettres") - 0.3, FadeIn(ev, shift=0.3 * DOWN), FadeIn(lev), rt=0.4); self.son("hop", 0.5)
        pt = petition(1.0).move_to([4.2, -1.05, 0]); cs = spectateurs(3, 1.25).move_to([5.9, -1.3, 0]); humeur(cs, "content", 1.25)
        lpt = bandeau("Comité de soutien : pour", 19).next_to(VGroup(pt, cs), DOWN, buff=0.15)
        self.at(W(13, 3, "comité") - 0.4, FadeIn(pt, scale=0.6), FadeIn(cs, shift=0.3 * LEFT), FadeIn(lpt), rt=0.45)
        self.play(*[b.animate(rate_func=there_and_back).shift(0.15 * UP) for b in cs], run_time=0.3); self.son("plop")
        # 14 — 25 novembre 1996 : recours de droit public au Tribunal fédéral
        self.vider(S(14, 1) - 0.4, rt=0.35)
        cal6 = date_fr("25 novembre", "1996").scale(0.9).move_to([-5.9, 2.3, 0])
        tf = tribunal(3.2).move_to([3.6, 0.6, 0]); ltf = sous(tf, "Tribunal fédéral", 24)
        ins3 = institutrice(2.2, "decide").move_to([-3.4, -0.8, 0])
        self.at(S(14, 1), FadeIn(cal6, shift=0.3 * DOWN), FadeIn(ins3, shift=0.3 * RIGHT), rt=0.4); self.son("ding", 0.5)
        self.at(W(14, 1, "Tribunal") - 0.4, FadeIn(tf, shift=0.2 * UP), FadeIn(ltf), rt=0.4)
        rd = lettre(1.1, "RECOURS", ROUGE).move_to(ins3.get_right() + [0.9, 0.4, 0])
        self.at(W(14, 1, "recours") - 0.5, FadeIn(rd, scale=0.4), FadeIn(bras_tendu(ins3, 1)), rt=0.25)
        self.play(donner(rd, tf.get_left() + [-1.3, 0.2, 0], -0.5, 0.7)); self.son("hop", 0.5)
        lrd = bandeau("Recours de droit public", 21).next_to(rd, UP, buff=0.15)
        self.play(FadeIn(lrd), run_time=0.3)
        self.fin()
