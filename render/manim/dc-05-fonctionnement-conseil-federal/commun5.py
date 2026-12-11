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


DEPS = [("Affaires", "étrangères"), ("Intérieur",), ("Justice", "et police"), ("Défense, population,", "sports"), ("Finances",),
        ("Économie, formation,", "recherche"), ("Environnement, transports,", "énergie, communication")]
COURT = ["Affaires étrangères", "Intérieur", "Justice et police", "Défense", "Finances", "Économie", "Environnement"]


def _ic(k, h=0.5):
    """Petit dessin d'un département : passeport, cœur, balance, bouclier, pièce, mallette, ampoule."""
    f = [lambda: passeport(0.5), lambda: coeur(0.6), lambda: balance(0.35), lambda: bouclier(0.45), lambda: piece(0.6), lambda: mallette(0.5), lambda: ampoule(0.5)][k]
    m = f(); m.clear_updaters()
    for s in m.get_family(): s.clear_updaters()
    return m.set(height=h)


def ic_dep(k, h=0.5): return _ic(k, h)


def dep(k, l=3.5, h=1.15, taille=19):
    """La carte d'un département : dessin à gauche, nom à droite. g.k : son rang (0 à 6)."""
    f = RoundedRectangle(corner_radius=0.16, width=l, height=h, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5)
    ic = _ic(k, min(0.6, h * 0.55)).move_to(f.get_left() + [0.55, 0, 0])
    tx = VGroup(*[T(s, taille, ENCRE) for s in DEPS[k]]).arrange(DOWN, buff=0.07)
    if tx.width > l - 1.25: tx.set(width=l - 1.25)
    tx.move_to(f.get_center() + [0.42, 0, 0])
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
