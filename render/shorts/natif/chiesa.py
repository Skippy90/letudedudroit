"""Short d'actualité « Comment Marco Chiesa a été élu » (élection du 9 décembre 2026), dessiné pour le format vertical.
Voix : enregistrement 43 de l'autrice (texte : scripts/shorts/03-election-marco-chiesa ; montage : render/shorts/natif/monter_chiesa.py).
Choix d'image (politique), annoncés à l'autrice le 10 décembre 2026 : le parti est écrit en toutes lettres, sans logo ni couleur de parti ;
Guy Parmelin, Thomas Aeschi, Michael Graber et Marco Chiesa sont des bonshommes de la série, sans ressemblance, avec une étiquette de nom ;
les deux autres personnes du premier tour, que la voix ne nomme pas, portent leur nom à l'image à la demande de l'autrice (10 décembre 2026,
« indiquer qui étaient les autres personnes ») : Delphine Klopfenstein Broggini (35 voix) et Céline Amaudruz (34 voix), d'après le tableau du Parlement ; aucun parti ; aucune image de la vie privée de Michael Graber, qui sort simplement du ticket.
Les nombres à l'écran sont ceux que dit la voix (82, 79, 35, 34, 123, 244, 114, 132) ; les barres des deuxième et troisième tours ne montrent
que le score dit par la voix. Scène de 1080 × 1000 points, aucun texte sous 38 points, la première image est la couverture.
Rendu : manim render -r 1080,1000 --fps 30 chiesa.py Chiesa"""
import json, os, sys, unicodedata
sys.path.insert(0, "/home/claude/cf")
os.environ.setdefault("D296_TIMINGS", "/home/claude/letudedudroit/voice/droit-constitutionnel/03-conseil-federal/timings.json")
from briques import *
from qui_elit import cartouche

config.frame_height = 10.0; config.frame_width = 10.8
R = json.load(open(os.environ.get("CHIESA_REPERES", "/tmp/chiesa/out/reperes.json")))
AVANT = 0.75           # la couverture, avant le premier mot
APRES = 2.3            # sortie : logo et marque sonore
D = R["D"]
def S(i): return R[i]["t"]
def F(i): return R[i]["fin"]
def _n(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum())
def W(i, debut):
    """Instant du premier mot du morceau i qui commence par « debut » (d'après la retranscription) ; à défaut, le début du morceau."""
    for m, t in R[i]["mots"]:
        if _n(m).startswith(_n(debut)) or _n(m.split("'")[-1]).startswith(_n(debut)): return t
    print(f"MOT INTROUVABLE {i} {debut}"); return S(i)

X0, LB, ECH = -4.7, 8.8, 160          # barres : origine, longueur pour 160 voix
def xv(n): return X0 + LB * n / ECH
def ligne(nom, y, couleur=CREME):
    """Une ligne de résultat pour l'écran vertical : le nom au-dessus, la barre dessous, le nombre au bout. g.nom, g.fond, g.y"""
    t = T(nom, 38, WHITE); t.move_to([X0 + t.width / 2, y + 0.42, 0])
    fond = Rectangle(width=LB, height=0.5, fill_color=ROUGE_4, fill_opacity=0.7, stroke_width=0).move_to([X0 + LB / 2, y - 0.2, 0])
    g = VGroup(fond, t); g.nom, g.fond, g.y, g.couleur = t, fond, y, couleur; return g
def barre(g, n):
    b = Rectangle(width=LB * n / ECH, height=0.5, fill_color=g.couleur, fill_opacity=1, stroke_width=0); b.move_to([X0 + b.width / 2, g.y - 0.2, 0])
    nb = T(str(n), 46, WHITE); nb.move_to([xv(n) + 0.25 + nb.width / 2, g.y - 0.2, 0]); return b, nb
def pousse(b): return GrowFromEdge(b, LEFT)
def nomme(b, nom, taille=38, buff=0.2): return bandeau(nom, taille).next_to(b, DOWN, buff=buff)
def tuile_jour(nom, l):
    f = RoundedRectangle(corner_radius=0.14, width=l, height=0.85, fill_color=ROUGE_4, fill_opacity=0.85, stroke_color=CREME, stroke_width=3)
    g = VGroup(f, T(nom, 38, CREME)); g.f = f; return g


class Chiesa(Scene):
    def at(self, t, *anims, rt=0.3):
        """t : instant de la voix montée. La scène commence AVANT secondes plus tôt."""
        d = t + AVANT - self.renderer.time
        if d > 1 / 30: self.wait(d)
        elif d < -0.15: print(f"RETARD {d:.2f} s à {t:.2f} s")
        if anims: self.play(*anims, run_time=rt)

    def vider(self, t, garder=(), rt=0.3):
        self.at(t)
        g = set()
        for m in (*garder, *self.deco): g.update(m.get_family())
        out = [m for m in self.mobjects if m not in g]
        if out: self.play(*[FadeOut(m) for m in out], run_time=rt)

    def construct(self):
        self.camera.background_color = ROUGE
        self.deco = [Circle(3.6, fill_color=ROUGE_2, fill_opacity=0.30, stroke_width=0).move_to([-3.9, 2.9, 0]),
                     Circle(2.9, fill_color=ROUGE_2, fill_opacity=0.30, stroke_width=0).move_to([4.1, -3.4, 0])]
        self.add(*self.deco)

        # ---------- Couverture : la date, le drapeau, « 3 tours », la question. Tout est là dès la première image.
        dt = bandeau("9 décembre 2026", 40).move_to([0, 4.4, 0])
        cd = 1.3; dr = VGroup(Square(cd, fill_color="#DA291C", fill_opacity=1, stroke_color=CREME, stroke_width=9),
                              Rectangle(width=cd * 0.625, height=cd * 0.1875, fill_color=WHITE, fill_opacity=1, stroke_width=0),
                              Rectangle(width=cd * 0.1875, height=cd * 0.625, fill_color=WHITE, fill_opacity=1, stroke_width=0)).move_to([4.25, 3.95, 0])
        n3 = T("3", 250, AMBRE).move_to([-3.1, 1.75, 0]); tt = T("tours", 96, WHITE).move_to([0.1, 1.45, 0])
        fa0 = siege(1.5).move_to([3.5, 1.45, 0])
        q0 = question(["Comment Marco Chiesa", "a-t-il été élu ?"], 52).move_to([0, -1.9, 0])
        self.add(dt, dr, n3, tt, fa0, q0)
        self.wait(0.1)
        self.play(n3.animate(rate_func=there_and_back).scale(1.12), q0.animate(rate_func=there_and_back).scale(1.05), run_time=0.3)

        # ---------- 01 — Le dimanche, il n'est pas sur le ticket. Le mercredi, il est élu au Conseil fédéral. Comment… ?
        jd = bandeau("Dimanche", 44).move_to([-2.7, 2.55, 0])
        tk = RoundedRectangle(corner_radius=0.25, width=4.5, height=3.1, fill_color=ROUGE_4, fill_opacity=0.85, stroke_color=CREME, stroke_width=5).move_to([-2.7, 0.35, 0])
        tkt = T("TICKET", 38, CREME).move_to(tk.get_top() + [0, -0.45, 0])
        tks = Line(tk.get_left() + [0.25, 0.65, 0], tk.get_right() + [-0.25, 0.65, 0], color=CREME, stroke_width=3)
        deux = VGroup(cit(0, 1.45, "content"), cit(8, 1.45, "content")).arrange(RIGHT, buff=0.7).move_to(tk.get_center() + [0, -0.45, 0])
        mc = cit(4, 1.9, "perplexe").move_to([-2.7, -2.75, 0])
        self.vider(S("01a") - 0.3, garder=(dt, dr), rt=0.22)
        self.at(S("01a") - 0.05, FadeIn(jd, shift=0.15 * DOWN), FadeIn(VGroup(tk, tkt, tks, deux), scale=0.92), entre(mc), rt=0.3)
        pn = coche(False, 0.5).move_to(tk.get_corner(DR) + [-0.1, 0.1, 0])
        fl0 = fleche(mc.get_top() + [0, 0.1, 0], tk.get_bottom() + [0, -0.12, 0])
        self.at(W("01a", "pas") - 0.25, GrowArrow(fl0), rt=0.25)
        self.play(FadeIn(pn, scale=0.4), mc.animate(rate_func=there_and_back).shift(0.12 * DOWN), run_time=0.3)
        jm = bandeau("Mercredi", 44).move_to([2.6, 2.55, 0]); fa = siege(1.9).move_to([2.6, 0.45, 0])
        self.at(S("01b") - 0.05, FadeIn(jm, shift=0.15 * DOWN), FadeIn(fa, scale=0.85), FadeOut(fl0), rt=0.3)
        self.bring_to_front(mc); humeur(mc, "content")
        self.at(W("01b", "elu") - 0.55, mc.animate(path_arc=-0.7).move_to(fa.get_center() + [0, 0.22, 0]), rt=0.6)
        el = tampon_vert("Élu", 40).move_to([4.35, 1.35, 0]).rotate(-0.08)
        self.play(FadeIn(el, scale=1.6), run_time=0.25)
        nm = bandeau("Marco Chiesa", 40).move_to([2.6, -1.15, 0])
        qa = question(["Comment a-t-il obtenu", "ce fauteuil ?"], 50).move_to([0, -3.3, 0])
        self.at(W("01c", "marco") - 0.3, FadeIn(nm, shift=0.15 * UP), mc.animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.35)
        self.at(W("01c", "obtenu") - 0.4, FadeIn(qa, scale=0.9), rt=0.35)

        # ---------- 02 — Le 9 décembre 2026, l'Assemblée fédérale remplace Guy Parmelin, de l'Union démocratique du centre.
        self.vider(S("02a") - 0.32, rt=0.25)
        d2 = bandeau("9 décembre 2026", 38).move_to([0, 4.5, 0])
        co = conseil(1.5, "content"); co.set(width=9.0); co.move_to([0, 2.85, 0])
        hm = hemicycle(1.0); hm.set(width=4.0); hm.move_to([0, -2.95, 0]); lh = bandeau("L'Assemblée fédérale", 38).move_to([0, -4.4, 0])
        self.at(S("02a") - 0.05, FadeIn(d2), LaggedStart(*[entre(b) for b in co], lag_ratio=0.05), rt=0.4)
        self.at(W("02a", "assemblee") - 0.3, FadeIn(hm, scale=0.9), FadeIn(lh, shift=0.15 * UP), rt=0.35)
        gp = co[2]; place = gp.get_center().copy()
        vide = T("?", 80, AMBRE).move_to(place)
        self.at(W("02a", "remplace") - 0.3, gp.animate.scale(1.2).move_to([0, 0.75, 0]), FadeIn(vide, scale=0.6), rt=0.5)
        humeur(gp, "content")
        lg = nomme(gp, "Guy Parmelin", 40)
        self.at(W("02a", "guy") - 0.2, FadeIn(lg, shift=0.12 * UP), rt=0.3)
        lp = puce("Union démocratique du centre", 38).next_to(lg, DOWN, buff=0.22)
        self.at(W("02a", "union") - 0.45, FadeOut(hm), FadeOut(lh), rt=0.15)
        self.play(FadeIn(lp, shift=0.12 * UP), run_time=0.3)
        # Son parti conserve le siège. Pourquoi ?
        cs = cartouche(["Le siège reste", "au même parti"], 42).move_to([0, -3.3, 0])
        self.at(W("02b", "conserve") - 0.3, FadeIn(cs, shift=0.15 * UP), vide.animate(rate_func=there_and_back).scale(1.3), rt=0.4)
        qp = question(["Pourquoi ?"], 84).move_to([0, -3.3, 0])
        self.at(S("02c") - 0.2, FadeOut(cs), FadeIn(qp, scale=0.8), rt=0.3)

        # ---------- 03 — C'est la formule magique. Depuis 1959, les principaux partis se répartissent les 7 sièges du gouvernement.
        self.vider(S("03a") - 0.32, rt=0.25)
        tf = question(["La formule magique"], 60).move_to([0, 4.0, 0])
        self.at(S("03a") - 0.02, FadeIn(tf, scale=0.85), rt=0.35)
        sg = VGroup(*[siege(1.0, ROUGE_4) for _ in range(7)]).arrange(RIGHT, buff=0.25).move_to([0, -0.9, 0])
        self.play(LaggedStart(*[FadeIn(x, shift=0.15 * UP) for x in sg], lag_ratio=0.06), run_time=0.5)
        an = T("1959", 130, AMBRE).move_to([0, 2.3, 0])
        self.at(W("03b", "1959") - 0.25, FadeIn(an, scale=1.3), rt=0.35)
        # quatre teintes de la série, qui ne sont celles d'aucun parti ; la voix ne dit pas la répartition : aucun nombre par parti à l'écran
        cs7 = [CIEL, CIEL, LILAS, LILAS, CREME, CREME, "#F6A5A5"]
        lpp = puce("Les principaux partis", 40).move_to([0, 0.75, 0])
        self.at(W("03b", "principaux") - 0.3, FadeIn(lpp, shift=0.12 * DOWN), rt=0.35)
        self.at(W("03b", "repartissent") - 0.2)
        self.play(LaggedStart(*[AnimationGroup(s[0].animate.set_fill(c, 1), s[2].animate.set_fill(c, 1)) for s, c in zip(sg, cs7)], lag_ratio=0.12), run_time=0.9)
        l7 = bandeau("Les 7 sièges du gouvernement", 38).move_to([0, -2.45, 0])
        self.at(W("03b", "sieges") - 0.35, FadeIn(l7, shift=0.12 * UP), rt=0.3)
        # Mais attention : ce n'est pas une règle de droit. C'est une pratique politique, et aucun article ne l'impose.
        self.at(S("03c") - 0.15, FadeOut(an), FadeOut(lpp), FadeOut(l7), sg.animate.scale(0.8).move_to([0, 2.2, 0]), rt=0.35)
        at_ = T("Mais attention", 60, AMBRE).move_to([0, 0.55, 0])
        self.play(FadeIn(at_, scale=1.2), run_time=0.25)
        cn = constit(e=0.85).move_to([-3.6, -2.4, 0]); pc = pastille_non(cn, 0.5)
        r1 = cartouche(["Pas une règle de droit"], 40).move_to([1.35, -1.25, 0])
        self.at(S("03d") - 0.1, FadeIn(cn, shift=0.2 * RIGHT), rt=0.3)
        self.at(W("03d", "regle") - 0.3, FadeIn(pc, scale=0.4), FadeIn(r1, shift=0.12 * LEFT), rt=0.3)
        r2 = puce("Une pratique politique", 40).move_to([1.35, -2.6, 0])
        self.at(W("03e", "pratique") - 0.3, FadeIn(r2, shift=0.12 * LEFT), rt=0.3)
        r3 = bandeau("Aucun article ne l'impose", 38).move_to([1.35, -3.85, 0])
        self.at(W("03e", "aucun") - 0.25, FadeIn(r3, shift=0.12 * LEFT), cn.animate(rate_func=there_and_back).rotate(0.06), rt=0.35)

        # ---------- 04 — Le groupe parlementaire de ce parti propose 2 noms : le Zougois Thomas Aeschi et le Valaisan Michael Graber. Un ticket.
        self.vider(S("04a") - 0.32, rt=0.25)
        gr = groupe(5, 2.0, "content", k0=1); gr.move_to([0, 0.9, 0]); lgr = bandeau("Le groupe parlementaire", 40).next_to(gr, DOWN, buff=0.3)
        self.at(S("04a") - 0.05, LaggedStart(*[entre(x) for x in gr], lag_ratio=0.06), FadeIn(lgr), rt=0.4)
        carte = RoundedRectangle(corner_radius=0.3, width=9.7, height=5.6, fill_color=ROUGE_4, fill_opacity=0.85, stroke_color=CREME, stroke_width=6).move_to([0, -1.75, 0])
        ta = cit(0, 2.0, "content").move_to([-2.45, -1.4, 0]); mg = cit(8, 2.0, "content").move_to([2.45, -1.4, 0])
        lta = nomme(ta, "Thomas Aeschi"); lmg = nomme(mg, "Michael Graber")
        zta = T("Zoug", 38, CREME).next_to(lta, DOWN, buff=0.2); zmg = T("Valais", 38, CREME).next_to(lmg, DOWN, buff=0.2)
        def place_vide(m): return VGroup(DashedVMobject(RoundedRectangle(corner_radius=0.2, width=1.5, height=2.2, stroke_color=CREME, stroke_width=4), num_dashes=22), T("?", 70, AMBRE)).move_to(m.get_center())
        v1, v2 = place_vide(ta), place_vide(mg)
        g2 = VGroup(gr, lgr)   # le groupe rapetisse, son étiquette garde sa taille (aucun texte sous 38 points)
        self.at(W("04a", "propose") - 0.35, gr.animate.scale(0.62).move_to([0, 3.95, 0]), lgr.animate.scale(38 / 40).move_to([0, 2.85, 0]), FadeIn(carte, scale=0.95), FadeIn(v1), FadeIn(v2), rt=0.4)
        self.at(W("04a", "deux") - 0.2, v1.animate(rate_func=there_and_back).scale(1.12), v2.animate(rate_func=there_and_back).scale(1.12), rt=0.3)
        self.at(W("04b", "thomas") - 0.45, FadeOut(v1), entre(ta), FadeIn(zta), rt=0.3)
        self.play(FadeIn(lta, shift=0.1 * UP), run_time=0.25)
        self.at(W("04b", "michael") - 0.6, FadeOut(v2), entre(mg), FadeIn(zmg), rt=0.3)
        self.play(FadeIn(lmg, shift=0.1 * UP), run_time=0.25)
        tkh = T("TICKET", 54, AMBRE).move_to(carte.get_top() + [0, -0.6, 0])
        self.at(W("04c", "ticket") - 0.35, FadeIn(tkh, scale=1.4), carte.animate(rate_func=there_and_back).scale(1.02), rt=0.35)

        # ---------- 05 — Mais 3 jours avant l'élection, Michael Graber se retire. Le lundi, Marco Chiesa prend sa place.
        jours = VGroup(tuile_jour("Dimanche", 3.0), tuile_jour("Lundi", 2.1), tuile_jour("Mercredi", 3.0)).arrange(RIGHT, buff=0.3).move_to([0, 4.15, 0])
        le = T("Élection", 38, AMBRE).next_to(jours[2], DOWN, buff=0.18)
        self.at(S("05a") - 0.25, FadeOut(g2), rt=0.2)
        self.at(W("05a", "trois") - 0.3, LaggedStart(*[FadeIn(j, shift=0.12 * DOWN) for j in jours], lag_ratio=0.1), FadeIn(le), rt=0.45)
        self.play(jours[0].f.animate.set_fill(AMBRE, 1), jours[0][1].animate.set_color(ENCRE), run_time=0.25)
        humeur(mg, "triste")
        trou = place_vide(mg)
        self.at(W("05a", "retire") - 0.45, VGroup(mg, lmg, zmg).animate.shift(4.2 * RIGHT).set_opacity(0), rt=0.55)
        self.remove(mg, lmg, zmg); self.play(FadeIn(trou, scale=0.8), run_time=0.25)
        mc = cit(4, 2.0, "content").move_to([6.4, -1.4, 0]); self.add(mc)
        self.at(S("05b") - 0.05, jours[0].f.animate.set_fill(ROUGE_4, 0.85), jours[0][1].animate.set_color(CREME), jours[1].f.animate.set_fill(AMBRE, 1), jours[1][1].animate.set_color(ENCRE), rt=0.3)
        self.at(W("05b", "marco") - 0.4, FadeOut(trou), mc.animate.move_to([2.45, -1.4, 0]), rt=0.5)
        lmc = nomme(mc, "Marco Chiesa")
        self.play(FadeIn(lmc, shift=0.1 * UP), mc.animate(rate_func=there_and_back).shift(0.18 * UP), run_time=0.3)

        # ---------- 06 — Ces 2 noms ne lient personne : aux 2 premiers tours, chaque parlementaire peut voter pour toute personne éligible.
        tkg = VGroup(carte, tkh, ta, lta, zta, mc, lmc)
        self.at(S("06a") - 0.3, FadeOut(jours), FadeOut(le), rt=0.2)
        nl = cartouche(["Le ticket ne lie personne"], 42).move_to([0, 4.1, 0])
        mini = VGroup(RoundedRectangle(corner_radius=0.25, width=4.4, height=3.0, fill_color=ROUGE_4, fill_opacity=0.85, stroke_color=CREME, stroke_width=5))
        mini.add(T("TICKET", 38, AMBRE).move_to(mini[0].get_top() + [0, -0.45, 0]), VGroup(cit(0, 1.5, "content"), cit(4, 1.5, "content")).arrange(RIGHT, buff=0.8).move_to(mini[0].get_center() + [0, -0.4, 0]))
        mini.move_to([-2.6, 1.6, 0])
        self.at(S("06a") + 0.1, FadeOut(tkg, scale=0.6), FadeIn(mini, scale=1.2), FadeIn(nl, shift=0.15 * DOWN), rt=0.45)
        t1 = cartouche(["1er tour"], 40).move_to([2.9, 2.35, 0]); t2 = cartouche(["2e tour"], 40).move_to([2.9, 1.05, 0])
        k1 = coche(True, 0.36).move_to(t1.get_corner(UR) + [0.05, 0.05, 0]); k2 = coche(True, 0.36).move_to(t2.get_corner(UR) + [0.05, 0.05, 0])
        self.at(W("06b", "premier") - 0.5, FadeIn(t1, shift=0.12 * LEFT), FadeIn(t2, shift=0.12 * LEFT), rt=0.3)
        self.play(FadeIn(k1, scale=0.4), FadeIn(k2, scale=0.4), run_time=0.25)
        pa = cit(3, 2.1, "decide").move_to([-2.95, -2.75, 0]); lpa = nomme(pa, "Parlementaire", 38, 0.15)
        self.at(W("06b", "chaque") - 0.3, entre(pa), FadeIn(lpa), rt=0.3)
        bf = RoundedRectangle(corner_radius=0.12, width=5.3, height=3.0, fill_color=CREME, fill_opacity=1, stroke_width=0)
        bh = Rectangle(width=5.3, height=0.8, fill_color=ENCRE, fill_opacity=1, stroke_width=0).align_to(bf, UP)
        bu = VGroup(bf, bh, T("Bulletin", 38, CREME).move_to(bh), VGroup(T("Le nom de toute", 38, ENCRE), T("personne éligible", 38, ENCRE)).arrange(DOWN, buff=0.16).move_to(bf.get_center() + [0, -0.4, 0])).move_to([2.35, -2.85, 0])
        self.at(W("06b", "voter") - 0.35, FadeIn(bu, shift=0.25 * LEFT), pa.animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.4)

        # ---------- 07 — Premier tour : 82 voix pour Marco Chiesa, 79 pour Thomas Aeschi. 2 autres personnes en reçoivent 35 et 34. Il en faut 123…
        self.vider(S("07a") - 0.32, rt=0.25)
        tt1 = bandeau("1er tour", 46); tt1.move_to([X0 + tt1.width / 2 - 0.1, 4.35, 0])
        ys = [2.85, 1.4, -0.05, -1.5]
        l1, l2, l3, l4 = ligne("Marco Chiesa", ys[0], CIEL), ligne("Thomas Aeschi", ys[1], CREME), ligne("Delphine Klopfenstein Broggini", ys[2], "#F6A5A5"), ligne("Céline Amaudruz", ys[3], LILAS)
        self.at(S("07a") - 0.02, FadeIn(tt1, shift=0.15 * DOWN), rt=0.3)
        b1, n1 = barre(l1, 82); b2, n2 = barre(l2, 79); b3, n3_ = barre(l3, 35); b4, n4 = barre(l4, 34)
        self.at(S("07b") - 0.1, FadeIn(l1), pousse(b1), rt=0.5); self.play(FadeIn(n1, scale=1.3), run_time=0.2)
        self.at(W("07b", "79") - 0.45, FadeIn(l2), pousse(b2), rt=0.45); self.play(FadeIn(n2, scale=1.3), run_time=0.2)
        self.at(S("07c") - 0.05, FadeIn(l3), FadeIn(l4), rt=0.3)
        self.at(W("07c", "35") - 0.4, pousse(b3), rt=0.3); self.play(FadeIn(n3_, scale=1.3), run_time=0.15)
        self.at(W("07c", "34") - 0.3, pousse(b4), rt=0.3); self.play(FadeIn(n4, scale=1.3), run_time=0.15)
        sx = xv(123)
        sl_ = DashedLine([sx, -2.15, 0], [sx, 3.75, 0], color=AMBRE, stroke_width=7); s123 = T("123", 50, AMBRE).move_to([sx, 4.2, 0])
        self.at(W("07d", "123") - 0.45, Create(sl_), rt=0.35); self.play(FadeIn(s123, scale=1.4), run_time=0.25)
        mj = cartouche(["Plus de la moitié", "des 244 bulletins valables"], 38).move_to([0, -3.55, 0])
        self.at(W("07e", "moitie") - 0.35, FadeIn(mj, shift=0.15 * UP), rt=0.35)

        # ---------- 08 — Deuxième tour : il monte à 114. Toujours pas assez.   (le tableau devient celui de Marco Chiesa, un tour par ligne)
        tmc = bandeau("Marco Chiesa", 46); tmc.move_to([X0 + tmc.width / 2 - 0.1, 4.35, 0])
        e1 = T("1er tour", 38, WHITE); e1.move_to([X0 + e1.width / 2, ys[0] + 0.42, 0])
        self.at(S("08a") - 0.3, FadeOut(VGroup(l2, b2, n2, l3, b3, n3_, l4, b4, n4, mj)), FadeOut(tt1), rt=0.25)
        self.play(FadeIn(tmc), Transform(l1.nom, e1), sl_.animate.put_start_and_end_on([sx, -1.0, 0], [sx, 3.75, 0]), run_time=0.3)
        r2_ = ligne("2e tour", ys[1], CIEL); c2, m2 = barre(r2_, 114)
        self.at(W("08a", "monte") - 0.5, FadeIn(r2_), rt=0.2)
        self.play(pousse(c2), run_time=0.6); self.play(FadeIn(m2, scale=1.3), run_time=0.2)
        pa2 = puce("Toujours pas assez", 42).move_to([0, -2.2, 0]); xn = coche(False, 0.34).next_to(m2, RIGHT, buff=0.25)
        self.at(S("08b") - 0.1, FadeIn(pa2, shift=0.15 * UP), FadeIn(xn, scale=0.4), rt=0.3)

        # ---------- 09 — Troisième tour : il ne reste que 3 noms. Marco Chiesa réunit 132 voix. La majorité absolue est franchie : il est élu.
        r3_ = ligne("3e tour", ys[2], CIEL); c3, m3 = barre(r3_, 132)
        self.at(S("09a") - 0.2, FadeOut(pa2), FadeIn(r3_), rt=0.25)
        def chip(k, nom, y):
            b = cit(k, 0.95, "content"); b.move_to([-4.3, y, 0]); t = T(nom, 38, WHITE); t.move_to([-3.55 + t.width / 2, y, 0]); return VGroup(b, t)
        ch = [chip(4, "Marco Chiesa", -2.0), chip(0, "Thomas Aeschi", -3.1), chip(3, "Céline Amaudruz", -4.2)]
        self.at(W("09a", "reste") - 0.3, LaggedStart(*[FadeIn(c, shift=0.15 * RIGHT) for c in ch], lag_ratio=0.2), rt=0.6)
        self.at(W("09b", "reunit") - 0.3, pousse(c3), rt=0.75); self.play(FadeIn(m3, scale=1.3), run_time=0.2)
        fa9 = siege(1.7).move_to([3.3, -3.2, 0]); mc9 = cit(4, 1.9, "content").move_to(fa9.get_center() + [0, 0.2, 0])
        self.at(S("09c") - 0.1, FadeIn(fa9, scale=0.85), rt=0.3)
        self.at(W("09c", "franchie") - 0.45, sl_.animate(rate_func=there_and_back).set_stroke(width=14), s123.animate(rate_func=there_and_back).scale(1.3), rt=0.4)
        ok = coche(True, 0.36).next_to(m3, RIGHT, buff=0.25)
        self.play(FadeIn(ok, scale=0.4), run_time=0.2)
        elu = tampon_vert("Élu", 50).move_to([4.15, -1.7, 0]).rotate(-0.08)
        self.at(S("09d") - 0.15, FadeIn(mc9, shift=0.4 * DOWN), ch[1].animate.set_opacity(0.4), ch[2].animate.set_opacity(0.4), rt=0.3)
        self.play(FadeIn(elu, scale=1.6), mc9.animate(rate_func=there_and_back).shift(0.2 * UP), run_time=0.3)

        # ---------- 10 — À votre avis : l'Assemblée fédérale aurait-elle pu élire quelqu'un d'un autre parti ? Écrivez votre réponse en commentaire.
        self.vider(S("10a") - 0.32, rt=0.25)
        qv = T("À votre avis", 60, AMBRE).move_to([0, 4.2, 0])
        hm = hemicycle(1.0); hm.set(width=4.3); hm.move_to([0, 2.55, 0]); lh = bandeau("L'Assemblée fédérale", 38).move_to([0, 0.95, 0])
        self.at(S("10a") - 0.02, FadeIn(qv, scale=0.9), FadeIn(hm, scale=0.9), rt=0.3)
        self.at(W("10b", "assemblee") - 0.25, FadeIn(lh, shift=0.12 * UP), rt=0.25)
        qf = question(["Pouvait-elle élire", "quelqu'un d'un", "autre parti ?"], 56).move_to([0, -1.45, 0])
        self.at(W("10b", "aurait") - 0.3, FadeIn(qf, scale=0.9), rt=0.35)
        lc = puce("Votre réponse en commentaire", 40).move_to([0, -4.1, 0])
        self.at(S("10c") + 0.1, FadeIn(lc, shift=0.15 * UP), qf.animate(rate_func=there_and_back).scale(1.04), rt=0.4)

        # ---------- Sortie — le logo et la marque sonore, comme à la fin des vidéos
        self.vider(D + 0.15, rt=0.25)
        sy = symbole(1.25).move_to([0, 1.5, 0]); nom = T("L’étude du droit", 82, WHITE).move_to([0, -1.2, 0])
        sl = VGroup(T("Le droit suisse démocratisé,", 38, CREME, False), T("notion par notion", 38, CREME, False)).arrange(DOWN, buff=0.16).move_to([0, -2.95, 0])
        for k in (2, 1, 0): self.play(FadeIn(sy.etages[k], shift=0.25 * UP), run_time=0.11)
        self.play(Create(sy.toit), FadeIn(nom, shift=0.15 * UP), run_time=0.35)
        self.play(FadeIn(sl), run_time=0.3)
        self.at(D + APRES)
