"""Écrit la fiche de publication YouTube de l'ATF 123 I 296 avec les minutages de la vidéo finale.
usage : D296_TIMINGS=…/timings.json python kit_publication.py <sortie.md> <version> <durée en secondes> [fichier des points d'écoute]"""
import sys
from temps import M, B, S
sortie, version, duree = sys.argv[1], sys.argv[2], float(sys.argv[3])
ecoute = open(sys.argv[4], encoding="utf-8").read().strip() if len(sys.argv) > 4 else "   - (aucun passage douteux relevé par la machine)"
CHAP = [(1, "Une institutrice, un foulard, une question"), (5, "Les faits : Genève, 1989-1996"), (10, "L'interdiction et les recours"), (15, "Croire et manifester : la liberté religieuse"),
        (19, "Les 3 questions du Tribunal fédéral"), (20, "1. La base légale"), (25, "2. La neutralité de l'État"), (29, "3. Le foulard et la proportionnalité"),
        (36, "L'affaire à Strasbourg"), (41, "L'élève de St. Margrethen (ATF 142 I 49)"), (45, "Enseignante et élève : la différence"),
        (47, "À retenir"), (50, "La question ouverte")]
def ms(t):
    t = int(t + 0.5); return f"{t // 60}:{t % 60:02d}"
chap = "\n".join(f"{'0:00' if k == 0 else ms(M(B(l)))} {t}" for k, (l, t) in enumerate(CHAP))
open(sortie, "w", encoding="utf-8").write(f"""# Publication YouTube — ATF 123 I 296, l'affaire Dahlab

## Titre (au choix)

1. Une enseignante peut-elle porter le foulard à l'école publique ? L'affaire Dahlab (ATF 123 I 296)
2. Foulard et neutralité de l'État : l'arrêt Dahlab expliqué (ATF 123 I 296)
3. Enseigner avec un foulard ? Tribunal fédéral, Strasbourg, et l'élève de St. Margrethen

## Description

```text
Genève, années 1990. Une institutrice de l'école primaire publique porte le foulard islamique. Aucun prosélytisme ne lui est reproché, aucun parent ne s'est plaint. Les autorités scolaires lui interdisent pourtant de le porter en classe. Le 12 novembre 1997, le Tribunal fédéral confirme l'interdiction (ATF 123 I 296). La Cour européenne des droits de l'homme déclare ensuite sa requête irrecevable. Dix-huit ans plus tard, le Tribunal fédéral juge autrement pour une élève (ATF 142 I 49) : pourquoi ?

Chapitres
{chap}

Décisions et articles cités :
• ATF 123 I 296, IIe Cour de droit public, arrêt du 12 novembre 1997 (extrait publié, en français), sur le site du Tribunal fédéral
  https://www.bger.ch
• Cour européenne des droits de l'homme, décision sur la recevabilité du 15 février 2001, Dahlab c. Suisse, requête n° 42393/98, sur HUDOC
  https://hudoc.echr.coe.int
• ATF 142 I 49 (2C_121/2015), arrêt du 11 décembre 2015, commune scolaire de St. Margrethen (en allemand)
  https://www.bger.ch
• Constitution fédérale, art. 15 (liberté de conscience et de croyance)
  https://www.fedlex.admin.ch/eli/cc/1999/404/fr
• En 1997 : art. 49 et art. 27 al. 3 de l'ancienne Constitution fédérale de 1874 ; art. 9 et 14 de la Convention européenne des droits de l'homme ; art. 6 et 120 al. 2 de la loi genevoise sur l'instruction publique, dans leur version de l'époque.

Le droit genevois cité est celui de 1996-1997 : il ne vaut pas pour les autres cantons. La chaîne ne prend pas position sur la question finale. La recourante est nommée une seule fois, par le nom de l'affaire jugée à Strasbourg ; l'élève de St. Margrethen n'est pas nommée.

La question ouverte
Un État religieusement neutre doit-il empêcher ses représentants de manifester visiblement leurs convictions, ou peut-il rester neutre en acceptant qu'ils affichent des croyances différentes ? La vidéo ne tranche pas. L'arrêt de 1997 répond pour une enseignante de l'école publique genevoise ; l'ATF 142 I 49 répond autrement pour une élève.

Gratuit, pour aller plus loin
Le script complet et l'audit des sources : https://github.com/Skippy90/letudedudroit/tree/atf-123-i-296-dahlab/scripts/arrets/atf-123-i-296-dahlab
Contenu sous licence CC BY-SA 4.0. Voix : enregistrement humain. Cette vidéo est une explication pédagogique, pas un conseil juridique.
```

## Commentaire à épingler

À votre avis : un État neutre doit-il empêcher ses représentants d'afficher leurs convictions, ou peut-il rester neutre avec des représentants aux croyances visibles ? Merci de rester courtois : on discute le raisonnement des juges, pas les personnes.

## Mots-clés

droit constitutionnel suisse, Tribunal fédéral, ATF 123 I 296, Dahlab, foulard, liberté de conscience et de croyance, liberté religieuse, neutralité de l'État, laïcité, école publique, Genève, Cour européenne des droits de l'homme, ATF 142 I 49, St. Margrethen, proportionnalité, base légale

## Réglages dans YouTube Studio

- Fichier vidéo : ATF_123_I_296_Dahlab_{version}.mp4 (1080p, {int(duree) // 60} min {int(duree) % 60} s).
- Miniature : miniature-atf-123-i-296.png (l'institutrice devant le tableau noir, « Enseigner avec un foulard ? »).
- Sous-titres : ATF_123_I_296_Dahlab_sous-titres.srt (français, « avec minutage »).
- Langue de la vidéo : français. Catégorie : Éducation. « Non, elle n'est pas conçue pour les enfants. »
- Écran de fin : à partir de {ms(duree - 15)}, sur les 15 dernières secondes, qui sont muettes.
- Playlist : « Grands arrêts de droit constitutionnel ».
- Sujet sensible : prévoir de modérer les commentaires (réglage « Retenir les commentaires potentiellement inappropriés »).
- Après la mise en ligne : épingler le commentaire, mettre la fiche PDF sur letudedudroit.ch.

## À vérifier avant de publier

1. Écouter les passages où la reconnaissance vocale hésite (minutages de la vidéo) :
{ecoute}
2. Relire l'arrêt sur bger.ch (consid. 2b, 3 et 4b) et la décision sur HUDOC : l'agent n'a eu accès qu'à des copies. Remplacer ensuite, dans la description, les liens généraux par les liens exacts.
3. Rouvrir l'art. 15 Cst. sur Fedlex (vérifié le 21 novembre 2026, pas rouvert le 2 décembre).
4. Valider la séquence 22 (« Ces règles prolongent l'article 27, alinéa 3 »), si ce n'est pas déjà fait, et cocher l'audit.
5. Le lien GitHub de la description pointe vers la branche de travail : il changera à la fusion.
""")
print(chap)
