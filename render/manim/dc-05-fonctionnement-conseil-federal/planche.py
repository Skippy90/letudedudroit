from briques import *
class Pl(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        r = route(9, 1.4).move_to([0, -2.6, 0]); v = voiture(0.8).move_to([-3, voie(r, 0) + 0.12, 0]); s = secours(0.8).move_to([0, voie(r, 0) + 0.15, 0]); cy = cycliste(0.8).move_to([3, voie(r, 1) + 0.15, 0])
        l1 = VGroup(panneau("Lausanne"), interdit(0.8), prioritaire(0.9), megaphone(0.9), bulle_parole(0.8), note_musique(0.9), ballon(0.9), horloge(7), giratoire(0.7), office(0.8)).arrange(RIGHT, buff=0.35).move_to([0, 2.9, 0])
        l2 = VGroup(manif(4, 1.1), cible(0.9), echelle_mesures(1.0), noyau_droit(0.6), curseur(3.0, 0.3), tuile_poids("Lieu symbolique", megaphone(0.5))).arrange(RIGHT, buff=0.4).move_to([0, 0.6, 0])
        l3 = VGroup(alinea(3, ["Toute restriction d’un droit", "fondamental doit être", "proportionnée au but visé."], 16).scale(0.6), chemin_pointille([[0, 0, 0], [0.8, 0.4, 0], [1.6, 0, 0]]), panneau_danger(0.7), enfants(3, 0.6)).arrange(RIGHT, buff=0.5).move_to([0, -1.2, 0])
        self.add(r, v, s, cy, l1, l2, l3)
class Pl2(Scene):
    def construct(self):
        self.camera.background_color = ROUGE
        rl = rail(2, ("ok", "ok", None, None)); m = rl.marque(3, "neutre"); m2 = rl.marque(2, "non"); self.add(rl)
