"""Reel d'actualité « Les langues au Conseil fédéral » (après l'élection du 9 décembre 2026), dessiné pour le format vertical.
Voix : enregistrement 47 de l'autrice (texte : scripts/shorts/04-repartition-linguistique ; montage : render/shorts/natif/monter_langues.py).
Choix d'image annoncés à l'autrice le 10 décembre 2026 : sept bonshommes de la série, sans ressemblance ; la langue de chaque groupe est montrée
par une bulle (« Grüezi », « Buongiorno », « Bonjour ») et une étiquette, jamais par un drapeau cantonal ; seul Marco Chiesa porte une étiquette
de nom, parce que la voix le nomme ; aucun parti. Les trois teintes des groupes sont des teintes de la série, sans rapport avec des partis.
Les nombres à l'écran sont ceux que dit la voix (2, 1848, 4, 2, 1, 23 %, 8 %, 175 al. 4, 1999). La chaîne ne dit pas si la répartition est
équitable : la question finale est celle de l'autrice, posée aux spectateurs.
Scène de 1080 × 1150 points (plus haute que les premières, à la demande de l'autrice : « tout est trop serré »), aucun texte sous 38 points,
la première image est la couverture.
Rendu : manim render -r 1080,1150 --fps 30 langues.py Langues"""
import json, os, sys, unicodedata
sys.path.insert(0, "/home/claude/cf")
os.environ.setdefault("D296_TIMINGS", "/home/claude/letudedudroit/voice/droit-constitutionnel/03-conseil-federal/timings.json")
from briques import *
from qui_elit import cartouche

config.frame_height = 11.5; config.frame_width = 10.8
K = 1.15                # la scène est plus haute que les premières (1080 × 1150) : chaque position verticale est étirée d'autant, pour aérer
R = json.load(open(os.environ.get("LANGUES_REPERES", "/tmp/langues/out/reperes.json")))
AVANT = 0.75           # la couverture, avant le premier mot
APRES = 2.3            # sortie : logo et marque sonore
D = R["D"]
def S(i): return R[i]["t"]
def F(i): return R[i]["fin"]
def _n(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum())
def W(i, debut, rang=1):
    """Instant du mot du morceau i qui commence par « debut » (le rang-ième) ; à défaut, le début du morceau."""
    k = 0
    for m, t in R[i]["mots"]:
        if _n(m).startswith(_n(debut)) or _n(m.split("'")[-1]).startswith(_n(debut)):
            k += 1
            if k == rang: return t
    print(f"MOT INTROUVABLE {i} {debut}"); return S(i)

AL, TI, RO = LILAS, CIEL, AMBRE          # trois teintes de la série pour les trois groupes de langue
def alemaniques(h): return VGroup(cit(8, h, "content"), cit(8, h, "content"), cit(3, h, "content"), cit(8, h, "content")).arrange(RIGHT, buff=0.22 * h)
def tessinois(h): return VGroup(cit(4, h, "content"), cit(4, h, "content")).arrange(RIGHT, buff=0.22 * h)
def romande(h): return VGroup(cit(7, h, "content"))
def nomme(b, nom, taille=38, buff=0.2): return bandeau(nom, taille).next_to(b, DOWN, buff=buff)
def drapeau_ch(c=1.3):
    return VGroup(Square(c, fill_color="#DA291C", fill_opacity=1, stroke_color=CREME, stroke_width=9),
                  Rectangle(width=c * 0.625, height=c * 0.1875, fill_color=WHITE, fill_opacity=1, stroke_width=0),
                  Rectangle(width=c * 0.1875, height=c * 0.625, fill_color=WHITE, fill_opacity=1, stroke_width=0))
def vignette(titre, ok):
    """Une vignette de comparaison : le titre, deux élus du même canton sous un même toit, le verdict."""
    f = RoundedRectangle(corner_radius=0.25, width=4.8, height=4.5, fill_color=ROUGE_4, fill_opacity=0.85, stroke_color=CREME, stroke_width=5)
    t = T(titre, 40, AMBRE).move_to(f.get_top() + [0, -0.5, 0])
    b = VGroup(cit(4, 1.7, "content" if ok else "triste"), cit(4, 1.7, "content" if ok else "triste")).arrange(RIGHT, buff=0.5).move_to(f.get_center() + [0, 0.05, 0])
    c = T("Même canton", 38, CREME).move_to(f.get_bottom() + [0, 0.95, 0])
    g = VGroup(f, t, b, c); g.b, g.f = b, f; return g


def carte_article(entete, lignes, l=9.6, taille=40):
    """Une carte d'article pour l'écran vertical : la référence dans un bandeau sombre, le contenu dessous. g.f : le fond."""
    tx = VGroup(*[T(x, taille, ENCRE) for x in lignes]).arrange(DOWN, buff=0.24)
    h = 0.85 + tx.height + 0.7
    f = RoundedRectangle(corner_radius=0.2, width=l, height=h, fill_color=CREME, fill_opacity=1, stroke_width=0)
    b = Rectangle(width=l, height=0.85, fill_color=ENCRE, fill_opacity=1, stroke_width=0).align_to(f, UP)
    e = T(entete, 38, CREME).move_to(b); tx.move_to(f.get_center() + [0, -0.42, 0])
    g = VGroup(f, b, e, tx); g.f = f; return g


class Langues(Scene):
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

        # ---------- Couverture : « 2 Tessinois au Conseil fédéral », les deux bonshommes, la question. Tout est là dès la première image.
        dr = drapeau_ch().move_to([4.25, K * 3.95, 0])
        n2 = T("2", 250, AMBRE).move_to([-3.6, K * 2.6, 0]); tt = T("Tessinois", 92, WHITE); tt.move_to([-2.3 + tt.width / 2, K * 2.75, 0])
        st = T("au Conseil fédéral", 46, CREME); st.move_to([-2.3 + st.width / 2, K * 1.55, 0])
        duo = tessinois(2.1).move_to([0, K * -0.75, 0]); bu1 = bulle_mot("Buongiorno", CREME, 38).next_to(duo, RIGHT, buff=0.25).shift(0.75 * UP)
        q0 = question(["Est-ce conforme", "à la Constitution ?"], 52).move_to([0, K * -3.45, 0])
        self.add(dr, n2, tt, st, duo, bu1, q0)
        self.wait(0.1)
        self.play(n2.animate(rate_func=there_and_back).scale(1.1), duo.animate(rate_func=there_and_back).shift(0.15 * UP), run_time=0.3)

        # ---------- 01 — Deux Tessinois au Conseil fédéral en même temps : du jamais-vu depuis 1848. Est-ce conforme à la Constitution ?
        self.at(S("01a") + 0.1, duo[0].animate(rate_func=there_and_back).shift(0.2 * UP), rt=0.3)
        self.play(duo[1].animate(rate_func=there_and_back).shift(0.2 * UP), run_time=0.3)
        em = puce("En même temps", 40).move_to([0, K * -2.25, 0])
        self.at(W("01a", "en") - 0.2, FadeOut(q0), FadeIn(em, shift=0.12 * UP), rt=0.3)
        jv = cartouche(["Du jamais-vu", "depuis 1848"], 46).move_to([0, K * -3.9, 0]).rotate(-0.03)
        self.at(W("01b", "jamais") - 0.3, FadeIn(jv, scale=1.3), rt=0.3)
        q0.move_to([0, K * -3.3, 0])
        self.at(S("01c") - 0.3, FadeOut(jv), FadeOut(em), rt=0.2)
        self.play(FadeIn(q0, scale=0.9), run_time=0.3)
        self.at(W("01c", "constitution") - 0.2, q0.animate(rate_func=there_and_back).scale(1.05), rt=0.35)

        # ---------- 02 — Avec l'élection de Marco Chiesa, le gouvernement comptera quatre Alémaniques, deux Tessinois et une seule Romande.
        self.vider(S("02a") - 0.32, rt=0.25)
        H = 1.5; XG = -4.75
        def rangee(g, y, mot, nb, nom, coul):
            g.move_to([XG + g.width / 2, y, 0])
            b = bulle_mot(mot, CREME, 38); b.move_to([XG + g.width + 0.3 + b.width / 2, y + 0.75, 0])
            n = T(nb, 80, coul); e = T(nom, 44, WHITE)
            lab = VGroup(n, e).arrange(RIGHT, buff=0.25, aligned_edge=DOWN); lab.move_to([4.95 - lab.width / 2, y - 0.35, 0])
            return g, b, lab
        gal, bal, lal = rangee(alemaniques(H), K * 2.75, "Grüezi", "4", "Alémaniques", AL)
        gti, bti, lti = rangee(tessinois(H), K * 0.2, "Buongiorno", "2", "Tessinois", TI)
        gro, bro, lro = rangee(romande(H), K * -2.35, "Bonjour", "1", "Romande", RO)
        # Marco Chiesa arrive d'abord, seul, avec son nom ; puis les trois groupes se forment
        mc = gti[1]; place = mc.get_center().copy(); mc.move_to([0, K * 0.5, 0]).scale(2.1)
        lmc = nomme(mc, "Marco Chiesa", 42)
        self.at(S("02a") - 0.05, entre(mc), rt=0.3)
        self.at(W("02a", "marco") - 0.3, FadeIn(lmc, shift=0.12 * UP), mc.animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.3)
        self.at(W("02a", "gouvernement") - 0.3, FadeOut(lmc), mc.animate.scale(1 / 2.1).move_to(place), FadeIn(gti[0], shift=0.2 * RIGHT), rt=0.4)
        # « comptera » : la date d'entrée en fonction s'affiche (relecture du 10 décembre 2026 : au jour du reel, les deux Tessinois ne siègent pas encore ensemble)
        des = bandeau("Dès le 1er janvier 2027", 40).move_to([0, K * 4.55, 0])
        self.at(W("02a", "comptera") - 0.25, FadeIn(des, shift=0.12 * DOWN), rt=0.25)
        self.at(W("02a", "4") - 0.3, LaggedStart(*[entre(b) for b in gal], lag_ratio=0.1), FadeIn(lal, shift=0.15 * LEFT), rt=0.45)
        self.play(FadeIn(bal, scale=0.6), run_time=0.2)
        self.at(W("02a", "2") - 0.25, FadeIn(lti, shift=0.15 * LEFT), FadeIn(bti, scale=0.6), gti.animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.35)
        self.at(W("02a", "une") - 0.3, entre(gro[0]), FadeIn(lro, shift=0.15 * LEFT), rt=0.35)
        self.play(FadeIn(bro, scale=0.6), run_time=0.2)

        # ---------- 03 — Pour comparer : le français est la langue principale de 23 % de la population, l'italien de 8 %.
        titre3 = bandeau("Langue principale · OFS, 2023", 38).move_to([0, K * -4.35, 0])
        p_fr = T("23 %", 60, RO).next_to(lro, DOWN, buff=0.2, aligned_edge=RIGHT); p_it = T("8 %", 60, TI).next_to(lti, DOWN, buff=0.2, aligned_edge=RIGHT)
        self.at(S("03a") + 0.2, FadeIn(titre3, shift=0.12 * UP), rt=0.3)
        self.at(W("03a", "23") - 0.3, FadeIn(p_fr, scale=1.4), gro.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35)
        self.at(W("03a", "8") - 0.3, FadeIn(p_it, scale=1.4), gti.animate(rate_func=there_and_back).shift(0.12 * UP), rt=0.35)

        # ---------- 04 — Le texte ne donne aucun chiffre. L'article 175, alinéa 4, dit ceci : les diverses régions et les communautés…
        self.vider(S("04a") - 0.32, rt=0.25)
        cn = constit(e=0.8).move_to([-3.7, K * 3.35, 0])
        ac = cartouche(["Aucun chiffre", "dans le texte"], 44).move_to([1.2, K * 3.35, 0])
        g4 = VGroup(cn, ac); g4.save_state(); g4.scale(1.2).move_to([0, K * 0.4, 0])     # un écran peu rempli se compose au centre, pas en haut
        self.at(S("04a") - 0.02, FadeIn(cn, shift=0.2 * RIGHT), rt=0.3)
        self.at(W("04a", "aucun") - 0.3, FadeIn(ac, shift=0.15 * LEFT), rt=0.3)
        carte = RoundedRectangle(corner_radius=0.2, width=9.9, height=5.4, fill_color=CREME, fill_opacity=1, stroke_width=0).move_to([0, K * -1.75, 0])
        entete = Rectangle(width=9.9, height=0.95, fill_color=ENCRE, fill_opacity=1, stroke_width=0).align_to(carte, UP).shift(0.0 * DOWN)
        ent = T("Constitution fédérale · art. 175 al. 4", 38, CREME).move_to(entete)
        lg = VGroup(T("Les diverses régions", 40, ENCRE), T("et les communautés linguistiques", 40, ENCRE), T("doivent être équitablement", 40, ENCRE),
                    T("représentées au Conseil fédéral.", 40, ENCRE)).arrange(DOWN, buff=0.34).move_to(carte.get_center() + [0, -0.45, 0])
        gu = T("«", 200, AMBRE).move_to(carte.get_center() + [0, -0.35, 0]).set_opacity(0.6)
        self.at(S("04b") - 0.4, Restore(g4), rt=0.3)
        self.play(FadeIn(VGroup(carte, entete, ent, gu), shift=0.2 * UP), run_time=0.35)
        self.at(W("04b", "175") - 0.2, ent.animate(rate_func=there_and_back).scale(1.06), rt=0.35)
        self.at(S("04c") - 0.1, FadeOut(gu), FadeIn(lg[0], shift=0.1 * UP), rt=0.3)
        self.at(W("04c", "et") - 0.3, FadeIn(lg[1], shift=0.1 * UP), rt=0.3)
        self.at(W("04c", "doivent") - 0.3, FadeIn(lg[2], shift=0.1 * UP), rt=0.3)
        soul = Rectangle(width=lg[2].width + 0.3, height=lg[2].height + 0.26, fill_color=AMBRE, fill_opacity=0.55, stroke_width=0).move_to(lg[2])
        self.at(W("04c", "equitablement") - 0.1, FadeIn(soul), rt=0.2); self.bring_to_front(lg[2])
        self.at(W("04c", "representees") - 0.3, FadeIn(lg[3], shift=0.1 * UP), rt=0.3)

        # ---------- 05 — Équitablement. Pas de quota : aucun siège n'est garanti à une langue, ni à un canton.
        self.vider(S("05a") - 0.32, rt=0.25)
        eq = T("Équitablement", 84, AMBRE).move_to([0, K * 3.7, 0])
        eq.save_state(); eq.move_to([0, K * 0.5, 0])
        self.at(S("05a") - 0.02, FadeIn(eq, scale=1.25), rt=0.3)
        self.at(S("05b") - 0.4, Restore(eq), rt=0.3)
        pq = cartouche(["Pas de quota"], 50).move_to([0, K * 2.05, 0]); pqx = coche(False, 0.42).move_to(pq.get_corner(UR) + [0.05, 0.05, 0])
        self.at(S("05b") - 0.05, FadeIn(pq, shift=0.15 * UP), rt=0.3); self.play(FadeIn(pqx, scale=0.4), run_time=0.2)
        def garantie(mot, x):
            f = RoundedRectangle(corner_radius=0.25, width=4.6, height=4.1, fill_color=ROUGE_4, fill_opacity=0.85, stroke_color=CREME, stroke_width=5).move_to([x, K * -1.9, 0])
            s = siege(1.45).move_to(f.get_center() + [0, 0.5, 0]); t = T(mot, 40, WHITE).move_to(f.get_bottom() + [0, 0.6, 0])
            c = coche(False, 0.46).move_to(f.get_corner(UR) + [-0.1, -0.1, 0]); return VGroup(f, s, t), c
        g1, c1 = garantie("Une langue", -2.55); g2, c2 = garantie("Un canton", 2.55)
        ag = bandeau("Aucun siège garanti", 42).move_to([0, K * 0.75, 0])
        self.at(S("05c") - 0.05, FadeIn(ag, shift=0.12 * UP), rt=0.3)
        self.at(W("05c", "une") - 0.4, FadeIn(g1, shift=0.15 * UP), rt=0.3); self.play(FadeIn(c1, scale=0.4), run_time=0.2)
        self.at(W("05c", "ni") - 0.3, FadeIn(g2, shift=0.15 * UP), rt=0.3); self.play(FadeIn(c2, scale=0.4), run_time=0.2)

        # ---------- 06 — Et deux élus du même canton ? C'est permis. Mais jusqu'en 1999, la Constitution l'interdisait. Le peuple et les cantons…
        self.vider(S("06a") - 0.32, rt=0.25)
        va = vignette("Aujourd'hui", True).scale(1.25).move_to([0, K * 0.9, 0])
        self.at(S("06a") - 0.02, FadeIn(va, scale=0.92), rt=0.35)
        ok = tampon_vert("Permis", 46).next_to(va.f, DOWN, buff=0.18).shift(0.3 * LEFT); okc = coche(True, 0.38).next_to(ok, RIGHT, buff=0.18)   # le verdict sous la vignette : rien sur le titre ni sur les personnages
        self.at(S("06b") - 0.1, FadeIn(ok, scale=1.5), FadeIn(okc, scale=0.4), va.b.animate(rate_func=there_and_back).shift(0.15 * UP), rt=0.3)
        vp = vignette("Jusqu'en 1999", False).move_to([-2.6, K * 2.6, 0])
        itd = bandeau("Interdit", 42).next_to(vp.f, DOWN, buff=0.22).shift(0.3 * LEFT); non = coche(False, 0.38).next_to(itd, RIGHT, buff=0.18)
        gva = VGroup(va, ok, okc); gva.generate_target(); gva.target.scale(1 / 1.25); gva.target.shift(np.array([2.6, K * 2.6, 0]) - gva.target[0].f.get_center())
        self.at(W("06c", "jusqu") - 0.4, MoveToTarget(gva), rt=0.4)
        self.play(FadeIn(vp, shift=0.2 * RIGHT), run_time=0.3)
        # « la Constitution l'interdisait » : l'ancien article, demandé par l'autrice. La règle est résumée, pas citée : l'ancienne rédaction
        # n'est plus en ligne sur Fedlex ; la référence (Constitution de 1874, art. 96) et le contenu viennent de la Feuille fédérale et des
        # explications officielles de la votation du 7 février 1999 (voir audit.md).
        anc = carte_article("Constitution de 1874 · art. 96", ["Pas plus d'un membre", "du Conseil fédéral", "dans le même canton"]).move_to([0, K * -2.85, 0])
        self.at(W("06c", "constitution") - 0.3, FadeIn(anc, shift=0.2 * UP), rt=0.35)
        self.at(W("06c", "interdi") - 0.3, FadeIn(non, scale=0.4), FadeIn(itd, scale=1.4), rt=0.3)
        # Le peuple et les cantons ont supprimé cette règle, pour la remplacer par l'équilibre des régions et des langues.
        self.at(S("06d") - 0.3, FadeOut(VGroup(va, ok, okc, vp, itd, non)), anc.animate.move_to([0, K * 3.05, 0]), rt=0.4)
        ur = urne(1.4).move_to([-4.0, K * 0.2, 0]); lpc = puce("Le peuple et les cantons", 38); lpc.move_to([-2.85 + lpc.width / 2, K * 0.2, 0])
        self.at(W("06d", "peuple") - 0.2, FadeIn(ur, scale=0.8), FadeIn(lpc, shift=0.15 * LEFT), rt=0.3)
        barre = Line(anc.f.get_corner(DL) + [0.35, 0.3, 0], anc.f.get_corner(UR) + [-0.35, -1.1, 0], color=ROUGE, stroke_width=14)   # sous le bandeau de référence, qui reste lisible
        sup = bandeau("Supprimée en 1999", 40).move_to(anc.f.get_center() + [0, -0.42, 0]).rotate(-0.05)
        self.at(W("06d", "supprime") - 0.25, Create(barre), anc[3].animate.set_opacity(0.35), rt=0.35)
        self.play(FadeIn(sup, scale=1.3), run_time=0.25)
        nouv = carte_article("Constitution actuelle · art. 175 al. 4", ["L'équilibre des régions", "et des langues"]).move_to([0, K * -2.95, 0])
        fl = fleche([0, K * -0.55, 0], [0, K * -1.35, 0])
        self.at(W("06d", "remplacer") - 0.3, GrowArrow(fl), rt=0.25)
        self.at(W("06d", "equilibre") - 0.35, FadeIn(nouv, shift=0.2 * UP), rt=0.4)

        # ---------- 07 — Qui y veille ? L'Assemblée fédérale, à chaque élection.
        self.vider(S("07a") - 0.32, rt=0.25)
        qv = question(["Qui y veille ?"], 70).move_to([0, K * 3.9, 0])
        qv.save_state(); qv.scale(1.2).move_to([0, K * 0.8, 0])
        self.at(S("07a") - 0.02, FadeIn(qv, scale=0.85), rt=0.3)
        self.at(S("07b") - 0.45, Restore(qv), rt=0.3)
        hm = hemicycle(1.0); hm.set(width=5.6); hm.move_to([0, K * 0.95, 0]); lh = bandeau("L'Assemblée fédérale", 42).move_to([0, K * -1.2, 0])
        self.at(S("07b") - 0.1, FadeIn(hm, scale=0.9), rt=0.3); self.play(FadeIn(lh, shift=0.12 * UP), run_time=0.25)
        ur7 = urne(1.4).move_to([-3.1, K * -3.3, 0]); ce = puce("À chaque élection", 42); ce.move_to([-1.9 + ce.width / 2, K * -3.3, 0])
        self.at(W("07b", "chaque") - 0.3, FadeIn(ur7, scale=0.8), FadeIn(ce, shift=0.15 * LEFT), rt=0.35)

        # ---------- 08 — Et vous : que pensez-vous de ce critère d'équité, et de la nouvelle répartition du gouvernement ? Dites-le en commentaire.
        self.vider(S("08a") - 0.32, rt=0.25)
        ev = T("Et vous ?", 84, AMBRE).move_to([0, K * 4.0, 0])
        mini = VGroup(alemaniques(1.05), tessinois(1.05), romande(1.05)).arrange(RIGHT, buff=0.7).move_to([0, K * 2.2, 0])
        # question redite par l'autrice (enregistrement 48) : « Et vous » s'enchaîne sans pause, le titre et la question arrivent donc ensemble
        qf = question(["Que pensez-vous", "de ce critère d'équité", "et de la nouvelle répartition", "du gouvernement ?"], 46).move_to([0, K * -1.15, 0])
        self.at(S("08a") - 0.02, FadeIn(ev, scale=1.2), rt=0.25)
        self.at(W("08a", "que") - 0.05, FadeIn(qf, scale=0.92), rt=0.4)
        self.at(W("08a", "nouvelle") - 0.4, LaggedStart(*[FadeIn(g, shift=0.15 * DOWN) for g in mini], lag_ratio=0.15), rt=0.45)
        lc = puce("Votre avis en commentaire", 40).move_to([0, K * -4.2, 0])
        self.at(S("08c") - 0.05, FadeIn(lc, shift=0.15 * UP), qf.animate(rate_func=there_and_back).scale(1.03), rt=0.4)

        # ---------- Sortie — le logo et la marque sonore, comme à la fin des vidéos
        self.vider(D + 0.15, rt=0.25)
        sy = symbole(1.25).move_to([0, K * 1.5, 0]); nom = T("L’étude du droit", 82, WHITE).move_to([0, K * -1.2, 0])
        sl = VGroup(T("Le droit suisse démocratisé,", 38, CREME, False), T("notion par notion", 38, CREME, False)).arrange(DOWN, buff=0.16).move_to([0, K * -2.95, 0])
        for k in (2, 1, 0): self.play(FadeIn(sy.etages[k], shift=0.25 * UP), run_time=0.11)
        self.play(Create(sy.toit), FadeIn(nom, shift=0.15 * UP), run_time=0.35)
        self.play(FadeIn(sl), run_time=0.3)
        self.at(D + APRES)
