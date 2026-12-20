"""Briques des vidéos généralistes de droit constitutionnel (initiative populaire, référendum) : carte des cantons, logo, listes de signatures, bulletins, voix cantonales."""
from base import *
from base import _vivant
import json as _js

_CH = _js.load(open("/home/claude/geo/cantons_ch.json"))   # contours : paquet swiss-maps 4.7.0 (géodonnées de l'Office fédéral de la statistique), année 2026
SIGLES = {1: "ZH", 2: "BE", 3: "LU", 4: "UR", 5: "SZ", 6: "OW", 7: "NW", 8: "GL", 9: "ZG", 10: "FR", 11: "SO", 12: "BS", 13: "BL", 14: "SH", 15: "AR", 16: "AI",
          17: "SG", 18: "GR", 19: "AG", 20: "TG", 21: "TI", 22: "VD", 23: "VS", 24: "NE", 25: "GE", 26: "JU"}
DEMI = (6, 7, 12, 13, 15, 16)      # art. 142 al. 4 Cst. : Obwald, Nidwald, Bâle-Ville, Bâle-Campagne, Appenzell Rhodes-Extérieures et Rhodes-Intérieures
LAC = "#9FD3F2"


def carte_ch(l=6.0, couleur=CREME, trait=ROUGE_2, ep=1.6, lacs=True):
    """La Suisse et ses 26 cantons. g.c[numéro] : le canton ; g.lacs : les lacs."""
    k = np.cos(np.radians(46.8))
    def pr(p): return [np.array([(x - 8.23) * k, y - 46.8, 0]) for x, y in p]
    g = VGroup(); g.c = {}
    for n, d in _CH["cantons"].items():
        c = VGroup(*[Polygon(*pr(p[::(3 if len(p) > 120 else 1)]), fill_color=couleur, fill_opacity=1, stroke_color=trait, stroke_width=ep) for p in d["polys"] if len(p) >= 8])
        g.c[int(n)] = c; g.add(c)
    g.lacs = VGroup(*[Polygon(*pr(p[::(2 if len(p) > 60 else 1)]), fill_color=LAC, fill_opacity=1, stroke_width=0) for p in _CH["lacs"] if len(p) >= 8])
    if lacs: g.add(g.lacs)
    g.centre = VectorizedPoint(ORIGIN); g.add(g.centre)      # centre géographique du pays (Älggi-Alp, Obwald : 46,80° N, 8,23° E)
    g.scale(l / g.width); return g


def symbole(e=1.0):
    """Le symbole de la marque : un toit et trois étages blancs, de plus en plus transparents vers le bas (docs/marque/symbole.svg)."""
    u = e / 100
    toit = VMobject(color=WHITE, stroke_width=20 * e * 0.55).set_points_as_corners([np.array([-144 * u, 56 * u, 0]), np.array([0, 152 * u, 0]), np.array([144 * u, 56 * u, 0])])
    toit.joint_type = LineJointType.ROUND; toit.cap_style = CapStyleType.ROUND
    et = VGroup(*[RoundedRectangle(corner_radius=10 * u, width=212 * u, height=52 * u, fill_color=WHITE, fill_opacity=o, stroke_width=0).move_to([0, y * u, 0]) for y, o in ((14, 1), (-54, 0.85), (-122, 0.7))])
    g = VGroup(toit, et); g.toit, g.etages = toit, et; return g


def feuille(titre_, lignes, e=1.0, taille=22):
    return page(titre_, lignes, taille=taille).scale(e)


def gribouillis(l=0.5, couleur=ENCRE, graine=0):
    r = np.random.default_rng(graine); n = 7
    pts = [np.array([l * i / (n - 1) - l / 2, (0.05 + 0.03 * r.random()) * (-1) ** i, 0]) for i in range(n)]
    return VMobject(color=couleur, stroke_width=2.5).set_points_smoothly(pts)


def liste_sig(e=1.0, n=5, signees=0, titre_="LISTE DE SIGNATURES"):
    """Une liste de signatures : en-tête, lignes ; g.sig : les signatures (les « signees » premières sont visibles)."""
    f = RoundedRectangle(corner_radius=0.06, width=2.2, height=2.75, fill_color=CREME, fill_opacity=1, stroke_width=0)
    ombre = f.copy().set_fill(ROUGE_4, 0.6).shift(0.08 * DOWN + 0.08 * RIGHT)
    b = Rectangle(width=2.2, height=0.42, fill_color=ROUGE_3, fill_opacity=1, stroke_width=0).move_to(f.get_top() + 0.21 * DOWN)
    tt = T(titre_, 12).move_to(b)
    lg = VGroup(*[Line([-0.9, 0, 0], [0.9, 0, 0], color=ENCRE, stroke_width=1.5).set_opacity(0.45).move_to(f.get_top() + (0.85 + 0.42 * i) * DOWN) for i in range(n)])
    sig = VGroup(*[gribouillis(0.75, ENCRE, i).move_to(lg[i].get_center() + 0.12 * UP + 0.35 * LEFT) for i in range(n)])
    for i in range(signees, n): sig[i].set_opacity(0)
    g = VGroup(ombre, f, b, tt, lg, sig).scale(e); g.sig = sig; g.lignes = lg; return g


def bulletin(mot="OUI", e=1.0, couleur=None):
    f = RoundedRectangle(corner_radius=0.05, width=1.5, height=1.05, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2)
    t0 = T("Bulletin de vote", 11, ENCRE, False).move_to(f.get_top() + 0.2 * DOWN)
    t = T(mot, 30, couleur or (VERT_OK if mot == "OUI" else ROUGE if mot == "NON" else ENCRE)).move_to(f.get_center() + 0.12 * DOWN)
    return VGroup(f, t0, t).scale(e)


def permis(e=1.0):
    """Un titre de séjour, sans drapeau ni pays : en-tête, portrait, lignes."""
    f = RoundedRectangle(corner_radius=0.08, width=1.9, height=1.2, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5)
    tt = T("PERMIS DE SÉJOUR", 11, ENCRE).move_to(f.get_top() + 0.2 * DOWN)
    p = VGroup(Circle(0.14, fill_color=ENCRE, fill_opacity=0.55, stroke_width=0), RoundedRectangle(corner_radius=0.1, width=0.42, height=0.26, fill_color=ENCRE, fill_opacity=0.55, stroke_width=0)).arrange(DOWN, buff=0.03).move_to(f.get_left() + [0.42, -0.14, 0])
    lg = VGroup(*[Line(ORIGIN, [0.85 - 0.15 * (i % 2), 0, 0], color=ENCRE, stroke_width=2.5).set_opacity(0.5) for i in range(3)]).arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to(f.get_center() + [0.38, -0.14, 0])
    return VGroup(f, tt, p, lg).scale(e)


def voix_cantons(e=1.0):
    """Les 23 voix cantonales : 20 cases entières et 6 demi-cases. g.cases : liste (case, poids)."""
    cs = []
    for i in range(20): cs.append((RoundedRectangle(corner_radius=0.06, width=0.5, height=0.5, fill_color=CREME, fill_opacity=0.25, stroke_color=CREME, stroke_width=2), 1.0))
    for i in range(6): cs.append((RoundedRectangle(corner_radius=0.06, width=0.5, height=0.23, fill_color=CREME, fill_opacity=0.25, stroke_color=CREME, stroke_width=2), 0.5))
    pleines = VGroup(*[c for c, p in cs[:20]]).arrange_in_grid(2, 10, buff=0.1)
    demies = VGroup(*[c for c, p in cs[20:]]).arrange_in_grid(2, 3, buff=(0.1, 0.14)).next_to(pleines, RIGHT, buff=0.35)
    g = VGroup(pleines, demies).scale(e); g.cases = cs; g.pleines, g.demies = pleines, demies; return g


def batiment(nom, e=1.0, taille=22, icone=None):
    b = (icone or palais_ch(1.0)).copy().scale(e); l = bandeau(nom, taille).next_to(b, DOWN, buff=0.15)
    g = VGroup(b, l); g.b, g.l = b, l; return g


def compteur(n, taille=44, couleur=CREME):
    return T(f"{n:,}".replace(",", " "), taille, couleur)


CIT = [None, "it", "yu", "autre"]     # habits : crème, menthe, ambre, lilas


def cit(k=0, h=1.3, humeur="content"):
    """Un citoyen ou une citoyenne, sans signe distinctif : une couleur d'habit, un visage simple."""
    b = bonhomme(h, [CREME, MENTHE, AMBRE, LILAS, CIEL][k % 5], femme=(k % 2 == 1)); b.h = h; visage(b, h, humeur); return b


def groupe(n=3, h=1.3, humeur="content", k0=0, buff=0.18):
    return VGroup(*[cit(k0 + i, h, humeur) for i in range(n)]).arrange(RIGHT, buff=buff * h, aligned_edge=DOWN)


def ampoule(e=1.0):
    v = Circle(0.42, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=3)
    c = RoundedRectangle(corner_radius=0.04, width=0.34, height=0.22, fill_color=ENCRE, fill_opacity=1, stroke_width=0).next_to(v, DOWN, buff=-0.05)
    r = VGroup(*[Line(ORIGIN, 0.2 * UP, color=AMBRE, stroke_width=5).move_to(0.72 * np.array([np.cos(a), np.sin(a), 0])).rotate(a - PI / 2) for a in np.linspace(0.15 * PI, 0.85 * PI, 5)])
    return _vivant(VGroup(c, v, r).scale(e), 0.04 * e)


def fleche(a, b, couleur=AMBRE): return fl(a, b, couleur)


def entre(m, d=UP): return FadeIn(m, shift=0.22 * d)


class Ini(Sec25):
    """Socle des sections : mêmes mouvements que les grands arrêts, raccourcis d'écriture."""
    def ap(self, t, *ms, d=UP, rt=0.4, son=None, g=0.5):
        self.at(t, *[entre(m, d) for m in ms], rt=rt)
        if son: self.son(son, g)

    ZOOM, CY = 1.07, -0.25      # cadre un peu plus serré que les grands arrêts : les schémas occupent mieux l'image

    def vie(self):
        cam = self.camera.frame; self._t = 0.0; self._t0 = 0.0; self._cur = 1.0; Z, CY = self.ZOOM, self.CY
        def respire(f, dt):
            self._t += dt; x = self._t
            u = min(1.0, max(0.0, (x - self._t0 - 0.3) / 10.0)); cible = 1 - 0.03 * u * u * (3 - 2 * u)
            self._cur += (cible - self._cur) * min(1.0, dt * 5)
            f.set(width=Z * config.frame_width * self._cur)
            f.move_to([0.05 * np.sin(TAU * x / 19), CY + 0.05 * np.sin(TAU * x / 13), 0])
        cam.set(width=Z * config.frame_width); cam.move_to([0, CY, 0]); cam.add_updater(respire); self.add(cam)
        def colle(m):
            k = cam.width / (1.1125 * config.frame_width)
            m.set(width=m.w0 * k); m.move_to(cam.get_center() + np.array([0, (m.y0 + 0.45) * k, 0]))
        self.filc.w0, self.filc.y0 = self.filc.width, self.filc.get_y(); self.filc.add_updater(colle)
        self.fond.add_updater(lambda m: m.move_to(cam.get_center()))

    def chap(self, k, titre_):
        super().chapitre(k, titre_, k + 1)


def croix(m, couleur=ENCRE, ep=9):
    return VGroup(Line(m.get_corner(UL), m.get_corner(DR), color=couleur, stroke_width=ep), Line(m.get_corner(UR), m.get_corner(DL), color=couleur, stroke_width=ep))


def cercle(m, couleur=AMBRE, buff=0.18):
    return RoundedRectangle(corner_radius=0.25, width=m.width + 2 * buff, height=m.height + 2 * buff, color=couleur, stroke_width=7).move_to(m)


def article(s, taille=26):
    """Le bloc « Art. N » : la disposition affichée au moment où elle devient pertinente."""
    t = T(s, taille, ENCRE); c = croix_suisse(0.42)
    f = RoundedRectangle(corner_radius=0.12, width=t.width + 1.25, height=0.72, fill_color=CREME, fill_opacity=1, stroke_width=0)
    cz = RoundedRectangle(corner_radius=0.08, width=0.5, height=0.5, fill_color=ROUGE, fill_opacity=1, stroke_width=0).move_to(f.get_left() + 0.45 * RIGHT)
    c.move_to(cz); t.move_to(f.get_center() + 0.3 * RIGHT)
    return VGroup(f, cz, c, t)


def cadre(x, titre_, l=6.5, h=4.3, y=-0.25, taille=28):
    """Cadre d'une vignette : fond sombre, titre en pastille."""
    f = RoundedRectangle(corner_radius=0.2, width=l, height=h, fill_color=ROUGE_3, fill_opacity=0.75, stroke_width=0).move_to([x, y, 0])
    t = puce(titre_, taille).move_to(f.get_top() + 0.5 * DOWN)
    g = VGroup(f, t); g.f, g.t = f, t; return g


def barre_h(l, h=0.5, couleur=CREME):
    return RoundedRectangle(corner_radius=0.08, width=max(l, 0.2), height=h, fill_color=couleur, fill_opacity=1, stroke_width=0)


def lien_casse(a, b):
    """Deux bouts de chaîne qui ne se rejoignent pas."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float); m = (a + b) / 2; u = (b - a) / np.linalg.norm(b - a)
    return VGroup(Line(a, m - 0.35 * u, color=CREME, stroke_width=7), Line(m + 0.35 * u, b, color=CREME, stroke_width=7),
                  Line(m + [-0.18, 0.3, 0], m + [0.18, -0.3, 0], color=AMBRE, stroke_width=7))


ROUGE_LIVRE = "#B5121B"


def _croix(e=0.1, couleur=WHITE, o=1.0):
    return VGroup(Rectangle(width=3 * e, height=e, fill_color=couleur, fill_opacity=o, stroke_width=0), Rectangle(width=e, height=3 * e, fill_color=couleur, fill_opacity=o, stroke_width=0))


def constit(gros=None, e=1.0):
    """La Constitution fédérale, à la manière de la brochure rouge de la Chancellerie fédérale : couverture rouge semée de petites croix suisses,
    titre en blanc. Dessin de la chaîne (demande de l'autrice, 5 décembre 2026), pas une reproduction de la brochure."""
    f = RoundedRectangle(corner_radius=0.07, width=2.5, height=3.3, fill_color=ROUGE_LIVRE, fill_opacity=1, stroke_color=CREME, stroke_width=3.5)
    ombre = RoundedRectangle(corner_radius=0.07, width=2.5, height=3.3, fill_color=ROUGE_4, fill_opacity=0.7, stroke_width=0).shift(0.11 * DOWN + 0.11 * RIGHT)
    tranche = Rectangle(width=0.16, height=3.3, fill_color="#8E0D15", fill_opacity=1, stroke_width=0).align_to(f, LEFT)
    semis = VGroup()
    for i in range(6):
        for j in range(8):
            x = -0.86 + 0.36 * i + (0.18 if j % 2 else 0); y = -1.4 + 0.4 * j
            if x > 1.08 or (j == 0 and abs(x) < 0.6): continue
            semis.add(_croix(0.045, WHITE, 0.3).move_to([x + 0.08, y, 0]))
    cart = RoundedRectangle(corner_radius=0.05, width=2.02, height=1.5 if not gros else 1.3, fill_color=ROUGE_LIVRE, fill_opacity=1, stroke_width=0).move_to([0.08, 0.62 if not gros else 0.72, 0])
    ecu = VGroup(RoundedRectangle(corner_radius=0.05, width=0.36, height=0.36, fill_color=WHITE, fill_opacity=1, stroke_width=0), _croix(0.075, ROUGE_LIVRE)).move_to(cart.get_top() + 0.27 * DOWN)
    tt = VGroup(T("Constitution", 19, WHITE), T("fédérale", 19, WHITE)).arrange(DOWN, buff=0.07).next_to(ecu, DOWN, buff=0.1)
    g = VGroup(ombre, f, tranche, semis, cart, ecu, tt)
    if gros:
        et = VGroup(RoundedRectangle(corner_radius=0.08, width=2.0, height=0.72, fill_color=WHITE, fill_opacity=1, stroke_width=0), T(gros, 27, ROUGE_LIVRE)).move_to([0.08, -0.62, 0]); g.add(et)
    g.add(T("RS 101", 13, WHITE, False).set_opacity(0.85).move_to([0.08, -1.42, 0]))
    return g.scale(e)


def feuille_federale(lignes=("Initiative populaire", "Titre et texte"), e=1.0):
    """La Feuille fédérale : un journal officiel — bandeau avec la croix, date, deux colonnes de texte, et l'avis publié dans un encadré."""
    L, H = 3.3, 4.0
    f = RoundedRectangle(corner_radius=0.05, width=L, height=H, fill_color="#F7F1E3", fill_opacity=1, stroke_width=0)
    ombre = f.copy().set_fill(ROUGE_4, 0.6).shift(0.1 * DOWN + 0.1 * RIGHT)
    pli = Polygon(f.get_corner(UR) + [-0.42, 0, 0], f.get_corner(UR) + [0, -0.42, 0], f.get_corner(UR) + [-0.42, -0.42, 0], fill_color="#D9CFB8", fill_opacity=1, stroke_width=0)
    coin = Polygon(f.get_corner(UR) + [-0.42, 0.01, 0], f.get_corner(UR) + [0.01, 0.01, 0], f.get_corner(UR) + [0.01, -0.42, 0], fill_color=ROUGE, fill_opacity=1, stroke_width=0)
    ecu = VGroup(RoundedRectangle(corner_radius=0.04, width=0.34, height=0.34, fill_color=ROUGE_LIVRE, fill_opacity=1, stroke_width=0), _croix(0.07, WHITE)).move_to(f.get_corner(UL) + [0.36, -0.36, 0])
    tt = T("Feuille fédérale", 17, ENCRE).next_to(ecu, RIGHT, buff=0.14)
    f1 = Line(f.get_left() + [0.18, 0, 0], f.get_right() + [-0.18, 0, 0], color=ENCRE, stroke_width=3).move_to([0, H / 2 - 0.68, 0])
    dt = T("FF · Publication officielle", 11, ENCRE, False).move_to([0, H / 2 - 0.86, 0]).align_to(f1, LEFT)
    f2 = f1.copy().set_stroke(width=1.2).move_to([0, H / 2 - 1.02, 0])
    enc = RoundedRectangle(corner_radius=0.06, width=L - 0.4, height=1.1, fill_color=WHITE, fill_opacity=1, stroke_color=ROUGE_LIVRE, stroke_width=3.5).move_to([0, H / 2 - 1.75, 0])
    tx = VGroup(*[T(x, 17 if k == 0 else 15, ROUGE_LIVRE if k == 0 else ENCRE, k == 0) for k, x in enumerate(lignes)]).arrange(DOWN, buff=0.1).move_to(enc)
    cols = VGroup()
    for cx in (-0.76, 0.76):
        for k in range(6):
            cols.add(Line([cx - 0.62, 0, 0], [cx + (0.62 if k % 3 != 2 else 0.25), 0, 0], color=ENCRE, stroke_width=2).set_opacity(0.38).shift([0, H / 2 - 2.6 - 0.2 * k, 0]))
    g = VGroup(ombre, f, coin, pli, ecu, tt, f1, dt, f2, cols, enc, tx); g.avis = VGroup(enc, tx); return g.scale(e)


def contour_ch(l=8.6, couleur=CREME, ep=9):
    """Le contour de la Suisse, sans rien dedans : un seul trait. g.centre : centre géographique du pays."""
    k = np.cos(np.radians(46.8)); p = max(_CH["pays"], key=len)[::3]
    c = Polygon(*[np.array([(x - 8.23) * k, y - 46.8, 0]) for x, y in p], color=couleur, stroke_width=ep, fill_opacity=0)
    c.joint_type = LineJointType.ROUND
    g = VGroup(c); g.centre = VectorizedPoint(ORIGIN); g.add(g.centre); g.scale(l / g.width); return g


def _cadre_controle(self):
    """Contrôle de cadrage : après chaque mouvement, tout ce qui est visible doit tenir dans l'image, au-dessus du fil conducteur.
    Marges prises sur le cadre le plus serré (la caméra avance de 3 % sur chaque plan). Écrit « HORS CADRE » dans le journal."""
    import os
    if os.environ.get("INI_CADRE", "1") == "0" or not hasattr(self, "filc"): return
    demi = 0.97 * self.ZOOM * config.frame_width / 2 - 0.12; cy = self.CY
    xg, xd, yh, yb = -demi, demi, cy + demi * 9 / 16 - 0.05, -3.0
    exclus = {id(m) for m in (self.fond, self.filc, self.deco, self.camera.frame)}
    vus = self.__dict__.setdefault("_hc", set())
    for top in self.mobjects:
        if id(top) in exclus or not isinstance(top, VMobject): continue
        for m in top.family_members_with_points():
            if max(m.get_fill_opacity(), m.get_stroke_opacity() if m.get_stroke_width() > 0 else 0) < 0.15: continue
            if m.width > 13.5 or m.height > 7.6: continue      # fonds, cartons plein écran
            l, r, b, t = m.get_left()[0], m.get_right()[0], m.get_bottom()[1], m.get_top()[1]
            if l < xg or r > xd or t > yh or b < yb:
                cle = (id(top), round(top.get_center()[0], 1), round(top.get_center()[1], 1))
                if cle in vus: break
                vus.add(cle)
                from temps import M
                tv = self.renderer.time + M(self.T0)
                print(f"HORS CADRE {type(self).__name__} à {int(tv // 60)}:{tv % 60:04.1f} : {type(top).__name__} x {top.get_left()[0]:.2f}..{top.get_right()[0]:.2f} y {top.get_bottom()[1]:.2f}..{top.get_top()[1]:.2f} (limites x ±{demi:.2f}, y {yb:.1f}..{yh:.2f})")
                break


_play0 = Ini.play
def _play(self, *a, **k):
    _play0(self, *a, **k); _cadre_controle(self)
Ini.play = _play


def _textes(m):
    return [x for x in m.get_family() if isinstance(x, Text) and getattr(x, "text", "") and x.get_fill_opacity() > 0.3]


def _chevauchements(self):
    """Contrôle des chevauchements : deux éléments porteurs de texte dont les boîtes se recouvrent en partie (aucun ne contient l'autre).
    Écrit « CHEVAUCHEMENT » dans le journal ; chaque ligne est à regarder sur l'image (un tampon posé sur une feuille est voulu)."""
    import os
    if os.environ.get("INI_CADRE", "1") == "0" or not hasattr(self, "filc"): return
    exclus = {id(m) for m in (self.fond, self.filc, self.deco, self.camera.frame)}
    els = []
    for top in self.mobjects:
        if id(top) in exclus or not isinstance(top, VMobject): continue
        tx = _textes(top)
        if not tx or top.width > 13.5: continue
        els.append((top, tx, top.get_left()[0], top.get_right()[0], top.get_bottom()[1], top.get_top()[1]))
    vus = self.__dict__.setdefault("_ch", set())
    for i in range(len(els)):
        for j in range(i + 1, len(els)):
            a, ta, al, ar, ab, at_ = els[i]; b, tb, bl, br, bb, bt = els[j]
            w = min(ar, br) - max(al, bl); h = min(at_, bt) - max(ab, bb)
            if w <= 0.06 or h <= 0.06: continue
            if (al <= bl and ar >= br and ab <= bb and at_ >= bt) or (bl <= al and br >= ar and bb <= ab and bt >= at_): continue
            # le recouvrement doit toucher un texte de l'un ou de l'autre
            def touche(tx, l, r, bo, to): return any(min(x.get_right()[0], r) - max(x.get_left()[0], l) > 0.03 and min(x.get_top()[1], to) - max(x.get_bottom()[1], bo) > 0.03 for x in tx)
            if not (touche(ta, bl, br, bb, bt) or touche(tb, al, ar, ab, at_)): continue
            cle = (ta[0].text[:20], tb[0].text[:20])
            if cle in vus: continue
            vus.add(cle)
            from temps import M
            tv = self.renderer.time + M(self.T0)
            print(f"CHEVAUCHEMENT {type(self).__name__} à {int(tv // 60)}:{tv % 60:04.1f} : « {ta[0].text[:28]} » / « {tb[0].text[:28]} »")


def _textes_dans_cadre(self):
    """Contrôle des textes posés dans un cadre (bulletin, feuille, bulle, case) : un groupe dont le premier élément est un rectangle plein
    est un cadre ; tout texte du groupe doit y tenir avec une marge de 0,1. Écrit « TEXTE DEBORDE » dans le journal."""
    import os
    if os.environ.get("INI_CADRE", "1") == "0" or not hasattr(self, "filc"): return
    exclus = {id(m) for m in (self.fond, self.filc, self.deco, self.camera.frame)}
    vus = self.__dict__.setdefault("_td", set())
    for top in self.mobjects:
        if id(top) in exclus or not isinstance(top, VMobject): continue
        for g in top.get_family():
            if isinstance(g, Text) or len(g.submobjects) < 2: continue
            c = g.submobjects[0]
            if not isinstance(c, (Rectangle, RoundedRectangle)) or c.get_fill_opacity() < 0.5 or c.width > 13.5: continue
            l, r = c.get_left()[0], c.get_right()[0]
            for s_ in g.submobjects[1:]:
                for x in _textes(s_):
                    if not (l < x.get_center()[0] < r and c.get_bottom()[1] < x.get_center()[1] < c.get_top()[1]): continue
                    if x.get_left()[0] < l + 0.1 or x.get_right()[0] > r - 0.1:
                        if x.text in vus: continue
                        vus.add(x.text)
                        from temps import M
                        tv = self.renderer.time + M(self.T0)
                        print(f"TEXTE DEBORDE {type(self).__name__} à {int(tv // 60)}:{tv % 60:04.1f} : « {x.text[:40]} » large de {x.width:.2f} dans un cadre de {c.width:.2f}")


def _play2(self, *a, **k):
    _play0(self, *a, **k); _cadre_controle(self); _chevauchements(self); _textes_dans_cadre(self)
Ini.play = _play2


BLEU_POUCE = "#3B82F6"


def pouce(e=1.0, couleur=BLEU_POUCE, pastille=False):
    """Un pouce levé, dessin de la chaîne : silhouette pleine dans une pastille crème (aplat, sans contour)."""
    fonce = "#1D4ED8"
    pastille_ = Circle(1.0, fill_color=CREME, fill_opacity=1, stroke_width=0)
    paume = RoundedRectangle(corner_radius=0.2, width=0.78, height=0.74, fill_color=couleur, fill_opacity=1, stroke_width=0).move_to([0.14, -0.2, 0])
    doigt = RoundedRectangle(corner_radius=0.15, width=0.3, height=0.86, fill_color=couleur, fill_opacity=1, stroke_width=0).rotate(-0.3).move_to([-0.02, 0.33, 0])
    phal = VGroup(*[RoundedRectangle(corner_radius=0.085, width=0.36, height=0.17, fill_color=couleur, fill_opacity=1, stroke_color=fonce, stroke_width=1.5).move_to([0.46, 0.06 - 0.172 * k, 0]) for k in range(4)])
    manche = RoundedRectangle(corner_radius=0.07, width=0.26, height=0.72, fill_color=fonce, fill_opacity=1, stroke_width=0).move_to([-0.48, -0.21, 0])
    main = VGroup(doigt, paume, phal, manche).move_to([0.0, 0.02, 0])
    # Dès l'épisode 02 : sans la pastille crème (demande de l'autrice, 5 décembre 2026) ; l'épisode 01 l'appelle avec pastille=True.
    return _vivant((VGroup(pastille_, main) if pastille else VGroup(main)).scale(e), 0.04 * e)


def bouton_abo(e=1.0):
    """Un bouton « S'abonner » générique : pastille crème, texte rouge, petit personnage."""
    f = RoundedRectangle(corner_radius=0.32, width=2.9, height=0.8, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=3)
    t = T("S'abonner", 28, ROUGE).move_to(f.get_center() + 0.22 * RIGHT)
    p = VGroup(Circle(0.11, fill_color=ROUGE, fill_opacity=1, stroke_width=0), Arc(radius=0.17, start_angle=0, angle=PI, color=ROUGE, stroke_width=5).shift(0.3 * DOWN)).move_to(f.get_left() + [0.42, 0.02, 0])
    return _vivant(VGroup(f, t, p).scale(e), 0.04 * e)


def cloche(e=1.0, couleur=AMBRE):
    """Une cloche : dôme, bord, battant, deux ondes."""
    pts = [[-0.48, -0.3, 0], [-0.4, -0.1, 0], [-0.36, 0.25, 0], [-0.2, 0.52, 0], [0, 0.6, 0], [0.2, 0.52, 0], [0.36, 0.25, 0], [0.4, -0.1, 0], [0.48, -0.3, 0]]
    dome = VMobject(fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=3).set_points_smoothly([np.array(p) for p in pts]); dome.add_line_to(np.array(pts[0]))
    bord = RoundedRectangle(corner_radius=0.07, width=1.15, height=0.16, fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=3).move_to([0, -0.36, 0])
    batt = Circle(0.11, fill_color=ENCRE, fill_opacity=1, stroke_width=0).move_to([0, -0.52, 0]); anse = Circle(0.08, color=ENCRE, stroke_width=3).move_to([0, 0.68, 0])
    ondes = VGroup(Arc(radius=0.78, start_angle=0.25, angle=0.7, color=CREME, stroke_width=5), Arc(radius=0.78, start_angle=PI - 0.95, angle=0.7, color=CREME, stroke_width=5))
    return _vivant(VGroup(anse, batt, dome, bord, ondes).scale(e), 0.04 * e)


OR_ALLIANCE = "#F2C14E"


def alliances(e=1.0):
    """Deux alliances entrelacées : image du mariage, sans personnage ni symbole (choix validé par l'autrice, 5 décembre 2026)."""
    a = Annulus(inner_radius=0.5, outer_radius=0.64, fill_color=OR_ALLIANCE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2).move_to([-0.36, 0, 0])
    b = a.copy().move_to([0.36, 0, 0])
    pont = Annulus(inner_radius=0.5, outer_radius=0.64, fill_color=OR_ALLIANCE, fill_opacity=1, stroke_width=0).move_to([-0.36, 0, 0])
    masque = Rectangle(width=0.5, height=0.5).move_to([0.0, 0.42, 0])
    haut = Intersection(pont, masque, fill_color=OR_ALLIANCE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2)
    return _vivant(VGroup(a, b, haut).scale(e), 0.04 * e)


def couple(k1, k2, h=1.2, humeur="content"):
    """Deux bonhommes côte à côte, sans signe distinctif : deux couleurs d'habit de la charte."""
    return VGroup(cit(k1, h, humeur), cit(k2, h, humeur)).arrange(RIGHT, buff=0.06 * h, aligned_edge=DOWN)


def couples(h=1.2, buff=0.6):
    """Trois couples : deux femmes, deux hommes, une femme et un homme (choix validé par l'autrice, 5 décembre 2026)."""
    return VGroup(couple(1, 3, h), couple(0, 2, h), couple(4, 1, h)).arrange(RIGHT, buff=buff, aligned_edge=DOWN)


def code_civil(e=1.0):
    return code("Code", "civil", "CC").scale(e)


def loi_f(l1="Loi", l2="fédérale", e=1.0, gros=None):
    return loi(l1, l2, gros).scale(e)


def demande_ref(e=1.0, lignes=("Contre la loi",)):
    return page("Référendum", list(lignes), taille=22).scale(e)


def barre_x(m, ep=9):
    return croix(m, ENCRE, ep)


def frise_delai(x0, x1, y, a="Publication", b="100 jours", taille=20):
    """Une frise : départ, arrivée, et la barre du délai qui se remplit (g.axe, g.plein, g.dep, g.arr)."""
    axe = Line([x0, y, 0], [x1, y, 0], color=CREME, stroke_width=10).set_opacity(0.35)
    plein = Line([x0, y, 0], [x1, y, 0], color=AMBRE, stroke_width=10)
    dep = VGroup(Circle(0.16, fill_color=AMBRE, fill_opacity=1, stroke_width=0).move_to([x0, y, 0]), bandeau(a, taille).move_to([x0, y - 0.55, 0]))
    arr = VGroup(Circle(0.16, fill_color=CREME, fill_opacity=1, stroke_width=0).move_to([x1, y, 0]), bandeau(b, taille).move_to([x1, y - 0.55, 0]))
    g = VGroup(axe, plein, dep, arr); g.axe, g.plein, g.dep, g.arr = axe, plein, dep, arr; return g


def ordonnance(e=1.0):
    """Une ordonnance : cahier clair, bandeau sombre « Conseil fédéral », le mot « Ordonnance », lignes d'articles."""
    f = RoundedRectangle(corner_radius=0.06, width=2.3, height=2.9, fill_color=CREME, fill_opacity=1, stroke_width=0)
    ombre = f.copy().set_fill(ROUGE_4, 0.6).shift(0.1 * DOWN + 0.1 * RIGHT)
    bande = Rectangle(width=2.3, height=0.56, fill_color=ENCRE, fill_opacity=1, stroke_width=0).align_to(f, UP)
    cx = croix_suisse(0.8).move_to(bande.get_left() + 0.34 * RIGHT); lf = T("Conseil fédéral", 12).move_to(bande.get_center() + 0.2 * RIGHT)
    tt = T("Ordonnance", 24, ENCRE).move_to(f.get_center() + 0.5 * UP)
    lg = VGroup(*[VGroup(T("Art. " + str(k + 1), 13, ROUGE), Line(ORIGIN, [1.1 - 0.25 * (k % 2), 0, 0], color=ENCRE, stroke_width=2.5).set_opacity(0.45)).arrange(RIGHT, buff=0.15) for k in range(3)]).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to(f.get_center() + 0.55 * DOWN)
    return VGroup(ombre, f, bande, cx, lf, tt, lg).scale(e)


def jugement(e=1.0):
    """Un jugement : la feuille des décisions, en-tête « JUGEMENT », une balance, le sceau à ruban."""
    g = decision("Tribunal", True, "JUGEMENT", 1.0); g[4].set_stroke(ENCRE); g[5].set_color(ENCRE)
    b = balance(0.26).set_color(CREME).next_to(g, UP, buff=0.12)
    return VGroup(g, b).scale(e)


def decision_admin(e=1.0):
    """Une décision administrative : la feuille des décisions, en-tête « DÉCISION », l'administration en dispositif."""
    g = decision("Administration", True, "DÉCISION", 1.0); g[4].set_stroke(ENCRE); g[5].set_color(ENCRE)
    return g.scale(e)


# ---------- Gestes et objets en mouvement (demande de l'autrice, 5 décembre 2026 : « plus d'illustrations et d'interactions ») ----------
def petit_bulletin(e=1.0, couleur=CREME):
    return RoundedRectangle(corner_radius=0.03 * e, width=0.34 * e, height=0.44 * e, fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=2)


def glisser_bulletins(ur, sources, e=1.0, lag=0.18):
    """Animation : un bulletin part de chaque source (personnage ou point), décrit un arc et disparaît dans la fente de l'urne."""
    fente = ur.get_top() + 0.1 * DOWN; an = []
    for k, s in enumerate(sources):
        p = s.get_top() + 0.1 * UP if hasattr(s, "get_top") else np.array(s, dtype=float)
        b = petit_bulletin(e).move_to(p).set_opacity(0)
        an.append(Succession(b.animate(run_time=0.01).set_opacity(1), b.animate(path_arc=-0.9 if p[0] < fente[0] else 0.9, run_time=0.5).move_to(fente + 0.25 * UP),
                             b.animate(run_time=0.18).move_to(fente + 0.15 * DOWN).set_opacity(0)))
    return LaggedStart(*an, lag_ratio=lag)


def tracer_signatures(liste, ks):
    """Animation : les signatures d'indices ks se tracent, l'une après l'autre."""
    for k in ks: liste.sig[k].set_stroke(opacity=1)
    return LaggedStart(*[Create(liste.sig[k]) for k in ks], lag_ratio=0.5)


def stylo(e=1.0):
    c = RoundedRectangle(corner_radius=0.04, width=0.12, height=0.7, fill_color=CIEL_S, fill_opacity=1, stroke_color=ENCRE, stroke_width=2)
    p = Polygon(c.get_corner(DL), c.get_corner(DR), c.get_bottom() + 0.16 * DOWN, fill_color=ENCRE, fill_opacity=1, stroke_width=0)
    return VGroup(c, p).rotate(-0.6).scale(e)


CIEL_S = "#9FD3F2"


def compteur_anime(scene, pos, a, b, rt=1.0, taille=44, suffixe=""):
    """Un nombre qui monte de a à b (séparateur de milliers : espace). Rend le nombre final, resté à l'écran."""
    v = ValueTracker(a)
    def dessine():
        n = int(round(v.get_value() / 1000.0) * 1000) if b >= 10000 else int(round(v.get_value()))
        return T(f"{n:,}".replace(",", " ") + suffixe, taille, CREME).move_to(pos)
    m = always_redraw(dessine); scene.add(m); scene.play(v.animate.set_value(b), run_time=rt, rate_func=rate_functions.ease_out_cubic)
    fin = T(f"{b:,}".replace(",", " ") + suffixe, taille, CREME).move_to(pos); scene.remove(m); scene.add(fin); return fin


def colorer_cantons(ca, oui, non=(), lag=0.05):
    """Animation : les cantons « oui » passent au vert, les « non » au rouge sombre."""
    return LaggedStart(*[ca.c[n].animate.set_fill(VERT_OK) for n in oui], *[ca.c[n].animate.set_fill(ROUGE_4) for n in non], lag_ratio=lag)


def pile_listes(n=3, e=0.55):
    g = VGroup(*[liste_sig(e, 5, 5) for _ in range(n)])
    for k, p in enumerate(g): p.shift(0.16 * k * RIGHT + 0.11 * k * DOWN)
    return g


def calendrier_jours(n=100, e=1.0):
    """Un bloc de calendrier : le nombre de jours en gros."""
    f = RoundedRectangle(corner_radius=0.1, width=1.7, height=1.6, fill_color=CREME, fill_opacity=1, stroke_width=0)
    b = Rectangle(width=1.7, height=0.4, fill_color=ROUGE_LIVRE, fill_opacity=1, stroke_width=0).align_to(f, UP)
    an = VGroup(*[Circle(0.06, fill_color=ENCRE, fill_opacity=1, stroke_width=0).move_to(b.get_center() + [x, 0.12, 0]) for x in (-0.45, 0.45)])
    t = T(str(n), 40, ENCRE).move_to(f.get_center() + 0.02 * UP); j = T("jours" if n > 30 else "mois", 16, ENCRE, False).move_to(f.get_center() + 0.52 * DOWN)
    return VGroup(f, b, an, t, j).scale(e)


def pastille_non(m, r=0.3):
    """Une petite pastille rouge à croix, dans le coin d'un document : « pas ici », sans cacher le dessin."""
    return coche(False, r).move_to(m.get_corner(UR) + [-0.05, -0.05, 0])


def carte_icone(icone, texte, l=5.4, h=2.3, taille=26, lignes=None):
    """Une carte illustrée : le dessin en haut, peu de mots en dessous (remplace les tuiles de texte seul)."""
    f = RoundedRectangle(corner_radius=0.22, width=l, height=h, fill_color=ROUGE_3, fill_opacity=0.9, stroke_color=CREME, stroke_width=2.5)
    tx = VGroup(*[T(x, taille, CREME, k == 0) for k, x in enumerate(lignes or [texte])]).arrange(DOWN, buff=0.1)
    if tx.width > l - 0.3: tx.scale_to_fit_width(l - 0.3)
    tx.move_to(f.get_bottom() + (0.22 + tx.height / 2) * UP)
    zone = h - tx.height - 0.55
    if icone.height > zone: icone.scale_to_fit_height(zone)
    if icone.width > l - 0.5: icone.scale_to_fit_width(l - 0.5)
    icone.move_to([f.get_x(), (f.get_top()[1] - 0.15 + tx.get_top()[1] + 0.15) / 2, 0])
    for m in icone.get_family(): m.clear_updaters()
    g = VGroup(f, icone, tx); g.f, g.ic, g.tx = f, icone, tx; return g


def bulle_mot(mot, couleur=CREME, taille=18, cote=1):
    """Une petite bulle de parole (« Pour », « Contre »)."""
    t = T(mot, taille, ENCRE); f = RoundedRectangle(corner_radius=0.16, width=t.width + 0.4, height=t.height + 0.3, fill_color=couleur, fill_opacity=1, stroke_width=0)
    q = Polygon(f.get_bottom() + [-0.12 * cote, 0.03, 0], f.get_bottom() + [0.1 * cote, 0.03, 0], f.get_bottom() + [0.22 * cote, -0.2, 0], fill_color=couleur, fill_opacity=1, stroke_width=0)
    return VGroup(q, f, t.move_to(f))


def vers(a, b):
    """Icône « a → b » : deux dessins reliés par une flèche."""
    return VGroup(a, fl([0, 0, 0], [0.6, 0, 0], AMBRE), b).arrange(RIGHT, buff=0.18)


def tampon_vert(mot, taille=20):
    t = T(mot, taille, VERT_OK)
    return VGroup(RoundedRectangle(corner_radius=0.08, width=t.width + 0.4, height=t.height + 0.3, color=VERT_OK, stroke_width=4, fill_color=CREME, fill_opacity=1), t).rotate(-0.06)


# ---------- Fil concret (choix de l'autrice, 5 décembre 2026 : « C ») : trois citoyens récurrents, la même loi, la carte du parcours ----------
def trio(h=1.4, humeur="decide"):
    """Les trois citoyens qu'on suit d'un bout à l'autre : toujours les mêmes couleurs (menthe, ambre, lilas)."""
    return groupe(3, h, humeur, 1)


def la_loi(e=0.8):
    """La loi qu'on suit comme un objet : toujours le même cahier."""
    return loi_f("Nouvelle", "loi", e)


NOMS_PARCOURS = ["Parlement", "Publication", "Signatures", "Chancellerie", "Votation", "En vigueur"]


def parcours(actif=0):
    """La carte du parcours, en haut de l'écran : six étapes, un cadre ambre sur l'étape où l'on se trouve. g.aller(k) : animation vers l'étape k."""
    ics = [ic_parlement(0.34), feuille_federale(("Loi", ""), 0.15), liste_sig(0.2, 5, 5), palais_ch(0.3), urne(0.42), coche(True, 0.2)]
    xs = [-5.75 + 2.3 * k for k in range(6)]; st = VGroup()
    for k, (ic, n) in enumerate(zip(ics, NOMS_PARCOURS)):
        for m in ic.get_family(): m.clear_updaters()
        if ic.height > 0.58: ic.scale_to_fit_height(0.58)
        ic.move_to([xs[k], 3.18, 0]); st.add(VGroup(ic, T(n, 15, CREME).move_to([xs[k], 2.68, 0])))
    lien = VGroup(*[Line([xs[k] + 0.75, 3.1, 0], [xs[k + 1] - 0.75, 3.1, 0], color=CREME, stroke_width=3).set_opacity(0.5) for k in range(5)])
    cadre_ = RoundedRectangle(corner_radius=0.14, width=1.75, height=1.12, color=AMBRE, stroke_width=5).move_to([xs[actif], 2.97, 0])
    g = VGroup(lien, st, cadre_); g.st, g.cadre, g.xs = st, cadre_, xs
    g.aller = lambda k: [cadre_.animate.move_to([xs[k], 2.97, 0]), st[k].animate(rate_func=there_and_back).shift(0.08 * UP)]
    return g


# =====================================================================================================================
# Article 36 Cst. (droits fondamentaux, épisode 01) : briques ajoutées le 6 décembre 2026
# =====================================================================================================================
ASPHALTE = "#34343C"; VERT_AR = "#1E8A4C"; BLEU_GYRO = "#3B82F6"; VITRE = "#DDF1FB"; ROUGE_SIGNAL = "#C4161C"


def route(l=11.0, h=1.5):
    """Un tronçon d'autoroute à deux voies : chaussée sombre, bords clairs, ligne discontinue. voie(r, 0 ou 1) : ordonnée de chaque voie."""
    ch = RoundedRectangle(corner_radius=0.08, width=l, height=h, fill_color=ASPHALTE, fill_opacity=1, stroke_width=0)
    bords = VGroup(*[Line([-l / 2 + 0.06, s * (h / 2 - 0.1), 0], [l / 2 - 0.06, s * (h / 2 - 0.1), 0], color=CREME, stroke_width=3) for s in (-1, 1)])
    n = int((l - 0.4) / 0.9)
    axe = VGroup(*[Line([-l / 2 + 0.35 + 0.9 * k, 0, 0], [-l / 2 + 0.35 + 0.9 * k + 0.45, 0, 0], color=CREME, stroke_width=3) for k in range(n)])
    g = VGroup(ch, bords, axe); g.ch = ch; return g


def voie(r, k=0):
    """Ordonnée de l'axe d'une voie (0 : celle du haut, 1 : celle du bas)."""
    return r.ch.get_center()[1] + (0.25 if k == 0 else -0.25) * r.ch.height


def voiture(e=1.0, couleur=CIEL):
    """Une voiture de profil, tournée vers la droite."""
    toit_ = RoundedRectangle(corner_radius=0.12, width=0.7, height=0.34, fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5).move_to([-0.06, 0.25, 0])
    vitre = RoundedRectangle(corner_radius=0.06, width=0.52, height=0.17, fill_color=VITRE, fill_opacity=1, stroke_width=0).move_to([-0.06, 0.29, 0])
    montant = Line([-0.06, 0.38, 0], [-0.06, 0.2, 0], color=ENCRE, stroke_width=2.5)
    caisse = RoundedRectangle(corner_radius=0.1, width=1.3, height=0.34, fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5)
    roues = VGroup(*[VGroup(Circle(0.15, fill_color="#1B1B1F", fill_opacity=1, stroke_color=CREME, stroke_width=1.5), Circle(0.055, fill_color=GRIS, fill_opacity=1, stroke_width=0)).move_to([x, -0.18, 0]) for x in (-0.4, 0.4)])
    phare = Circle(0.05, fill_color=AMBRE, fill_opacity=1, stroke_width=0).move_to([0.6, 0.03, 0])
    return VGroup(toit_, vitre, montant, caisse, roues, phare).scale(e)


def secours(e=1.0):
    """Un véhicule de secours : fourgon blanc, bande orange, gyrophare bleu. Ni croix ni emblème."""
    caisse = RoundedRectangle(corner_radius=0.08, width=1.5, height=0.66, fill_color=BLANC, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5).move_to([0, 0.16, 0])
    bande = Rectangle(width=1.46, height=0.13, fill_color="#F26B21", fill_opacity=1, stroke_width=0).move_to([0, 0.06, 0])
    vitre = RoundedRectangle(corner_radius=0.05, width=0.38, height=0.2, fill_color=VITRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=1.5).move_to([0.47, 0.32, 0])
    gyro = RoundedRectangle(corner_radius=0.05, width=0.24, height=0.14, fill_color=BLEU_GYRO, fill_opacity=1, stroke_color=ENCRE, stroke_width=1.5).move_to([0.1, 0.56, 0])
    eclats = VGroup(*[Line(ORIGIN, 0.14 * UP, color=BLEU_GYRO, stroke_width=4).rotate(a).move_to(gyro.get_center() + 0.26 * np.array([-np.sin(a), np.cos(a), 0])) for a in (-0.8, 0, 0.8)])
    roues = VGroup(*[VGroup(Circle(0.15, fill_color="#1B1B1F", fill_opacity=1, stroke_color=CREME, stroke_width=1.5), Circle(0.055, fill_color=GRIS, fill_opacity=1, stroke_width=0)).move_to([x, -0.18, 0]) for x in (-0.45, 0.45)])
    g = VGroup(caisse, bande, vitre, gyro, eclats, roues).scale(e); g.eclats = eclats; return g


def panneau(texte="Lausanne", e=1.0, taille=20, pied=True):
    """Un panneau d'autoroute : fond vert, texte blanc (signalisation des autoroutes suisses)."""
    t = T(texte, taille, WHITE)
    f = RoundedRectangle(corner_radius=0.08, width=t.width + 0.5, height=t.height + 0.36, fill_color=VERT_AR, fill_opacity=1, stroke_color=WHITE, stroke_width=3)
    g = VGroup(f, t.move_to(f))
    if pied: g.add_to_back(Rectangle(width=0.09, height=0.55, fill_color=GRIS, fill_opacity=1, stroke_width=0).next_to(f, DOWN, buff=0))
    return g.scale(e)


def interdit(e=1.0):
    """Le signal d'interdiction : disque rouge, barre blanche."""
    return VGroup(Circle(0.5, fill_color=ROUGE_SIGNAL, fill_opacity=1, stroke_color=WHITE, stroke_width=6), RoundedRectangle(corner_radius=0.04, width=0.62, height=0.17, fill_color=WHITE, fill_opacity=1, stroke_width=0)).scale(e)


def prioritaire(e=1.0):
    """Le signal « route prioritaire » : losange jaune à bord blanc."""
    a = Square(0.8, fill_color=WHITE, fill_opacity=1, stroke_color=ENCRE, stroke_width=2).rotate(PI / 4)
    b = Square(0.52, fill_color="#F5C83B", fill_opacity=1, stroke_width=0).rotate(PI / 4)
    return VGroup(a, b).scale(e)


def banderole(l=3.0, texte=None, taille=18):
    """Une banderole sans slogan ni logo : deux hampes, une toile claire, des traits à la place du texte."""
    toile = RoundedRectangle(corner_radius=0.05, width=l, height=0.55, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5)
    hampes = VGroup(*[Line([s * (l / 2 - 0.12), 0.34, 0], [s * (l / 2 - 0.12), -0.8, 0], color=BOIS, stroke_width=6) for s in (-1, 1)])
    g = VGroup(hampes, toile)
    if texte: g.add(T(texte, taille, ENCRE).move_to(toile))
    else: g.add(VGroup(*[Line([-l / 2 + 0.3, y, 0], [l / 2 - 0.3 - (0.6 if y < 0 else 0), y, 0], color=ENCRE, stroke_width=3).set_opacity(0.4) for y in (0.1, -0.1)]))
    return g


def manif(n=4, h=1.2, humeur="decide", k0=1, texte=None):
    """Des manifestants derrière une banderole sans slogan. g.gens : les personnes ; g.b : la banderole."""
    gens = groupe(n, h, humeur, k0)
    b = banderole(max(1.6, gens.width * 0.85), texte).move_to(gens.get_top() + [0, 0.42, 0])
    g = VGroup(b, gens); g.gens, g.b = gens, b; return g


def megaphone(e=1.0, couleur=AMBRE):
    cone = Polygon([-0.25, 0.12, 0], [0.45, 0.4, 0], [0.45, -0.4, 0], [-0.25, -0.12, 0], fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=3)
    emb = RoundedRectangle(corner_radius=0.05, width=0.2, height=0.3, fill_color=ENCRE, fill_opacity=1, stroke_width=0).move_to([-0.33, 0, 0])
    poignee = RoundedRectangle(corner_radius=0.04, width=0.13, height=0.36, fill_color=ENCRE, fill_opacity=1, stroke_width=0).move_to([-0.05, -0.3, 0])
    ondes = VGroup(*[Arc(radius=r, start_angle=-0.6, angle=1.2, color=CREME, stroke_width=5).move_arc_center_to([0.45, 0, 0]) for r in (0.28, 0.5)])
    return VGroup(poignee, emb, cone, ondes).scale(e)


def bulle_parole(e=1.0, couleur=CREME):
    """Une bulle de parole avec trois traits : l'opinion qu'on exprime."""
    f = RoundedRectangle(corner_radius=0.2, width=1.3, height=0.85, fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=3)
    q = Polygon([-0.3, -0.4, 0], [0.0, -0.4, 0], [-0.4, -0.72, 0], fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=3)
    cache = Rectangle(width=0.27, height=0.08, fill_color=couleur, fill_opacity=1, stroke_width=0).move_to([-0.15, -0.39, 0])
    lg = VGroup(*[Line([-0.4, y, 0], [0.4 - (0.25 if k == 2 else 0), y, 0], color=ENCRE, stroke_width=4).set_opacity(0.55) for k, y in enumerate((0.2, 0.0, -0.2))])
    return VGroup(q, f, cache, lg).scale(e)


def note_musique(e=1.0, couleur=LILAS):
    t1 = Ellipse(width=0.32, height=0.23, fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=2.5).rotate(0.3).move_to([-0.25, -0.3, 0]); t2 = t1.copy().move_to([0.25, -0.2, 0])
    h1 = Line([-0.11, -0.27, 0], [-0.11, 0.38, 0], color=ENCRE, stroke_width=5); h2 = Line([0.39, -0.17, 0], [0.39, 0.48, 0], color=ENCRE, stroke_width=5)
    lien = Line([-0.11, 0.36, 0], [0.39, 0.46, 0], color=ENCRE, stroke_width=10)
    return VGroup(h1, h2, lien, t1, t2).scale(e)


def ballon(e=1.0, couleur=MENTHE):
    c = Circle(0.32, fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=3)
    r = Arc(radius=0.2, start_angle=0.5, angle=0.9, color=WHITE, stroke_width=4).set_opacity(0.8)
    f = VMobject(color=ENCRE, stroke_width=2.5).set_points_smoothly([np.array(p) for p in ([0, -0.32, 0], [0.06, -0.5, 0], [-0.05, -0.68, 0], [0.03, -0.86, 0])])
    return VGroup(f, c, r).scale(e)


def horloge(heure=7.0, e=1.0):
    """Un cadran : la petite aiguille sur l'heure donnée, la grande sur midi."""
    c = Circle(0.5, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=5)
    tics = VGroup(*[Line(0.38 * d, 0.46 * d, color=ENCRE, stroke_width=3) for d in [np.array([np.sin(a), np.cos(a), 0]) for a in np.arange(12) * TAU / 12]])
    a = (heure % 12) * TAU / 12
    pa = Line(ORIGIN, 0.25 * np.array([np.sin(a), np.cos(a), 0]), color=ENCRE, stroke_width=7); ga = Line(ORIGIN, [0, 0.37, 0], color=ROUGE, stroke_width=4)
    return VGroup(c, tics, ga, pa, Circle(0.045, fill_color=ENCRE, fill_opacity=1, stroke_width=0)).scale(e)


def giratoire(e=1.0):
    """Un giratoire vu de dessus : anneau de chaussée, îlot vert, trois branches, flèches de circulation."""
    br = VGroup(*[Rectangle(width=0.4, height=0.8, fill_color=ASPHALTE, fill_opacity=1, stroke_width=0).rotate(a).move_to(1.0 * np.array([-np.sin(a), np.cos(a), 0])) for a in (0, TAU / 3, 2 * TAU / 3)])
    anneau = Annulus(inner_radius=0.3, outer_radius=0.75, fill_color=ASPHALTE, fill_opacity=1, stroke_color=CREME, stroke_width=2)
    ilot = Circle(0.3, fill_color="#57B36A", fill_opacity=1, stroke_color=CREME, stroke_width=2)
    fl_ = VGroup(*[Arc(radius=0.53, start_angle=a, angle=1.3, color=CREME, stroke_width=3).add_tip(tip_length=0.13, tip_width=0.13) for a in (0.4, 0.4 + TAU / 3, 0.4 + 2 * TAU / 3)])
    return VGroup(br, anneau, ilot, fl_).scale(e)


def cycliste(e=1.0, couleur=MENTHE, trait=CREME):
    """Un coureur cycliste de profil, sans marque ni dossard."""
    r1 = Circle(0.24, color=trait, stroke_width=4).move_to([-0.36, 0, 0]); r2 = r1.copy().move_to([0.36, 0, 0])
    cd = VGroup(Line([-0.36, 0, 0], [-0.06, 0.3, 0]), Line([-0.06, 0.3, 0], [0.26, 0.3, 0]), Line([0.26, 0.3, 0], [0.36, 0, 0]), Line([-0.06, 0.3, 0], [0.04, 0, 0]), Line([0.04, 0, 0], [-0.36, 0, 0]), Line([0.26, 0.3, 0], [0.3, 0.42, 0])).set_stroke(trait, 4)
    torse = Polygon([-0.12, 0.36, 0], [0.02, 0.34, 0], [0.3, 0.6, 0], [0.18, 0.7, 0], fill_color=couleur, fill_opacity=1, stroke_color=ENCRE, stroke_width=2)
    bras_ = Line([0.22, 0.6, 0], [0.3, 0.42, 0], color=couleur, stroke_width=6)
    tete = Circle(0.1, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2).move_to([0.34, 0.78, 0])
    jambe = Line([-0.05, 0.36, 0], [0.04, 0.02, 0], color=couleur, stroke_width=6)
    return VGroup(r1, r2, cd, jambe, torse, bras_, tete).scale(e)


def office(e=1.0):
    """Le bâtiment d'un office fédéral : immeuble de bureaux clair, fenêtres, croix suisse au-dessus de l'entrée."""
    f = RoundedRectangle(corner_radius=0.05, width=1.9, height=1.5, fill_color=CREME, fill_opacity=1, stroke_width=0)
    fen = VGroup(*[RoundedRectangle(corner_radius=0.02, width=0.24, height=0.22, fill_color=ROUGE_3, fill_opacity=0.75, stroke_width=0).move_to([-0.68 + 0.34 * i, 0.48 - 0.34 * j, 0]) for i in range(5) for j in range(2)])
    porte = RoundedRectangle(corner_radius=0.03, width=0.34, height=0.46, fill_color=ENCRE, fill_opacity=1, stroke_width=0).move_to([0, -0.52, 0])
    cx = croix_suisse(0.42).move_to([0, -0.14, 0])
    toit_ = Rectangle(width=2.05, height=0.1, fill_color=ENCRE, fill_opacity=1, stroke_width=0).move_to([0, 0.8, 0])
    return VGroup(f, fen, porte, cx, toit_).scale(e)


def cible(e=1.0):
    """Une cible et sa flèche au centre : la mesure atteint-elle son but ?"""
    c = VGroup(Circle(0.5, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=3), Circle(0.33, fill_color=ROUGE_SIGNAL, fill_opacity=1, stroke_width=0), Circle(0.16, fill_color=CREME, fill_opacity=1, stroke_width=0))
    f = VGroup(Line([0.62, 0.5, 0], [0.04, 0.03, 0], color=ENCRE, stroke_width=5), Polygon([0.62, 0.5, 0], [0.8, 0.52, 0], [0.7, 0.66, 0], fill_color=AMBRE, fill_opacity=1, stroke_width=0))
    return VGroup(c, f).scale(e)


def echelle_mesures(e=1.0):
    """Trois mesures, de la plus douce à la plus dure : la plus douce qui suffit est entourée."""
    bs = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.34, height=h_, fill_color=c_, fill_opacity=1, stroke_color=ENCRE, stroke_width=2) for h_, c_ in ((0.34, MENTHE), (0.62, AMBRE), (0.92, ROUGE_SIGNAL))]).arrange(RIGHT, buff=0.12, aligned_edge=DOWN)
    an = RoundedRectangle(corner_radius=0.1, width=0.52, height=0.54, color=WHITE, stroke_width=4).move_to(bs[0])
    return VGroup(bs, an).scale(e)


def noyau_droit(e=1.0, texte=True):
    """Un droit fondamental et son noyau : la couronne peut être limitée, le cœur jamais. g.cour, g.coeur, g.cad."""
    cour = Circle(1.45, fill_color=ROUGE_3, fill_opacity=1, stroke_color=CREME, stroke_width=4)
    tirets = DashedVMobject(Circle(1.45, color=CREME, stroke_width=4), num_dashes=40)
    coeur_ = Circle(0.62, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=4)
    cad = cadenas(0.75).move_to(coeur_)
    g = VGroup(cour, coeur_, cad).scale(e); g.cour, g.coeur, g.cad = cour, coeur_, cad; return g


def curseur(l=6.0, pos=0.5):
    """Une réglette : de « aucune limite » à « interdiction totale ». g.bouton ; g.x(a) : abscisse du bouton pour a entre 0 et 1."""
    ligne = Line([-l / 2, 0, 0], [l / 2, 0, 0], color=CREME, stroke_width=10).set_opacity(0.5)
    b = Circle(0.24, fill_color=AMBRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=4).move_to([-l / 2 + l * pos, 0, 0])
    g = VGroup(ligne, b); g.bouton, g.ligne = b, ligne; return g


COND = ["Base légale", "Intérêt public", "Proportionnalité", "Essence"]


def rail(actif=None, etats=(None, None, None, None)):
    """Le fil de l'analyse, en haut de l'écran : les quatre conditions de l'article 36. g.aller(k) : le cadre ambre va sur la condition k ;
    g.marque(k, "ok" | "non" | "neutre") : pose le résultat (à faire apparaître par FadeIn)."""
    xs = [-5.25, -1.75, 1.75, 5.25]; g = VGroup(); g.cartes = []; g.xs = xs; g.marques = {}
    for k, n in enumerate(COND):
        f = RoundedRectangle(corner_radius=0.14, width=3.2, height=0.66, fill_color=ROUGE_3, fill_opacity=0.95, stroke_color=CREME, stroke_width=2).move_to([xs[k], 3.2, 0])
        num = VGroup(Circle(0.2, fill_color=CREME, fill_opacity=1, stroke_width=0), T(str(k + 1), 17, ROUGE)).move_to(f.get_left() + 0.38 * RIGHT)
        t = T(n, 17, CREME).move_to(f.get_center() + 0.1 * RIGHT)
        c = VGroup(f, num, t); g.cartes.append(c); g.add(c)
    g.cadre = RoundedRectangle(corner_radius=0.18, width=3.38, height=0.84, color=AMBRE, stroke_width=5).move_to([xs[actif or 0], 3.2, 0])
    if actif is None: g.cadre.set_stroke(opacity=0)
    g.add(g.cadre)
    def marque(k, etat):
        m = coche(True, 0.17) if etat == "ok" else coche(False, 0.17) if etat == "non" else VGroup(Circle(0.17, fill_color=AMBRE, fill_opacity=1, stroke_width=0), Line([-0.08, 0, 0], [0.08, 0, 0], color=ENCRE, stroke_width=4))
        m.move_to(g.cartes[k][0].get_right() + 0.33 * LEFT); g.add(m); g.marques[k] = m; return m
    for k, e_ in enumerate(etats):
        if e_: marque(k, e_)
    g.marque = marque
    g.aller = lambda k: [g.cadre.animate.set_stroke(opacity=1).move_to([xs[k], 3.2, 0])]
    return g


def alinea(n, lignes, taille=21, l=5.4):
    """Un alinéa de l'article 36 de la Constitution, texte exact (Fedlex, état le 3 mars 2024)."""
    return page(f"Art. 36 al. {n} Cst.", lignes, l=l, taille=taille)


def tuile_poids(texte, icone=None, l=2.6, taille=17):
    """Un poids posé sur un plateau de la balance : petite carte claire, une icône à gauche, peu de mots."""
    f = RoundedRectangle(corner_radius=0.1, width=l, height=0.56, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2)
    t = T(texte, taille, ENCRE); g = VGroup(f, t)
    if icone is not None:
        for m in icone.get_family(): m.clear_updaters()
        icone.scale_to_fit_height(0.38)
        if icone.width > 0.5: icone.scale_to_fit_width(0.5)
        icone.move_to(f.get_left() + 0.4 * RIGHT)
        if t.width > l - 0.95: t.scale_to_fit_width(l - 0.95)
        t.move_to([f.get_left()[0] + 0.78 + t.width / 2, f.get_y(), 0]); g.add(icone)
    else:
        if t.width > l - 0.3: t.scale_to_fit_width(l - 0.3)
        t.move_to(f)
    return g


def au_pied(m, x, y):
    """Pose un dessin les pieds à l'ordonnée y."""
    m.move_to([x, y + m.height / 2, 0]); return m


def chemin_pointille(pts, couleur=AMBRE):
    """Un parcours imposé : ligne pointillée qui passe par les points donnés, drapeau à l'arrivée."""
    ln = VMobject(color=couleur, stroke_width=6).set_points_smoothly([np.array(p, dtype=float) for p in pts])
    d = DashedVMobject(ln, num_dashes=14)
    fin = np.array(pts[-1], dtype=float)
    dr = VGroup(Line(fin, fin + 0.5 * UP, color=CREME, stroke_width=4), Polygon(fin + 0.5 * UP, fin + [0.32, 0.4, 0], fin + 0.3 * UP, fill_color=couleur, fill_opacity=1, stroke_width=0))
    return VGroup(d, dr)


def hotel_de_ville(e=1.0):
    """Un hôtel de ville générique (cas d'école) : façade claire, fronton, horloge ; ni drapeau ni armoiries."""
    corps = Rectangle(width=2.6 * e, height=1.3 * e, fill_color=CREME, fill_opacity=1, stroke_width=0)
    toit_ = Polygon([-1.45 * e, 0, 0], [1.45 * e, 0, 0], [0, 0.6 * e, 0], fill_color=ENCRE, fill_opacity=1, stroke_width=0).next_to(corps, UP, buff=0)
    hor = VGroup(Circle(0.17 * e, fill_color=CREME, fill_opacity=1, stroke_color=ENCRE, stroke_width=2 * e), Line(ORIGIN, [0, 0.1 * e, 0], color=ENCRE, stroke_width=2 * e), Line(ORIGIN, [0.08 * e, 0, 0], color=ENCRE, stroke_width=2 * e)).move_to(toit_.get_center() + 0.05 * e * DOWN)
    fen = VGroup(*[RoundedRectangle(corner_radius=0.04 * e, width=0.3 * e, height=0.42 * e, fill_color=VITRE, fill_opacity=1, stroke_color=ENCRE, stroke_width=1.5 * e) for _ in range(5)]).arrange(RIGHT, buff=0.17 * e).move_to(corps.get_center() + 0.27 * e * UP)
    porte_ = RoundedRectangle(corner_radius=0.12 * e, width=0.44 * e, height=0.52 * e, fill_color=ENCRE, fill_opacity=1, stroke_width=0).align_to(corps, DOWN)
    return VGroup(corps, toit_, hor, fen, porte_)


SOUS = ["Aptitude", "Nécessité", "Pesée des intérêts"]


def sousrail(actif=None, etats=(None, None, None)):
    """Sous le rail, les trois temps de la proportionnalité. g.aller(k) ; g.marque(k, "ok" | "non")."""
    xs = [-0.55, 1.75, 4.5]; ls = [2.0, 2.2, 2.9]; g = VGroup(); g.cartes = []; g.xs = xs
    for k, n in enumerate(SOUS):
        f = RoundedRectangle(corner_radius=0.12, width=ls[k], height=0.5, fill_color=CREME, fill_opacity=1, stroke_width=0).move_to([xs[k], 2.45, 0])
        t = T(n, 16, ROUGE).move_to(f.get_center() + 0.08 * LEFT)
        c = VGroup(f, t); g.cartes.append(c); g.add(c)
    tr = Line([1.75, 2.87, 0], [1.75, 2.7, 0], color=CREME, stroke_width=3); g.add(tr)
    g.cadre = RoundedRectangle(corner_radius=0.16, width=ls[actif or 0] + 0.16, height=0.66, color=AMBRE, stroke_width=5).move_to([xs[actif or 0], 2.45, 0])
    if actif is None: g.cadre.set_stroke(opacity=0)
    g.add(g.cadre)
    def marque(k, etat):
        m = coche(etat == "ok", 0.14).move_to(g.cartes[k][0].get_right() + 0.24 * LEFT); g.add(m); return m
    for k, e_ in enumerate(etats):
        if e_: marque(k, e_)
    g.marque = marque
    g.aller = lambda k: [g.cadre.animate.set_stroke(opacity=1).stretch_to_fit_width(ls[k] + 0.16).move_to([xs[k], 2.45, 0])]
    return g


class A36(Ini):
    """Socle des sections de l'article 36 : cartons de partie sur six étapes, rail des quatre conditions."""
    def chap(self, k, titre_):
        c = self.camera.frame.get_center()
        pan = Rectangle(width=20, height=11.5, fill_color=ROUGE_4, fill_opacity=1, stroke_width=0)
        t = VGroup(T(f"{k + 1} / 6", 30, CREME, False).set_opacity(0.7), T(titre_, 86 if len(titre_) < 15 else 70)).arrange(DOWN, buff=0.3)
        trait = Line(LEFT * 1.6, RIGHT * 1.6, color=CREME, stroke_width=6).next_to(t, DOWN, buff=0.4)
        g = VGroup(pan, t, trait).move_to(c)
        self.play(FadeIn(pan), FadeIn(t, shift=0.15 * UP), Create(trait), run_time=0.45)
        self.etape(k, rt=0.25); self.wait(0.45)
        self.play(FadeOut(g), run_time=0.45); self.remove(g); self._t0 = self._t

    def at(self, t, *anims, rt=0.6):
        d = (M(t) - M(self.T0)) - self.renderer.time
        if d < -0.15: print(f"RETARD {type(self).__name__} {d:.2f} s (ligne de narration à {t:.1f} s)")
        super().at(t, *anims, rt=rt)

    def poser_rail(self, actif=None, etats=(None, None, None, None), rt=0.35):
        self.rl = rail(actif, etats); self.play(FadeIn(self.rl, shift=0.15 * DOWN), run_time=rt); return self.rl

    def vid(self, t, *garder, rt=0.3):
        """Vide l'écran en gardant le rail et le sous-rail (s'ils existent) et ce qu'on nomme."""
        self.vider(t, garder=(*[x for x in (getattr(self, "rl", None), getattr(self, "sr", None)) if x is not None], *garder), rt=rt)


# =====================================================================================================================
# Le Conseil fédéral (droit constitutionnel, épisode 03) : briques ajoutées le 6 décembre 2026
# =====================================================================================================================
COUL_CF = [MENTHE, AMBRE, LILAS, CIEL, "#F6A5A5", CREME, "#B9E28C"]   # sept couleurs fixes, sans rapport avec les couleurs des partis


def siege(e=1.0, couleur=ROUGE_4):
    """Un siège du Conseil fédéral : fauteuil à haut dossier."""
    dos = RoundedRectangle(corner_radius=0.12, width=0.9, height=1.25, fill_color=couleur, fill_opacity=1, stroke_color=CREME, stroke_width=3).move_to([0, 0.35, 0])
    assise = RoundedRectangle(corner_radius=0.08, width=1.05, height=0.3, fill_color=couleur, fill_opacity=1, stroke_color=CREME, stroke_width=3).move_to([0, -0.35, 0])
    pieds = VGroup(*[Line([x, -0.5, 0], [x, -0.78, 0], color=CREME, stroke_width=4) for x in (-0.4, 0.4)])
    return VGroup(dos, pieds, assise).scale(e)


def sieges(n=7, e=0.8, buff=0.25):
    return VGroup(*[siege(e) for _ in range(n)]).arrange(RIGHT, buff=buff)


def membre(k=0, h=1.2, humeur="content"):
    """Un membre du Conseil fédéral : une couleur fixe par siège (aucune couleur de parti), un visage."""
    b = bonhomme(h, COUL_CF[k % 7], femme=(k % 2 == 1)); b.h = h; visage(b, h, humeur); return b


def conseil(h=1.2, humeur="content", buff=0.28, n=7):
    """Les sept membres du Conseil fédéral, côte à côte."""
    return VGroup(*[membre(k, h, humeur) for k in range(n)]).arrange(RIGHT, buff=buff * h, aligned_edge=DOWN)


def hemicycle(e=1.0):
    """L'Assemblée fédérale (Chambres réunies) : 246 sièges en éventail. g.cn : 200 points clairs (Conseil national) ;
    g.ce : 46 points ambre au dernier rang (Conseil des États)."""
    cn, ce = VGroup(), VGroup()
    for i, n in enumerate((22, 27, 32, 36, 40, 43, 46)):
        r = 1.0 + 0.25 * i
        for k in range(n):
            an = PI * (0.04 + 0.92 * k / (n - 1))
            d = Circle(0.068, fill_color=AMBRE if i == 6 else CREME, fill_opacity=1, stroke_width=0).move_to([r * np.cos(an), r * np.sin(an), 0])
            (ce if i == 6 else cn).add(d)
    trib = RoundedRectangle(corner_radius=0.05, width=0.9, height=0.3, fill_color=ENCRE, fill_opacity=1, stroke_color=CREME, stroke_width=2).move_to([0, 0.2, 0])
    g = VGroup(cn, ce, trib).scale(e); g.cn, g.ce, g.trib = cn, ce, trib; return g


def points(n, cols=20, couleur=CREME, r=0.06, pas=0.2):
    """n sièges rangés en lignes : une chambre du Parlement, comptée."""
    return VGroup(*[Circle(r, fill_color=couleur, fill_opacity=1, stroke_width=0).move_to([(k % cols) * pas, -(k // cols) * pas, 0]) for k in range(n)])


def etapes(noms, actif=None, y=3.2, taille=17):
    """Le parcours en haut de l'écran : une case par étape, cadre ambre sur l'étape en cours. g.aller(k) ; g.marque(k)."""
    n = len(noms); pas = 14.0 / n; l = pas - 0.22; xs = [-7.0 + pas * (k + 0.5) for k in range(n)]; g = VGroup(); g.cartes = []; g.xs = xs
    for k, nm in enumerate(noms):
        f = RoundedRectangle(corner_radius=0.14, width=l, height=0.62, fill_color=ROUGE_3, fill_opacity=0.95, stroke_color=CREME, stroke_width=2).move_to([xs[k], y, 0])
        t = T(nm, taille, CREME)
        if t.width > l - 0.3: t.scale_to_fit_width(l - 0.3)
        t.move_to(f)
        c = VGroup(f, t); g.cartes.append(c); g.add(c)
    g.cadre = RoundedRectangle(corner_radius=0.18, width=l + 0.16, height=0.8, color=AMBRE, stroke_width=5).move_to([xs[actif or 0], y, 0])
    if actif is None: g.cadre.set_stroke(opacity=0)
    g.add(g.cadre)
    def marque(k):
        m = coche(True, 0.15).move_to(g.cartes[k][0].get_corner(UR) + [-0.1, -0.02, 0]); g.add(m); return m
    g.marque = marque
    g.aller = lambda k: [g.cadre.animate.set_stroke(opacity=1).move_to([xs[k], y, 0])]
    return g


def barre_voix(nom, n, total=240, l=7.0, couleur=CREME, taille=26):
    """Une ligne de résultat : le nom, une barre proportionnelle aux voix, le nombre. g.barre, g.nb ; la barre commence à l'abscisse 0."""
    fond = Rectangle(width=l, height=0.52, fill_color=ROUGE_4, fill_opacity=0.7, stroke_width=0).move_to([l / 2, 0, 0])
    b = Rectangle(width=max(0.05, l * n / total), height=0.52, fill_color=couleur, fill_opacity=1, stroke_width=0); b.move_to([b.width / 2, 0, 0])
    t = T(nom, taille, CREME).move_to([-0.55, 0, 0]); nb = T(str(n), taille, CREME).move_to([l + 0.65, 0, 0])
    g = VGroup(fond, b, t, nb); g.fond, g.barre, g.nom, g.nb = fond, b, t, nb; return g


def seuil(l=7.0, part=121 / 240, h=2.4, texte="121"):
    """Le trait de la majorité absolue sur un tableau de barres (même origine que barre_voix)."""
    x = l * part
    return VGroup(DashedLine([x, -h / 2, 0], [x, h / 2, 0], color=AMBRE, stroke_width=6), T(texte, 22, AMBRE).move_to([x, h / 2 + 0.28, 0]))


class CF(A36):
    """Socle des sections du Conseil fédéral : cartons de partie sur six étapes, parcours de l'élection en haut de l'écran."""
    PARCOURS = ["Candidats", "Vote secret", "Majorité absolue", "Élection", "Serment", "En fonction"]

    def poser_parcours(self, actif=None, faits=(), rt=0.35):
        self.rl = etapes(self.PARCOURS, actif)
        for k in faits: self.rl.marque(k)
        self.play(FadeIn(self.rl, shift=0.15 * DOWN), run_time=rt); return self.rl
