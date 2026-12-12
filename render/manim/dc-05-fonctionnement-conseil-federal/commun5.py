"""Épisode 05, « Comment fonctionne le Conseil fédéral ? » : briques propres à la vidéo et accès tolérant aux instants de la narration.
Les sept départements sont montrés par une carte et un petit dessin neutre, sans logo officiel ; les couleurs des membres sont celles
de l'épisode 03 (aucune couleur de parti)."""
from briques import *
import temps as _t
from temps import M, NB


def S(l, p=1): return _t.S(l, min(p, NB[l]))
def E(l, p=None): return _t.E(l, min(p, NB[l]) if p else None)
def W(l, p, mot, n=1): return _t.W(l, min(p, NB[l]), mot, n)
def P(l, p, f): return _t.P(l, min(p, NB[l]), f)


VERT_SANTE = "#2E9E5B"
DEPS = [("Affaires", "étrangères"), ("Intérieur",), ("Justice", "et police"), ("Défense, population,", "sports"), ("Finances",),
        ("Économie, formation,", "recherche"), ("Environnement, transports,", "énergie, communication")]
COURT = ["Affaires étrangères", "Intérieur", "Justice et police", "Défense", "Finances", "Économie", "Environnement"]


def croix_sante(e=1.0):
    """La croix verte de la santé, pour le Département de l'intérieur (santé publique, assurances sociales).
    Remplace le cœur (« intérieur avec un cœur ? », 11 décembre 2026). Ce n'est pas la croix suisse : verte, sans fond rouge."""
    u = 0.17 * e
    pts = [[-u, 3 * u, 0], [u, 3 * u, 0], [u, u, 0], [3 * u, u, 0], [3 * u, -u, 0], [u, -u, 0], [u, -3 * u, 0], [-u, -3 * u, 0], [-u, -u, 0], [-3 * u, -u, 0], [-3 * u, u, 0], [-u, u, 0]]
    return VGroup(Polygon(*pts, fill_color=VERT_SANTE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2).round_corners(0.03 * e))


def balance_dep(e=1.0):
    """Une balance lisible sur fond clair comme sur fond sombre : fléau, pied et plateaux ambre, cernés d'encre
    (la balance crème de la série ne se voyait pas sur une carte crème : « l'icône ne s'affiche pas », 11 décembre 2026)."""
    def trait(p, q, ep=7): return VGroup(Line(p, q, color=ENCRE, stroke_width=ep + 4), Line(p, q, color=AMBRE, stroke_width=ep))
    pied = trait([0, -0.55 * e, 0], [0, 0.5 * e, 0]); socle = trait([-0.32 * e, -0.55 * e, 0], [0.32 * e, -0.55 * e, 0]); fleau = trait([-0.7 * e, 0.42 * e, 0], [0.7 * e, 0.42 * e, 0])
    def plateau(x):
        fils = VGroup(Line([x, 0.42 * e, 0], [x - 0.26 * e, -0.08 * e, 0], color=ENCRE, stroke_width=2.5), Line([x, 0.42 * e, 0], [x + 0.26 * e, -0.08 * e, 0], color=ENCRE, stroke_width=2.5))
        coupe = Polygon([x - 0.3 * e, -0.08 * e, 0], [x + 0.3 * e, -0.08 * e, 0], [x + 0.18 * e, -0.26 * e, 0], [x - 0.18 * e, -0.26 * e, 0], fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2).round_corners(0.05 * e)
        return VGroup(fils, coupe)
    return VGroup(socle, pied, fleau, plateau(-0.7 * e), plateau(0.7 * e), Dot([0, 0.5 * e, 0], radius=0.07 * e, color=ENCRE))


def _trait(p, q, coul, ep=6):
    return VGroup(Line(p, q, color=ENCRE, stroke_width=ep + 4), Line(p, q, color=coul, stroke_width=ep))


def casquette(e=1.0):
    """Une casquette de police, sans insigne : calotte bleu clair, bandeau et visière bleu soutenu, un point ambre."""
    cal = Polygon([-0.5 * e, 0, 0], [-0.56 * e, 0.22 * e, 0], [-0.3 * e, 0.36 * e, 0], [0.3 * e, 0.36 * e, 0], [0.56 * e, 0.22 * e, 0], [0.5 * e, 0, 0], fill_color=CIEL, fill_opacity=1, stroke_color=ENCRE, stroke_width=2).round_corners(0.08 * e)
    ban = RoundedRectangle(corner_radius=0.03 * e, width=1.0 * e, height=0.2 * e, fill_color="#2B4C8C", fill_opacity=1, stroke_color=ENCRE, stroke_width=2).move_to([0, -0.1 * e, 0])
    vis = Polygon([-0.5 * e, -0.2 * e, 0], [0.5 * e, -0.2 * e, 0], [0.62 * e, -0.36 * e, 0], [-0.3 * e, -0.36 * e, 0], fill_color="#2B4C8C", fill_opacity=1, stroke_color=ENCRE, stroke_width=2).round_corners(0.05 * e)
    return VGroup(vis, cal, ban, Dot([0, -0.1 * e, 0], radius=0.06 * e, color=AMBRE))


def toque(e=1.0):
    """La toque des diplômés, pour la formation : losange lilas, calotte, pompon ambre."""
    cal = RoundedRectangle(corner_radius=0.05 * e, width=0.62 * e, height=0.3 * e, fill_color="#B79AD9", fill_opacity=1, stroke_color=ENCRE, stroke_width=2).move_to([0, -0.2 * e, 0])
    los = Polygon([-0.62 * e, 0.02 * e, 0], [0, 0.3 * e, 0], [0.62 * e, 0.02 * e, 0], [0, -0.26 * e, 0], fill_color=LILAS, fill_opacity=1, stroke_color=ENCRE, stroke_width=2)
    fil = VGroup(Line([0, 0.02 * e, 0], [0.5 * e, -0.02 * e, 0], color=ENCRE, stroke_width=2), Line([0.5 * e, -0.02 * e, 0], [0.5 * e, -0.3 * e, 0], color=ENCRE, stroke_width=2))
    return VGroup(cal, los, fil, Dot([0.5 * e, -0.34 * e, 0], radius=0.07 * e, color=AMBRE))


def feuille_verte(e=1.0):
    """Une feuille, pour l'environnement."""
    f = ArcPolygon([-0.45 * e, -0.4 * e, 0], [0.45 * e, 0.4 * e, 0], arc_config=[{"angle": 1.5}, {"angle": 1.5}], fill_color=VERT_SANTE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2)
    return VGroup(f, Line([-0.45 * e, -0.4 * e, 0], [0.25 * e, 0.22 * e, 0], color=ENCRE, stroke_width=2))


def ondes(e=1.0):
    """Un émetteur et ses ondes, pour la communication."""
    arcs = VGroup(*[VGroup(Arc(radius=r * e, start_angle=PI / 4, angle=PI / 2, color=ENCRE, stroke_width=ep + 3), Arc(radius=r * e, start_angle=PI / 4, angle=PI / 2, color=CIEL, stroke_width=ep)) for r, ep in ((0.28, 5), (0.5, 5))])
    return VGroup(arcs, Dot(ORIGIN, radius=0.1 * e, color=ENCRE), Dot(ORIGIN, radius=0.065 * e, color=CIEL))


def balle(e=1.0):
    """Un ballon de sport (le « ballon » de la série est un ballon de baudruche)."""
    c = Circle(0.42 * e, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5)
    p = RegularPolygon(5, radius=0.17 * e, fill_color=ENCRE, fill_opacity=1, stroke_width=0)
    r = VGroup(*[Line(0.17 * e * np.array([np.cos(a), np.sin(a), 0]), 0.42 * e * np.array([np.cos(a), np.sin(a), 0]), color=ENCRE, stroke_width=2) for a in (PI / 2 + k * 2 * PI / 5 for k in range(5))])
    return VGroup(c, r, p)


def deux_personnes(e=1.0):
    """Deux personnes, pour la protection de la population."""
    def p(x, c): return VGroup(RoundedRectangle(corner_radius=0.1 * e, width=0.34 * e, height=0.46 * e, fill_color=c, fill_opacity=1, stroke_color=ENCRE, stroke_width=2).move_to([x, -0.2 * e, 0]),
                               Circle(0.15 * e, fill_color=c, fill_opacity=1, stroke_color=ENCRE, stroke_width=2).move_to([x, 0.2 * e, 0]))
    return VGroup(p(-0.2 * e, AMBRE), p(0.2 * e, LILAS))


# Un département qui réunit plusieurs domaines porte un pictogramme fait de plusieurs symboles (demande de l'autrice, 11 décembre 2026).
# Les domaines sont ceux du nom du département ; pour l'Intérieur : santé publique, assurances sociales, culture (annexe 1 OLOGA, ch. II, ouverte sur Fedlex).
SYMBOLES = [
    [lambda: passeport(0.5)],
    [lambda: croix_sante(0.6), lambda: parapluie(0.5), lambda: note_musique(0.6)],
    [lambda: balance_dep(0.35), lambda: casquette(0.6)],
    [lambda: bouclier(0.45), lambda: deux_personnes(0.6), lambda: balle(0.6)],
    [lambda: piece(0.6)],
    [lambda: mallette(0.5), lambda: toque(0.6), lambda: loupe(0.5)],
    [lambda: feuille_verte(0.6), lambda: voiture(0.5), lambda: eclair(0.6), lambda: ondes(0.6)],
]


def _ic(k, h=0.5):
    """Petit dessin d'un département. Plusieurs domaines : plusieurs symboles réunis (deux empilés, trois en triangle, quatre en carré).
    En tout petit (moins de 0,3), le premier symbole seul, pour rester lisible."""
    fs = SYMBOLES[k] if h >= 0.3 else SYMBOLES[k][:1]
    ms = []
    for f in fs:
        m = f(); m.clear_updaters()
        for s in m.get_family(): s.clear_updaters()
        m.scale(min(1.0 / m.width, 0.8 / m.height) if len(fs) > 1 else 1.0); ms.append(m)
    if len(ms) == 1: g = ms[0]
    elif len(ms) == 2: ms[0].move_to([-0.32, 0.44, 0]); ms[1].move_to([0.32, -0.44, 0]); g = VGroup(*ms)
    elif len(ms) == 3: g = VGroup(ms[0], VGroup(ms[1], ms[2]).arrange(RIGHT, buff=0.14)).arrange(DOWN, buff=0.12)
    else: g = VGroup(VGroup(ms[0], ms[1]).arrange(RIGHT, buff=0.14), VGroup(ms[2], ms[3]).arrange(RIGHT, buff=0.14)).arrange(DOWN, buff=0.12)
    g.set(height=h * (1.15 if len(ms) > 1 else 1.0))
    if g.width > 1.3 * h: g.set(width=1.3 * h)
    return g


def ic_dep(k, h=0.5): return _ic(k, h)


def dep(k, l=3.5, h=1.15, taille=19):
    """La carte d'un département : dessin à gauche, nom à droite. g.k : son rang (0 à 6)."""
    f = RoundedRectangle(corner_radius=0.16, width=l, height=h, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5)
    ic = _ic(k, min(0.6, h * 0.55)).move_to(f.get_left() + [0.55, 0, 0])
    tx = VGroup(*[T(s, taille, ENCRE) for s in DEPS[k]]).arrange(DOWN, buff=0.07)
    if tx.width > l - 1.4: tx.set(width=l - 1.4)
    tx.move_to(f.get_center() + [0.5, 0, 0])
    g = VGroup(f, ic, tx); g.k = k; return g


def depc(k, taille=17):
    """Version courte : une étiquette crème avec le nom abrégé du département."""
    t = T(COURT[k], taille, ENCRE)
    g = VGroup(RoundedRectangle(corner_radius=0.12, width=t.width + 0.36, height=t.height + 0.26, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), t); g.k = k; return g


def table7(x=0.0, y=-1.2, h=0.95, humeur_="content", rx=2.5, ry=1.05):
    """Le collège autour de sa table : sept membres en demi-cercle. g.m : les membres ; g.t : la table."""
    tb = Ellipse(width=2 * rx - 0.9, height=1.25, fill_color=BOIS, fill_opacity=1, stroke_color=ENCRE, stroke_width=3).move_to([x, y - 0.35, 0])
    ms = VGroup(*[membre(k, h, humeur_).move_to([x + rx * np.cos(a), y + ry * np.sin(a), 0]) for k, a in enumerate(np.linspace(0.93 * PI, 0.07 * PI, 7))])
    g = VGroup(ms, tb); g.m = ms; g.t = tb; return g


def nomme(m, nom, taille=20):
    """Étiquette de nom sous un personnage nommé par le script (sans parti, sans ressemblance)."""
    return sous(m, nom, taille)


def loi_bloc(s, taille=24):
    """Le bloc « Art. N » de la charte, posé en bas à droite au moment où la règle est dite."""
    return article(s, taille).move_to([5.3, -2.55, 0])


def vote(pos, mot, taille=20):
    """Un petit carton de vote levé au-dessus d'un membre : « Oui » vert, « Non » rouge, « — » gris pour l'abstention."""
    c = {"Oui": VERT, "Non": ROUGE_2, "—": GRIS}[mot]
    t = T(mot, taille, WHITE if mot == "Non" else ENCRE)
    return VGroup(RoundedRectangle(corner_radius=0.1, width=max(0.8, t.width + 0.3), height=0.55, fill_color=c, fill_opacity=1, stroke_color=ENCRE, stroke_width=2), t).move_to(pos)
