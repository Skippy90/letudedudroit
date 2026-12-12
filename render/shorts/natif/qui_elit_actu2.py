"""Reel d'actualité « Qui élit le Conseil fédéral ? » (9 décembre 2026), version finale : accroche datée, deux premières phrases redites par l'autrice
(« le peuple suisse n'a élu aucune d'entre elles »), voix de la vidéo validée à partir du passage 2, puis « Le nouvel élu s'appelle Marco Chiesa. » et l'appel.
Le nom apparaît à l'image parce que la voix de l'autrice le dit : un bonhomme de la série, sans ressemblance, une étiquette de nom, aucun parti.
Les repères de temps viennent du montage de la voix (render/shorts/natif/monter_reel2.py).
Rendu : REEL_V=b manim render -r 1080,1000 --fps 30 qui_elit_actu.py QuiElitActu"""
import json, os, sys
sys.path.insert(0, "/home/claude/cf")
os.environ.setdefault("D296_TIMINGS", "/home/claude/letudedudroit/voice/droit-constitutionnel/03-conseil-federal/timings.json")
from briques import *
from temps import S, E, W, M
from qui_elit import carte_large, cartouche

config.frame_height = 10.0; config.frame_width = 10.8
R = json.load(open(f"/tmp/reel/out2/reperes-{os.environ.get('REEL_V', 'brut')}.json"))
AVANT = 0.45           # entrée, avant le premier mot
APRES = 2.3            # sortie : logo et marque sonore
X0, C0, A0, D = R["X0"], R["C0"], R["A0"], R["D"]
V0, COUPE = R["V0"], R["COUPE"]   # la voix de la vidéo reprend à COUPE (temps de la vidéo), posée à V0 (temps de la voix montée)


class QuiElitActu(Scene):
    def at(self, t, *anims, rt=0.3, video=False):
        """t : instant de la narration de la vidéo (extrait), ou instant de la voix montée si video=True."""
        d = (t if video else M(t) - COUPE + V0) + AVANT - self.renderer.time
        if d > 1 / 30: self.wait(d)
        elif d < -0.15: print(f"RETARD {d:.2f} s à {t:.2f} s")
        if anims: self.play(*anims, run_time=rt)

    def vider(self, t, garder=(), rt=0.3, video=False):
        self.at(t, video=video)
        g = set()
        for m in (*garder, *self.deco): g.update(m.get_family())
        out = [m for m in self.mobjects if m not in g]
        if out: self.play(*[FadeOut(m) for m in out], run_time=rt)

    def construct(self):
        self.camera.background_color = ROUGE
        self.deco = [Circle(3.6, fill_color=ROUGE_2, fill_opacity=0.30, stroke_width=0).move_to([-3.9, 2.9, 0]),
                     Circle(2.9, fill_color=ROUGE_2, fill_opacity=0.30, stroke_width=0).move_to([4.1, -3.4, 0])]
        self.add(*self.deco)

        # Accroche — la couverture : un fauteuil vide, la date, la question. Tout est là dès la première image.
        dt = bandeau("9 décembre 2026", 40).move_to([0, 4.4, 0])
        # Le drapeau suisse dès la première image (demande du 9 décembre 2026) : on sait tout de suite de quel pays on parle. Un carré, pas d'écusson.
        cd = 1.3; dr = VGroup(Square(cd, fill_color="#DA291C", fill_opacity=1, stroke_color=CREME, stroke_width=9),
                              Rectangle(width=cd * 0.625, height=cd * 0.1875, fill_color=WHITE, fill_opacity=1, stroke_width=0),
                              Rectangle(width=cd * 0.1875, height=cd * 0.625, fill_color=WHITE, fill_opacity=1, stroke_width=0)).move_to([4.25, 3.95, 0])
        fa = siege(1.9).move_to([0, 2.0, 0]); pq = T("?", 120, AMBRE).move_to(fa.get_center() + [0, 0.55, 0])
        l1 = T("Un fauteuil très convoité", 50, WHITE).move_to([0, -0.75, 0])
        q0 = question(["Qui l'a attribué ?"], 58).move_to([0, -2.6, 0])
        self.add(dt, dr, fa, pq, l1, q0)
        self.wait(0.1)
        self.play(pq.animate(rate_func=there_and_back).scale(1.25), q0.animate(rate_func=there_and_back).scale(1.06), run_time=0.35)
        # « un fauteuil très convoité » : le fauteuil s'éclaire
        halo = Circle(1.9, stroke_color=AMBRE, stroke_width=10, fill_opacity=0).move_to(fa)
        self.at(R["fauteuil"] - 0.15, Create(halo), fa.animate(rate_func=there_and_back).scale(1.08), rt=0.5, video=True)
        # « a trouvé preneur » : une personne s'y assoit (elle passe devant le siège), tampon « Élu »
        pe = cit(4, 2.2, "content").move_to([-4.2, -4.2, 0])   # un homme (le tampon dit « Élu »), d'une couleur que ne porte aucun des trois citoyens
        self.add(pe); self.bring_to_front(pe)
        self.at(R["preneur"] - 0.2, FadeOut(pq), FadeOut(halo), pe.animate(path_arc=-0.6).move_to(fa.get_center() + [0, 0.22, 0]), rt=0.6, video=True)
        el = tampon_vert("Élu", 40).move_to([2.7, 3.0, 0]).rotate(-0.08)
        self.play(FadeIn(el, scale=1.6), run_time=0.25)
        # « Le peuple, lui, n'a pas voté » : vous, l'urne, la pastille rouge
        vous = au_pied(trio(1.9, "content"), -3.1, -4.35); lv = bandeau("Le peuple", 38).next_to(vous, RIGHT, buff=0.3).shift(0.55 * DOWN)
        ur = urne(1.7).move_to([3.2, -3.4, 0])
        self.at(R["peuple"] - 0.25, FadeOut(q0), FadeOut(l1), entre(vous), FadeIn(lv), FadeIn(ur, scale=0.7), rt=0.35, video=True)
        pn = pastille_non(ur, 0.5); la = puce("Le peuple suisse n'a pas voté", 46).move_to([0, -0.8, 0])
        self.at(R["vote"] - 0.2, FadeIn(pn, scale=0.4), FadeIn(la, shift=0.15 * UP), rt=0.3, video=True)
        humeur(vous, "perplexe")

        # Extrait de la vidéo — la scène de qui_elit.py, à partir de sa première image
        self.vider(X0 - 0.3, rt=0.25, video=True)
        n7 = T("7", 250, AMBRE).move_to([-3.5, 3.05, 0])
        pal = palais_ch(1.0); pal.set(width=4.9); pal.move_to([1.9, 3.0, 0])
        co = conseil(1.6, "content"); co.set(width=9.7); au_pied(co, 0, -1.55)
        lco = bandeau("Le Conseil fédéral", 38).next_to(co, DOWN, buff=0.25)
        q0 = question(["Qui les élit ?"], 62).move_to([0, -4.0, 0])
        self.at(X0 + 0.02, FadeIn(VGroup(n7, pal, co, lco, q0), scale=0.96), rt=0.25, video=True)
        # 1.1 — sept personnes dirigent le gouvernement suisse
        self.at(R["dirige"] - 0.3, video=True); self.play(LaggedStart(*[b.animate(rate_func=there_and_back).shift(0.22 * UP) for b in co], lag_ratio=0.08), run_time=0.7)

        # 1.2 — vous n'avez élu directement aucune d'entre elles
        self.at(R["s12"] - 0.3, FadeOut(VGroup(n7, pal, lco, q0)), co.animate.set(width=6.6).move_to([0, 3.7, 0]), rt=0.4, video=True)
        vous = au_pied(trio(2.0, "content"), -2.6, -3.75); lv = bandeau("Le peuple suisse", 38).next_to(vous, DOWN, buff=0.2)
        ur = urne(1.9).move_to([2.4, -2.9, 0])
        self.at(R["particularite"] - 0.5, entre(vous), FadeIn(lv), rt=0.3, video=True)
        self.at(R["elu"] - 0.9, FadeIn(ur, scale=0.7), glisser_bulletins(ur, list(vous)), rt=0.8, video=True)
        lc = lien_casse(ur.get_top() + [0, 0.35, 0], co.get_bottom() + [1.3, -0.3, 0])
        la = cartouche(["Le peuple suisse", "n'a élu aucune", "d'entre elles"], 38).move_to([-2.55, 0.55, 0])   # formule demandée par l'autrice le 9 décembre 2026
        self.at(R["aucune"] - 0.4, Create(lc), FadeIn(la, shift=0.15 * UP), rt=0.4, video=True)
        humeur(vous, "perplexe")

        # 2.1 — ce sont 246 parlementaires qui choisissent les membres du Conseil fédéral, lors d'un scrutin secret organisé à Berne
        self.vider(S(2, 1) - 0.4, rt=0.3)
        hm = hemicycle(1.0); hm.set(width=8.4); hm.move_to([0, -2.05, 0])
        self.at(S(2, 1) - 0.1, FadeIn(hm, scale=0.9), rt=0.2)
        self.at(W(2, 1, "deux") - 0.25)
        nb = compteur_anime(self, [-2.55, 1.15, 0], 0, 246, 0.6, 112); lp = T("parlementaires", 42, CREME).next_to(nb, RIGHT, buff=0.3).shift(0.12 * DOWN)
        self.play(FadeIn(lp), run_time=0.15)
        c7 = conseil(1.0, "content"); c7.set(width=6.4); c7.move_to([0, 3.95, 0]); f7 = fleche([0, 1.95, 0], [0, 3.0, 0])
        self.at(W(2, 1, "choisissent") - 0.4, GrowArrow(f7), LaggedStart(*[entre(b) for b in c7], lag_ratio=0.06), rt=0.5)
        ur = urne(2.0).move_to([-0.9, -1.9, 0]); cd = cadenas(1.7).move_to([1.5, -1.9, 0]); ls = bandeau("Scrutin secret", 42).move_to([0, -3.55, 0])
        self.at(W(2, 1, "scrutin") - 0.45, hm.animate.set_opacity(0.22), FadeIn(ur, scale=0.7), FadeIn(cd, scale=0.5), FadeIn(ls, shift=0.15 * UP), rt=0.35)
        lb = puce("À Berne", 40).move_to([0, -4.5, 0])
        self.at(W(2, 1, "berne") - 0.4, FadeIn(lb, scale=0.8), rt=0.3)

        # 3.1 — et le plus surprenant ?
        self.vider(S(3, 1) - 0.4, rt=0.3)
        q = question(["Et le plus", "surprenant ?"], 76).move_to([0, 0.4, 0])
        self.at(S(3, 1) - 0.02, FadeIn(q, scale=0.85), rt=0.35)

        # 3.2 à 3.4 — pas nécessaire : être parlementaire, appartenir à un parti, avoir présenté sa candidature
        self.at(S(3, 2) - 0.35, q.animate.scale(0.5).move_to([0, 4.25, 0]), rt=0.3)
        tn = bandeau("Pas nécessaire pour être élu :", 40).move_to([0, 3.15, 0])
        ks = [carte_large(ic_parlement(1.0), ["Être parlementaire"], 1.5),
              carte_large(manif(3, 0.9, "content", 1), ["Appartenir", "à un parti"], -0.95),
              carte_large(VGroup(feuille("Candidature", ["Je me présente", "au Conseil fédéral"], 0.5)), ["Avoir présenté", "sa candidature"], -3.4)]
        bx = [pastille_non(k.tu, 0.42) for k in ks]
        self.at(S(3, 2) - 0.02, FadeIn(tn, shift=0.15 * DOWN), rt=0.3)
        self.at(W(3, 2, "nécessaire") - 0.5, entre(ks[0]), rt=0.3)
        self.at(W(3, 2, "parlementaire") - 0.2, FadeIn(bx[0], scale=0.4), rt=0.3)
        self.at(S(3, 3) - 0.2, entre(ks[1]), rt=0.3)
        self.at(W(3, 3, "parti") - 0.2, FadeIn(bx[1], scale=0.4), rt=0.3)
        self.at(S(3, 4) - 0.2, entre(ks[2]), rt=0.3)
        self.at(W(3, 4, "candidature") - 0.2, FadeIn(bx[2], scale=0.4), rt=0.3)

        # 4.1 — en théorie, une personne qui remplit les conditions constitutionnelles peut donc être élue au gouvernement
        self.vider(S(4, 1) - 0.45, rt=0.3)
        c6 = conseil(1.0, "content", n=6); c6.set(width=5.6); c6.move_to([-0.9, 3.6, 0]); lg = bandeau("Le gouvernement", 36).next_to(c6, DOWN, buff=0.22).shift(0.6 * LEFT)
        pers = au_pied(cit(1, 2.5, "content"), -3.1, -3.7); lpn = bandeau("Une personne", 38).next_to(pers, DOWN, buff=0.2)
        self.at(S(4, 1) - 0.1, FadeIn(c6, shift=0.2 * DOWN), FadeIn(lg), entre(pers), FadeIn(lpn), rt=0.3)
        cond = cartouche(["Remplit les conditions", "constitutionnelles"], 36).move_to([1.75, -2.2, 0]); ok = coche(True, 0.42).move_to(cond.get_corner(UR) + [-0.05, -0.05, 0])
        self.at(W(4, 1, "remplit") - 0.3, FadeIn(cond, shift=0.15 * LEFT), rt=0.3)
        self.at(W(4, 1, "conditions") + 0.3, FadeIn(ok, scale=0.4), rt=0.25)
        place = c6.get_right() + [0.62, 0, 0]
        self.at(W(4, 1, "élue") - 0.45, FadeOut(VGroup(lpn, cond, ok)), pers.animate.set(height=c6.height).move_to([place[0], c6.get_center()[1], 0]), rt=0.5)
        el = tampon_vert("Élue", 36).move_to([place[0] + 0.75, 2.25, 0]).rotate(-0.08)
        self.play(FadeIn(el, scale=1.6), pers.animate(rate_func=there_and_back).shift(0.2 * UP), run_time=0.3)

        # 4.2 — même sans avoir fait campagne pour cette fonction
        meg = megaphone(2.6).move_to([0, -1.6, 0]); pn = pastille_non(meg, 0.55); lm = puce("Sans avoir fait campagne", 42).move_to([0, -3.75, 0])
        self.at(S(4, 2) - 0.15, FadeIn(meg, scale=0.7), rt=0.3)
        self.at(W(4, 2, "campagne") - 0.45, FadeIn(pn, scale=0.4), FadeIn(lm, shift=0.15 * UP), rt=0.3)


        # Chute — « Le nouvel élu s'appelle Marco Chiesa. » : le fauteuil de l'accroche, l'homme en bleu, son nom sur une étiquette. Aucun parti.
        self.vider(C0 - 0.25, rt=0.22, video=True)
        fa2 = siege(2.0).move_to([0, 2.0, 0]); pe2 = cit(4, 2.3, "content").move_to(fa2.get_center() + [0, 0.23, 0])
        el2 = tampon_vert("Élu", 44).move_to([2.9, 3.4, 0]).rotate(-0.08)
        d2 = bandeau("9 décembre 2026", 38).move_to([0, 4.45, 0])
        self.at(C0 + 0.05, FadeIn(VGroup(fa2, pe2, d2), scale=0.92), rt=0.3, video=True)
        self.play(FadeIn(el2, scale=1.6), run_time=0.25)
        nm = question(["Marco Chiesa"], 70).move_to([0, -1.6, 0]); cf = bandeau("Nouveau conseiller fédéral", 40).move_to([0, -3.2, 0])
        self.at(R["nom"] - 0.25, FadeIn(nm, scale=0.85), pe2.animate(rate_func=there_and_back).shift(0.18 * UP), rt=0.35, video=True)
        self.play(FadeIn(cf, shift=0.15 * UP), run_time=0.25)

        # Appel — « Vous le saviez ? Dites-le en commentaire. »
        self.vider(A0 - 0.22, rt=0.2, video=True)
        qs = question(["Vous le saviez ?"], 70).move_to([0, 1.6, 0])
        self.at(A0 + 0.05, FadeIn(qs, scale=0.85), rt=0.3, video=True)
        bulle = RoundedRectangle(corner_radius=0.5, width=3.0, height=1.9, fill_color=CREME, fill_opacity=1, stroke_width=0).move_to([0, -1.7, 0])
        queue_b = Triangle(fill_color=CREME, fill_opacity=1, stroke_width=0).scale(0.38).rotate(PI).move_to(bulle.get_bottom() + [-0.7, -0.2, 0])
        pts = VGroup(*[Dot(radius=0.17, color=ROUGE) for _ in range(3)]).arrange(RIGHT, buff=0.3).move_to(bulle)
        lc = puce("Dites-le en commentaire", 44).move_to([0, -4.0, 0])
        self.at(A0 + 1.1, FadeIn(VGroup(bulle, queue_b), scale=0.7), LaggedStart(*[FadeIn(p, scale=0.3) for p in pts], lag_ratio=0.3), FadeIn(lc, shift=0.15 * UP), rt=0.45, video=True)

        # Sortie — le logo et la marque sonore, comme à la fin des vidéos
        self.vider(D + 0.05, rt=0.25, video=True)
        sy = symbole(1.25).move_to([0, 1.5, 0]); nom = T("L’étude du droit", 82, WHITE).move_to([0, -1.2, 0])
        sl = VGroup(T("Le droit suisse démocratisé,", 38, CREME, False), T("notion par notion", 38, CREME, False)).arrange(DOWN, buff=0.16).move_to([0, -2.95, 0])
        for k in (2, 1, 0): self.play(FadeIn(sy.etages[k], shift=0.25 * UP), run_time=0.11)
        self.play(Create(sy.toit), FadeIn(nom, shift=0.15 * UP), run_time=0.35)
        self.play(FadeIn(sl), run_time=0.3)
        self.at(D + APRES, video=True)
