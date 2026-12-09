"""Source unique de la feuille d'enregistrement « Short d'actualité : pourquoi trois tours ? » (élection au Conseil fédéral du 9 décembre 2026).
Lu par tools/script_arret_annote.py. Texte proposé par l'agent le 9 décembre 2026 ; tout est à valider par l'autrice."""
TITRE = "Short d'actualité : pourquoi trois tours ?"
SOUS_TITRE = "Feuille d'enregistrement · 8 passages · environ 40 secondes de lecture · proposition du 9 décembre 2026"
REF = "Short trois tours"
ENTETE = "L’ÉTUDE DU DROIT / SHORTS · FEUILLE D’ENREGISTREMENT · À VALIDER"
PARTIES = [(1, "A — L'accroche : une seule des trois sera montée"), (4, "B — L'enjeu : la règle en une phrase"), (5, "C — La chute, la question et la sortie")]
TEXTE_MODIFIE = set(range(1, 9))
DIRECTION_MODIFIEE = set()

_A = "vif, comme une nouvelle qu'on annonce ; la question monte"
S = [
 (1, "ACCROCHE", _A, "Version du jour, sans nom. Petite pause avant « Pourquoi ».", "Ce matin, il a fallu trois tours pour élire un conseiller fédéral. Pourquoi pas un seul ?"),
 (2, "ACCROCHE", _A, "Version du jour, avec le nom. Détacher « au troisième tour ».", "Marco Chiesa vient d'être élu au Conseil fédéral… au troisième tour. Pourquoi trois ?"),
 (3, "ACCROCHE", _A, "Version qui reste juste dans un mois.", "Le 9 décembre 2026, il a fallu trois tours pour élire un conseiller fédéral. Pourquoi pas un seul ?"),
 (4, "ENJEU", "posé, sûr ; la deuxième phrase tombe net", "Juste après l'accroche. L'extrait de la vidéo enchaîne sur « Un deuxième tour est organisé. »", "Parce qu'il faut la majorité absolue : plus de la moitié des voix valables. Et au premier tour, personne ne l'avait."),
 (5, "CHUTE", "souriant, on referme la boucle", "Version du jour. Vient juste après « jusqu'à ce qu'une personne obtienne la majorité absolue ».", "Ce matin, elle est tombée au troisième tour : 132 voix."),
 (6, "CHUTE", "souriant, on referme la boucle", "Version qui reste juste dans un mois.", "Le 9 décembre 2026, elle est tombée au troisième tour : 132 voix."),
 (7, "QUESTION", "complice, on tend la main", "Pour faire répondre en commentaire. La réponse est dans le short.", "À vous : aux deux premiers tours, peut-on voter pour une personne qui n'est pas candidate ? Répondez‿en commentaire."),
 (8, "SORTIE", "chaleureux", "Dernière phrase.", "L'explication complète est sur la chaîne. À bientôt sur L'étude du droit."),
]
VOIX = [("Le 9 décembre 2026", "Le neuf décembre deux mille vingt-six"), ("132 voix", "cent trente-deux voix")]
NOTES = [
 "Tout ce texte est une proposition de l'agent. Rien n'est à enregistrer avant validation.",
 "Plan du short (55 secondes environ) : accroche, 3 secondes (le fait du jour et la question) ; enjeu, 6 secondes (la règle en une phrase, et pourquoi elle bloque) ; les marches, 38 secondes (ta voix de la vidéo validée, passages 49 à 54 : deuxième tour, troisième tour, éliminations) ; chute, 3 secondes (retour au fait du jour, avec le chiffre) ; question et sortie, 5 secondes.",
 "Une seule accroche et une seule chute seront montées. 01 et 05 vont ensemble (« ce matin »), 03 et 06 ensemble (la date). 02 nomme l'élu : c'est ton choix, la chaîne ne prend pas position et l'image ne porte ni nom ni parti.",
 "Faits du jour : l'Assemblée fédérale a élu Marco Chiesa au Conseil fédéral le 9 décembre 2026 (admin.ch, « Élection au Conseil fédéral : 9 décembre 2026 ») ; majorité absolue obtenue au troisième tour, avec 132 voix (RTS, suivi en direct du 9 décembre 2026 ; chiffre repris par Le Temps, 20 minutes et Watson). Pages consultées le 9 décembre 2026.",
 "Passage 04 : art. 130 al. 2 LParl (« plus de la moitié des bulletins valables ») ; « voix valables » est la formule du script validé (passage 44). « Au premier tour, personne ne l'avait » : il y a eu trois tours, donc aucune majorité absolue aux deux premiers.",
 "Passage 07 : art. 132 al. 3 LParl (« aux deux premiers tours de scrutin, les députés peuvent voter pour les personnes éligibles de leur choix »). Réponse : oui, si la personne est éligible.",
 "L'élection du 9 décembre 2026 pourvoit un siège vacant (art. 133 LParl), et les règles des tours figurent à l'art. 132, intitulé « Renouvellement intégral ». L'art. 133 n'y renvoie pas. Le Bureau de l'Assemblée fédérale les applique aux sièges vacants : communication sur la procédure de l'élection du 20 septembre 2017 (parlament.ch). À VÉRIFIER : la communication du Bureau pour l'élection du 9 décembre 2026, non consultée.",
 "Loi sur le Parlement (RS 171.10) ouverte sur Fedlex le 9 décembre 2026, état le 2 mars 2026 : art. 130, 131, 132, 133.",
 "Enregistrement : même téléphone, même pièce et même distance que d'habitude ; deux secondes de silence entre deux passages ; chaque passage peut être dit deux fois, la meilleure prise est gardée.",
]
DIRECTION_GENERALE = "Direction générale : ces phrases entourent un extrait de ta vidéo, enregistré sur un ton posé. Un peu plus de relief que lui, sans rupture : même débit, même distance au téléphone. L'accroche se dit comme une nouvelle qu'on vient d'apprendre ; la chute, avec le sourire de quelqu'un qui referme la boucle. Les nombres se disent en toutes lettres."
