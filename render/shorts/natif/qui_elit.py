"""Short écrit pour le format vertical : « Qui élit le Conseil fédéral ? » (passages 1 à 4 de la vidéo sur le Conseil fédéral).
La voix est celle de la vidéo validée ; seule l'image est redessinée, pour une scène de 1080 × 1000 points où tout se lit sur un téléphone.
Déroulement : une entrée (la couverture s'anime, 0,6 s), le récit, la chute (« même sans avoir fait campagne »), la sortie (logo et marque sonore).
Rendu : manim render -r 1080,1000 --fps 30 qui_elit.py QuiElit"""
import os, sys
sys.path.insert(0, "/home/claude/cf")
os.environ.setdefault("D296_TIMINGS", "/home/claude/letudedudroit/voice/droit-constitutionnel/03-conseil-federal/timings.json")
from briques import *
from temps import S, E, W, M

config.frame_height = 10.0; config.frame_width = 10.8
AVANT = 0.6            # entrée, avant le premier mot
VOIX = 36.75           # durée de l'extrait de voix (temps de la vidéo)
APRES = 2.3            # sortie : logo et marque sonore


def carte_large(icone, lignes, y, l=9.6, h=2.15, taille=42):
    """Carte crème sur toute la largeur : le dessin à gauche, le texte à droite, lisible sur un téléphone."""
    f = RoundedRectangle(corner_radius=0.22, width=l, height=h, fill_color=CREME, fill_opacity=1, stroke_width=0)
    tu = RoundedRectangle(corner_radius=0.18, width=2.9, height=h - 0.4, fill_color=ROUGE, fill_opacity=1, stroke_width=0).move_to(f.get_left() + [1.75, 0, 0])
    if icone.height / 1.35 > icone.width / 2.4: icone.set(height=1.35)
    else: icone.set(width=2.4)
    icone.move_to(tu)
    t = VGroup(*[T(x, taille, ENCRE) for x in lignes]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    t.move_to(f.get_left() + [3.4 + t.width / 2, 0, 0])
    g = VGroup(f, tu, icone, t).move_to([0, y, 0]); g.ic = icone; g.tu = tu; return g


def cartouche(lignes, taille=36):
    t = VGroup(*[T(x, taille, ENCRE) for x in lignes]).arrange(DOWN, buff=0.14)
    f = RoundedRectangle(corner_radius=0.2, width=t.width + 0.7, height=t.height + 0.55, fill_color=CREME, fill_opacity=1, stroke_width=0)
    return VGroup(f, t)


class QuiElit(Scene):
    def at(self, t, *anims, rt=0.3, video=False):
        """t : instant de la narration (ou de la vidéo si video=True). La scène commence AVANT secondes plus tôt que la voix."""
        d = (t if video else M(t)) + AVANT - self.renderer.time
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

        # Entrée — tout est là dès la première image (c'est la couverture) ; le 7 et la question s'animent avant le premier mot.
        n7 = T("7", 250, AMBRE).move_to([-3.5, 3.05, 0])
        pal = palais_ch(1.0); pal.set(width=4.9); pal.move_to([1.9, 3.0, 0])
        co = conseil(1.6, "content"); co.set(width=9.7); au_pied(co, 0, -1.55)
        lco = bandeau("Le Conseil fédéral", 38).next_to(co, DOWN, buff=0.25)
        q0 = question(["Qui les élit ?"], 62).move_to([0, -4.0, 0])
        self.add(n7, pal, co, lco, q0)
        self.wait(0.1)
        self.play(n7.animate(rate_func=there_and_back).scale(1.16), q0.animate(rate_func=there_and_back).scale(1.08), run_time=0.4)
        # 1.1 — sept personnes dirigent le gouvernement suisse
        self.at(W(1, 1, "dirige") - 0.3, LaggedStart(*[b.animate(rate_func=there_and_back).shift(0.22 * UP) for b in co], lag_ratio=0.08), rt=0.7)

        # 1.2 — vous n'avez élu directement aucune d'entre elles
        self.at(S(1, 2) - 0.3, FadeOut(VGroup(n7, pal, lco, q0)), co.animate.set(width=6.6).move_to([0, 3.7, 0]), rt=0.4)
        vous = au_pied(trio(2.0, "content"), -2.9, -3.75); lv = bandeau("Vous", 38).next_to(vous, DOWN, buff=0.2)
        ur = urne(1.9).move_to([2.4, -2.9, 0])
        self.at(W(1, 2, "particularité") - 0.5, entre(vous), FadeIn(lv), rt=0.3)
        self.at(W(1, 2, "élu") - 0.5, FadeIn(ur, scale=0.7), glisser_bulletins(ur, list(vous)), rt=0.8)
        lc = lien_casse(ur.get_top() + [0, 0.35, 0], co.get_bottom() + [1.3, -0.3, 0])
        la = puce("Pas d'élection directe", 40).move_to([-2.1, 0.9, 0])
        self.at(W(1, 2, "aucune") - 0.4, Create(lc), FadeIn(la, shift=0.15 * UP), rt=0.4)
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

        # Sortie — le logo et la marque sonore, comme à la fin des vidéos
        self.vider(VOIX, rt=0.25, video=True)
        sy = symbole(1.25).move_to([0, 1.5, 0]); nom = T("L’étude du droit", 82, WHITE).move_to([0, -1.2, 0])
        sl = VGroup(T("Le droit suisse démocratisé,", 38, CREME, False), T("notion par notion", 38, CREME, False)).arrange(DOWN, buff=0.16).move_to([0, -2.95, 0])
        for k in (2, 1, 0): self.play(FadeIn(sy.etages[k], shift=0.25 * UP), run_time=0.11)
        self.play(Create(sy.toit), FadeIn(nom, shift=0.15 * UP), run_time=0.35)
        self.play(FadeIn(sl), run_time=0.3)
        self.at(VOIX + APRES, video=True)
