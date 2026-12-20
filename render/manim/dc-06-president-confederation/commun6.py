"""Épisode 06, « À quoi sert le président de la Confédération ? » : briques propres à la vidéo.
Le président de l'année est le membre 0 (affaires étrangères, comme dans le script) ; le président sortant, le membre 5. Aucun parti, aucune ressemblance :
les personnes nommées par le script sont des bonhommes de la série avec une étiquette de nom."""
from commun5 import *


def insigne(texte="Présidence", taille=18):
    t = T(texte, taille, ENCRE); return VGroup(RoundedRectangle(corner_radius=0.16, width=t.width + 0.4, height=t.height + 0.3, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), t)


def sur(ins, m, dy=0.42):
    """Pose l'insigne au-dessus d'un personnage."""
    return ins.move_to(m.get_top() + [0, dy, 0])


def carton(s, taille=40, l=None, h=None, fond=CREME, texte=ROUGE):
    """Un carton de chiffre ou de mot fort (« 1 an », « × 2 », « + 12 000 francs »)."""
    lignes = s if isinstance(s, (list, tuple)) else [s]
    t = VGroup(*[T(x, taille if k == 0 else int(taille * 0.55), texte) for k, x in enumerate(lignes)]).arrange(DOWN, buff=0.1)
    return VGroup(RoundedRectangle(corner_radius=0.12, width=l or t.width + 0.6, height=h or t.height + 0.5, fill_color=fond, fill_opacity=1, stroke_width=0), t)


def president(h=1.9, humeur_="content", avec=True, texte="Présidence"):
    """Le président de l'année : le membre 0 et son insigne. g.p : le personnage ; g.i : l'insigne."""
    p = membre(0, h, humeur_); i = sur(insigne(texte, max(16, int(10 * h))), p, 0.2 * h + 0.1)
    g = VGroup(p, i) if avec else VGroup(p); g.p, g.i = p, i; return g


def pres_a(g, x, y):
    """Place le président (personnage au sol en y, insigne au-dessus)."""
    dx, dy = x - g.p.get_x(), y - g.p.get_bottom()[1]; g.shift([dx, dy, 0]); return g


def tunnel(e=1.0):
    """Une montagne et l'entrée d'un tunnel ferroviaire : dessin de la chaîne, aucun lieu reproduit."""
    m = Polygon([-2.4 * e, -1.0 * e, 0], [-0.7 * e, 1.1 * e, 0], [0.2 * e, 0.35 * e, 0], [1.0 * e, 1.4 * e, 0], [2.6 * e, -1.0 * e, 0], fill_color=GRIS, fill_opacity=1, stroke_color=ENCRE, stroke_width=3)
    neige = VGroup(Polygon([-0.98 * e, 0.75 * e, 0], [-0.7 * e, 1.1 * e, 0], [-0.4 * e, 0.85 * e, 0], [-0.7 * e, 0.7 * e, 0], fill_color=WHITE, fill_opacity=1, stroke_width=0),
                   Polygon([0.72 * e, 1.03 * e, 0], [1.0 * e, 1.4 * e, 0], [1.3 * e, 0.95 * e, 0], [1.0 * e, 0.85 * e, 0], fill_color=WHITE, fill_opacity=1, stroke_width=0))
    b = VGroup(Rectangle(width=0.9 * e, height=0.55 * e, fill_color=ENCRE, fill_opacity=1, stroke_width=0).move_to([0.3 * e, -0.72 * e, 0]), Arc(radius=0.45 * e, start_angle=0, angle=PI, fill_color=ENCRE, fill_opacity=1, stroke_width=0).move_to([0.3 * e, -0.22 * e, 0]))
    rails = VGroup(*[Line([0.3 * e + s * 0.22 * e, -1.0 * e, 0], [0.3 * e + s * 0.5 * e, -1.55 * e, 0], color=ENCRE, stroke_width=4) for s in (-1, 1)])
    return VGroup(m, neige, b, rails)


def lune(e=1.0):
    c = Circle(0.5 * e, fill_color=CREME, fill_opacity=1, stroke_width=0); o = Circle(0.42 * e, fill_color=ROUGE_3, fill_opacity=1, stroke_width=0).move_to([0.22 * e, 0.14 * e, 0])
    return VGroup(c, o)


def rangee(n, r=0.13, couleur=AMBRE, buff=0.12):
    """n pastilles : autant de présidences."""
    return VGroup(*[Circle(r, fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=2) for _ in range(n)]).arrange(RIGHT, buff=buff)


def barre_nom(nom, n, total=246, l=7.2, couleur=CREME, taille=24):
    """Une ligne de résultat pour un nom long : le nom au-dessus de la barre, le nombre de voix à droite. g.barre, g.nb."""
    fond = Rectangle(width=l, height=0.6, fill_color=ROUGE_4, fill_opacity=0.7, stroke_width=0)
    b = Rectangle(width=max(0.05, l * n / total), height=0.6, fill_color=couleur, fill_opacity=1, stroke_width=0).align_to(fond, LEFT)
    t = T(nom, taille, CREME).next_to(fond, UP, buff=0.15).align_to(fond, LEFT); nb = T(f"{n} voix", taille + 4, CREME).next_to(fond, RIGHT, buff=0.3)
    g = VGroup(fond, b, t, nb); g.fond, g.barre, g.nom, g.nb = fond, b, t, nb; return g
