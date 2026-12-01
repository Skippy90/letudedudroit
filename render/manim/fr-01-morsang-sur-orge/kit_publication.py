"""Écrit la fiche de publication YouTube de FR-01 avec les minutages de la vidéo finale.
usage : FR01_TIMINGS=…/timings.json python kit.py <sortie.md> <version> <durée en secondes>"""
import sys
from temps import M, B, S
sortie, version, duree = sys.argv[1], sys.argv[2], float(sys.argv[3])
CHAP = [(1, "Un spectacle interdit"), (4, "Les faits : Morsang-sur-Orge, 1991"), (7, "L'arrêté du maire"), (9, "Les pouvoirs de police municipale"),
        (12, "Le tribunal administratif de Versailles"), (15, "Devant le Conseil d'État"), (17, "La dignité entre dans l'ordre public"),
        (20, "L'application au spectacle"), (21, "Et le consentement ?"), (23, "Liberté du travail, liberté du commerce"), (27, "La décision"),
        (30, "La portée de l'arrêt"), (34, "Protéger contre son propre choix ?"), (39, "Le piège"), (41, "À retenir"), (43, "La question pour vous")]
def ms(t):
    t = int(t + 0.5); return f"{t // 60}:{t % 60:02d}"
chap = "\n".join(f"{'0:00' if k == 0 else ms(M(B(l)))} {t}" for k, (l, t) in enumerate(CHAP))
E_ = {k: ms(M(S(*k))) for k in [(1, 3), (5, 1), (5, 2), (15, 2), (17, 1), (29, 2), (32, 1)]}
open(sortie, "w", encoding="utf-8").write(f"""# Publication YouTube — FR-01, Commune de Morsang-sur-Orge (Conseil d'État, 27 octobre 1995)

## Titre (au choix)

1. Interdit au nom de sa propre dignité ? L'arrêt Morsang-sur-Orge (Conseil d'État, 1995)
2. Peut-on protéger quelqu'un contre son propre choix ? L'arrêt Morsang-sur-Orge
3. La dignité humaine, composante de l'ordre public : Morsang-sur-Orge expliqué

## Description

```text
Droit français. En 1991, à Morsang-sur-Orge, une discothèque prévoit une attraction dans laquelle une personne de petite taille doit être projetée par des spectateurs. Le participant est d'accord et rémunéré, des protections sont prévues. Le maire interdit pourtant le spectacle. Le 27 octobre 1995, l'Assemblée du Conseil d'État juge l'arrêté légal : le respect de la dignité de la personne humaine fait partie de l'ordre public, et le maire peut interdire une telle attraction même sans circonstances locales particulières.

Chapitres
{chap}

Décisions et article cités :
• Conseil d'État, Assemblée, 27 octobre 1995, Commune de Morsang-sur-Orge, n° 136727 (Lebon p. 372), texte intégral sur ArianeWeb, la base du Conseil d'État
  https://www.conseil-etat.fr/fr/arianeweb/CE/decision/1995-10-27/136727
• Article L. 131-2 du Code des communes, dans sa version de 1991 (cité par l'arrêt). La police municipale figure aujourd'hui à l'article L. 2212-2 du Code général des collectivités territoriales, à lire sur Légifrance
  https://www.legifrance.gouv.fr
• Le précédent évoqué sans être nommé : Conseil d'État, Section, 18 décembre 1959, Société « Les Films Lutetia », n° 36385

Cette vidéo porte sur le droit administratif français : elle ne décrit pas le droit suisse. Le participant est nommé une fois, comme dans l'arrêt publié.

Réponse à la question finale
Le motif retenu n'est ni le danger pour le participant, ni un trouble propre à la commune. C'est l'atteinte à la dignité de la personne humaine, que le Conseil d'État range parmi les composantes de l'ordre public : par son objet même, l'attraction porte atteinte à cette dignité, même si des mesures de sécurité ont été prises et même si le participant est consentant et rémunéré. La première question appelle votre avis : la vidéo ne la tranche pas.

Gratuit, pour aller plus loin
Le script complet et l'audit des sources : https://github.com/Skippy90/letudedudroit/tree/fr-01-morsang-sur-orge/scripts/arrets-francais/fr-01-morsang-sur-orge
Contenu sous licence CC BY-SA 4.0. Voix : enregistrement humain. Cette vidéo est une explication pédagogique, pas un conseil juridique.
```

## Commentaire à épingler

Deux réponses, s'il vous plaît : votre avis (le consentement doit-il toujours empêcher l'État d'interdire une activité au nom de la dignité ?) et la règle (quel est le motif précis retenu par le Conseil d'État ?). La solution de la seconde est dans la description.

## Mots-clés

droit français, droit administratif, Conseil d'État, Morsang-sur-Orge, dignité humaine, ordre public, police administrative, police municipale, pouvoirs du maire, grands arrêts, GAJA, liberté du commerce et de l'industrie, consentement, 27 octobre 1995

## Réglages dans YouTube Studio

- Fichier vidéo : FR-01_Morsang-sur-Orge_{version}.mp4 (1080p, {int(duree) // 60} min {int(duree) % 60} s).
- Miniature : miniature-fr-01-morsang-sur-orge.png (une porte de discothèque barrée, « Interdit pour sa dignité ? », « même s'il est d'accord »).
- Sous-titres : FR-01_Morsang-sur-Orge_sous-titres.srt (français, « avec minutage »).
- Langue de la vidéo : français. Catégorie : Éducation. « Non, elle n'est pas conçue pour les enfants. »
- Écran de fin : à partir de {ms(duree - 15)}, sur les 15 dernières secondes, qui sont muettes.
- Playlist : « Les grands arrêts français » (à créer : c'est le premier de la série).
- Après la mise en ligne : épingler le commentaire, mettre la fiche PDF sur letudedudroit.ch.

## À vérifier avant de publier

1. Écouter les passages où la reconnaissance vocale hésite (minutages de la vidéo) :
   - vers {E_[(1, 3)]}, « Pourtant, le maire interdit le spectacle » : sur un extrait court, la machine n'entend pas le « le ». Probablement une diction rapide.
   - vers {E_[(5, 1)]}, le nom « Manuel Wackenheim » : la machine ne sait pas l'écrire, à confirmer à l'oreille ; puis « contre rémunération » ({E_[(5, 2)]}).
   - vers {E_[(15, 2)]}, « l'une de ses formations » : la machine entend « l'une des formations ».
   - vers {E_[(17, 1)]}, « commence par rappeler » : la machine entend « appeler ». Une autre prise existe, mais elle dit « une fonction fondamentale. » sans la suite ; j'ai gardé la prise complète.
   - vers {E_[(29, 2)]}, « le participant et Fun Production » ; vers {E_[(32, 1)]}, « indigne ».
2. Relire sur Légifrance l'article L. 131-2 du Code des communes (version au 25 octobre 1991) et l'article L. 2212-2 du CGCT, puis remplacer dans la description le lien général par le lien exact. Je n'ai pas pu ouvrir Légifrance (vérification de sécurité du site, que je ne contourne pas) : le texte de l'article est vérifié par la citation qu'en fait l'arrêt.
3. Cocher l'audit (FR-01_Morsang-sur-Orge_audit_juridique.md).
4. Le lien GitHub de la description pointe vers la branche de travail : il changera à la fusion.
""")
print(chap)
