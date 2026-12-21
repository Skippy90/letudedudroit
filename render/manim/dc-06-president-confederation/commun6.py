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


# =====================================================================================================================
# Ajouts du 20 décembre 2026 (remarques de l'autrice sur la version 1) : écharpe du président, chefs d'État d'ailleurs,
# décors (Palais fédéral, salles, bureau), présidences comptées par des petits personnages.
# =====================================================================================================================
def ceindre(b, rentre=0.0):
    """Écharpe rouge à croix blanche sur un personnage : le code de dessin de la présidence dans cette vidéo.
    C'est un code de la chaîne (comme l'écharpe des gouvernements cantonaux dans la série) : aucun texte ouvert ne prévoit d'insigne."""
    h = getattr(b, "h", b.height / 0.96); o = b[0].get_bottom(); P = lambda x, y: o + np.array([x * h, y * h, 0.0])
    bord = Polygon(P(-0.195, 0.655), P(-0.035, 0.655), P(0.175 - rentre, 0.14 + rentre), P(0.035, 0.06), fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=1)
    rouge = Polygon(P(-0.165, 0.655), P(-0.065, 0.655), P(0.152 - rentre, 0.135 + rentre), P(0.06, 0.082), fill_color=ROUGE, fill_opacity=1, stroke_width=0)
    c = P(0.0, 0.37); u = 0.021 * h
    croix = VGroup(Rectangle(width=3 * u, height=u, fill_color=WHITE, fill_opacity=1, stroke_width=0), Rectangle(width=u, height=3 * u, fill_color=WHITE, fill_opacity=1, stroke_width=0)).move_to(c)
    e = VGroup(bord, rouge, croix); b.add(e); b.echarpe = e; return b


def president(h=1.9, humeur_="content", avec=True, texte="Présidence"):
    """Le président de l'année : le membre 0, son écharpe et son insigne. g.p : le personnage ; g.i : l'insigne."""
    p = ceindre(membre(0, h, humeur_)); i = sur(insigne(texte, max(16, int(10 * h))), p, 0.2 * h + 0.1)
    g = VGroup(p, i) if avec else VGroup(p); g.p, g.i = p, i; return g


def presidences(n, k=0, h=0.6, femmes=False):
    """n présidences : n petits personnages à écharpe, en rang (une année chacun). Remplace les pastilles ambre, incomprises (« c'est quoi ces trucs jaunes ? »)."""
    return VGroup(*[ceindre(membre((1 + 2 * (i % 3)) if femmes else k, h, "content")) for i in range(n)]).arrange(RIGHT, buff=0.1 * h, aligned_edge=DOWN)


def roi(h=2.0, humeur_="content"):
    """Un roi de livre d'images : couronne, manteau bordé d'hermine. Aucun souverain réel, aucune ressemblance, aucun emblème de pays."""
    b = bonhomme(h, "#C9B6E8"); b.h = h; visage(b, h, humeur_); o = b[0].get_bottom(); P = lambda x, y: o + np.array([x * h, y * h, 0.0])
    manteau = Polygon(P(-0.2, 0.66), P(-0.31, 0.02), P(-0.12, 0.02), P(-0.1, 0.56), P(0.1, 0.56), P(0.12, 0.02), P(0.31, 0.02), P(0.2, 0.66), fill_color="#8E1B2E", fill_opacity=1, stroke_color=ENCRE, stroke_width=1.5)
    col = Polygon(P(-0.22, 0.67), P(0.22, 0.67), P(0.13, 0.55), P(-0.13, 0.55), fill_color=WHITE, fill_opacity=1, stroke_color=ENCRE, stroke_width=1.5)
    pois = VGroup(*[Dot(P(x, 0.61), radius=0.012 * h, color=ENCRE) for x in (-0.12, -0.04, 0.04, 0.12)])
    t = b[1].get_top(); r = b[1].width / 2; Q = lambda x, y: t + np.array([x * r, y * r, 0.0])
    cour = Polygon(Q(-0.85, -0.18), Q(-0.95, 0.62), Q(-0.45, 0.22), Q(0, 0.8), Q(0.45, 0.22), Q(0.95, 0.62), Q(0.85, -0.18), fill_color="#F2C230", fill_opacity=1, stroke_color=ENCRE, stroke_width=1.5)
    joy = VGroup(*[Dot(Q(x, 0.02), radius=0.09 * r, color=c) for x, c in ((-0.5, ROUGE), (0, "#4FA3D9"), (0.5, ROUGE))])
    b.add(manteau, col, pois, cour, joy); return b


def president_ailleurs(h=2.0, humeur_="content"):
    """Le président d'un autre pays, tel qu'on l'imagine : costume sombre, grand collier doré. Aucun pays, aucune personne réelle, aucune ressemblance."""
    b = bonhomme(h, "#35507A"); b.h = h; visage(b, h, humeur_); o = b[0].get_bottom(); P = lambda x, y: o + np.array([x * h, y * h, 0.0])
    col = ArcBetweenPoints(P(-0.15, 0.655), P(0.15, 0.655), angle=2.2, color="#F2C230", stroke_width=5)
    med = VGroup(Circle(0.045 * h, fill_color="#F2C230", fill_opacity=1, stroke_color=ENCRE, stroke_width=1.5), Star(5, outer_radius=0.028 * h, fill_color=CREME, fill_opacity=1, stroke_width=0)).move_to(P(0, 0.42))
    b.add(col, med); return b


# ---------------------------------------------------------------------------------------------------------------------
# Décors : des lieux en ton sur ton derrière les scènes (demande de l'autrice : « un peu d'environnement », « du bâti, genre Palais fédéral »).
# Dessins de la chaîne, simplifiés ; aucune photo. Ils vivent dans self.deco : vider() les garde, le contrôle de cadre les ignore.
# ---------------------------------------------------------------------------------------------------------------------
_SOL_Y = -2.05


def _sol(couleur=ROUGE_3, op=0.5, lignes=True):
    g = VGroup(Rectangle(width=19, height=3.6, fill_color=couleur, fill_opacity=op, stroke_width=0).move_to([0, _SOL_Y - 1.8, 0]))
    if lignes: g.add(Line([-9.5, _SOL_Y, 0], [9.5, _SOL_Y, 0], color=CREME, stroke_width=2).set_opacity(0.22))
    return g


def _fenetre(x, y, l=1.1, hh=2.3, ciel=CREME, op=0.13, arc=True):
    c = VGroup(Rectangle(width=l, height=hh, fill_color=ciel, fill_opacity=op, stroke_color=CREME, stroke_width=2.5).set_stroke(opacity=0.3).move_to([x, y, 0]))
    if arc: c.add(AnnularSector(inner_radius=0, outer_radius=l / 2, angle=PI, start_angle=0, fill_color=ciel, fill_opacity=op, stroke_color=CREME, stroke_width=2.5).set_stroke(opacity=0.3).move_to([x, y + hh / 2 + l / 4, 0]))
    c.add(Line([x, y - hh / 2, 0], [x, y + hh / 2, 0], color=CREME, stroke_width=2).set_opacity(0.25), Line([x - l / 2, y + 0.2, 0], [x + l / 2, y + 0.2, 0], color=CREME, stroke_width=2).set_opacity(0.25))
    return c


def decor_palais(x=0.0, e=1.0):
    """Le Palais fédéral vu de la place : corps central à coupole verte, deux tourelles, ailes à fenêtres en arc. Dessin simplifié."""
    F = dict(fill_color="#E9D9B8", fill_opacity=0.2, stroke_color=CREME, stroke_width=2); V = "#6FAE98"; y0 = _SOL_Y
    def bloc(cx, l, hh): return Rectangle(width=l, height=hh, **F).set_stroke(opacity=0.28).move_to([cx, y0 + hh / 2, 0])
    g = VGroup(_sol())
    ailes = VGroup(bloc(-4.3, 4.2, 2.0), bloc(4.3, 4.2, 2.0)); centre = bloc(0, 4.6, 2.7); tours = VGroup(bloc(-1.75, 0.8, 3.5), bloc(1.75, 0.8, 3.5))
    fen = VGroup(*[RoundedRectangle(corner_radius=0.1, width=0.22, height=0.5, fill_color=ROUGE_4, fill_opacity=0.45, stroke_width=0).move_to([cx + s * (2.6 + 0.48 * i), y0 + yy, 0]) for s in (-1, 1) for i in range(8) for yy, cx in ((0.55, 0), (1.35, 0))])
    cols = VGroup(*[Rectangle(width=0.14, height=1.5, fill_color=CREME, fill_opacity=0.22, stroke_width=0).move_to([-0.9 + 0.36 * i, y0 + 1.15, 0]) for i in range(6)])
    porte = VGroup(*[RoundedRectangle(corner_radius=0.12, width=0.3, height=0.62, fill_color=ROUGE_4, fill_opacity=0.5, stroke_width=0).move_to([-0.5 + 0.5 * i, y0 + 0.32, 0]) for i in range(3)])
    fronton = Polygon([-1.25, y0 + 2.7, 0], [1.25, y0 + 2.7, 0], [0, y0 + 3.25, 0], **F).set_stroke(opacity=0.28)
    tambour = Rectangle(width=1.9, height=0.5, **F).set_stroke(opacity=0.28).move_to([0, y0 + 3.35, 0])
    coupole = AnnularSector(inner_radius=0, outer_radius=0.98, angle=PI, start_angle=0, fill_color=V, fill_opacity=0.7, stroke_color=CREME, stroke_width=2).set_stroke(opacity=0.4); coupole.move_to([0, y0 + 3.6 + 0.49, 0])
    lant = VGroup(Rectangle(width=0.26, height=0.36, fill_color=V, fill_opacity=0.5, stroke_width=0).move_to([0, y0 + 4.74, 0]), Line([0, y0 + 4.92, 0], [0, y0 + 5.3, 0], color=CREME, stroke_width=3).set_opacity(0.4))
    croix = VGroup(Line([-0.1, y0 + 5.18, 0], [0.1, y0 + 5.18, 0], color=CREME, stroke_width=3).set_opacity(0.4))
    toits = VGroup(*[AnnularSector(inner_radius=0, outer_radius=0.42, angle=PI, start_angle=0, fill_color=V, fill_opacity=0.5, stroke_width=0).move_to([s * 1.75, y0 + 3.5 + 0.21, 0]) for s in (-1, 1)])
    g.add(ailes, fen, tours, centre, cols, porte, fronton, tambour, coupole, lant, croix, toits)
    b = VGroup(*g[1:]); b.scale(e, about_point=[0, y0, 0]).shift([x, 0, 0]); return g


def decor_hemicycle():
    """La salle où siège l'Assemblée fédérale, côté tribune : trois grandes baies, la tribune du président, les pupitres en arc au premier plan."""
    g = VGroup(_sol(ROUGE_4, 0.42))
    mur = Rectangle(width=19, height=1.1, fill_color=ROUGE_3, fill_opacity=0.45, stroke_width=0).move_to([0, _SOL_Y + 0.55, 0])
    baies = VGroup(*[_fenetre(x, 1.0, 2.6, 2.6, CREME, 0.1) for x in (-4.6, 0, 4.6)])
    pil = VGroup(*[Rectangle(width=0.34, height=5.9, fill_color=ROUGE_3, fill_opacity=0.5, stroke_width=0).move_to([x, 0.9, 0]) for x in (-6.9, -2.3, 2.3, 6.9)])
    trib = VGroup(Rectangle(width=3.4, height=0.75, fill_color=BOIS, fill_opacity=0.35, stroke_color=CREME, stroke_width=2).set_stroke(opacity=0.25).move_to([0, _SOL_Y + 0.38, 0]),
                  Rectangle(width=1.5, height=0.5, fill_color=BOIS, fill_opacity=0.35, stroke_color=CREME, stroke_width=2).set_stroke(opacity=0.25).move_to([0, _SOL_Y + 1.0, 0]))
    g.add(mur, pil, baies, trib); return g


def decor_salle():
    """La salle du Conseil fédéral : boiseries, trois hautes fenêtres, un lustre, le parquet."""
    g = VGroup(_sol(BOIS, 0.28))
    lambris = Rectangle(width=19, height=1.5, fill_color=ROUGE_4, fill_opacity=0.4, stroke_width=0).move_to([0, _SOL_Y + 0.75, 0])
    cimaise = Line([-9.5, _SOL_Y + 1.5, 0], [9.5, _SOL_Y + 1.5, 0], color=CREME, stroke_width=2).set_opacity(0.22)
    pan = VGroup(*[Rectangle(width=1.5, height=1.0, stroke_color=CREME, stroke_width=1.5, fill_opacity=0).set_stroke(opacity=0.16).move_to([x, _SOL_Y + 0.72, 0]) for x in np.arange(-8.2, 8.3, 1.82)])
    fen = VGroup(*[_fenetre(x, 1.55, 1.25, 2.7, "#FFE7B0", 0.14) for x in (-5.2, 0, 5.2)])
    rid = VGroup(*[Polygon([x + s * 0.72, 3.55, 0], [x + s * 1.05, 3.55, 0], [x + s * 1.0, 0.1, 0], [x + s * 0.8, 0.1, 0], fill_color=ROUGE_4, fill_opacity=0.5, stroke_width=0) for x in (-5.2, 0, 5.2) for s in (-1, 1)])
    lus = VGroup(Line([2.6, 3.9, 0], [2.6, 3.2, 0], color=AMBRE, stroke_width=2).set_opacity(0.4), Arc(radius=0.5, start_angle=PI, angle=PI, color=AMBRE, stroke_width=4, arc_center=[2.6, 3.2, 0]).set_opacity(0.45),
                 *[Dot([2.6 + dx, 3.2 - dy, 0], radius=0.07, color="#FFE7B0").set_opacity(0.7) for dx, dy in ((-0.5, 0), (0.5, 0), (-0.25, 0.42), (0.25, 0.42), (0, 0.5))])
    lus2 = lus.copy().shift([-5.2, 0, 0])
    parquet = VGroup(*[Line([x, _SOL_Y, 0], [x * 1.5, _SOL_Y - 3.2, 0], color=CREME, stroke_width=1.5).set_opacity(0.1) for x in np.arange(-9, 9.1, 1.5)])
    g.add(lambris, cimaise, pan, fen, rid, lus, lus2, parquet); return g


def decor_bureau(nuit=False):
    """Un bureau du Palais fédéral : une bibliothèque, une plante ; la nuit, une fenêtre en haut à droite (ciel sombre, lune, étoiles).
    De jour, pas de fenêtre : elle tombait sous les titres et les cartons (remarque de l'autrice sur la cacophonie visuelle)."""
    g = VGroup(_sol(BOIS, 0.26))
    lambris = Rectangle(width=19, height=1.1, fill_color=ROUGE_4, fill_opacity=0.4, stroke_width=0).move_to([0, _SOL_Y + 0.55, 0]); g.add(lambris)
    if nuit:
        ciel = "#1D2244"; fx, fy = 5.55, 1.95
        fen = VGroup(Rectangle(width=2.3, height=2.3, fill_color=ciel, fill_opacity=0.85, stroke_color=CREME, stroke_width=4).set_stroke(opacity=0.45).move_to([fx, fy, 0]),
                     Circle(0.3, fill_color="#FBF3E4", fill_opacity=0.95, stroke_width=0).move_to([fx + 0.55, fy + 0.55, 0]), Circle(0.25, fill_color=ciel, fill_opacity=1, stroke_width=0).move_to([fx + 0.69, fy + 0.64, 0]),
                     *[Dot([fx + dx, fy + dy, 0], radius=0.03, color=CREME).set_opacity(0.8) for dx, dy in ((-0.85, 0.7), (-0.4, 0.2), (-0.7, -0.45), (0.15, -0.7), (0.85, -0.25), (-0.1, 0.8))],
                     Line([fx, fy - 1.15, 0], [fx, fy + 1.15, 0], color=CREME, stroke_width=3).set_opacity(0.45), Line([fx - 1.15, fy, 0], [fx + 1.15, fy, 0], color=CREME, stroke_width=3).set_opacity(0.45))
        g.add(fen)
    else:
        px = 6.7; pot = Polygon([px - 0.3, _SOL_Y + 0.55, 0], [px + 0.3, _SOL_Y + 0.55, 0], [px + 0.22, _SOL_Y, 0], [px - 0.22, _SOL_Y, 0], fill_color=BOIS, fill_opacity=0.5, stroke_width=0)
        feu = VGroup(*[Ellipse(width=0.3, height=0.95, fill_color="#3F6B4F", fill_opacity=0.55, stroke_width=0).rotate(a_).move_to([px + 0.33 * np.sin(-a_), _SOL_Y + 0.95 + 0.1 * np.cos(a_), 0]) for a_ in (-0.6, -0.2, 0.2, 0.6)])
        g.add(feu, pot)
    bx = -5.6; bib = VGroup(Rectangle(width=2.6, height=3.9, fill_color=ROUGE_4, fill_opacity=0.5, stroke_color=CREME, stroke_width=2).set_stroke(opacity=0.25).move_to([bx, _SOL_Y + 1.1 + 1.95, 0]))
    for r in range(4):
        yy = _SOL_Y + 1.3 + 0.95 * r
        bib.add(Line([bx - 1.3, yy, 0], [bx + 1.3, yy, 0], color=CREME, stroke_width=2).set_opacity(0.25))
        bib.add(*[Rectangle(width=0.16, height=0.55 + 0.08 * ((i + r) % 3), fill_color=c, fill_opacity=0.3, stroke_width=0).move_to([bx - 1.1 + 0.2 * i, yy + 0.3 + 0.04 * ((i + r) % 3), 0]) for i, c in enumerate([CREME, AMBRE, "#9FD3F2", CREME, "#BFE3C0", AMBRE, CREME, "#D9C2F0", CREME, AMBRE, "#9FD3F2", CREME][: 9 + r % 3])])
    g.add(bib); return g


def decor_archives():
    """Les archives : deux rayonnages de registres, de part et d'autre. Pour les faits d'histoire. Le centre reste libre pour les titres."""
    g = VGroup(_sol(BOIS, 0.26)); cs = [CREME, AMBRE, "#9FD3F2", CREME, "#BFE3C0", AMBRE, "#D9C2F0"]
    for bx in (-5.9, 5.9):
        g.add(Rectangle(width=2.5, height=5.6, fill_color=ROUGE_4, fill_opacity=0.5, stroke_color=CREME, stroke_width=2).set_stroke(opacity=0.25).move_to([bx, _SOL_Y + 2.8, 0]))
        for r in range(5):
            yy = _SOL_Y + 0.25 + 1.08 * r
            g.add(Line([bx - 1.25, yy, 0], [bx + 1.25, yy, 0], color=CREME, stroke_width=2).set_opacity(0.25))
            g.add(*[Rectangle(width=0.17, height=0.62 + 0.08 * ((i + r) % 3), fill_color=cs[(i + r) % 7], fill_opacity=0.28, stroke_width=0).move_to([bx - 1.05 + 0.21 * i, yy + 0.34 + 0.04 * ((i + r) % 3), 0]) for i in range(11)])
    return g


def decor_alpes():
    """Dehors, la montagne : deux chaînes de sommets, de la neige, des sapins."""
    g = VGroup()
    loin = Polygon([-9.5, _SOL_Y, 0], [-7.4, 0.6, 0], [-5.6, -0.5, 0], [-3.3, 1.5, 0], [-1.2, -0.3, 0], [0.8, 1.0, 0], [3.0, -0.6, 0], [5.4, 1.7, 0], [7.6, 0.1, 0], [9.5, 0.9, 0], [9.5, _SOL_Y, 0], fill_color=ROUGE_3, fill_opacity=0.45, stroke_width=0)
    neige = VGroup(*[Polygon([x - 0.42, y - 0.42, 0], [x, y, 0], [x + 0.42, y - 0.42, 0], [x + 0.15, y - 0.3, 0], [x - 0.1, y - 0.45, 0], fill_color=WHITE, fill_opacity=0.3, stroke_width=0) for x, y in ((-3.3, 1.5), (5.4, 1.7), (0.8, 1.0), (-7.4, 0.6))])
    pres = Polygon([-9.5, _SOL_Y, 0], [-6.5, -0.9, 0], [-4.0, _SOL_Y + 0.2, 0], [-1.0, -1.0, 0], [2.5, _SOL_Y + 0.3, 0], [6.2, -0.8, 0], [9.5, _SOL_Y + 0.1, 0], [9.5, _SOL_Y, 0], fill_color=ROUGE_4, fill_opacity=0.42, stroke_width=0)
    sap = VGroup(*[Polygon([x - 0.22, _SOL_Y, 0], [x, _SOL_Y + 0.75, 0], [x + 0.22, _SOL_Y, 0], fill_color="#3F6B4F", fill_opacity=0.55, stroke_width=0) for x in (-8.4, -7.8, -6.9, 6.6, 7.3, 8.1, 8.7)])
    g.add(loin, neige, pres, sap, _sol("#3F6B4F", 0.22)); return g


DECORS = {"palais": decor_palais, "hemicycle": decor_hemicycle, "salle": decor_salle, "bureau": decor_bureau, "nuit": lambda: decor_bureau(True), "archives": decor_archives, "alpes": decor_alpes}


def _poser_lieu(self, nom, **k):
    d = DECORS[nom](**k)
    for m in d.get_family(): m.set_z_index(-50)
    return d


def _lieu0(self, nom=None, **k):
    """Pose un décor sans transition (début d'une section) ; None : aucun."""
    self.fond.set_z_index(-100)
    anc = getattr(self, "_lieu", None)
    if anc is not None: self.deco.remove(anc)
    self._lieu = None
    if nom: self._lieu = _poser_lieu(self, nom, **k); self.deco.add(self._lieu)
    self._lieu_nom = nom


def _changer(self, nom, **k):
    """Animations du changement de décor, et le ménage à faire après."""
    self.fond.set_z_index(-100)
    anc = getattr(self, "_lieu", None); new = None; an = []
    if nom: new = _poser_lieu(self, nom, **k); self.deco.add(new); an.append(FadeIn(new))
    if anc is not None: an.append(anc.animate.set_opacity(0))
    def apres():
        if anc is not None: self.deco.remove(anc)
        self._lieu = new; self._lieu_nom = nom
    return an, apres


def _vider(self, t=None, garder=(), rt=0.5, lieu=False, **k):
    """Comme vider() ; lieu="salle" change de décor dans le même mouvement, lieu=None retire le décor, lieu=False n'y touche pas."""
    if lieu is False or lieu == getattr(self, "_lieu_nom", None): return _vider0(self, t, garder=garder, rt=rt)
    if t is not None: self.jusqua(t)
    g = set()
    for m in (self.fond, self.filc, self.deco, *garder): g.update(m.get_family())
    sortants = [m for m in self.mobjects if m not in g and m is not self.camera.frame]
    an, apres = _changer(self, lieu, **k)
    self.play(*[FadeOut(m, shift=0.7 * LEFT) for m in sortants], *an, run_time=rt, rate_func=rate_functions.ease_in_sine); apres(); self._t0 = self._t


def _chap(self, k, titre_, lieu=False, **kw):
    """Carton de partie ; le décor change pendant que le carton couvre l'écran."""
    c = self.camera.frame.get_center()
    pan = Rectangle(width=20, height=11.5, fill_color=ROUGE_4, fill_opacity=1, stroke_width=0)
    t = VGroup(T(f"{k + 1} / 6", 30, CREME, False).set_opacity(0.7), T(titre_, 86 if len(titre_) < 15 else 70)).arrange(DOWN, buff=0.3)
    trait = Line(LEFT * 1.6, RIGHT * 1.6, color=CREME, stroke_width=6).next_to(t, DOWN, buff=0.4)
    g = VGroup(pan, t, trait).move_to(c)
    self.play(FadeIn(pan), FadeIn(t, shift=0.15 * UP), Create(trait), run_time=0.45)
    if lieu is not False: _lieu0(self, lieu, **kw)
    self.etape(k, rt=0.25); self.wait(0.45)
    self.play(FadeOut(g), run_time=0.45); self.remove(g); self._t0 = self._t


def _lieu(self, t, nom=None, rt=0.4, **k):
    """Au milieu d'une scène : retire le décor (nom=None) quand un grand élément arrive, ou le remet ensuite (nom="palais")."""
    if nom == getattr(self, "_lieu_nom", None): return
    self.jusqua(t); an, apres = _changer(self, nom, **k)
    if an: self.play(*an, run_time=rt)
    apres()


_vider0 = CF.vider
CF.vider = _vider; CF.chap = _chap; CF.lieu0 = _lieu0; CF.lieu = _lieu
