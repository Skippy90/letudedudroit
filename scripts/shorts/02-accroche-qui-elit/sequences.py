"""Source unique de la feuille d'enregistrement « Reel d'actualité : qui élit le Conseil fédéral ? » (9 décembre 2026).
Lu par tools/script_arret_annote.py. Texte proposé par l'agent le 9 décembre 2026 ; tout est à valider par l'autrice.
Remplace la première proposition (« Pourquoi trois tours ? »), écartée par l'autrice : passage trop procédural, mots répétés."""
TITRE = "Reel d'actualité : qui élit le Conseil fédéral ?"
SOUS_TITRE = "Feuille d'enregistrement · 4 passages · à enregistrer : 01 (nouvelle accroche) et 04 · déjà enregistrés : 02 et 03"
REF = "Reel qui elit"
ENTETE = "L’ÉTUDE DU DROIT / SHORTS · FEUILLE D’ENREGISTREMENT · À VALIDER"
PARTIES = [(1, "A — L'accroche : avant l'extrait"), (2, "B — La chute et l'appel : après l'extrait"), (4, "C — Phrase à remplacer dans l'extrait")]
TEXTE_MODIFIE = {1, 2, 3, 4}
DIRECTION_MODIFIEE = set()

S = [
 (1, "ACCROCHE", "bas, presque une confidence ; la seconde phrase tombe net", "Laisser un vrai silence après « preneur ». « Lui » se détache.", "Le matin du 9 décembre 2026, un fauteuil très convoité a trouvé preneur. Le peuple, lui, n'a pas voté."),
 (2, "CHUTE", "posé, regard droit ; on ne sourit pas encore", "Juste après « même sans avoir fait campagne pour cette fonction ».", "Le prochain siège vacant se jouera exactement de la même façon."),
 (3, "APPEL", "complice, souriant", "Dernière phrase du reel.", "Vous le saviez ? Dites-le en commentaire."),
 (4, "EXTRAIT", "posé, comme dans la vidéo ; même débit, même distance au téléphone", "Dire les trois phrases d'une traite. Seule celle du milieu sera gardée : elle remplace « vous n'avez élu directement aucune d'entre elles ».", "Sept personnes dirigent le gouvernement suisse. Mais voici une particularité : le peuple suisse n'a élu aucune d'entre elles. Ce sont 246 parlementaires qui choisissent les membres du Conseil fédéral, lors d'un scrutin secret organisé à Berne."),
]
VOIX = [("246 parlementaires", "deux cent quarante-six parlementaires"), ("Le matin du 9 décembre 2026", "Le matin du neuf décembre deux mille vingt-six")]
NOTES = [
 "Tout ce texte est une proposition de l'agent. Rien n'est à enregistrer avant validation.",
 "Plan du reel (50 secondes environ) : accroche, 5 secondes (une image, puis le manque : le peuple n'a pas voté) ; l'extrait de ta vidéo, 37 secondes (passages 1 à 4 : qui élit, puis « Et le plus surprenant ? », qui relance l'attention au milieu) ; chute, 3 secondes (la règle vaudra encore la prochaine fois) ; appel, 2 secondes.",
 "La tension : l'accroche dit qu'un siège a été attribué sans le vote du peuple, sans dire par qui ni comment. L'extrait répond. Aucun mot de l'accroche ne revient dans l'extrait, et aucun mot fort ne se répète d'un passage à l'autre.",
 "Passage 01 : l'Assemblée fédérale a élu un membre du Conseil fédéral le 9 décembre 2026 (admin.ch, « Élection au Conseil fédéral : 9 décembre 2026 », consultée le 9 décembre 2026). « Le peuple n'a pas voté » : art. 168 al. 1 et 175 al. 2 Cst., le Conseil fédéral est élu par l'Assemblée fédérale (script validé de la vidéo, passages 1 et 2). « Ce matin » n'est juste que le 9 décembre : dire « Hier » pour une publication le 10.",
 "Passage 02 : art. 133 LParl (siège vacant) et art. 130 LParl (élection par l'Assemblée fédérale, à bulletin secret). Loi sur le Parlement ouverte sur Fedlex le 9 décembre 2026, état le 2 mars 2026.",
 "Aucun nom, aucun parti : ni dans le texte, ni à l'image.",
 "Passage 01, nouvelle version (demande de l'autrice du 9 décembre 2026) : « Le matin du 9 décembre 2026 » remplace « Ce matin », pour que le reel reste juste après le jour même. Une fois le passage 04 monté, « peuple » reviendra deux fois en dix secondes (accroche, puis extrait) : à juger à l'oreille.",
 "Passage 04 (demande de l'autrice du 9 décembre 2026) : dans le reel seulement, « vous n'avez élu directement aucune d'entre elles » devient « le peuple suisse n'a élu aucune d'entre elles ». Art. 168 al. 1 et 175 al. 2 Cst. : le Conseil fédéral est élu par l'Assemblée fédérale (audit de la vidéo ; Constitution non rouverte pour cette feuille). La vidéo longue n'est pas modifiée. On enregistre la phrase d'avant et la phrase d'après pour que le ton raccorde ; seule celle du milieu est montée.",
 "Enregistré le 9 décembre 2026. L'autrice a dit « Ce matin, en Suisse, … » : c'est son texte, la feuille est mise à jour. Elle a aussi enregistré « Ce matin 9 décembre 2026, … » (dernière prise) : montée à part, car la transcription y entend « couvoité » au lieu de « convoité » ; à trancher à l'oreille.",
 "Enregistrement : même téléphone, même pièce et même distance que pour la vidéo ; deux secondes de silence entre deux passages ; chaque passage peut être dit deux fois, la meilleure prise est gardée.",
]
DIRECTION_GENERALE = "Direction générale : trois phrases autour d'un extrait de ta vidéo, enregistré sur un ton posé. Même débit que lui, même distance au téléphone. L'accroche se dit plus bas que le reste, comme une confidence : c'est le silence après « preneur » qui crée la tension."
