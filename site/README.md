# Site — L'étude du droit

Le site est une vitrine générée à partir du dépôt : `make site` écrit `site/public/` (non versionné).

- `site/site.json` : nom, liens (YouTube, Instagram, GitHub), adresse du formulaire d'inscription, et la liste des vidéos avec, pour chacune, `en_ligne` (page publiée ou non), `youtube` (identifiant de la vidéo une fois postée) et `scene` (seconde des schémas utilisée comme image de la page).
- `site/style.css` : la feuille de style, aux couleurs de la marque (`docs/marque/README.md`).
- `tools/construire_site.py` : les pages ; `tools/fiche.py` : la fiche de cours en PDF de chaque vidéo.

Aucun texte juridique n'est écrit pour le site : les pages et les fiches reprennent le script, la fiche de publication (articles, arrêts, réponse) et le curriculum, déjà audités.

## Pages

| Page | Contenu |
| --- | --- |
| Accueil | La marque, la signature, les vidéos (miniatures), la méthode, l'inscription aux fiches |
| Une page par vidéo en ligne | La vidéo (un lien vers YouTube : aucun lecteur YouTube n'est chargé sur le site), le cas, le script complet, la réponse à la question, les articles et arrêts avec leurs liens, la fiche PDF |
| Parcours | Les notions de chaque matière, dans l'ordre du curriculum, avec leur état |
| À propos, protection des données, mentions légales | Projets à compléter (mentions « À VÉRIFIER ») |

## Quand une vidéo est postée sur YouTube

Dans `site/site.json`, mettre `"en_ligne": true` et son identifiant YouTube (la partie après `watch?v=`), puis `make site` et mettre en ligne `site/public/`.

## Mettre le site à jour depuis un environnement incomplet (8 décembre 2026)

Le site en ligne est la branche `gh-pages`. Trois choses ne sont pas dans le dépôt et manquent donc dans un environnement neuf : `site/identite.json` (mentions légales), les schémas rendus (`render/manim/media`, `out/schemas` : image des pages et dernière page des fiches) et les dates de mise en ligne. Reconstruire tout le site sans elles abîme les pages existantes.

Dans ce cas, ne publier que ce qui change :

1. relever les identifiants des nouvelles vidéos sur la page publique de la chaîne et les inscrire dans `site/site.json` (avec `date` si le jour de mise en ligne est certain) ;
2. `python tools/construire_site.py /tmp/site-essai`, puis comparer à `gh-pages` (`diff -rq`) ;
3. copier dans `gh-pages` la page d'accueil et les seuls dossiers des nouvelles vidéos ; laisser les autres pages, les fiches existantes, `mentions/` et `confidentialite/` comme elles sont ;
4. vérifier le site en ligne (accueil, une nouvelle page, sa fiche, une ancienne page).

**20 décembre 2026, vidéo « Comment fonctionne le Conseil fédéral ? »** : son script n'est pas encore dans cette branche (pull request de la vidéo non fusionnée). Pour construire sa page, le dossier `scripts/droit-constitutionnel/05-fonctionnement-conseil-federal` a été pris sur la branche de la vidéo le temps de la construction, sans être enregistré ici ; `branche` dans `site.json` fait pointer le lien GitHub de la page vers cette branche. L'image de la page est la miniature réellement en ligne sur YouTube (vérifiée sur la chaîne), réduite à 1280 × 720. Seules la page d'accueil et le dossier de la nouvelle vidéo ont été copiés dans `gh-pages`.

Les vidéos généralistes (droit constitutionnel) ont leur propre gabarit de fiche : plan, points à retenir, cas pratique corrigé, sources (`tools/fiche.py`).

## À décider avant la mise en ligne

1. **Le nom de domaine** (par exemple `letudedudroit.ch`), à réserver chez un registraire suisse.
2. **L'hébergement** : GitHub Pages (gratuit, publié automatiquement depuis le dépôt) ou un hébergeur suisse (par exemple Infomaniak), si les données doivent rester en Suisse.
3. **Le service d'envoi des fiches** (lettre d'information) : il garde les adresses, gère le double consentement, la désinscription, et envoie la fiche. Une fois choisi, mettre l'adresse de son formulaire dans `inscription.action` ; le formulaire du site s'ouvre alors.
4. **Les pages légales** : compléter les « À VÉRIFIER » (responsable, adresse, service d'envoi, pays d'hébergement).

## Plus tard

Le module de cours (exercices, progression, répétition espacée, jeu « Pris dans le Code ») et les offres payantes demandent des comptes et un paiement : ce n'est plus un site statique. À concevoir une fois l'audience et le contenu du premier module en place.

## Formulaire d'inscription (Infomaniak Newsletter)

- `site/site.json`, rubrique `inscription` : adresse d'envoi, identifiant du formulaire (26892), clé publique, nom du champ e-mail (`inf[1]`) et version des scripts, repris du code d'intégration HTML d'Infomaniak.
- Les deux champs pièges à robots, `inf_email_check` et `website`, restent vides et invisibles ; le contrôle anti-robots ALTCHA d'Infomaniak est chargé avec le formulaire. Sans eux, les inscriptions peuvent être rejetées.
- **Si les paramètres du formulaire changent dans Infomaniak, recopier le code HTML** (« Voir le code d'intégration », onglet HTML) et mettre à jour `site.json` : Infomaniak précise que le code doit être mis à jour après chaque modification.
- Le texte et le style restent ceux du site ; ceux du code d'Infomaniak (« Newsletter », « Ne manquez pas les promotions… ») ne sont pas repris.

