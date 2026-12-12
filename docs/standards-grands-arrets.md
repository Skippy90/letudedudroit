# Standards des vidéos « grands arrêts de droit constitutionnel »

Ce document consigne ce qui a été demandé, corrigé et validé sur les quatre premières vidéos de la série (Emmen, ATF 129 I 217 ; Aînées pour le climat, ATF 146 I 145 ; Zurich, ATF 129 I 232 ; Minimum vital, ATF 121 I 367). Il s'applique d'office à chaque nouvelle vidéo de la série : rien de ce qui suit ne doit avoir à être redemandé. Section 8 : la série « Les grands arrêts français ». Il complète le brief (`CLAUDE.md`) et la charte visuelle (`docs/charte-visuelle.md`) ; en cas de désaccord sur le style, c'est ce document qui vaut pour la série.

Dernière mise à jour : 26 novembre 2026 (série française ajoutée).

## 1. Déroulement d'une vidéo

1. **L'autrice envoie son script** (PDF, deux colonnes : direction de voix, texte à enregistrer).
2. **Audit** contre l'arrêt et contre Fedlex, puis réponse courte : ce qui est faux, ce qui est à resserrer, ce qui est conforme. Chaque correction est proposée avec sa formulation de remplacement.
3. **Script revu en PDF**, dans la mise en page de l'autrice, dès qu'elle a validé les corrections. C'est ce document qu'elle lit pour enregistrer : ne pas se contenter de la pull request.
   - Livré en **PDF annoté et en Word modifiable**, avec les **liaisons à faire mises en évidence** (signe ‿ et lettres soulignées en rouge) : seulement les liaisons obligatoires ou attendues en lecture soignée, jamais les facultatives ni les simples enchaînements.
   - Séquences corrigées repérées (trait ambre), consignes de voix ajustées repérées (brun). Après toute correction, relire chaque consigne de voix : elle doit viser des mots réellement présents dans sa séquence.
   - Outil : `python tools/script_arret_annote.py arrets/<slug>` produit `script.md`, `tts.txt`, le PDF et le Word à partir de `sequences.py` (modèle : ATF 121 I 367).
4. **Pull request « script »** : `script.md`, `audit.md`, `tts.txt`, générés d'une seule source pour rester identiques.
5. **L'autrice enregistre** (voix humaine, téléphone, prises ratées comprises).
6. **Montage, images, son, contrôles** (sections 2 à 6), puis livraison : vidéo 1080p, version légère, sous-titres, miniature, kit de publication, fiche PDF.
7. **Pull request « enregistrement »**. Rien n'est publié : l'autrice met en ligne elle-même. Quand elle donne le lien et la date, mettre à jour la page du site.

Le dossier porte la référence de l'arrêt tant que le numéro dans la série n'est pas attribué.

## 2. Vérification juridique

- Lois : ouvrir Fedlex avec le navigateur intégré (le shell et la recherche web ne l'atteignent pas), noter l'état et la date de consultation, citer le texte exact dans l'audit.
- Arrêt : lire le texte original. Si seul un miroir est accessible (servat.unibe.ch), le dire dans l'audit et laisser la relecture sur bger.ch à l'autrice.
- Tout ce qui s'affiche à l'écran reprend le script ou un article vérifié. Aucun chiffre inventé pour « faire vrai » (pas de pourcentage de vote fictif).
- Ne jamais prêter à une partie un motif que l'arrêt ne rapporte pas : distinguer ce que disent les faits, ce que soutient l'autorité et ce qu'apprécie le Tribunal.
- L'audit donne pour chaque correction son fondement (considérant, page, courte citation) et traite à part les points que l'autrice demande de vérifier.
- Institutions cantonales : nom officiel français à la première occurrence (« Conseil-exécutif bernois »), forme courante ensuite.
- Une phrase de l'autrice sans source est signalée, avec l'état réel de la pratique ; elle décide de la garder ou de la couper.
- « Cour EDH » pour la Cour, « CEDH » pour la Convention. Strasbourg n'est pas l'Union européenne : jamais d'étoiles.
- **Vidéo qui parle de religion : les choix d'image sont annoncés et répertoriés avec leur minutage** (demande du 4 décembre 2026, « si c'est une vidéo qui parle de religion, les choix doivent être annoncés et répertoriés temporellement ») : avant le rendu, la liste de tout ce qui représente une religion, une tenue, une conversion ou un lieu de culte est soumise à l'autrice ; à la livraison, cette liste figure dans le kit de publication (section « Choix visuels liés à la religion ») et dans `religion.md`, chaque ligne avec son minutage dans la vidéo. Rien de ce genre n'est décidé seul.
- **Aucun symbole religieux, aucun insigne sur un personnage** (4 décembre 2026, ATF 123 I 296) : une étoile jaune posée sur un homme « d'une autre confession » a dû être retirée d'urgence, elle évoquait l'insigne imposé aux Juifs. Une tenue qui désigne une religion précise est un choix de l'autrice, jamais de l'agent : pour « un homme portant la tenue d'une autre confession », elle a choisi la robe d'un moine bouddhiste (`tenue_bouddhiste` : safran, drapé sur une épaule, tête nue, aucun symbole). Avant de livrer, relire chaque image en se demandant ce qu'elle peut évoquer hors du contexte de la vidéo ; au moindre doute, retirer.
- Partis et personnes : le parti auteur est nommé, jamais son logo ; les particuliers ne sont pas nommés. La chaîne ne prend pas position.

## 3. La voix

### Montage
- `tools/alignement.py` retrouve chaque phrase et garde la dernière bonne prise. Le moteur de transcription local tronque parfois le dernier mot d'un passage court : l'alignement peut alors déborder sur le passage voisin.
- **Contrôles obligatoires avant tout rendu** (`tools/controle_voix.py`) :
  1. aucune coupe ne mord sur un passage de voix voisin (fin d'une prise écartée, début de la phrase suivante) ;
  2. aucun son à niveau de voix dans les silences entre deux phrases ;
  3. la narration montée, retranscrite, redonne le texte, séquence par séquence ; les passages douteux sont retranscrits à part, sur un extrait plus long ;
  4. les passages que la machine ne peut pas trancher sont donnés à l'autrice avec leur minutage, dans la vidéo ;
  5. **reprises cachées** : chaque phrase dont une prise a été écartée, ou que l'autrice a relue, est aussi retranscrite **par morceaux de deux secondes environ, coupés aux silences** de l'enregistrement brut. Sur un long extrait, la transcription lisse les accrocs : à 8:09 de la vidéo sur l'ATF 121 I 367, « ni un revue de lit… un revenu déterminé » n'apparaissait qu'en morceaux courts.
- **Relecture partielle** (demande du 25 novembre 2026, « 8:09 y a une reprise ») : quand l'autrice bute dans une phrase puis relit seulement une partie, l'alignement garde la première prise, complète mais ratée. Couper le texte de voix à la ponctuation (table `VOIX` de `sequences.py`, sans toucher au script) pour que le montage garde la relecture, puis décaler les numéros de phrase dans les scènes et dans `temps.py`. Exemples dans l'ATF 121 I 367 : 13 (« gouvernement, »), 17 (« alors : »), 38 (« bernois : »), 39 (« précis : »).
- **Contrôle du texte** (`tools/controle_texte.py`, 2 décembre 2026, ATF 123 I 296) : chaque phrase de la narration montée est retranscrite en entier, et par morceaux courts pour les phrases à prises multiples ou douteuses. Il a révélé deux reprises que l'alignement avait gardées (« Deuxième question. Que signifie la… que signifie la neutralité », « L'affaire ne s'arrête pas en Suisse. L'institutrice… L'affaire ne s'arrête pas en Suisse »). Il est lent (plus d'une heure sur 2 cœurs) : le lancer dès que le montage passe `controle_voix.py`, avant le rendu en haute définition, et attendre son résultat avant d'encoder.
- **Bégaiement sans silence** (2 décembre 2026, « 0:59 y a un stutter ») : deux prises séparées de 0,2 s seulement sont lues comme une seule phrase, et la retranscription les lisse. `controle_texte.py` signale donc aussi toute phrase 1,45 fois plus lente que la médiane (durée par caractère) : la retranscrire par morceaux et isoler la bonne prise dans sa propre zone.
- **Nouvel enregistrement complet** (4 décembre 2026, ATF 123 I 296) : avant de transcrire, mesurer le niveau, le bruit et le timbre minute par minute ; dire tout de suite à l'autrice si le timbre est stable. Les réglages propres à l'ancien enregistrement sont remis à zéro (`D296_RUPTURE` vide, `absentes` retiré, `PLUS` réajusté pour −15 à −16 LUFS). Si l'autrice dit autre chose que le script (ici la sortie : « C'est tout pour aujourd'hui. À bientôt sur L'étude du droit. »), c'est son texte : `sequences.py` est mis à jour, la différence lui est signalée, et le script reste soumis à sa validation dans la pull request.
- **Audit complet** (`tools/audit_voix.py`, demande du 4 décembre 2026) : chaque morceau entre deux silences est retranscrit seul et comparé mot à mot au texte. Il signale beaucoup de fins de mots tronquées par la machine : seuls comptent les mots **en trop** ou répétés, à vérifier en retranscrivant la phrase entière. À lancer une fois le montage stable ; une heure environ.
- **Faux départs collés** (4 décembre 2026, « 2:17 y a un stutter ») : `tools/controle_departs.py` découpe chaque phrase aux silences de 80 ms et retranscrit ce qui suit la première coupure ; si cette suite redonne à elle seule la phrase, le début est un faux départ (« Pour la direc… Pour la direction… »). Il a aussi révélé une phrase dont seule la seconde moitié avait été relue (32). **Obligatoire avant tout rendu en haute définition**, avec `controle_voix.py` ; il dure une dizaine de minutes. Le contrôle du débit ne suffit pas : un faux départ d'une seconde ne rallonge pas assez la phrase.
- **Séquence non enregistrée en fin de script** : `{"absentes": [52]}` dans `reglages.json` ; la vidéo se termine par la sortie muette (référence de l'arrêt, nom de la chaîne). Le dire à l'autrice, qui peut ajouter la phrase à la fin d'un enregistrement ; on ne synthétise jamais sa voix.
- **Un rendu partiel suffit après une retouche du montage** : comparer la durée attendue de chaque section (`temps.py`) à celle de son fichier rendu ; seules les sections dont la durée change sont rendues de nouveau (`refaire.sh`).
- Une prise ratée sans rechange : proposer de réenregistrer **la phrase d'avant, la phrase, la phrase d'après** (on ne garde que celle du milieu), ou une coupe si le sens reste complet. Pour montrer un passage, envoyer un extrait audio de l'enregistrement brut, avec des minutages en minutes et secondes, en précisant s'il s'agit de l'enregistrement ou de la vidéo.
- On ne synthétise jamais la voix de l'autrice.

### Qualité du son
- **Timbre de référence : la voix traitée de la vidéo 25** (`render/manim/atf-129-i-232/son/ref25.npy`, spectre par tiers d'octave). Chaque nouvelle voix est égalisée vers cette référence (±8 dB au plus) ; l'écart moyen visé est inférieur à 1,5 dB. À l'intérieur d'une vidéo, les parties enregistrées à des moments différents sont d'abord ramenées au même timbre.
- **Niveau** : chaque séquence au même niveau, vidéo finale entre −15 et −16 LUFS.
- **Pas de limiteur qui pompe** : monter la narration assez bas pour que le limiteur du montage ne touche presque rien (`reglages.json`, `{"niveau": -22}` pour un enregistrement faible), donner le niveau au mixage, limiteur doux sur les seules crêtes (1 % d'échantillons retouchés au plus).
- **Enregistrement plus sourd ou plus réverbéré que d'habitude** (1er décembre 2026, FR-01, « un écho et un petit grésillement ») : ne pas forcer le timbre jusqu'à la référence. Si la correction demandée dépasse 5 dB sur une bande, envoyer à l'autrice le même extrait de 30 secondes en trois réglages (correction entière, à moitié, aucune) et garder celui qu'elle choisit (`FR01_EQ`, ici 0,5). Le limiteur est **à anticipation, sans palier** (`son/egaliser.py` de FR-01) : l'ancien, par blocs de 5 ms, aplatissait les crêtes dès que le gain demandé était fort, d'où le grésillement.
- **Filtre du timbre à phase minimale** (1er décembre 2026, FR-01, écho levé à l'écoute par l'autrice) : un filtre symétrique sonne avant chaque attaque de mot dès que la correction est forte, ce qui s'entend comme un écho. Avant d'accuser la pièce, mesurer la décroissance de l'enregistrement brut et la comparer aux précédents ; puis faire écouter le même extrait avec et sans chaque étage du traitement (filtre, accélération).
- **Rythme** (« sinon c'est soporifique ») : voix accélérée de 5 % sans changer la hauteur ; silences resserrés, mais **réglés sur le sens du texte**, pas uniformes (demande du 25 novembre 2026, « comprendre la structure du texte et le flow des idées ») :
  - les séquences sont groupées en **blocs d'idées** (`BLOCS` dans `temps.py`) : 0,6 s entre deux séquences d'un même bloc, 1 s avant une séquence qui ouvre un bloc, 1 s avant un carton de partie ; 0,38 s entre deux phrases d'une séquence ;
  - 0,9 s avant une séquence qui change de direction (« Pourtant », « Or », « Mais », « Surtout », « Autrement dit ») ;
  - **les indications de marge de l'autrice sont appliquées** (« pause avant la question », « silence après… », « détacher les 2 idées ») : entre deux phrases, à la durée voulue ; dans une phrase, seulement là où la voix s'arrête déjà, pour ne jamais couper un mot ;
  - environ 1 s après une question qui ouvre une partie ; les énumérations restent enchaînées ; une pause de réflexion (2,2 s) après la question finale ;
  - **une question qui clôt les faits ou une partie se détache** (demande du 25 novembre 2026, « une petite pause avant “Est-ce juridiquement possible ?” ») : environ 1,1 s avant, 1,2 s après ;
  - **tout silence de plus d'une demi-seconde à l'intérieur d'une phrase** (souffle, jonction entre deux morceaux de prise, reprise abandonnée) est ramené à 0,35 s ;
  - pendant une pause voulue, l'image se pose : rien de nouveau n'apparaît.
- **Enregistrement faible, pièce et bruit de fond qui remontent** (2 décembre 2026, ATF 123 I 296, « passablement d'écho », puis « 4, mais il y a encore des bruits parasites derrière ») : un enregistrement à −37 LUFS (téléphone loin de la bouche) laisse entendre la pièce une fois mis au niveau. `son/nettoyer.py` passe avant l'égalisation : réverbération réduite (WPE), queues de mots abaissées, bruit de fond soustrait d'après les silences de l'enregistrement **brut** (le montage ferme une porte dans les silences : le bruit n'y est plus, mais il reste derrière la voix). Toujours faire choisir l'autrice sur des extraits du même passage, un par étage du traitement, enregistrement brut compris ; remesurer le niveau après nettoyage (il baisse d'environ 1,5 dB). Lui rappeler qu'un téléphone plus près de la bouche règle le problème à la source.
- **Rupture de timbre au milieu d'un enregistrement** (2 décembre 2026, ATF 123 I 296, « un énorme changement de son à 2:31 ») : quand l'autrice s'interrompt puis reprend, le téléphone n'est plus au même endroit (ici, 12 dB d'aigus en moins à partir de la phrase 13.3). **Avant tout rendu, mesurer le timbre séquence par séquence** (rapport aigus/médiums des trames de voix) et chercher une marche de plus de 5 dB ; la situer phrase par phrase. Les deux parties sont ramenées au même timbre avant l'égalisation, chacune faisant la moitié du chemin (`D296_RUPTURE` dans `son/egaliser.py`), puis on remesure autour du raccord et on envoie l'extrait à l'autrice.
- **La chaîne s'arrête si le son échoue** (2 décembre 2026) : un bruitage inconnu de `mix.py` a fait échouer le mixage, et l'encodage a repris une ancienne piste. `tout.sh` efface `mix.wav` avant de le refaire et s'arrête en cas d'échec ; lire `mix.log` avant de mesurer le niveau.
- **Bruitages** discrets (mixés à 0,22) ; jamais de son strident (le « zip » est banni, remplacé par un souffle).
- Dire ce que la mesure montre, et rappeler que le résultat ne peut pas être écouté par l'agent : c'est l'oreille de l'autrice qui tranche.

## 4. L'image

### Principes
- Style rouge : fond rouge de la marque, formes crème et encre, **des icônes en couleur** (voir la palette).
- **Chaque phrase fait apparaître ou bouger quelque chose.** Aucun écran vide plus d'une seconde et demie, aucun plan fixe de plus de quatre secondes.
- **La narration est en images jusqu'à la fin.** Les séquences de portée, de droit actuel, de synthèse et la question finale sont des petites scènes avec personnages, pas des listes de texte.
- Jamais plus de douze mots affichés à la fois, hors texte d'article.
- Rien ne sort du cadre, rien ne se chevauche : contrôler chaque section sur une planche-contact avant le rendu final, puis des images de la vidéo finale.
- **Une image se comprend sans la voix** (demandes du 25 novembre 2026, « c'est quoi les prestations sociales imagées ? », « c'est quoi le truc bleu clair ? », « c'est quoi ce câble ? ») : pas de métaphore abstraite (barres pour des prestations, bouclier pour un droit, trait fin pour désigner). Des objets concrets et des personnages en action. Quand l'autrice demande « c'est quoi ? », l'image est à refaire, et son remplaçant devient un standard (tableau des institutions ci-dessous).
- **Une distinction juridique se montre en deux vignettes côte à côte** (« image et illustration pauvres ») : ce qui suffit et ce qui ne suffit pas, chacun dans son cadre avec ses personnages ou ses objets en action, coche verte d'un côté, croix rouge de l'autre. Jamais une liste à cocher seule.
- **Une rangée d'icônes reçoit le même traitement** (« pourquoi il n'y a que la liberté de réunion en couleur ? ») : toutes en couleur. Une seule icône en couleur parmi des icônes crème se lit comme une mise en évidence.

### Personnages : toujours un visage, toujours une réaction
| Personnage | Dessin | Brique |
| --- | --- | --- |
| Personne qui demande la naturalisation (ou requérante) | robe d'une couleur fixe par personnage | `candidat` |
| Personne naturalisée | une croix suisse apparaît sur son maillot ; la personne refusée n'a rien et son visage est triste | `maillot_ch` |
| Corps électoral | maillot aux couleurs du canton (Zurich : bleu et blanc), drapeau du canton et drapeau suisse à côté du groupe | `electeurs(..., drapeaux=True)`, `colorer_foule` |
| Juge | robe noire, rabat blanc, toque | `juge` |
| Agent de l'administration | silhouette claire, col sombre ; à un guichet, enseigne au nom de l'autorité (« Commune ») et drapeau du canton nommé à côté | `agent`, `guichet` |
| Membre d'un gouvernement cantonal | silhouette claire, **écharpe aux couleurs héraldiques du canton** (Berne : noir et rouge), drapeau du canton et drapeau suisse à côté | `membre_be` (modèle pour les autres cantons) |
| Parti politique | trois militants à écharpe derrière une banderole à son nom, jamais le logo | `parti`, `militant` |
| La Terre (climat) | varie selon le récit : contente, inquiète, malade (poche de glace et thermomètre médical sur le front), chaude | `terre` |

- **Le personnage principal est sympathique, mais son visage suit le récit** (demandes des 2 et 4 décembre 2026, « on veut qu'elle soit sympathique », puis « la dame au voile sourit tout le temps ») : bouche au trait fin, joues roses, jamais de sourcils froncés ni de bouche de travers. Elle sourit quand tout va bien (elle enseigne, aucune plainte) ; au repos la bouche est presque droite ; décidée, droite ; quand elle perd, les coins tombent un peu et les sourcils se lèvent au milieu ; perplexe, un sourcil levé. Dans les scènes d'explication, elle est au repos, pas souriante (`b.sympa = True`, `visage` dans `render/manim/atf-123-i-296-dahlab/base.py`). Les bouches sont au trait, jamais remplies. La miniature est refaite quand le visage change.
- **Les femmes et les filles ont des cheveux** (demande du 4 décembre 2026, « donne des cheveux aux femmes à partir de maintenant dans les vidéos ») : toute silhouette féminine reçoit une chevelure (`cheveux`, appelée d'office par `_bh(femme=True)`), dessinée devant la tête sans toucher au visage ; couleur et style (long, carré, chignon, couettes) tournent d'un personnage à l'autre, et restent fixes pour un personnage qui revient. Un foulard couvre les cheveux ; un chapeau les laisse voir. Les agentes de l'administration sont dessinées en femmes (`agent(femme=True)`) quand le script dit « l'inspectrice », « la directrice ». Dans un groupe, une personne sur deux est une femme.
- **Émotions cohérentes avec le récit** : à chaque décision, les personnages concernés réagissent (content et petit saut quand on gagne, triste quand on perd, surpris devant un coup de théâtre, perplexe devant une question ouverte, muet pour un vote secret). Un personnage suit son affaire d'une instance à l'autre et change de visage à chaque étape.
- **Les personnages interagissent avec le texte** : le juge montre du doigt le passage de l'article, la requérante parle, l'agent examine le dossier à la loupe, les électeurs reçoivent l'information.
- **Montrer du doigt, jamais de « câble »** (demande du 25 novembre 2026) : quand un personnage désigne quelque chose, il tend le bras et une flèche ambre courte et épaisse se pose juste devant la cible. Plus de trait fin tiré du personnage jusqu'à la cible : il se lit comme un câble. Brique : `baguette` (le nom est resté, le dessin a changé).
- **Les objets passent de main en main** (demande du 25 novembre 2026, « plus d'images pour illustrer et plus d'interactions illustratives ») : l'autorité *remet* sa décision (elle part de la main de l'agent et arrive devant les intéressés), le tampon *s'abat* sur la feuille, les documents de voyage sont *tendus*, la barrière *se lève* pour laisser passer, l'aide (colis, assiette, pièce) est *donnée* par l'État à la personne, les votants *glissent* leur bulletin dans l'urne, le juge *épingle* les cartes et *suit* les critères à la loupe. Une scène où un objet apparaît seul est à revoir : qui le donne, qui le reçoit ? Briques : `main_de`, `bras_tendu`, `donner`, `tamponner`, `ouvrir_barriere`, `valise` (`render/manim/atf-121-i-367/base.py`).
- **Davantage d'interactions** (demande du 4 décembre 2026, « un peu plus d'interaction avec des objets, personnes ») : qui donne tend le bras (`bras_tendu`) ; l'enseignante montre le tableau et des élèves lèvent la main (`main_levee`) ; un juge désigne l'article ou l'objet dont on parle (`baguette`) ; chaque partie pose elle-même son intérêt sur la balance (`FadeIn(..., target_position=main_de(p))`) ; un groupe réagit par un petit saut ; les personnes dont on parle apparaissent à côté de la ligne qui les nomme (parents, élèves).
- **Chaque séquence a au moins une interaction** entre deux personnages, ou entre un personnage et un objet ; les personnages concernés réagissent ensuite (soulagés, tristes, ils reculent, ils se serrent autour d'un cœur).
- **Tout personnage à l'écran a un rôle lisible** : une étiquette sous lui (« Une autorité », « Tribunal fédéral ») ou une action claire. Jamais de silhouette posée là sans raison (« pourquoi il y a un bonhomme tout seul en haut à droite ? » : un personnage debout sur un socle, sans action, a été retiré), jamais d'étiquette ou de tampon par-dessus un personnage. Quand une instance « répond », c'est son personnage qui apparaît (un juge pour le Tribunal fédéral), pas une étiquette seule.

### Cantons et drapeaux
- Les couleurs d'un canton sont réservées à son identité (maillots des électeurs, drapeau). **Les objets génériques restent neutres** : le bandeau de l'urne est menthe, pas bleu, pour ne pas être lu comme zurichois ou lucernois.
- Deux cantons peuvent avoir les mêmes couleurs (Zurich et Lucerne : bleu et blanc). Dès que deux cantons sont comparés, chaque drapeau porte le nom du canton à côté (`drapeau_nomme`).
- Chaque drapeau est vérifié sur une source avant d'être dessiné. Zurich : tranché, bleu côté hampe en bas, blanc en haut au vent (`drapeau_zh`). Lucerne : coupé, blanc en haut, bleu en bas (`drapeau_lu`). Berne : champ rouge, bande d'or de l'angle haut côté hampe vers l'angle bas, ours noir qui monte vers la hampe, langue et griffes rouges ; drapeau carré ; couleurs héraldiques rouge et noir (`drapeau_be`, `drapeaux_be_ch` ; source : Flags of the World). Une commune (Emmen) est située par le drapeau de son canton, nommé.
- **Le spectateur sait toujours dans quel canton l'affaire a commencé** (demande du 25 novembre 2026, « faut que les gens savent que c'est un arrêt qui a débuté à Berne ») : drapeau du canton, nommé, à côté de chaque autorité cantonale ou communale (guichet de la commune, gouvernement, constitution et loi cantonales, carte), et écharpe aux couleurs du canton pour le membre du gouvernement.

### Institutions, textes et décisions
| Élément | Dessin | Brique |
| --- | --- | --- |
| Parlement | hémicycle et tribune | `ic_parlement` |
| Autorité de surveillance, conseil | membres à une table | `ic_district` |
| Gouvernement cantonal | hôtel du gouvernement, drapeau | `ic_gouvernement` |
| Tribunal fédéral | temple à colonnes | `tribunal`, `ic_tf` |
| Cour de Strasbourg | bâtiment à deux tours rondes, sans étoiles ; « Conseil de l'Europe : 46 États, dont la Suisse » une fois | `cour` |
| Parcours de procédure | une carte illustrée par instance, avec date et décision | `station` |
| Constitution fédérale | cahier clair, bandeau sombre, croix suisse | `constit` |
| Loi fédérale hors code | livret crème, bandeau sombre, croix suisse | `loi` |
| Code (CO, CC, CP) | livre jaune | `code` |
| Traité | couverture bleu nuit et or, emblème (balance pour la Convention) | `traite` |
| Article cité | page avec son texte exact ; le passage dit est encadré au moment où il est dit | `page`, `cadre_autour` |
| Droit fondamental | carte avec une image qui porte l'émotion : arbre pour la vie, foyer pour la vie privée et familiale, fiche sous cadenas pour les données | `carte_droit`, `icone_vie`, `icone_foyer`, `donnees` |
| **Décision** | feuille à en-tête (« DÉCISION », « ARRÊT DU TRIBUNAL FÉDÉRAL »), dispositif en tampon vert ou rouge, sceau à ruban | `decision`, `arret_tf`, `verdict` |
| Initiative, acte invalidé | page, tampon « INVALIDE » | `initiative`, `tampon` |
| **Demande** (d'une personne à une autorité) | formulaire crème à en-tête ambre « DEMANDE », objet en dessous (« de réintégration »), cases, ligne de signature, stylo | `demande` |
| **Statut de réfugié** | une personne et sa valise, à l'abri sous le toit de l'État d'accueil (drapeau au faîte) ; étiquette « Réfugiés reconnus en Suisse » | `icone_refugie`, `toit` |
| **Protection d'un État** | un toit, le drapeau de l'État au faîte ; ambre pour la Suisse, gris pour l'État quitté | `toit` |
| **Protection d'un droit** (minimum vital, garantie) | parapluie ambre ouvert au-dessus des personnes protégées ; pastille « ? » quand la question est ouverte. Remplace le bouclier, mal compris | `parapluie` |
| Prestations sociales | étagère : en haut l'argent, l'aide en nature, le dossier ; en bas manger, se vêtir, un abri ; trait du seuil indispensable | `besoins`, `piece`, `colis`, `assiette`, `habit`, `abri` |
| Dossier d'une personne | chemise ambre à onglet, feuille à en-tête, portrait agrafé ; les rubriques apparaissent une à une | `fiche` (dossier du candidat), `dossier` (petite icône) |

### Palette des icônes
Dossier ambre, cadenas doré, loupe à verre bleu, urne à bandeau menthe, fenêtres éclairées, passeport rouge à croix blanche, pastille verte pour oui, croix rouge pour non, pastille ambre pour une question ouverte, robes menthe, ambre, lilas et ciel.

## 5. Le texte du bas et les sous-titres

- Une ligne à la fois, **42 caractères au plus**, coupée de préférence après une ponctuation, **jamais sur un petit mot** (« à la », « de », « qui »), jamais avec une ponctuation en tête de ligne.
- **Pas d'effet karaoké** (demande du 25 novembre 2026) : chaque ligne s'affiche entière, en même temps que la voix, sans surlignage mot à mot. Les instants des mots servent seulement à faire commencer et finir chaque ligne au bon moment (`ass.py`).
- Chiffres arabes pour les dates, les articles et les nombres ; orthographe et tournures du texte de l'autrice.
- Le fichier `.srt` livré est le même découpage.

## 6. Contrôles avant de livrer

| Contrôle | Seuil |
| --- | --- |
| Coupes de montage | aucune ne mord sur un passage voisin ; chaque coupe tombe dans un silence de l'enregistrement brut (`controle_voix.py`, point 1 bis), sinon une syllabe est tranchée |
| Silences | aucun son à niveau de voix entre deux phrases |
| Texte | retranscription conforme, passages douteux listés avec leur minutage |
| Reprises | phrases à prises multiples retranscrites par morceaux courts : aucun mot ni groupe de mots répété |
| Images | aucune métaphore abstraite, aucune icône seule en couleur dans une rangée, aucun personnage sans rôle |
| Calage son-image | écart constant d'un bout à l'autre (0,13 à 0,16 s) |
| Niveau | −15 à −16 LUFS |
| Timbre | écart moyen à la référence inférieur à 1,5 dB |
| Scènes | aucun « DEPASSEMENT », aucun « MOT INTROUVABLE » dans les journaux de rendu. La machine écrit parfois un mot autrement (accord, nom propre) : `W()` prend alors le mot le plus proche ; un nom propre se repère par son début (« mor » pour Morsang) |
| Planches | planche-contact de chaque section, images de la vidéo finale aux endroits modifiés |
| Chevauchements | **avant toute livraison, version muette comprise** : la vidéo entière est relue sur planches-contact (une image toutes les trois secondes), puis les images douteuses sont agrandies. Aucun objet, tampon, étiquette ou loupe sur un personnage, un texte ou une autre étiquette ; rien de coupé par le bord (une étiquette placée « à droite de » un groupe large sort vite du cadre : regarder les bords de chaque image). À refaire après le recalage sur la voix, qui déplace les apparitions (demande du 1er décembre 2026) |
| Images sensibles | religion, origine, politique : répertoire minuté remis à l'autrice ; aucun symbole ni insigne sur un personnage |
| Emblèmes sur les livres | l'emblème tient au-dessus du titre (contrôle dans `traite`) |
| Chapitres | recalculés à chaque changement de durée, dix secondes au moins entre deux |

## 7. Miniature, kit de publication, fiche

- **Miniature** : **une idée différente pour chaque vidéo**, jamais le gabarit de la précédente. Ce qui reste commun : les couleurs de la marque, un seul objet ou une seule idée, peu de mots et très gros, lisible en tout petit, sobre, exacte en droit, les références en bas. Exemples : Aînées, deux panneaux « NON. » / « OUI. » avec la Terre sur la couture (Tribunal fédéral en rouge, Strasbourg en brun) ; Zurich, un bulletin de vote « Peut-elle devenir suisse ? » frappé du tampon « INVALIDE ». Source : une page HTML photographiée (`miniature/m.html`).
- **Kit** (`publication.md`) : trois titres, description, chapitres, sources avec liens Fedlex et bger, ce que disent les articles, réponse à la question finale, commentaire à épingler, mots-clés, réglages, points à vérifier avant de publier. Mention de la licence CC BY-SA 4.0 et de la voix humaine.
- **Fiche de cours** : deux pages au plus, tirée du texte du script.
- Fichiers livrés avec un numéro de version dans le nom ; une version « légère » pour regarder, la version 1080p pour YouTube.

## 8. Série « Les grands arrêts français » (droit étranger)

Ouverte le 26 novembre 2026 avec FR-01, Morsang-sur-Orge. Tout ce qui précède s'applique, avec ces différences :

- **Numérotation et dossiers** : FR-01, FR-02… ; `scripts/arrets-francais/fr-NN-<slug>/`. Le script de l'autrice est découpé en **actes** (I · Le paradoxe, II · La bataille…) : ils figurent en marge du PDF et du Word (`ACTES` dans `sequences.py`) et servent de repères de montage, jamais de sous-titres à l'écran.
- **Sources** : l'arrêt sur ArianeWeb, la base du Conseil d'État (conseil-etat.fr, lisible avec le navigateur intégré), au lieu de bger.ch ; les codes sur **Légifrance**, au lieu de Fedlex. Légifrance oppose une vérification de sécurité au navigateur de l'agent : elle n'est jamais contournée ; le texte est vérifié par la citation qu'en fait l'arrêt, et la relecture sur Légifrance est laissée à l'autrice dans l'audit. Pour un article abrogé (Code des communes), citer aussi l'article qui le reprend aujourd'hui (Code général des collectivités territoriales), sans dire que l'arrêt l'applique.
- **Droit étranger signalé** : la vidéo dit dès l'accueil que l'arrêt est français et situe l'institution (« le Conseil d'État, la plus haute juridiction administrative française ») ; elle ne transpose jamais la règle au droit suisse.
- **Personnes nommées dans l'arrêt publié** (demande du 26 novembre 2026) : nommées une seule fois, ensuite par leur rôle (« le participant »). Les sociétés restent nommées.
- **Style visuel** (demande du 26 novembre 2026, « on passe au bleu drapeau français ») : fond **bleu du drapeau français**, `#000091`, la nuance foncée remise sur le drapeau de l'Élysée depuis juillet 2020 (à confirmer sur la charte de l'État avant le premier rendu). Mêmes formes crème et encre, mêmes icônes en couleur, mêmes personnages ; le rouge reste réservé aux croix « non » et aux liaisons du script.
- **Nombres dans le texte de voix** : à la manière romande de l'autrice (« nonante »), puisque c'est elle qui lit ; le texte de voix ne sert qu'à l'alignement.
- **Production muette d'abord** (demande du 26 novembre 2026, « commence la production muette ») : dès que le script est validé, les images sont produites sur des instants estimés (2,8 mots par seconde, débit mesuré de l'autrice ; `FR01_TIMINGS`), avec le texte du bas et une piste silencieuse (`muet.sh`). Après l'enregistrement, on recale sur les vrais instants sans redessiner.
- **Briques de la série** (`render/manim/fr-01-morsang-sur-orge/base.py`, section « FRANCE ») :

| Élément | Dessin | Brique |
| --- | --- | --- |
| Drapeau français | bandes verticales bleu, blanc, rouge, bleu côté hampe, liseré crème (sinon le bleu se perd sur le fond) | `drapeau_fr` |
| Maire | silhouette claire, écharpe tricolore de l'épaule droite au côté gauche, bleu près du col, glands dorés (CGCT, art. D. 2122-4) | `maire`, `echarpe_fr` |
| Mairie | façade crème, horloge au fronton, enseigne « MAIRIE », drapeau tricolore | `mairie` |
| Juridiction administrative | façade à colonnes, drapeau tricolore, nom en pastille | `palais` |
| Conseil d'État | longue façade à arcades sur deux niveaux (Palais-Royal), fronton, drapeau | `conseil_etat` |
| Code français | livre bleu clair, ruban tricolore ; pas de couverture d'éditeur | `code_fr` |
| Ordre public | cadre titré « ORDRE PUBLIC », une tuile crème par composante ; la dignité est une tuile ambre qui vient s'y ajouter | `ordre_public`, `tuile_dignite`, `tuile` |
| Pesée de deux intérêts | balance ; le plateau le plus lourd descend | `balance`, `pencher` |
| Argent | pièce « F » (francs français avant 2002), billets avec leur montant | `piece_fr`, `billets` |
| Carte | France métropolitaine (Natural Earth), la Suisse en repère ; loupe pour situer une commune près de Paris | `carte_france`, `projette` |
| Distinction juridique | deux vignettes ; neutres (pastille ambre) quand la vidéo ne tranche pas | `vignette` |

## 9. Ce qui est automatisé, et où

- Briques graphiques : `render/manim/atf-129-i-232/base.py`, section « STANDARDS GRANDS ARRÊTS », et `render/manim/atf-121-i-367/base.py` (Berne, membre du gouvernement, guichet, demande, réfugié, toit, parapluie, étagère des prestations, geste de désigner, objets donnés de main en main). À extraire dans `render/manim/commun/` à la prochaine vidéo, sans changer les noms.
- ATF 123 I 296 (`render/manim/atf-123-i-296-dahlab/base.py`) : institutrice et élève avec foulard, chapeau et écharpe, enfants, tableau noir, école nommée, drapeaux de Genève et de Saint-Gall, lettre, journal, pétition, couvre-chef interdit, carte de question, `sursaut` (aucun plan fixe de plus de quatre secondes).
- Texte du bas et sous-titres : `srt.py`, `ass.py`.
- Son : `son/egaliser.py` (timbre de référence, niveau, limiteur doux), `son/mix.py` (rythme, bruitages).
- Contrôles de la voix : `tools/controle_voix.py` (coupes, silences, niveau, timbre), `tools/controle_departs.py` (faux départs collés) et `tools/controle_texte.py` (texte, reprises cachées).
- Chaîne complète : `tout.sh <version>` ; `tout.sh <version> son` pour ne refaire que le son et l'encodage. Ne jamais lancer deux `tout.sh` en même temps : ils écrivent dans les mêmes fichiers.
- Kit de publication : `kit_maj.py <publication.md> <version> <durée>` recalcule chapitres, durée, écran de fin et points d'écoute (`render/manim/atf-121-i-367/`).

Toute nouvelle demande récurrente de l'autrice est ajoutée ici le jour même, avec la brique ou le contrôle qui l'applique.
- Reprise par une autre session ou un autre modèle : `docs/passation-grands-arrets.md` (état des pull requests, chaîne de production, chemins à adapter, erreurs à surveiller) ; outils `tools/transcrire_secours.py` et `tools/extrait_audio.py`.

## 10. Vidéos généralistes de droit constitutionnel

Normes fixées par l'autrice les 4 et 5 décembre 2026 sur l'épisode 01 (« L'initiative populaire »). Elles s'appliquent d'office à toutes les vidéos généralistes suivantes (épisode 02, « Le référendum », et après). Les sections 1 à 7 restent valables, sauf sur les points ci-dessous.

### Script
- **Accroche sans date** : la vidéo ne s'ouvre jamais sur une date (« une introduction catchy qui ne donne pas l'impression que la vidéo est périmée »). L'exemple daté vient après l'accroche.
- **« Bienvenue sur L'étude du droit »** après l'accroche, avant l'annonce du plan.
- **Promotion des fiches** uniquement dans la conclusion.
- Passages numérotés conservés ; phrases longues scindées ; peu de numéros d'articles dans la narration ; correction du cas pratique rédigée pour la description.

### Son
- **Voix à sa vitesse réelle** : pas d'accélération (`temps.py`, `K = 1.0`), silences à peine resserrés (0,55 à 1,25 s). Une vidéo de 14 minutes ne pose pas de problème.
- **Aucun traitement de la voix au-delà de la mise à niveau** : pas de nettoyage (il changeait les « s » en « ch »), pas d'égalisation (« un grésillement ou un truc flou », « la version originale est plus claire »). `tout.sh` : `D296_NETTOYAGE=0`, `D296_EQ=0`. On ne monte pas plus fort si le limiteur doit retoucher plus de 1 % du son (épisode 01 : −16,8 LUFS).
- Ces étages ne se rallument que pour un enregistrement très faible ou très réverbéré, et **toujours après écoute par l'autrice du même extrait à chaque étage**, enregistrement brut compris. Les mesures de spectre ne suffisent pas.
- **Marque sonore** sur le logo (`son/mix.py`, son « marque »), à l'accroche et à la fin.

### Image
- **Jamais d'ouverture muette.** L'effet d'entrée se joue sur les premiers mots, puis coupe franche vers la scène. Épisode 01 : fond uni, le seul contour de la Suisse (`contour_ch`), traversé en une demi-seconde sur « En Suisse », zoom centré sur le milieu du pays.
- **Logo** après l'accroche, juste avant « Bienvenue sur L'étude du droit », et à la fin.
- **Constitution fédérale** : couverture rouge semée de petites croix suisses, titre blanc, à la manière de la brochure de la Chancellerie (`constit`). Dessin de la chaîne, pas une reproduction.
- **Feuille fédérale** : son propre dessin de journal officiel (`feuille_federale`).
- **Traité** : toujours l'icône du traité (`traite`), jamais une feuille.
- **Protection** : le parapluie (`parapluie`), jamais le bouclier.
- **Pouce, abonnement, cloche** : des icônes dessinées par la chaîne (`pouce`, `bouton_abo`, `cloche`), pas des tuiles de texte. Le pouce est un aplat bleu, sans contour (la première version, à gros traits, a été jugée « très moche »). **Dès l'épisode 02, sans la pastille crème autour** (« bien mieux, mais pour la prochaine vidéo sans le blanc autour ») : `pouce()` la retire par défaut ; seul l'épisode 01 la garde.
- **Choix d'image sensibles** (origine, politique, religion, couples) soumis à l'autrice avant tout rendu. Épisode 01 : personne étrangère = personnage comme les autres, carte « permis de séjour », signature grisée ; votation = bulletin et chiffres officiels, sans personnage ni slogan.

### Contrôles avant tout rendu en haute définition
- **Cadrage** : zéro ligne « HORS CADRE » dans les journaux (`_cadre_controle`, `briques.py`). Tout tient dans l'image la plus serrée et au-dessus du fil du bas.
- **Chevauchements** : lignes « CHEVAUCHEMENT » regardées une à une (`_chevauchements`) ; un tampon sur une feuille est voulu.
- Ce que les contrôles ne voient pas, à chercher à l'œil sur les planches : un cadre de mise en évidence qui touche un titre, une étiquette posée sur un trait, un manche ou un objet sur un autre objet.
- Après une correction, dire ce qui a été revu à l'image et ce qui ne l'a pas été.

Socle à reprendre : `render/manim/dc-01-initiative-populaire/` (`briques.py`, `temps.py`, `tout.sh`, `son/`).


### Ajouts du 5 décembre 2026 (épisode 02, le référendum)

- **Plus d'illustrations et d'interactions** (« j'aimerai plus d'illustrations et d'interactions ») : pas d'écran fait de phrases posées. Les personnages agissent (ils vont signer, portent les listes, glissent leur bulletin dans l'urne), les objets bougent (compteur de signatures qui monte, cantons qui se colorent sur la carte, enveloppes de vote), et les passages techniques sont des frises ou des schémas, pas des colonnes de texte. Briques : `glisser_bulletins`, `tracer_signatures`, `compteur_anime`, `colorer_cantons`, `pile_listes`, `calendrier_jours`.
- **Signatures** (« les signatures sont chelous ») : une signature se trace (`tracer_signatures`) ; ne jamais la faire apparaître par `set_opacity(1)`, qui remplit le trait.
- **Bruitages** (« 4:50 y a un grésillement sonore louche ») : le bruit de fermeture éclair (`zip`), déjà banni à la section 3, avait été repris par erreur ; il est retiré des scènes et remplacé par un son court (`hop`). Avant tout rendu : `grep zip` sur les scènes doit ne rien trouver.
- **Une question se voit** (« 6:55 c'est une question ») : quand la voix pose une question, elle s'affiche en carton de question, avec des points d'interrogation sur les éléments concernés, puis la réponse.
- **Chaque type d'acte a son dessin** (« icônes spéciales pour décision, ordonnance et jugement ») : `decision_admin`, `ordonnance`, `jugement` ; un acte exclu porte une pastille rouge dans le coin (`pastille_non`), pas une croix qui cache le dessin.
- **Mariage pour tous** (choix de l'autrice) : alliances entrelacées et trois couples de bonhommes (`alliances`, `couples`), sans symbole.
- **Du concret, pas des icônes abstraites** (« c'est déjà bien mais un peu abstrait encore », « qualité méga pro, genre un mec de Harvard bon en pédagogie », choix « C ») : on suit **trois citoyens récurrents** (`trio`, toujours menthe, ambre, lilas), **la même loi comme un objet** (`la_loi`), et **la carte du parcours** reste en haut de l'écran pendant les parties qui déroulent une procédure (`parcours`, cadre ambre sur l'étape en cours : Parlement, Publication, Signatures, Chancellerie, Votation, En vigueur). Les tuiles de texte seul sont remplacées par des cartes illustrées (`carte_icone`).
- **Aucun début de phrase sur un écran vide** : dès le premier mot d'une phrase, quelque chose est à l'écran ; ne pas attendre le mot-clé de la fin de la phrase pour montrer le premier dessin.
- **Relecture** : la vidéo entière sur planches, une image toutes les trois secondes, avant de livrer (section 6). Une image toutes les neuf secondes ne suffit pas (« pourquoi une image toutes les 9 secondes ? »).
- **Ne jamais lancer deux rendus en même temps quand un texte nouveau apparaît dans les deux** : le cache des textes (`/tmp/…/texts`) reçoit un fichier vide et les rendus suivants échouent (« ParseError ») ; supprimer les `.svg` de taille nulle.
- **Deux notions voisines se distinguent par un schéma, pas par une phrase** (6 décembre 2026, « il est ardu de comprendre la différence entre référendum obligatoire et initiative populaire ») : l'initiative, c'est *qui propose* ; le référendum obligatoire, c'est *le vote automatique* qui suit toute modification de la Constitution (art. 140 al. 1 let. a Cst.). Schéma en entonnoir : deux entrées (le Parlement, des citoyens par initiative), une seule sortie (le vote du peuple et des cantons). À l'audit du script, vérifier que chaque paire de notions proches est comparée explicitement, et proposer la phrase qui manque avant l'enregistrement.

### Ajouts du 6 décembre 2026 (droits fondamentaux, épisode 01 : l'article 36)

- **L'autrice ne regarde que des vidéos terminées** (« je veux regarder que les vidéos complètes ») : aucune étape intermédiaire ne lui est envoyée, ni narration montée seule, ni section, ni planche. L'agent tranche lui-même les détails, les consigne dans le kit de publication, et livre la vidéo complète avec la seule liste de ce que la machine n'a pas pu juger. Restent à part : les corrections de droit, et tout ce qui ne se défait pas.
- **Le fil de l'analyse reste à l'écran** : quand la vidéo déroule une grille de contrôle (les quatre conditions de l'article 36), la grille tient en haut de l'écran (`rail`), le cadre ambre suit la condition traitée, et le résultat s'y inscrit (coche verte, croix, pastille ambre quand le tribunal ne tranche pas). Sous-étapes : `sousrail` (aptitude, nécessité, pesée des intérêts).
- **Une pesée d'intérêts se montre sur une balance, avec des poids lisibles** (`balance`, `tuile_poids`) : texte des poids à 19 points au moins, jamais réduit pour tenir dans le plateau ; les petites illustrations restent dans les marges.
- **Le sigle d'une loi n'apparaît à l'écran que si la loi a été ouverte sur Fedlex** : sinon, la loi est nommée comme dans le script (« Routes nationales », « Circulation routière »), sans sigle ni numéro.
- **Manifestation, cortège, parti** : banderole sans slogan ni sigle (`manif`, `banderole`), organisation requérante jamais nommée ; course cycliste sans marque ni dossard (`cycliste`) ; ville d'un cas d'école sans drapeau ni armoiries (`hotel_de_ville`).
- **Garanties absolues** (interdiction de la torture) : le texte de l'article et un cadenas ; aucune représentation de l'acte.
- **Faux départ au début d'une phrase** : `tools/controle_departs.py` l'a trouvé (« En juill… En juillet 2023 ») alors que la retranscription de la phrase entière le lissait ; le faux départ va dans une zone à part de `transcription.json` (numéro 100000 + zone), avec une ligne dans `corrections_a_la_main`, puis `alignement.py` est relancé avant tout rendu.
- **Un seul rendu à la fois, sans exception** : `tout.sh` rend désormais les sections l'une après l'autre.


### Ajouts du 7 décembre 2026 (droit constitutionnel, épisode 03 : le Conseil fédéral ; premiers shorts)

- **Partis politiques** : jamais de logo ni de couleur de parti. Sièges et bonhommes de couleurs neutres, qui ne sont celles d'aucun parti, nom en toutes lettres ; un parti que le script ne nomme pas n'est pas nommé à l'écran (`rang`, `sieges`, `conseil`).
- **Personnalités politiques nommées par le script** : un bonhomme de la série, sans ressemblance ni photo, une étiquette de nom, aucune mention de parti (`membre`).
- **Une procédure par étapes garde sa carte en haut de l'écran** (`poser_parcours`, `etapes`) : l'étape en cours est encadrée, les étapes faites sont cochées.
- **Un exemple chiffré se joue sur des barres avec le seuil tracé** (`barre_voix`, `seuil`) : les totaux sont contrôlés dans l'audit avant le rendu, et les nombres à l'écran sont ceux du script, jamais des nombres ajoutés.
- **`vider` garde un élément par mot-clé** : `self.vider(t, garder=(titre,))`. Passé en position, l'élément disparaît ; avant tout rendu en haute définition, `grep -n "self.vider(.*, [a-z0-9]*, rt" s_*.py` ne doit rien trouver.
- **Un dessin ajouté tard se contrôle comme les autres** : relire le journal du rendu (`HORS CADRE`) après chaque retouche, même pour un seul objet.
- **Shorts tirés des vidéos livrées** (`tools/short_extrait.py`, liste dans `render/shorts/liste.json`) : l'extrait est repris tel quel, image et voix déjà validées ; seule l'accroche est propre au short et elle ne dit rien de plus que le script, avec ses mots. Un short commence sur une phrase entière et finit sur une phrase entière ou sur la question de l'ouverture ; il ne finit jamais sur un écran vide (option `fige`). Le droit étranger est annoncé dans l'accroche (« France, 1995 »). Un montage de plusieurs passages n'est gardé que si chaque raccord tombe entre deux phrases et que le sens reste exact sans les phrases retirées. Niveau sonore mesuré sur chaque fichier. Les coupes partent des sous-titres puis sont posées au creux de silence le plus proche (`render/shorts/nouveaux.py`) ; la toute première image de chaque short est contrôlée (un extrait qui ne part pas du début de la vidéo affichait une image sombre : `setpts` sur chaque segment). **En-tête** (demande du 7 décembre 2026, « le logo à côté du nom et plus d'espace entre la marque et le titre ») : le symbole de la marque à gauche du nom, en blanc (`marque`, `symbole` dans `tools/short_extrait.py`, géométrie de `docs/marque/symbole.svg`), puis un vide net avant l'accroche ; une accroche de trois lignes est composée plus petit pour garder ce vide, et aucune ligne ne touche le bord. **Shorts dessinés pour le vertical** (demande du 8 décembre 2026, « des shorts from scratch designés pour TikTok et Insta ») : la voix reste celle de la vidéo validée, seule l'image est redessinée dans une scène de 1080 × 1000 points (`render/shorts/natif/`, modèle `qui_elit.py`) ; aucun texte sous 38 points, des cartes sur toute la largeur avec le dessin à gauche et le texte à droite, une pastille rouge dans le coin pour « non » ; **la première image est la couverture** : le nombre ou le mot fort en très grand et la question, présents dès l'image 0. Pas de bandeau de renvoi vers YouTube sur TikTok et Instagram. **Carnet de shorts** (même demande, « quand tu produis et que tu vois des éléments très bons pour des shorts, tu mets de côté et tu prends note ») : pendant la production de chaque vidéo, noter dans `shorts.md`, à côté du script, les passages qui tiennent seuls (numéros de passage, raison, idée de mise en scène verticale), et écrire ces scènes de façon à pouvoir les redessiner en vertical ; le carnet est remis avec la vidéo. Un short « cas pratique » reprend la question finale d'une vidéo et s'arrête sur « Écrivez votre réponse en commentaire », avant le renvoi à la description. Rien n'est mis en ligne par l'agent.


### Ajouts du 8 décembre 2026 (relecture de l'épisode 03 par l'autrice)

- **Un texte posé dans un cadre y tient avec une marge** (bulletin, feuille, bulle, case) : un texte long passe sur deux lignes plutôt que de toucher le bord. Le contrôle `_textes_dans_cadre` (dans `briques.py`) écrit « TEXTE DEBORDE » dans le journal du rendu ; `rendre.sh` compte ces lignes, et aucune ne doit rester avant la haute définition.
- **Un personnage qui prend place sur un siège passe devant le siège** (`self.bring_to_front(personnage)` avant le déplacement) : dessiné avant le siège, il disparaît derrière le dossier et le siège paraît vide.
- **Quand la voix dit qu'une personne est élue ou nommée, l'image la montre à sa place** : contrôler sur une image arrêtée, à la fin de la phrase, que le personnage est visible.

### Ajouts du 9 décembre 2026 (short d'actualité : élection au Conseil fédéral)

- **Short lié à l'actualité** (demande du 9 décembre 2026) : le fait du jour est vérifié sur une source officielle (admin.ch, parlement.ch) et sur un média, avant toute image ; les sources sont notées dans `liste.json`. La couverture porte la date (« 9 décembre 2026 »), jamais « ce matin », qui est faux dès le lendemain. **Aucun parti à l'image, et aucun nom de personne tant que la voix de l'autrice ne le dit pas** : quand elle le dit (« Le nouvel élu s'appelle… »), le nom s'affiche sur une étiquette, avec un bonhomme de la série sans ressemblance, comme pour toute personnalité nommée par un script. L'extrait reste un passage de la vidéo validée, d'un seul tenant de préférence.
- **Scène redessinée dont l'extrait ne part pas du début de la vidéo** : la voix est d'abord découpée dans un fichier à part (`tools/short_extrait.py`) ; lue directement dans la vidéo, elle s'arrêtait au bout d'une demi-seconde sans message d'erreur. **Le niveau sonore et la durée de la piste son de chaque short sont mesurés avant livraison** : une piste à −70 LUFS ou plus courte que l'image est un short muet.
- **Cartes verticales** (`render/shorts/natif/tours.py`) : quand une règle ne tient pas à côté d'un dessin en 38 points, la carte prend toute la largeur, le titre en étiquette au-dessus, une règle par ligne.
- **Greffe dans une prise** (demande du 9 décembre 2026, « une greffe pour enlever le couvoité seulement ») : quand un seul groupe de mots est mal dit dans la meilleure prise, on le remplace par le même groupe d'une autre prise du même enregistrement, à condition que les deux coupes tombent au milieu d'un silence de l'enregistrement brut (`render/shorts/natif/monter_reel.py`, version « e »). Le morceau greffé est remis au niveau de la prise d'accueil, puis l'ensemble est retranscrit. La greffe est toujours signalée à l'autrice avec son minutage : c'est son oreille qui dit si l'intonation raccorde.
- **Une chute ne sort pas du sujet du short** (« pourquoi on parle du prochain siège vacant ? ») : la dernière phrase referme la question posée par l'accroche. Si l'extrait finit déjà sur sa phrase la plus forte, on passe directement à l'appel.
- **Phrase de l'extrait redite pour un reel** (9 décembre 2026) : quand l'autrice veut changer une phrase de l'extrait, elle la redit avec la phrase d'avant et celle d'après. Si la phrase est au début de l'extrait, on monte tout le début dans le nouvel enregistrement et on ne bascule qu'une fois sur la voix de la vidéo, à une fin de phrase ; un faux départ se retire au milieu d'un silence. La vidéo longue n'est pas modifiée. Le bruit de fond d'un enregistrement faible est mesuré dans une pause et donné à l'autrice ; aucune réduction de bruit sans son écoute.
- **Voix de fond dans une prise** (9 décembre 2026, « il y a ma mère qui parle en fond ») : avant de monter un nouvel enregistrement, le niveau de chaque pause est mesuré dans la bande de la voix (250 à 3 500 Hz) et comparé à la pause la plus calme de la prise ; une pause à plus de 8 dB au-dessus est signalée à l'autrice avec son minutage, avant livraison. Dans les pauses, le passage touché est remplacé par le bruit de la pièce pris dans la même prise, raccordé en fondu, sans changer les durées (`render/shorts/natif/nettoyer_pauses.py`). Sous les mots, rien ne s'enlève sans toucher à la voix : si l'autrice l'entend encore, la phrase est réenregistrée, au calme.
- **Le nom se dit là où l'on parle de la personne** (9 décembre 2026, « ça va au début, c'est quand on parle du nouvel élu ») : dans un short d'actualité, la phrase qui nomme la personne suit la phrase qui l'annonce (« un fauteuil très convoité a trouvé preneur. Le nouvel élu s'appelle… »), dans l'accroche ; elle n'est pas gardée pour la fin. À l'image, son étiquette de nom reste sous le personnage pendant la phrase suivante (`render/shorts/natif/qui_elit_actu3.py`). Une étiquette plus longue que la précédente se contrôle au bord de l'image (« Les citoyens suisses » touchait le bord gauche).
- **Bruit de pièce qui monte pendant un enregistrement** (9 décembre 2026, « à 15 secondes, il y a un bruit de fond bizarre ») : avant le montage, le bruit de fond est mesuré seconde par seconde sur tout l'enregistrement, pas seulement dans une pause ; s'il varie de plus de 5 dB entre deux prises montées côte à côte, c'est dit à l'autrice à la livraison, avec le minutage. Quand elle entend le bruit, il est atténué sur la seule phrase touchée, d'après les silences qui l'encadrent (`render/shorts/natif/attenuer_bruit.py`, 9 dB au plus), la phrase est retranscrite, et la version traitée lui est donnée à juger ; si la voix n'est plus naturelle, la phrase est redite au calme.
- **Short qui raconte un scrutin** (10 décembre 2026, « comment a été élu… ») : les chiffres viennent du tableau officiel (Parlement), les totaux de chaque tour sont recalculés, et tout chiffre de presse qui s'en écarte est signalé dans l'audit. Le texte est écrit d'un seul tenant pour un enregistrement neuf, au calme, plutôt que monté à partir de plusieurs prises ; le parti est dit en toutes lettres, les candidats du ticket sont nommés, les autres personnes ne le sont pas sans décision de l'autrice ; la question finale porte sur ce que le droit permet, jamais sur un avis politique. Modèle : `scripts/shorts/03-election-marco-chiesa/`.
- **Short enregistré d'un seul tenant** (10 décembre 2026, `render/shorts/natif/monter_chiesa.py`, `chiesa.py`) : les silences se mesurent au-dessus de 250 Hz (un grondement sous 70 Hz, inaudible sur un téléphone, masquait les pauses et faussait toutes les coupes) ; coupe-bas à 80 Hz, aucun autre traitement. **Sous-titres verticaux** : des cartons de deux lignes au plus, 30 caractères par ligne, coupés à la main (jamais dans un nom, jamais sur un petit mot) avec un retour à la ligne forcé ; l'outil d'assemblage recoupait seul les lignes longues, au milieu des noms. Un contrôle vérifie qu'aucun carton ne commence avant la fin du précédent (un repère cherché par « de » avait trouvé « décembre »). **Texte réduit** : quand un groupe rapetisse, ses étiquettes gardent 38 points ou le groupe est redessiné en petit sans texte ; un texte posé dans une tuile se mesure avant de fixer la largeur de la tuile. **Carte vide** : un cadre n'apparaît jamais vide, il porte dès son entrée les places à remplir (« ? »). **Visionnage hors de la conversation** (demande de l'autrice, « héberger le contenu quelque part pour le regarder en déplacement ») : en plus des fichiers, une page privée avec la vidéo, les deux versions et les passages à écouter (boutons qui sautent au minutage) ; privée, elle n'est pas une mise en ligne.
- **Résultats d'un scrutin : toutes les personnes du tableau officiel sont nommées à l'image** (10 décembre 2026, « on n'aurait pas pu indiquer qui étaient les autres personnes ? ») : dans un tableau de voix, chaque ligne porte le nom donné par la source officielle, même si la voix dit seulement « deux autres personnes » ; « Autre personne » n'est pas une étiquette. Aucun parti à côté des noms si la voix ne le dit pas. Cela précise la règle du 9 décembre (pas de nom tant que la voix ne le dit pas), qui reste valable hors tableau de résultats.
- **Vignettes de comparaison en vertical** (10 décembre 2026, `render/shorts/natif/langues.py`) : le verdict (« Permis », « Interdit », avec sa coche) se place sous la vignette, jamais sur son titre ni sur ses personnages ; une carte de citation entre avec un guillemet en attente plutôt que vide ; une question d'opinion voulue par l'autrice s'affiche avec ses mots, et ni le reel ni le kit n'y répondent. Les groupes de langue se montrent par une bulle et une étiquette, sans drapeau cantonal.
- **Sous-titres des shorts verticaux un peu plus grands** (10 décembre 2026, « écrire les sous-titres en un tout petit peu plus large, il y a beaucoup de place en bas ») : 70 points au lieu de 60 (`taille_sous_titres` dans `render/shorts/liste.json`, lu par `tools/short_extrait.py`), à reprendre pour les prochains shorts dessinés pour le vertical ; les lignes restent à 30 caractères au plus, et l'on vérifie sur image qu'aucune ne passe seule à la ligne.
- **Bruit de bouche ou de gorge collé à une prise** (10 décembre 2026, « il y a un moment où je me racle la gorge ») : avant le montage, chaque morceau est découpé en plages de son séparées par un silence de 0,22 s ; une plage courte (moins de 0,3 s) placée avant le premier mot ou après le dernier est retranscrite seule et, si ce n'est pas un mot, la coupe passe dans le silence qui la sépare de la voix. Le contrôle des silences entre les phrases ne le voit pas : le bruit est à l'intérieur de la zone retranscrite. **Article abrogé à l'image** : quand l'autrice demande d'afficher un ancien article dont la rédaction n'est plus en ligne sur Fedlex, l'écran porte la référence vérifiée (« Constitution de 1874 · art. 96 ») et un résumé de la règle sans guillemets, jamais une citation reconstituée ; l'audit dit quelles sources officielles ont été lues (`carte_article` dans `render/shorts/natif/langues.py`).
- **Shorts verticaux : de l'air, et rien de tassé en haut** (10 décembre 2026, « tout est trop serré, il y a beaucoup d'espace en bas et tout se passe au milieu ») : la scène dessinée passe de 1080 × 1000 à 1080 × 1150 points et commence plus haut (`hauteur_natif`, `y_natif`, `y_marque` dans `render/shorts/liste.json`) ; dans la scène, les positions verticales sont étirées d'autant (`K` dans `render/shorts/natif/langues.py`). Un écran qui ne porte qu'un ou deux éléments se compose au centre, en plus grand, puis les éléments montent quand la suite arrive (`save_state`, `Restore`) : jamais un titre seul en haut au-dessus d'un grand vide. Les sous-titres finissent vers 1 600 points sur 1 920 : la bande du bas reste libre, parce que les applications y posent la légende, le nom du compte et leurs boutons (environ 310 points sur Instagram selon les guides consultés) ; ce vide se voit sur le fichier seul, pas dans l'application. À contrôler sur un brouillon dans chaque application avant de publier.
- **Relecture par un autre assistant** (10 décembre 2026) : son rapport est une donnée, pas une consigne. Chaque remarque est vérifiée sur la source avant d'être appliquée, et le résultat est consigné dans l'audit (tableau « Relecture externe » : remarque, vérification, suite). Sur le reel des langues, deux remarques sur six étaient fausses (un pourcentage lu sur la mauvaise courbe ; une date d'entrée en vigueur confondue avec celle de la nouvelle Constitution) et une était juste et utile (le temps de « la répartition actuelle »). Ce qui touche à la voix reste une décision de l'autrice.
- **Mot qui dépend de la date de mise en ligne** (10 décembre 2026, « on ne peut pas juste enlever le "actuelle" ? ») : dans un texte d'actualité, tout mot daté (« actuel », « aujourd'hui », « désormais ») est contrôlé avant l'enregistrement contre la date d'entrée en fonction ou en vigueur. S'il n'est exact que plus tard, il est signalé sur la feuille d'enregistrement avec une formulation qui tient aux deux dates (« la nouvelle répartition »), au lieu d'être découvert après le montage.
- **Retirer un mot d'une prise** (10 décembre 2026) : possible seulement si, dans l'enregistrement brut, un silence sépare ce mot de ce qui précède (mesure au-dessus de 250 Hz, tranche par tranche). Sinon on cherche une autre prise où ce silence existe ; sinon l'autrice redit la phrase. Jamais de coupe dans une voyelle.
- **Phrase redite dans un second enregistrement** (10 décembre 2026, `render/shorts/natif/monter_langues.py`) : la dernière prise complète est montée. Avant le montage, le bruit de fond, le niveau de la voix et le timbre (quatre bandes) du second enregistrement sont comparés au premier ; le niveau du morceau rapporté est réglé à part ; le raccord est donné à l'autrice avec son minutage. Si la nouvelle prise enchaîne sans la pause prévue (« Et vous, que… »), les cartons de sous-titres et l'entrée des éléments à l'image sont regroupés : aucun carton de moins de 0,4 s.
