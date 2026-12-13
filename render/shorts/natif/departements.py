"""Reel « Comment sont répartis les départements ? », dessiné pour le format vertical (13 décembre 2026, version 3).
Voix : celle de la vidéo validée « Comment fonctionne le Conseil fédéral ? » (épisode 05), passages 1, 19, 20, 22, 24 (phrase 1) et 25,
montée par render/shorts/natif/monter_departements.py. Rien n'est réenregistré.
Version 2, à la demande de l'autrice : le reel s'ouvre sur l'actualité (passage 1) au lieu de la liste des départements ; la couverture pose
la question ; un petit drapeau suisse et « Conseil fédéral » restent en haut de l'image du début à la fin.
Version 3, à la demande de l'autrice : la question est « comment », pas « qui » (couverture ; le passage 18 n'est plus dit) ; le reel finit
sur une question écrite à l'écran, pendant 4 secondes sans voix, puis le logo. La question est celle de l'autrice (« que pensez-vous de la
répartition actuelle du gouvernement ? »), précisée en « des départements » pour qu'on ne la lise pas comme une question sur les partis.
Choix d'image : les bonshommes de la série, sans ressemblance, aucun parti (un parti est montré par des militants et une banderole sans logo) ;
seul Marco Chiesa porte une étiquette de nom, parce que la voix le nomme ; la date, « Le lendemain » et « Dès 2027 » sont ceux que la vidéo
affiche ; les pictogrammes des départements sont ceux de la vidéo ; l'article affiché est celui que la vidéo affiche (art. 35 al. 3 LOGA,
vérifié sur Fedlex, état le 1er mai 2025), résumé sans guillemets. Les nombres à l'écran : 2026, 2027 et 35 (voix), 1 à 7 (rangs).
Scène de 1080 × 1150 points, aucun texte sous 38 points, la première image est la couverture.
Rendu : manim render -r 1080,1150 --fps 30 departements.py Departements"""
import json, os, sys, unicodedata
sys.path.insert(0, "/home/claude/cf5")
os.environ.setdefault("D296_TIMINGS", "/home/claude/letudedudroit/voice/droit-constitutionnel/05-fonctionnement-conseil-federal/timings.json")
from briques import *
from commun5 import _ic

config.frame_height = 11.5; config.frame_width = 10.8
K = 1.15                # chaque position verticale est étirée pour la scène haute (1080 × 1150)
R = json.load(open(os.environ.get("DEP_REPERES", "/tmp/dep/out/reperes.json")))
AVANT = 0.75           # la couverture, avant le premier mot
APRES = 2.3            # sortie : logo et marque sonore
D = R["D"]; DV = R["Dv"]       # D : début du logo ; DV : fin de la voix
def S(i): return R[i]["t"]
def F(i): return R[i]["fin"]
def _n(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum())
def W(i, debut, rang=1):
    """Instant du mot de la phrase i qui commence par « debut » (le rang-ième) ; à défaut, le début de la phrase."""
    k = 0
    for m, t in R[i]["mots"]:
        if _n(m).startswith(_n(debut)):
            k += 1
            if k == rang: return t
    print(f"MOT INTROUVABLE {i} {debut}"); return S(i)

NOMS = [("Affaires étrangères",), ("Intérieur",), ("Justice et police",), ("Défense, population, sports",), ("Finances",),
        ("Économie, formation,", "recherche"), ("Environnement, transports,", "énergie, communication")]
XS = [-4.5 + 1.5 * k for k in range(7)]          # sept colonnes sur la largeur


def cartouche(lignes, taille=36):
    t = VGroup(*[T(x, taille, ENCRE) for x in lignes]).arrange(DOWN, buff=0.14)
    f = RoundedRectangle(corner_radius=0.2, width=t.width + 0.7, height=t.height + 0.55, fill_color=CREME, fill_opacity=1, stroke_width=0)
    return VGroup(f, t)


def carte_dep(k, l=9.9, taille=40):
    """La carte d'un département sur toute la largeur : le dessin à gauche, le nom à droite."""
    h = 1.12 if len(NOMS[k]) == 1 else 1.62
    f = RoundedRectangle(corner_radius=0.2, width=l, height=h, fill_color=CREME, fill_opacity=1, stroke_width=0)
    ic = _ic(k, 0.7); ic.move_to(f.get_left() + [0.9, 0, 0])
    tx = VGroup(*[T(s, taille, ENCRE) for s in NOMS[k]]).arrange(DOWN, buff=0.14, aligned_edge=LEFT); tx.move_to(f.get_left() + [1.8 + tx.width / 2, 0, 0])
    if tx.get_right()[0] > f.get_right()[0] - 0.2: print(f"TEXTE DEBORDE carte {k}")
    g = VGroup(f, ic, tx); g.ic = ic; return g


def tuile_dep(k, c=1.2):
    """Un département en petit : son dessin dans une tuile claire."""
    f = RoundedRectangle(corner_radius=0.18, width=c, height=c, fill_color=CREME, fill_opacity=1, stroke_width=0)
    ic = _ic(k, c * 0.52).move_to(f); return VGroup(f, ic)


def rang7(h=1.75, y=0.0, humeur="content"):
    return VGroup(*[membre(k, h, humeur).move_to([XS[k], y, 0]) for k in range(7)])


def drapeau_ch(c=0.62):
    return VGroup(Square(c, fill_color="#DA291C", fill_opacity=1, stroke_color=CREME, stroke_width=5),
                  Rectangle(width=c * 0.625, height=c * 0.1875, fill_color=WHITE, fill_opacity=1, stroke_width=0),
                  Rectangle(width=c * 0.1875, height=c * 0.625, fill_color=WHITE, fill_opacity=1, stroke_width=0))


def numero(n, r=0.36):
    return VGroup(Circle(r, fill_color=AMBRE, fill_opacity=1, stroke_width=0), T(str(n), 42, ENCRE))


def carte_article(entete, lignes, l=9.6, taille=40):
    """Une carte d'article pour l'écran vertical : la référence dans un bandeau sombre, le contenu dessous. g.f : le fond ; g.tx : le contenu."""
    tx = VGroup(*[T(x, taille, ENCRE) for x in lignes]).arrange(DOWN, buff=0.24)
    h = 0.85 + tx.height + 0.7
    f = RoundedRectangle(corner_radius=0.2, width=l, height=h, fill_color=CREME, fill_opacity=1, stroke_width=0)
    b = Rectangle(width=l, height=0.85, fill_color=ENCRE, fill_opacity=1, stroke_width=0).align_to(f, UP)
    e = T(entete, 38, CREME).move_to(b); tx.move_to(f.get_center() + [0, -0.42, 0])
    g = VGroup(f, b, e, tx); g.f, g.tx = f, tx; return g


def vignette(k, lignes, l=4.8, h=2.9):
    """Un poste précis (« chef des finances ») : le dessin du département et le nom du poste."""
    f = RoundedRectangle(corner_radius=0.25, width=l, height=h, fill_color=ROUGE_4, fill_opacity=0.85, stroke_color=CREME, stroke_width=5)
    t = tuile_dep(k, 1.15).move_to(f.get_top() + [0, -0.85, 0])
    tx = VGroup(*[T(x, 38, WHITE) for x in lignes]).arrange(DOWN, buff=0.12).move_to(f.get_bottom() + [0, 0.78, 0])
    g = VGroup(f, t, tx); g.f = f; return g


class Departements(Scene):
    def at(self, t, *anims, rt=0.3):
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
        self.deco = [Circle(3.6, fill_color=ROUGE_2, fill_opacity=0.30, stroke_width=0).move_to([-3.9, K * 2.9, 0]),
                     Circle(2.9, fill_color=ROUGE_2, fill_opacity=0.30, stroke_width=0).move_to([4.1, K * -3.4, 0])]
        self.add(*self.deco)

        # Repère fixe (demande de l'autrice : « un petit drapeau suisse et situer d'emblée qu'on parle du Conseil fédéral ») : il reste à l'écran du début à la fin
        rep = VGroup(drapeau_ch(0.62), T("Conseil fédéral", 42, WHITE)).arrange(RIGHT, buff=0.25).move_to([0, 5.2, 0])
        self.deco.append(rep); self.add(rep)

        # ---------- Couverture : la question, le nouvel élu et son nom, la date, un département encore inconnu. Tout est là dès la première image.
        q0 = question(["Comment sont répartis", "les départements ?"], 54).move_to([0, K * 3.0, 0])
        mc = membre(6, 3.3, "content").move_to([-2.5, K * -1.35, 0]); lmc = bandeau("Marco Chiesa", 42).next_to(mc, DOWN, buff=0.25)
        da = puce("9 décembre 2026", 40).next_to(mc, UP, buff=0.3)
        cadre = RoundedRectangle(corner_radius=0.3, width=3.0, height=3.0, fill_color=CREME, fill_opacity=1, stroke_width=0).move_to([2.45, K * -0.95, 0])
        inc = T("?", 190, ROUGE).move_to(cadre); ld = bandeau("Son département", 40).next_to(cadre, DOWN, buff=0.3)
        self.add(q0, mc, lmc, da, cadre, inc, ld)
        self.wait(0.1)
        self.play(q0.animate(rate_func=there_and_back).scale(1.05), inc.animate(rate_func=there_and_back).scale(1.15), run_time=0.3)

        # ---------- 01 — Marco Chiesa vient d'être élu au Conseil fédéral. Dès le lendemain, on sait déjà quel département il dirigera en 2027 :
        #                  l'économie, la formation et la recherche.
        self.at(W("1a", "elu") - 0.2, mc.animate(rate_func=there_and_back).shift(0.25 * UP), da.animate(rate_func=there_and_back).scale(1.1), rt=0.35)
        self.at(W("1a", "conseil") - 0.1, rep.animate(rate_func=there_and_back).scale(1.12), rt=0.35)
        le = puce("Le lendemain", 40).move_to(da)
        self.at(S("1b") + 0.05, FadeOut(da, shift=0.15 * UP), FadeIn(le, shift=0.15 * UP), rt=0.3)
        self.at(W("1b", "quel") - 0.3, inc.animate(rate_func=there_and_back).scale(1.25), cadre.animate(rate_func=there_and_back).scale(1.05), rt=0.4)
        an = VGroup(RoundedRectangle(corner_radius=0.16, width=3.0, height=0.95, fill_color=AMBRE, fill_opacity=1, stroke_width=0), T("Dès 2027", 44, ENCRE)).next_to(cadre, UP, buff=0.3)
        self.at(W("1b", "deux") - 0.4, FadeIn(an, shift=0.15 * UP), rt=0.3)
        d5 = _ic(5, 1.75).move_to(cadre)
        nd = VGroup(T("Économie,", 42, WHITE), T("formation,", 42, WHITE), T("recherche", 42, WHITE)).arrange(DOWN, buff=0.14).next_to(cadre, DOWN, buff=0.3)
        self.at(W("1b", "economie") - 0.45, FadeOut(inc), FadeOut(ld), FadeIn(d5, scale=0.7), rt=0.35)
        self.play(FadeIn(nd, shift=0.1 * UP), run_time=0.25)
        self.at(W("1b", "recherche") - 0.3, d5.animate(rate_func=there_and_back).scale(1.1), mc.animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.4)

        # ---------- 19 — Ce n'est pas le Parlement qui décide. Le Parlement élit les membres du gouvernement. Il n'élit pas un chef des finances, ni une cheffe de la justice.
        self.vider(S("19a") - 0.3, rt=0.25)
        hm = hemicycle(1.0); hm.set(width=4.4); lh = bandeau("Le Parlement", 42).next_to(hm, DOWN, buff=0.25)
        gp = VGroup(hm, lh).move_to([0, K * 2.85, 0]); gp.save_state(); gp.scale(1.45).move_to([0, K * 0.6, 0])
        self.at(S("19a") - 0.02, FadeIn(gp, scale=0.9), rt=0.3)
        non = coche(False, 0.55).move_to(gp.get_corner(UR) + [0.1, 0.0, 0])
        self.at(W("19a", "pas") + 0.1, FadeIn(non, scale=0.4), rt=0.25)
        self.at(S("19b") - 0.45, FadeOut(non), Restore(gp), rt=0.35)
        m19 = rang7(1.6, K * -0.2); fl19 = fleche([0, K * 1.3, 0], [0, K * 0.68, 0])
        self.at(W("19b", "elit") - 0.3, GrowArrow(fl19), rt=0.2)
        self.play(LaggedStart(*[entre(m, DOWN) for m in m19], lag_ratio=0.05), run_time=0.3)
        el = puce("Il élit les 7 membres", 40).move_to([-0.35, K * -1.4, 0]); elc = coche(True, 0.36).next_to(el, RIGHT, buff=0.2)
        self.at(W("19b", "membres") - 0.05, FadeIn(el, shift=0.12 * UP), FadeIn(elc, scale=0.4), rt=0.3)
        v1 = vignette(4, ["Chef", "des finances"], 4.6, 2.9).move_to([-2.5, K * -3.45, 0]); v2 = vignette(2, ["Cheffe", "de la justice"], 4.6, 2.9).move_to([2.5, K * -3.45, 0])
        c1 = coche(False, 0.44).move_to(v1.f.get_corner(UR) + [-0.1, -0.1, 0]); c2 = coche(False, 0.44).move_to(v2.f.get_corner(UR) + [-0.1, -0.1, 0])
        self.at(W("19c", "chef") - 0.4, FadeIn(v1, shift=0.15 * UP), rt=0.3); self.play(FadeIn(c1, scale=0.4), run_time=0.2)
        self.at(W("19c", "ni") - 0.3, FadeIn(v2, shift=0.15 * UP), rt=0.3); self.play(FadeIn(c2, scale=0.4), run_time=0.2)

        # ---------- 20 — Ce ne sont pas non plus les partis politiques. L'article 35 de la loi sur l'organisation du gouvernement est clair :
        #                  le Conseil fédéral répartit lui-même les départements entre ses membres.
        self.vider(S("20a") - 0.3, rt=0.25)
        mil = groupe(3, 2.9, "content", k0=8); bd = banderole(5.6).next_to(mil, UP, buff=0.05)
        lp = bandeau("Les partis politiques", 46).next_to(mil, DOWN, buff=0.35)
        gpar = VGroup(bd, mil, lp).move_to([0, K * 0.3, 0])
        self.at(S("20a") - 0.02, FadeIn(gpar, scale=0.9), rt=0.3)
        nonp = coche(False, 0.7).move_to(bd.get_corner(UR) + [0.1, 0.15, 0])
        self.at(W("20a", "non") - 0.2, FadeIn(nonp, scale=0.4), rt=0.25)
        self.vider(S("20b") - 0.35, rt=0.25)
        art = carte_article("Art. 35 al. 3 LOGA", ["Loi sur l'organisation", "du gouvernement", "et de l'administration"]).move_to([0, K * 2.4, 0])
        regle = VGroup(T("Le Conseil fédéral répartit", 40, ENCRE), T("lui-même les départements", 40, ENCRE), T("entre ses membres", 40, ENCRE)).arrange(DOWN, buff=0.24).move_to(art.tx)
        art.save_state(); art.scale(1.08).move_to([0, K * 0.5, 0])        # seule à l'écran pendant quatre secondes : au centre, puis elle monte
        self.at(W("20b", "article") - 0.05, FadeIn(art, shift=0.2 * DOWN), rt=0.3)
        self.at(W("20b", "trente") + 0.1, art[2].animate(rate_func=there_and_back).scale(1.08), rt=0.35)
        m20 = rang7(1.75, K * -0.9); t20 = VGroup(*[tuile_dep(k, 1.3).move_to([XS[k], K * -3.05, 0]) for k in range(7)])
        places = [t.get_center().copy() for t in t20]
        for k, t in enumerate(t20): t.move_to([XS[k], K * -4.3, 0])
        self.at(W("20b", "conseil") - 0.75, Restore(art), rt=0.35)
        self.play(FadeOut(art.tx), FadeIn(regle[0], shift=0.1 * UP), LaggedStart(*[entre(m) for m in m20], lag_ratio=0.05), run_time=0.4)
        self.at(W("20b", "lui") - 0.3, FadeIn(regle[1], shift=0.1 * UP), LaggedStart(*[FadeIn(t, scale=0.6) for t in t20], lag_ratio=0.05), rt=0.3)
        soul = Rectangle(width=regle[1].width + 0.3, height=regle[1].height + 0.26, fill_color=AMBRE, fill_opacity=0.55, stroke_width=0).move_to(regle[1])
        self.play(FadeIn(soul), run_time=0.2); self.bring_to_front(regle[1])
        self.at(W("20b", "departements") - 0.3, LaggedStart(*[t.animate.move_to(p) for t, p in zip(t20, places)], lag_ratio=0.07), rt=0.6)
        self.at(W("20b", "entre") - 0.2, FadeIn(regle[2], shift=0.1 * UP), LaggedStart(*[m.animate(rate_func=there_and_back).shift(0.15 * UP) for m in m20], lag_ratio=0.05), rt=0.45)

        # ---------- 22 — Comment ? Les membres s'expriment par ordre d'ancienneté. Celui qui siège depuis le plus longtemps dit en premier
        #                  ce qu'il souhaite : garder son département, ou en changer. Le nouvel élu s'exprime en dernier.
        self.vider(S("22a") - 0.3, rt=0.25)
        qc = question(["Comment ?"], 72).move_to([0, K * 3.4, 0]); qc.save_state(); qc.scale(1.25).move_to([0, K * 0.6, 0])
        self.at(S("22a") - 0.02, FadeIn(qc, scale=0.85), rt=0.3)
        self.at(S("22b") - 0.45, Restore(qc), rt=0.3)
        YM = -0.3
        m22 = rang7(2.0, YM); nums = VGroup(*[numero(k + 1).move_to([XS[k], YM + 1.6, 0]) for k in range(7)])
        oa = bandeau("Par ordre d'ancienneté", 44).move_to([0, K * 2.35, 0])
        self.at(S("22b") - 0.1, LaggedStart(*[entre(m) for m in m22], lag_ratio=0.05), rt=0.4)
        self.at(W("22b", "ordre") - 0.3, FadeIn(oa, shift=0.12 * DOWN), LaggedStart(*[FadeIn(n, scale=0.5) for n in nums], lag_ratio=0.1), rt=0.6)
        fo = fleche([-4.9, YM - 1.3, 0], [4.9, YM - 1.3, 0])
        self.play(GrowArrow(fo), run_time=0.3)
        anc = puce("Le plus ancien", 40); anc.move_to([-5.0 + anc.width / 2, YM - 2.05, 0])
        self.at(S("22c") - 0.05, FadeIn(anc, shift=0.12 * UP), m22[0].animate(rate_func=there_and_back).shift(0.2 * UP), nums[0].animate(rate_func=there_and_back).scale(1.3), rt=0.35)
        ep = bandeau("En premier", 40).next_to(anc, RIGHT, buff=0.25)
        self.at(W("22c", "dit") - 0.2, FadeIn(ep, shift=0.12 * LEFT), rt=0.25)
        def choix(mot, x, deux):
            f = RoundedRectangle(corner_radius=0.25, width=4.8, height=2.55, fill_color=ROUGE_4, fill_opacity=0.85, stroke_color=CREME, stroke_width=5).move_to([x, K * -3.6, 0])
            if deux:
                a, b = tuile_dep(0, 1.0), tuile_dep(4, 1.0); fa = fleche([-0.38, 0.14, 0], [0.38, 0.14, 0]); fb = fleche([0.38, -0.14, 0], [-0.38, -0.14, 0])
                d = VGroup(a, VGroup(fa, fb), b).arrange(RIGHT, buff=0.2)
            else: d = tuile_dep(0, 1.0)
            d.move_to(f.get_center() + [0, 0.45, 0]); t = T(mot, 42, WHITE).move_to(f.get_bottom() + [0, 0.5, 0]); return VGroup(f, d, t)
        ga, ch = choix("Garder", -2.6, False), choix("Changer", 2.6, True)
        self.at(W("22c", "garder") - 0.3, FadeIn(ga, shift=0.15 * UP), rt=0.3)
        self.at(W("22c", "changer") - 0.4, FadeIn(ch, shift=0.15 * UP), rt=0.3)
        nv = puce("Le nouvel élu", 40); nv.move_to([5.0 - nv.width / 2, YM - 2.05, 0])
        self.at(W("22d", "nouvel") - 0.3, FadeOut(ep), FadeIn(nv, shift=0.12 * UP), m22[6].animate(rate_func=there_and_back).shift(0.2 * UP), rt=0.35)
        self.at(W("22d", "dernier") - 0.3, nums[6].animate(rate_func=there_and_back).scale(1.35), rt=0.4)

        # ---------- 24 — Attention : l'ancienneté donne un ordre de parole, pas un droit.
        att = cartouche(["Attention"], 60).move_to([0, K * 3.4, 0])
        self.at(S("24a") - 0.3, FadeOut(VGroup(ga, ch)), FadeOut(qc), rt=0.25)
        self.play(FadeIn(att, scale=1.2), run_time=0.25)
        self.at(W("24a", "ancien") - 0.3, oa.animate(rate_func=there_and_back).scale(1.1), LaggedStart(*[n.animate(rate_func=there_and_back).scale(1.25) for n in nums], lag_ratio=0.08), rt=0.6)
        op = cartouche(["Un ordre de parole"], 52).move_to([-0.4, K * -3.2, 0]); opc = coche(True, 0.46).next_to(op, RIGHT, buff=0.22)
        pd = cartouche(["Pas un droit"], 52).move_to([-0.4, K * -4.3, 0]); pdc = coche(False, 0.46).next_to(pd, RIGHT, buff=0.22)
        self.at(W("24a", "ordre") - 0.35, FadeIn(op, shift=0.15 * UP), FadeIn(opc, scale=0.4), fo.animate(rate_func=there_and_back).set_color(WHITE), rt=0.35)
        self.at(W("24a", "pas") - 0.25, FadeIn(pd, shift=0.15 * UP), FadeIn(pdc, scale=0.4), rt=0.3)

        # ---------- 25 — Autre règle, plus surprenante. Chaque membre est tenu d'accepter le département qui lui est attribué. Il ne peut pas le refuser.
        self.vider(S("25a") - 0.3, rt=0.25)
        ar = cartouche(["Autre règle"], 60).move_to([0, K * 3.45, 0]); ar.save_state(); ar.scale(1.2).move_to([0, K * 0.9, 0])
        ps = T("Plus surprenante", 52, AMBRE).move_to([0, K * -0.45, 0])
        self.at(S("25a") - 0.02, FadeIn(ar, scale=1.2), rt=0.25)
        self.at(W("25a", "plus") - 0.2, FadeIn(ps, shift=0.12 * UP), rt=0.25)
        col = VGroup(*[membre(k, 1.45, "content") for k in (0, 1, 3, 4, 5, 6)]).arrange(RIGHT, buff=0.45).move_to([0, K * 2.05, 0])
        lc = bandeau("Le collège", 40).next_to(col, DOWN, buff=0.22)
        moi = membre(2, 2.9, "content").move_to([-2.2, K * -1.75, 0])
        td = tuile_dep(3, 2.2).move_to(col.get_center()); arrivee = np.array([2.5, K * -1.75, 0])
        self.at(S("25b") - 0.4, FadeOut(ps), Restore(ar), rt=0.3)
        self.play(LaggedStart(*[entre(m, DOWN) for m in col], lag_ratio=0.05), FadeIn(lc), entre(moi), run_time=0.4)
        self.at(W("25b", "tenu") - 0.5, FadeIn(td, scale=0.5), rt=0.2)
        self.play(td.animate.move_to(arrivee), run_time=0.45)
        ta = cartouche(["Tenu d'accepter"], 52).move_to([0, K * -3.65, 0])
        visage(moi, 2.9, "surpris")
        self.play(FadeIn(ta, scale=1.3), run_time=0.25)
        a35 = bandeau("Art. 35 al. 3 LOGA", 38).move_to([0, K * -4.5, 0])
        self.at(W("25b", "attribue") - 0.3, FadeIn(a35, shift=0.1 * UP), td.animate(rate_func=there_and_back).scale(1.1), rt=0.35)
        bu = bulle_mot("Je refuse", CREME, 42, cote=-1); bu.move_to(moi.get_top() + [2.5, 0.5, 0])       # entre l'étiquette du collège et le pictogramme, sans les toucher
        self.at(S("25c") - 0.1, FadeIn(bu, scale=0.6), rt=0.25)
        visage(moi, 2.9, "perplexe")
        nb = coche(False, 0.5).next_to(bu, RIGHT, buff=0.15)      # la croix à côté de la bulle, pas sur son coin : elle ne mord ni sur la bulle ni sur l'étiquette au-dessus
        self.at(W("25c", "pas") - 0.2, FadeIn(nb, scale=0.4), rt=0.3)
        self.at(W("25c", "refuser") - 0.1, ta.animate(rate_func=there_and_back).scale(1.08), rt=0.4)

        # ---------- Question finale, écrite seulement (demande de l'autrice : « une question à la fin pour ne pas finir de manière si abrupte »).
        # La voix de l'autrice ne la dit pas : aucune voix n'est ajoutée. Question d'opinion voulue par l'autrice ; la chaîne, elle, ne donne pas d'avis.
        self.vider(DV + 0.1, rt=0.25)
        ev = T("Et vous ?", 88, AMBRE).move_to([0, K * 3.05, 0])
        qf = question(["Que pensez-vous", "de la répartition actuelle", "des départements ?"], 48).move_to([0, K * 0.95, 0])
        tf = VGroup(*[tuile_dep(k, 1.3).move_to([XS[k], K * -1.6, 0]) for k in range(7)])
        lc = puce("Dites-le en commentaire", 42).move_to([0, K * -3.4, 0])
        self.play(FadeIn(ev, scale=1.2), FadeIn(qf, scale=0.92), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(t, shift=0.2 * UP) for t in tf], lag_ratio=0.07), run_time=0.5)
        self.at(DV + 1.45, FadeIn(lc, shift=0.15 * UP), rt=0.3)
        self.at(DV + 3.0, LaggedStart(*[t.animate(rate_func=there_and_back).scale(1.12) for t in tf], lag_ratio=0.07), rt=0.6)

        # ---------- Sortie — le logo et la marque sonore, comme à la fin des vidéos
        self.vider(D + 0.15, rt=0.25)
        sy = symbole(1.25).move_to([0, K * 1.5, 0]); nom = T("L’étude du droit", 82, WHITE).move_to([0, K * -1.2, 0])
        sl = VGroup(T("Le droit suisse démocratisé,", 38, CREME, False), T("notion par notion", 38, CREME, False)).arrange(DOWN, buff=0.16).move_to([0, K * -2.95, 0])
        for k in (2, 1, 0): self.play(FadeIn(sy.etages[k], shift=0.25 * UP), run_time=0.11)
        self.play(Create(sy.toit), FadeIn(nom, shift=0.15 * UP), run_time=0.35)
        self.play(FadeIn(sl), run_time=0.3)
        self.at(D + APRES)
