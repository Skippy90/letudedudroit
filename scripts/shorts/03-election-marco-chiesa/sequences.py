"""Source unique de la feuille d'enregistrement du short « Comment Marco Chiesa a été élu » (élection du 9 décembre 2026).
Lu par tools/script_arret_annote.py. Texte proposé par l'agent le 10 décembre 2026, à la demande de l'autrice
(« les tours, les candidats du ticket, expliquer la formule magique et pourquoi ce parti ») ; tout est à valider par elle avant l'enregistrement."""
TITRE = "Short d'actualité : comment Marco Chiesa a été élu"
SOUS_TITRE = "Feuille d'enregistrement · 10 passages · enregistrée le 10 décembre 2026 (enregistrement 43) · 88 secondes de voix"
REF = "Short election Chiesa"
ENTETE = "L’ÉTUDE DU DROIT / SHORTS · FEUILLE D’ENREGISTREMENT · À VALIDER"
PARTIES = [(1, "A — L'accroche"), (2, "B — Pourquoi ce parti : la formule magique"), (4, "C — Le ticket, et celui qui s'en retire"), (7, "D — Les trois tours"), (10, "E — La question")]
TEXTE_MODIFIE = {4}
DIRECTION_MODIFIEE = set()

S = [
 (1, "ACCROCHE", "bas, comme une confidence ; la question tombe net", "Un temps après « ticket », un temps après « Conseil fédéral ».",
  "Le dimanche, il n'est pas sur le ticket. Le mercredi, il est élu au Conseil fédéral. Comment Marco Chiesa a-t-il obtenu ce fauteuil ?"),
 (2, "LE SIÈGE", "récit, posé", "« Pourquoi ? » se détache.",
  "Le 9 décembre 2026, l'Assemblée fédérale remplace Guy Parmelin, de l'Union démocratique du centre. Son parti conserve le siège. Pourquoi ?"),
 (3, "FORMULE MAGIQUE", "clair, pédagogique ; « Mais attention » plus lent", "Pause avant « Mais attention ».",
  "C'est la formule magique. Depuis 1959, les principaux partis se répartissent les sept sièges du gouvernement. Mais attention : ce n'est pas une règle de droit. C'est une pratique politique, et aucun article ne l'impose."),
 (4, "LE TICKET", "pas à pas", "Détacher les deux noms.",
  "Le groupe parlementaire de ce parti propose deux noms : le Zougois Thomas Aeschi et le Valaisan Michael Graber. On appelle cela un ticket."),
 (5, "LE RETRAIT", "récit ; « se retire » tombe net", "Un temps après « se retire ».",
  "Mais trois jours avant l'élection, Michael Graber se retire. Le lundi, Marco Chiesa prend sa place."),
 (6, "LA LIBERTÉ DE VOTE", "clair, pédagogique", "Pause avant « aux deux premiers tours ».",
  "Ces deux noms ne lient personne : aux deux premiers tours, chaque parlementaire peut voter pour toute personne éligible."),
 (7, "PREMIER TOUR", "récit, chiffres détachés", "Chaque nombre se dit lentement. Pause avant « Il en faut ».",
  "Premier tour : 82 voix pour Marco Chiesa, 79 pour Thomas Aeschi. Deux autres personnes en reçoivent 35 et 34. Il en faut 123 : plus de la moitié des 244 bulletins valables."),
 (8, "DEUXIÈME TOUR", "récit, la tension monte", "Court. « Toujours pas assez » tombe net.",
  "Deuxième tour : il monte à 114. Toujours pas assez."),
 (9, "TROISIÈME TOUR", "récit, puis soulagement", "Un temps avant « il est élu ».",
  "Troisième tour : il ne reste que trois noms. Marco Chiesa réunit 132 voix. La majorité absolue est franchie : il est élu."),
 (10, "QUESTION", "direct, souriant", "Dernière phrase du short.",
  "À votre avis : l'Assemblée fédérale aurait-elle pu élire quelqu'un d'un autre parti ? Écrivez votre réponse en commentaire."),
]
VOIX = [("Le 9 décembre 2026", "Le neuf décembre deux mille vingt-six"), ("Depuis 1959", "Depuis mille neuf cent cinquante-neuf"),
        ("82 voix", "quatre-vingt-deux voix"), ("79 pour", "septante-neuf pour"), ("35 et 34", "trente-cinq et trente-quatre"),
        ("Il en faut 123", "Il en faut cent vingt-trois"), ("des 244 bulletins", "des deux cent quarante-quatre bulletins"),
        ("monte à 114", "monte à cent quatorze"), ("réunit 132 voix", "réunit cent trente-deux voix")]
NOTES = [
 "Enregistré par l'autrice le 10 décembre 2026 (enregistrement 43). Elle a ajouté « le Zougois » devant Thomas Aeschi au passage 04 : c'est son texte, la feuille est mise à jour (Thomas Aeschi est élu du canton de Zoug : dépêche Keystone-ATS, RTS). Montage : pour chaque phrase, la dernière bonne prise ; au passage 04, la première phrase n'a été dite qu'une fois et la suite vient de la dernière prise.",
 "Passages 04 et 05 : le parti a proposé Thomas Aeschi (Zoug) et Michael Graber (Valais) en novembre (dépêche Keystone-ATS). Michael Graber a annoncé son retrait le dimanche 6 décembre 2026, dans une vidéo, en invoquant la protection de sa sphère privée (Keystone-ATS ; Swissinfo). Le short dit le fait, pas le motif : il touche à sa vie privée. Le groupe parlementaire a désigné Marco Chiesa le lundi 7 décembre (communiqué du parti). « Trois jours avant l'élection » : du dimanche 6 au mercredi 9.",
 "Tout ce texte est une proposition de l'agent. Rien n'est à enregistrer avant ta validation. Tu peux changer chaque phrase : dis-moi laquelle, ou redis-la à ta façon, c'est ton texte qui sera monté.",
 "Le fil du short : l'accroche pose une énigme (dimanche pas sur le ticket, mercredi élu) ; la partie B dit pourquoi le siège reste au même parti (une pratique, pas une règle de droit) ; la partie C explique le ticket et résout l'énigme (le Valaisan Michael Graber se retire, Marco Chiesa le remplace) ; la partie D raconte les trois tours avec les vrais chiffres ; la question finale fait réfléchir à la différence entre la pratique et le droit.",
 "Les nombres se disent à ta manière (huitante-deux ou quatre-vingt-deux, septante-neuf) : seul le fichier de voix les écrit en toutes lettres, pour l'alignement.",
 "Résultats officiels (Parlement suisse, « Marco Chiesa élu au Conseil fédéral », page consultée le 10 décembre 2026). Premier tour : 244 bulletins valables, majorité absolue 123 ; Marco Chiesa 82, Thomas Aeschi 79, Delphine Klopfenstein Broggini 35, Céline Amaudruz 34, divers 14. Deuxième tour : Marco Chiesa 114, Thomas Aeschi 81, Céline Amaudruz 35, divers 14. Troisième tour : Marco Chiesa 132, Thomas Aeschi 78, Céline Amaudruz 34. Les totaux font 244 à chaque tour.",
 "Passage 01 : le ticket réunissait Thomas Aeschi et Michael Graber jusqu'au retrait de ce dernier, le dimanche 6 décembre ; le groupe parlementaire a désigné Marco Chiesa le lundi 7 décembre (communiqué du parti ; RTS ; Le Temps ; Swissinfo). L'élection a eu lieu le mercredi 9 décembre. Deuxième version (demande de l'autrice, « parler aussi du Valaisan avant Marco Chiesa ») : Michael Graber est nommé aux passages 04 et 05.",
 "Passage 02 : « Son parti conserve le siège » est un fait (l'élu est membre du même parti que Guy Parmelin). La chaîne ne dit pas si c'est bien ou mal.",
 "Passage 03 : reprend les passages 68 et 71 à 73 du script validé de la vidéo sur le Conseil fédéral (la formule apparaît en 1959 ; elle n'est pas une disposition de la Constitution ; c'est une pratique politique).",
 "Passage 06 : art. 132 al. 3 LParl (aux deux premiers tours, les députés peuvent voter pour les personnes éligibles de leur choix). L'article 133 LParl, sur les sièges vacants, ne renvoie pas expressément à l'article 132 ; le Bureau de l'Assemblée fédérale applique ces règles aux élections de remplacement (communication de 2017 ; page « Élection du Conseil fédéral : procédure » de la Confédération). À relire par toi.",
 "Passage 07 : les deux autres personnes ne sont pas nommées. La première était la candidate d'un autre parti, la seconde une élue du même parti que le ticket, sans y figurer. Majorité absolue : art. 130 al. 2 et 3 LParl (plus de la moitié des bulletins valables ; les blancs et les nuls ne comptent pas).",
 "Passage 09 : « il ne reste que trois noms » est un constat tiré du tableau officiel. La règle derrière : dès le deuxième tour, qui obtient moins de dix voix est éliminé, et à partir du troisième tour aucune nouvelle candidature n'est admise (art. 132 al. 3 et 4 LParl ; passages 51 et 52 de la vidéo).",
 "Passage 10, réponse pour la description et le commentaire épinglé : oui. En droit, l'Assemblée fédérale peut élire toute personne de nationalité suisse éligible au Conseil national (art. 175 al. 3 Cst.) ; la formule magique est une pratique politique. La Constitution demande seulement que les régions et les communautés linguistiques soient équitablement représentées (art. 175 al. 4 Cst.).",
 "Choix d'image, soumis à ta validation avant tout rendu (politique) : le parti est écrit en toutes lettres, sans logo ni couleur de parti ; Guy Parmelin, Thomas Aeschi et Marco Chiesa sont des bonshommes de la série, sans ressemblance, avec une étiquette de nom, et Michael Graber de même : au passage 05, il quitte l'image et Marco Chiesa prend sa place à côté de Thomas Aeschi ; aucune image de sa vie privée ; les deux autres personnes portent leur nom à l'image à la demande de l'autrice (Delphine Klopfenstein Broggini, Céline Amaudruz), sans parti ; les trois tours se jouent sur des barres de voix avec le seuil de 123 tracé ; la formule magique est montrée par sept sièges de couleurs neutres et un tampon « Pratique politique », à côté d'une Constitution où rien n'est écrit sur le sujet.",
 "Enregistrement : au calme, téléphone près de la bouche, même pièce du début à la fin. Hier, un bruit de fond a monté pendant la prise : coupe ce qui peut tourner dans la pièce. Deux secondes de silence entre deux passages ; chaque passage peut être dit deux fois, la dernière bonne prise est gardée.",
]
DIRECTION_GENERALE = "Direction générale : une histoire en trois temps, racontée vite mais sans avaler les nombres. L'accroche se dit bas ; la partie sur la formule magique, posée ; les trois tours, de plus en plus tendus, jusqu'à « il est élu ». La question finale, avec le sourire."
