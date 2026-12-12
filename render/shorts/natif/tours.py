"""Short écrit pour le format vertical : « Pourquoi plusieurs tours ? » (passages 48 à 54 de la vidéo sur le Conseil fédéral).
La voix est celle de la vidéo validée ; seule l'image est redessinée, pour une scène de 1080 × 1000 points où tout se lit sur un téléphone.
Actualité du 9 décembre 2026 : l'Assemblée fédérale a élu un membre du Conseil fédéral au troisième tour (admin.ch ; RTS). Aucun nom, aucun parti à l'image.
Déroulement : la couverture (0,6 s), la question, les règles tour par tour sur trois cartes, la chute (la majorité absolue), la sortie (logo et marque sonore).
Rendu : manim render -r 1080,1000 --fps 30 tours.py Tours"""
import os, sys
sys.path.insert(0, "/home/claude/cf")
os.environ.setdefault("D296_TIMINGS", "/home/claude/letudedudroit/voice/droit-constitutionnel/03-conseil-federal/timings.json")
from briques import *
from temps import S, E, W, M

config.frame_height = 10.0; config.frame_width = 10.8
T0 = 365.75            # début de l'extrait dans la vidéo
AVANT = 0.6            # entrée, avant le premier mot
VOIX = 42.85           # durée de l'extrait de voix (temps de la vidéo)
APRES = 2.3            # sortie : logo et marque sonore
LARG = 9.9             # largeur d'une carte
GAUCHE = -LARG / 2


def carte_tour(titre, n, haut, extra=0.0):
    """Carte sombre sur toute la largeur : le nom du tour en étiquette, puis n lignes de règle, une par rangée."""
    h = 0.75 + 0.82 * n + extra
    f = RoundedRectangle(corner_radius=0.22, width=LARG, height=h, fill_color=ROUGE_4, fill_opacity=1, stroke_width=0).move_to([0, haut - h / 2, 0])
    e = puce(titre, 40); e.move_to([GAUCHE + 0.35 + e.width / 2, haut, 0])
    g = VGroup(f, e); g.haut = haut; return g


def regle(carte, rang, ok, texte, sous=None):
    """Une règle dans une carte : pastille verte ou rouge, texte de 38 points ; « sous » ajoute une précision sur la ligne suivante."""
    y = carte.haut - 0.95 - 0.82 * rang
    c = coche(ok, 0.3).move_to([GAUCHE + 0.6, y, 0])
    t = T(texte, 38, CREME); t.move_to([GAUCHE + 1.15 + t.width / 2, y, 0])
    g = VGroup(c, t)
    if sous:
        s = T(sous, 38, CREME, False); s.move_to([GAUCHE + 1.15 + s.width / 2, y - 0.7, 0]); g.add(s); g.sous = s
    return g


class Tours(Scene):
    def at(self, t, *anims, rt=0.3, video=False):
        """t : instant de la narration (ou de la vidéo si video=True). L'extrait commence à T0 ; la scène commence AVANT secondes plus tôt."""
        d = (t if video else M(t)) - T0 + AVANT - self.renderer.time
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

        # Entrée — la couverture : tout est là dès la première image.
        n3 = T("3 tours", 180, AMBRE).move_to([0, 3.15, 0])
        l1 = T("pour élire un conseiller fédéral", 42, WHITE).move_to([0, 1.5, 0])
        dt = bandeau("9 décembre 2026", 40).move_to([0, 0.55, 0])
        ch = VGroup(*[puce(x, 38) for x in ("1er tour", "2e tour", "3e tour")]).arrange(RIGHT, buff=0.75).move_to([0, -1.25, 0])
        fc = VGroup(*[fl(ch[k].get_right() + [0.1, 0, 0], ch[k + 1].get_left() + [-0.1, 0, 0], AMBRE, 8) for k in range(2)])
        q0 = question(["Pourquoi plusieurs tours ?"], 48).move_to([0, -3.45, 0])
        self.add(n3, l1, dt, ch, fc, q0)
        self.wait(0.1)
        self.play(n3.animate(rate_func=there_and_back).scale(1.1), q0.animate(rate_func=there_and_back).scale(1.08), run_time=0.4)

        # 48.1 — mais que se passe-t-il si personne n'obtient suffisamment de voix ?
        self.vider(S(48, 1) + 0.25, rt=0.3)
        q = question(["Et si personne n'obtient", "assez de voix ?"], 56).move_to([0, 2.7, 0])
        piste = RoundedRectangle(corner_radius=0.12, width=8.6, height=0.8, fill_color=ROUGE_4, fill_opacity=1, stroke_width=0).move_to([0, -0.9, 0])
        plein = Rectangle(width=0.02, height=0.8, fill_color=CREME, fill_opacity=1, stroke_width=0).move_to(piste.get_left() + [0.01, 0, 0])
        trait = DashedLine([0.25, -0.15, 0], [0.25, -1.65, 0], color=AMBRE, stroke_width=7, dash_length=0.14)
        lm = T("majorité absolue", 40, AMBRE).move_to([0.25, 0.25, 0])
        self.at(S(48, 1) + 0.6, FadeIn(q, scale=0.85), rt=0.3)
        self.at(W(48, 1, "personne") - 0.3, FadeIn(piste), FadeIn(trait), FadeIn(lm, shift=0.1 * UP), rt=0.3)
        self.add(plein)
        self.play(plein.animate.stretch_to_fit_width(3.75).move_to(piste.get_left() + [1.875, 0, 0]), run_time=0.6)
        sg = siege(1.25).move_to([3.3, -3.2, 0]); pq = T("?", 64, AMBRE).move_to(sg.get_center() + [0, 0.35, 0])
        self.at(W(48, 1, "suffisamment") - 0.2, FadeIn(sg, scale=0.8), FadeIn(pq, scale=0.5), rt=0.3)

        # 49.1 — un deuxième tour est organisé ; 50 à 53 — les règles, tour par tour
        self.vider(S(49, 1) - 0.4, rt=0.3)
        c1 = carte_tour("1er tour", 1, 4.4); c2 = carte_tour("2e tour", 2, 2.3); c3 = carte_tour("3e tour et suivants", 3, -0.6, extra=0.7)
        self.at(S(49, 1) - 0.02, FadeIn(c1, shift=0.2 * DOWN), rt=0.25)
        self.at(S(49, 1) + 0.4, FadeIn(c2, shift=0.3 * UP), rt=0.3)
        # 50.1 — aux deux premiers tours : vote pour n'importe quelle personne éligible
        r1 = [regle(c, 0, True, "Toute personne éligible") for c in (c1, c2)]
        self.at(W(50, 1, "voter") - 0.5, FadeIn(r1[0], shift=0.15 * RIGHT), FadeIn(r1[1], shift=0.15 * RIGHT), rt=0.35)
        self.at(E(50, 1) - 0.9, *[r[0].animate(rate_func=there_and_back).scale(1.35) for r in r1], rt=0.4)
        # 51.1 / 51.2 — dès le troisième tour, aucune nouvelle candidature
        self.at(W(51, 1, "troisième") - 0.4, FadeIn(c3, shift=0.3 * UP), rt=0.3)
        r3 = regle(c3, 0, False, "Aucune nouvelle candidature")
        self.at(S(51, 2) - 0.02, FadeIn(r3, shift=0.15 * RIGHT), rt=0.3)
        # 52.1 — dès le deuxième tour : moins de dix voix, éliminé
        self.at(S(52, 1) + 0.15, c2[1].animate(rate_func=there_and_back).scale(1.15), rt=0.4)
        r10 = [regle(c2, 1, False, "Moins de 10 voix : éliminé"), regle(c3, 1, False, "Moins de 10 voix : éliminé")]
        self.at(W(52, 1, "moins") - 0.5, FadeIn(r10[0], shift=0.15 * RIGHT), FadeIn(r10[1], shift=0.15 * RIGHT), rt=0.35)
        # 53.1 — dès le troisième tour : le dernier est éliminé, sauf égalité au dernier rang
        self.at(S(53, 1) + 0.25, c3[1].animate(rate_func=there_and_back).scale(1.12), rt=0.4)
        rd = regle(c3, 2, False, "Le dernier : éliminé", "sauf égalité au dernier rang")
        self.at(W(53, 1, "moins") - 0.6, FadeIn(VGroup(rd[0], rd[1]), shift=0.15 * RIGHT), rt=0.35)
        self.at(W(53, 1, "sauf") - 0.25, FadeIn(rd.sous, shift=0.1 * UP), rt=0.3)
        self.at(E(53, 1) - 0.9, rd[0].animate(rate_func=there_and_back).scale(1.35), rt=0.4)

        # 54.1 — le scrutin se poursuit jusqu'à ce qu'une personne obtienne la majorité absolue
        self.vider(S(54, 1) - 0.4, rt=0.3)
        tt = VGroup(*[puce(x, 38) for x in ("1er tour", "2e tour", "3e tour", "…")]).arrange(RIGHT, buff=0.6).move_to([0, 3.3, 0])
        fs = VGroup(*[fl(tt[k].get_right() + [0.08, 0, 0], tt[k + 1].get_left() + [-0.08, 0, 0], AMBRE, 8) for k in range(3)])
        sg = siege(2.1).move_to([0, -0.9, 0]); lmaj = puce("Majorité absolue", 46).move_to([0, -3.6, 0])
        fz = fl([0, 2.55, 0], [0, 1.25, 0], AMBRE, 11)
        self.at(S(54, 1) - 0.02, FadeIn(tt[0]), rt=0.25)
        self.play(LaggedStart(*[AnimationGroup(GrowArrow(fs[k]), FadeIn(tt[k + 1])) for k in range(3)], lag_ratio=0.6), run_time=1.3)
        ok = coche(True, 0.42).next_to(lmaj, RIGHT, buff=0.25)
        self.at(W(54, 1, "majorité") - 0.6, GrowArrow(fz), FadeIn(sg, scale=0.85), FadeIn(lmaj, shift=0.15 * UP), rt=0.4)
        self.play(FadeIn(ok, scale=0.4), run_time=0.25)

        # Sortie — le logo et la marque sonore, comme à la fin des vidéos
        self.vider(T0 + VOIX, rt=0.25, video=True)
        sy = symbole(1.25).move_to([0, 1.5, 0]); nom = T("L’étude du droit", 82, WHITE).move_to([0, -1.2, 0])
        sl = VGroup(T("Le droit suisse démocratisé,", 38, CREME, False), T("notion par notion", 38, CREME, False)).arrange(DOWN, buff=0.16).move_to([0, -2.95, 0])
        for k in (2, 1, 0): self.play(FadeIn(sy.etages[k], shift=0.25 * UP), run_time=0.11)
        self.play(Create(sy.toit), FadeIn(nom, shift=0.15 * UP), run_time=0.35)
        self.play(FadeIn(sl), run_time=0.3)
        self.at(T0 + VOIX + APRES, video=True)
