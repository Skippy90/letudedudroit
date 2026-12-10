"""Source unique de la feuille d'enregistrement du reel « Deux Tessinois, une Romande : la répartition linguistique du Conseil fédéral ».
Lu par tools/script_arret_annote.py. Texte proposé par l'agent le 10 décembre 2026, à la demande de l'autrice ; tout est à valider par elle avant l'enregistrement."""
TITRE = "Reel d'actualité : les langues au Conseil fédéral"
SOUS_TITRE = "Feuille d'enregistrement · 8 passages · enregistrée le 10 décembre 2026 (enregistrements 47 et 48) · 60 secondes de voix"
REF = "Reel langues Conseil federal"
ENTETE = "L’ÉTUDE DU DROIT / SHORTS · FEUILLE D’ENREGISTREMENT · À VALIDER"
PARTIES = [(1, "A — L'accroche"), (2, "B — Les faits"), (4, "C — Ce que dit la Constitution"), (6, "D — Avant 1999"), (8, "E — La question")]
TEXTE_MODIFIE = {8}
DIRECTION_MODIFIEE = set()

S = [
 (1, "ACCROCHE", "étonnée, puis la question tombe net", "Un temps avant la question.",
  "Deux Tessinois au Conseil fédéral en même temps : du jamais-vu depuis 1848. Est-ce conforme à la Constitution ?"),
 (2, "LES FAITS", "récit, posé", "Détacher les trois groupes.",
  "Avec l'élection de Marco Chiesa, le gouvernement comptera quatre Alémaniques, deux Tessinois et une seule Romande."),
 (3, "POUR COMPARER (facultatif)", "neutre, sans appuyer", "Passage facultatif : à toi de dire si tu le gardes.",
  "Pour comparer : le français est la langue principale de 23 % de la population, l'italien de 8 %."),
 (4, "LA RÈGLE", "clair, pédagogique ; la citation plus lente", "Pause avant la citation.",
  "Le texte ne donne aucun chiffre. L'article 175, alinéa 4, dit ceci : les diverses régions et les communautés linguistiques doivent être équitablement représentées au Conseil fédéral."),
 (5, "PAS DE QUOTA", "net", "« Équitablement » se détache.",
  "Équitablement. Pas de quota : aucun siège n'est garanti à une langue, ni à un canton."),
 (6, "AVANT 1999", "comme une anecdote, puis posé", "La question monte ; « C'est permis » tombe net.",
  "Et deux élus du même canton ? C'est permis. Mais jusqu'en 1999, la Constitution l'interdisait. Le peuple et les cantons ont supprimé cette règle, pour la remplacer par l'équilibre des régions et des langues."),
 (7, "QUI Y VEILLE", "direct", "Court.",
  "Qui y veille ? L'Assemblée fédérale, à chaque élection."),
 (8, "QUESTION", "direct, ouvert, sans donner d'avis", "Un temps après « Et vous ». Dernière phrase du reel.",
  "Et vous : que pensez-vous de ce critère d'équité, et de la nouvelle répartition du gouvernement ? Dites-le en commentaire."),
]
VOIX = [("depuis 1848", "depuis mille huit cent quarante-huit"), ("de 23 % de", "de vingt-trois pour cent de"), ("de 8 %", "de huit pour cent"),
        ("L'article 175, alinéa 4,", "L'article cent septante-cinq, alinéa quatre,"), ("jusqu'en 1999", "jusqu'en mille neuf cent nonante-neuf")]
NOTES = [
 "Enregistré par l'autrice le 10 décembre 2026 (enregistrement 47), passage 03 compris : il est monté. Montage : pour chaque phrase, la dernière bonne prise. La question du passage 08 a été redite le même soir (enregistrement 48) ; sa dernière prise complète est montée.",
 "Passage 08 : question finale demandée par l'autrice le 10 décembre 2026 (« Que pensez-vous du critère qui veut que la répartition soit équitable et de la répartition courante créée par l'Assemblée ? », « on peut écrire ça à la fin »). Elle est resserrée pour l'oral et garde ses deux idées, le critère et la répartition actuelle ; « créée par l'Assemblée » est retiré, parce que la répartition résulte d'élections successives, siège par siège. Variante plus courte, qui reprend le mot de la Constitution : « Et vous : est-ce équitable ? Dites-le en commentaire. » La question s'affiche aussi à l'écran. La chaîne demande l'avis des spectateurs sans donner le sien. Le 10 décembre 2026 au soir, l'autrice a redit la question (enregistrement 48) : « la répartition actuelle » était inexact avant l'entrée en fonction du 1er janvier 2027 ; le texte monté est « la nouvelle répartition du gouvernement ».",
 "Tout ce texte est une proposition de l'agent. Rien n'est à enregistrer avant ta validation. Tu peux changer chaque phrase : c'est ton texte qui sera monté.",
 "Le fil du reel : l'accroche part du fait du jour et pose une question de droit ; la réponse tient en deux temps (la Constitution demande un équilibre sans fixer de chiffres ; deux élus du même canton sont permis depuis la suppression de la clause cantonale). La chaîne ne dit pas si la nouvelle répartition est équitable : elle dit ce que le texte exige et qui en décide.",
 "Passage 01 : « du jamais-vu depuis 1848 » vise deux Tessinois en même temps, pas le fait qu'il n'y ait qu'une Romande (c'était déjà le cas en 1966, selon la RTS et Watson). Sources : Keystone-ATS (Bluewin), 20 minutes, Watson, consultés le 10 décembre 2026.",
 "Passage 02 : quatre Alémaniques, deux Tessinois, une Romande (Le Temps, RTS, Keystone-ATS). « Comptera » : Marco Chiesa n'est pas encore entré en fonction. Aucun autre nom que le sien n'est dit.",
 "Passage 03, facultatif : chiffres de l'Office fédéral de la statistique pour 2023 (allemand et suisse allemand 61 %, français 23 %, italien 8 %, romanche 0,5 %), lus dans un extrait de la publication, à relire. Avec ce passage, le spectateur a de quoi se faire son idée ; sans lui, le reel reste sur le droit. Si tu le gardes, les deux nombres s'affichent ; sinon, aucun pourcentage à l'écran.",
 "Passage 04 : texte exact de l'article 175 alinéa 4 de la Constitution, relu sur Fedlex le 10 décembre 2026 (état le 3 mars 2024).",
 "Passage 05 : reprend le passage 29 du script validé de la vidéo sur le Conseil fédéral (« sans fixer de quotas précis »).",
 "Passage 06 : la clause cantonale (pas plus d'un membre du Conseil fédéral par canton) a été supprimée par la votation du 7 février 1999, acceptée par le peuple et les cantons ; les explications du Conseil fédéral disaient que l'Assemblée fédérale pourrait choisir plus d'une personne du même canton, en veillant à la représentation équitable des régions et des langues. L'alinéa 4 actuel vient de cette votation (note de Fedlex).",
 "Passage 07 : c'est l'Assemblée fédérale qui élit (art. 168 al. 1 et 175 al. 2 de la Constitution) ; l'équilibre se joue donc à chaque élection. Le reel ne dit rien d'un contrôle par un tribunal : je ne l'ai pas vérifié.",
 "Choix d'image, soumis à ta validation avant tout rendu : sept sièges et sept bonshommes de la série, sans ressemblance ; la langue de chacun est montrée par une bulle (« Grüezi », « Buongiorno », « Bonjour ») et une étiquette de langue, pas par un drapeau cantonal ; seul Marco Chiesa porte une étiquette de nom, puisque tu le nommes ; la Constitution ouverte à l'article 175 ; pour 1999, une urne et l'ancienne règle barrée. Aucun parti.",
 "Enregistrement : comme ce matin, au calme, téléphone près de la bouche, deux secondes entre deux passages.",
]
DIRECTION_GENERALE = "Direction générale : une minute, sur le ton de l'explication tranquille. L'accroche étonnée ; la citation de la Constitution plus lente que le reste ; l'anecdote de 1999 comme une confidence."
