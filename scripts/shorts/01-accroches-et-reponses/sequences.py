"""Source unique de la feuille d'enregistrement « Shorts : accroches, sorties et réponses aux cas pratiques ».
Lu par tools/script_arret_annote.py. Texte proposé par l'agent le 8 décembre 2026 à partir des scripts validés ; tout est à valider par l'autrice."""
TITRE = "Shorts : accroches, sorties et réponses aux cas pratiques"
SOUS_TITRE = "Feuille d'enregistrement · 17 passages · environ 2 minutes 30 de lecture · proposition du 8 décembre 2026"
REF = "Shorts accroches et reponses"
ENTETE = "L’ÉTUDE DU DROIT / SHORTS · FEUILLE D’ENREGISTREMENT · À VALIDER"
PARTIES = [(1, "A — Accroches : la phrase qui ouvre le short"), (11, "B — Sorties et liaison"), (14, "C — Réponses aux cas pratiques")]
TEXTE_MODIFIE = set(range(1, 18))
DIRECTION_MODIFIEE = set()

_A = "vif, comme une confidence ; la question monte"
_S = "chaleureux, souriant"
_R = "clair, pas à pas ; la réponse tombe net"
S = [
 (1, "ACCROCHE", _A, "Short : la double majorité.", "Une initiative peut gagner le vote du peuple… et être rejetée quand même. Comment est-ce possible ?"),
 (2, "ACCROCHE", _A, "Short : Appenzell.", "En 1990, un canton suisse refuse encore le droit de vote aux femmes."),
 (3, "ACCROCHE", _A, "Short : la non-réélection.", "Le Parlement peut-il renvoyer un conseiller fédéral ?"),
 (4, "ACCROCHE", _A, "Short : Emmen.", "Le peuple est souverain. Doit-il quand même justifier sa décision ?"),
 (5, "ACCROCHE", _A, "Short : référendum et initiative.", "50 000 signatures pour un référendum. 100 000 pour une initiative. Pourquoi cette différence ?"),
 (6, "ACCROCHE", _A, "Short : les Aînées pour le climat. Bien détacher le « Non ».", "Le Tribunal fédéral a-t-il validé la politique climatique de la Suisse ? Non."),
 (7, "ACCROCHE", _A, "Short : le minimum vital.", "Le droit au minimum vital s'arrête-t-il à la frontière de la nationalité ?"),
 (8, "ACCROCHE", _A, "Short : l'article 36.", "L'État peut-il limiter un droit fondamental ? Oui, mais à quatre conditions."),
 (9, "ACCROCHE", _A, "Short : la présidence.", "Le président de la Confédération dirige-t-il la Suisse ?"),
 (10, "ACCROCHE", _A, "Short : la formule magique.", "La formule magique est-elle écrite dans la Constitution ?"),
 (11, "SORTIE", _S, "Fin de tous les shorts.", "À bientôt sur L'étude du droit."),
 (12, "SORTIE", _S, "Variante, avec le slogan.", "L'étude du droit : le droit suisse démocratisé, notion par notion."),
 (13, "LIAISON", "complice", "Fin des shorts « cas pratique », après la question.", "La réponse arrive dans‿une prochaine vidéo."),
 (14, "RÉPONSE", _R, "Cas pratique de l'initiative populaire.", "120 000 signatures, mais deux propositions sans lien entre elles : l'initiative ira-t-elle au vote ? Pas forcément. Les signatures ne garantissent pas le vote. Une initiative doit aussi respecter l'unité de la matière : il faut un rapport intrinsèque entre ses différentes parties. Si ce lien manque, c'est l'Assemblée fédérale qui déclare l'initiative totalement ou partiellement nulle."),
 (15, "RÉPONSE", _R, "Cas pratique du référendum.", "Une loi avec 60 000 signatures, une révision de la Constitution sans‿aucune signature : les deux projets iront-ils au vote ? Oui, les deux. Pour la loi, il fallait 50 000 signatures dans les 100 jours : c'est fait. La majorité du peuple suffira. Pour la Constitution, le vote est obligatoire, sans‿aucune signature. Et il faudra la double majorité : le peuple et les cantons."),
 (16, "RÉPONSE", _R, "Cas pratique de l'article 36.", "Une ville interdit toute manifestation sur une place pendant six mois, au nom de la sécurité. Où est le problème ? Dans la nécessité. Une restriction doit être proportionnée au but visé. Or, si encadrer les‿horaires et le parcours suffit à protéger la sécurité, une interdiction générale de six mois va au-delà du nécessaire. Restent à contrôler les‿autres conditions : la base légale, l'intérêt public et l'essence du droit fondamental."),
 (17, "RÉPONSE", _R, "Cas pratique du Conseil fédéral.", "230 bulletins valables, une candidate obtient 116 voix : est-elle élue ? Oui, dès ce tour. La majorité absolue se calcule sur les bulletins valables, pas sur les 246 membres de l'Assemblée fédérale. Les bulletins blancs et nuls ne comptent pas. La moitié de 230, c'est 115. Il faut donc 116 voix. Elle les‿a."),
]
VOIX = [("50 000 signatures pour un référendum", "Cinquante mille signatures pour un référendum"), ("100 000 pour une initiative", "Cent mille pour une initiative"),
        ("120 000 signatures, mais", "Cent vingt mille signatures, mais"), ("230 bulletins valables, une", "Deux cent trente bulletins valables, une"),
        ("En 1990", "En mille neuf cent nonante"), ("120 000", "cent vingt mille"), ("100 000", "cent mille"), ("60 000", "soixante mille"), ("50 000", "cinquante mille"),
        ("100 jours", "cent jours"), ("246", "deux cent quarante-six"), ("230", "deux cent trente"), ("116", "cent seize"), ("115", "cent quinze")]
NOTES = [
 "Tout ce texte est une proposition de l'agent, écrite à partir des scripts validés. Rien n'est à enregistrer avant validation.",
 "Enregistrement : même téléphone, même pièce et même distance que d'habitude ; deux secondes de silence entre deux passages ; chaque passage peut être dit deux fois, la meilleure prise est gardée.",
 "Passage 01 : art. 142 al. 2 Cst. (majorité des votants et majorité des cantons). La première phrase reprend le passage validé de la vidéo sur l'initiative populaire.",
 "Passage 02 : Landsgemeinde du 29 avril 1990, Appenzell Rhodes-Intérieures, dernier canton à refuser le droit de vote cantonal aux femmes (script validé de la vidéo sur l'arrêt). « Le droit de vote » : il s'agit du droit de vote cantonal ; à préciser à l'image.",
 "Passage 03 : aucune disposition ne prévoit de vote de défiance ; un membre peut ne pas être réélu au renouvellement intégral (script validé, passages 76 à 80).",
 "Passage 04 : question tirée de la vidéo sur l'affaire d'Emmen (ATF 129 I 217), sans y répondre.",
 "Passage 05 : art. 141 al. 1 Cst. (50 000 signatures ou huit cantons, 100 jours) ; art. 139 al. 1 Cst. (100 000 signatures, 18 mois).",
 "Passage 06 : reprend le « piège » de la vidéo sur les Aînées pour le climat (ATF 146 I 145) : le Tribunal fédéral ne s'est pas prononcé sur le caractère suffisant des mesures.",
 "Passage 07 : reprend la formule de la vidéo sur le minimum vital (ATF 121 I 367), sous forme de question.",
 "Passage 08 : art. 36 al. 1 à 4 Cst. (base légale ; intérêt public ou protection d'un droit fondamental d'autrui ; proportionnalité ; essence inviolable).",
 "Passage 09 : art. 176 Cst. ; le short répond que le président n'est pas un chef de gouvernement (script validé, passages 83 à 89).",
 "Passage 10 : la formule magique est une pratique politique, pas une disposition de la Constitution (script validé, passages 65 à 67).",
 "Passage 14 : art. 139 al. 3 Cst. ; art. 75 al. 1 et 2 LDP (« rapport intrinsèque entre les différentes parties »). Reprend la correction publiée avec la vidéo.",
 "Passage 15 : art. 141 al. 1 let. a, 142 al. 1, 140 al. 1 let. a et 142 al. 2 Cst. Reprend la correction publiée avec la vidéo. L'art. 142 al. 1 dit « majorité des votants » ; « majorité du peuple » est la formule du script validé.",
 "Passage 16 : art. 36 al. 3 Cst. La nécessité comme volet de la proportionnalité vient de la jurisprudence, pas du texte de l'article (script validé de la vidéo sur l'article 36).",
 "Passage 17 : art. 130 al. 2 et 3 LParl. Calcul contrôlé : 230 / 2 = 115, il faut plus de la moitié, donc 116.",
 "Textes ouverts sur Fedlex le 8 décembre 2026 : Constitution (état le 3 mars 2024), loi sur les droits politiques (état le 23 octobre 2022), loi sur le Parlement (état le 2 mars 2026).",
]
DIRECTION_GENERALE = "Direction générale : ces phrases ouvrent ou ferment un short de trente à quarante secondes. Plus de relief que dans une vidéo longue, sans forcer : une question se pose vraiment, une réponse tombe net. Les nombres se disent en toutes lettres (voir tts.txt)."
