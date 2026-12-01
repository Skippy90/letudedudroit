"""Illustration fixe : le lancer, tel que l'arrêt le décrit (une personne projetée par des spectateurs), sans caricature."""
from base import *
from base import _bh, _vivant


class Lancer(Scene):
    def construct(self):
        self.camera.background_color = BLEU
        sol = Line([-7.2, -2.55, 0], [7.2, -2.55, 0], color=BLEU_3, stroke_width=6)
        dq = discotheque(1.15).move_to([-4.3, 1.75, 0]).set_opacity(0.9)
        # deux spectateurs qui viennent de lancer, bras tendus
        sp = spectateurs(2, 2.0).arrange(RIGHT, buff=0.95, aligned_edge=DOWN).move_to([-4.6, -1.45, 0])
        for b in sp: b.h = 2.0; visage(b, 2.0, "content")
        bras = VGroup(*[Line(b[1].get_center() + [0.3, -0.62, 0], b[1].get_center() + [0.9, 0.05, 0], color=ENCRE, stroke_width=11).set_cap_style(CapStyleType.ROUND) for b in sp])
        # la trajectoire, du lancer au tapis
        A, C, Bz = np.array([-2.7, -0.5, 0]), np.array([0.4, 3.3, 0]), np.array([4.3, -2.1, 0])
        arc = VMobject(stroke_color=CREME, stroke_width=6).set_points_smoothly([(1 - t) ** 2 * A + 2 * t * (1 - t) * C + t ** 2 * Bz for t in np.linspace(0, 1, 30)])
        tirets = DashedVMobject(arc, num_dashes=26, dashed_ratio=0.55).set_opacity(0.85)
        t0 = 0.47; pos = (1 - t0) ** 2 * A + 2 * t0 * (1 - t0) * C + t0 ** 2 * Bz
        pa = participant(1.7, "content"); cq = casque(0.6).move_to(pa[1].get_top() + 0.03 * UP)
        vol = VGroup(pa, cq).rotate(-0.95).move_to(pos + 0.1 * UP)
        cache = Circle(1.15, fill_color=BLEU, fill_opacity=1, stroke_width=0).move_to(vol)      # la trajectoire s'interrompt derrière lui
        vent = VGroup(*[Line(vol.get_left() + [-0.25 - 0.5, y, 0], vol.get_left() + [-0.25, y + 0.12, 0], color=CREME, stroke_width=5).set_opacity(0.7) for y in (-0.35, 0.0, 0.35)])
        tp = tapis(3.4).scale(1.25).move_to([4.3, -2.3, 0])
        fl = Triangle(fill_color=CREME, fill_opacity=1, stroke_width=0).scale(0.16).rotate(-2.2).move_to(Bz + [-0.1, 0.42, 0])
        e1 = bandeau("Des spectateurs", 24).next_to(sp, DOWN, buff=0.22); e2 = bandeau("Un tapis de réception", 24).next_to(tp, DOWN, buff=0.2)
        e3 = bandeau("Le participant, casqué", 24).next_to(vol, UP, buff=0.25)
        self.add(sol, dq, tirets, cache, vent, sp, bras, tp, fl, vol, e1, e2, e3)


class Mini(Scene):
    """Fond de la miniature : le lancer seul, sans étiquette ; le titre est posé par miniature/m.html."""
    def construct(self):
        self.camera.background_color = BLEU
        sp = spectateurs(2, 2.3).arrange(RIGHT, buff=1.0, aligned_edge=DOWN).move_to([-4.7, -1.75, 0])
        for b in sp: b.h = 2.3; visage(b, 2.3, "content")
        bras = VGroup(*[Line(b[1].get_center() + [0.34, -0.7, 0], b[1].get_center() + [1.05, 0.08, 0], color=ENCRE, stroke_width=13).set_cap_style(CapStyleType.ROUND) for b in sp])
        A, C, Bz = np.array([-2.4, -0.9, 0]), np.array([2.6, 5.0, 0]), np.array([4.55, -2.3, 0])
        f = lambda t: (1 - t) ** 2 * A + 2 * t * (1 - t) * C + t ** 2 * Bz
        tirets = DashedVMobject(VMobject(stroke_color=CREME, stroke_width=8).set_points_smoothly([f(t) for t in np.linspace(0, 1, 30)]), num_dashes=24, dashed_ratio=0.55).set_opacity(0.9)
        pa = participant(2.3, "content"); cq = casque(0.82).move_to(pa[1].get_top() + 0.04 * UP)
        vol = VGroup(pa, cq).rotate(-1.0).move_to(f(0.56) + 0.05 * UP)
        cache = Circle(1.5, fill_color=BLEU, fill_opacity=1, stroke_width=0).move_to(vol)
        vent = VGroup(*[Line(vol.get_left() + [-0.95, y - 0.25, 0], vol.get_left() + [-0.25, y, 0], color=CREME, stroke_width=7).set_opacity(0.75) for y in (-0.2, 0.3, 0.8)])
        tp = tapis(3.4).scale(1.3).move_to([4.5, -2.55, 0])
        self.add(tirets, cache, vent, sp, bras, tp, vol)
