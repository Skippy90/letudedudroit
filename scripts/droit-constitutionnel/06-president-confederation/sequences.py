"""Source unique du script « À quoi sert le président de la Confédération ? » (droit constitutionnel, épisode 06).
Lu par tools/script_arret_annote.py. Texte PROPOSÉ par l'agent le 11 décembre 2026, à la demande de l'autrice
(« après on en fera une sur le président de la Confédération ? », puis « ajoute tout ça au texte pour la vidéo ») : ce n'est pas encore son texte.
Tout est à réécrire ou à valider par elle avant l'enregistrement ; c'est sa version qui sera montée."""
import re

TITRE = "À quoi sert le président de la Confédération ? | Droit suisse"
SOUS_TITRE = "Droit constitutionnel · Épisode 06 · 63 passages · texte dit par l'autrice le 20 décembre 2026 (formule de fin reprise de l'enregistrement de l'article 36)"
REF = "President Confederation"
ENTETE = "L’ÉTUDE DU DROIT / DROIT CONSTITUTIONNEL · SCRIPT DE VOIX OFF · TEXTE ENREGISTRÉ"
PARTIES = [(1, "01 — Introduction : un président pour un an"), (6, "02 — Qui le choisit, et pour combien de temps ?"),
           (12, "03 — Pourquoi connaît-on son nom à l'avance ?"), (18, "04 — Que fait-il pendant son année ?"),
           (27, "05 — Que peut-il décider seul ?"), (34, "06 — Ce que le président n'est pas"),
           (40, "07 — Combien gagne-t-il ?"), (43, "08 — Quelques records"), (49, "09 — Les cinq choses à retenir"), (55, "10 — La question pour vous")]
TEXTE_MODIFIE = {28, 40, 43, 59, 60, 61}   # ce que l'autrice a dit autrement le 20 décembre 2026, et la formule de fin reprise (voir audit.md)
DIRECTION_MODIFIEE = set()
_E = {1: ("ACCROCHE", "intrigant, posé"), 6: ("L'ÉLECTION", "clair, pas à pas"), 12: ("LE TOUR DE RÔLE", "récit, sans hâte"),
      18: ("LES TÂCHES", "net, une tâche à la fois"), 27: ("L'URGENCE", "précis, un peu plus grave"), 34: ("LE PIÈGE", "posé, comparatif"),
      40: ("LE TRAITEMENT", "net, chiffres détachés"), 43: ("LES RECORDS", "léger, un fait à la fois"), 49: ("À RETENIR", "un point à la fois"),
      55: ("CAS PRATIQUE", "posé, puis chaleureux")}
_T = {
1: "Le premier janvier 2027, la Suisse change de président. Ignazio Cassis succède à Guy Parmelin.",
2: "Pourtant, vous n'avez pas voté. Ce sont les parlementaires qui l'ont élu, le 9 décembre. Et dans un an, il devra céder sa place.",
3: "Il ne choisit pas ses collègues. Il ne peut pas les renvoyer. Et la fonction lui rapporte douze mille francs de plus par an.",
4: "Alors, à quoi sert le président de la Confédération ? Qui le choisit ? Que peut-il décider seul ? Et qui est, au juste, le chef de l'État suisse ?",
5: "Bienvenue sur L'étude du droit.",
6: "Le président de la Confédération est élu par l'Assemblée fédérale : les deux chambres du Parlement, réunies.",
7: "Il est forcément choisi parmi les sept membres du Conseil fédéral. Impossible d'élire quelqu'un d'autre.",
8: "L'élection a lieu chaque année en décembre, pendant la session d'hiver. Le vote est secret. Il faut plus de la moitié des bulletins valables.",
9: "Le mandat dure un an. Et l'article 176 de la Constitution interdit de l'enchaîner : le président ne peut pas être réélu pour l'année suivante.",
10: "Le même jour, le Parlement élit un vice-président du Conseil fédéral. Là aussi, pour un an. Et le président sortant ne peut pas prendre cette place.",
11: "Nous avons détaillé ce scrutin dans la vidéo sur l'élection du Conseil fédéral.",
12: "En droit, le Parlement est libre. Il peut élire n'importe lequel des sept, sauf le président sortant.",
13: "En pratique, le résultat est presque toujours prévisible. Une règle non écrite s'applique : le tour de rôle, selon l'ancienneté.",
14: "Les membres du Conseil fédéral deviennent vice-président, puis président l'année suivante, chacun à son tour.",
15: "Cette règle ne figure dans aucune loi. Elle s'est pourtant imposée vers 1890.",
16: "La dernière exception remonte à 1918. Gustave Ador, entré au Conseil fédéral en juin 1917, est élu président pour 1919, après un an et demi seulement au gouvernement.",
17: "Ce qui varie, c'est le score. Pour 2027, Ignazio Cassis obtient cent cinquante-cinq voix. Pour 2011, Micheline Calmy-Rey avait été élue avec cent six voix : le résultat le plus faible depuis 1979.",
18: "Première tâche : il dirige le Conseil fédéral. Il prépare les délibérations, il établit la liste des objets à examiner, et il dirige les séances.",
19: "Il cherche aussi à concilier les points de vue. Et il peut charger un collègue de présenter un dossier dans un certain délai.",
20: "Lors des votes, il vote comme les autres. Mais en cas d'égalité, sa voix compte double. Sauf lorsqu'il s'agit de nominations.",
21: "Deuxième tâche : il représente le Conseil fédéral, en Suisse et à l'étranger.",
22: "Il représente aussi le gouvernement devant le Parlement. C'est le cas lors des débats sur le programme de la législature et sur les objectifs annuels.",
23: "Il est encore chargé des relations avec les cantons, pour les questions générales d'intérêt commun.",
24: "S'y ajoutent des traditions. Le président prononce les allocutions du Nouvel An et du premier août. Et il reçoit le corps diplomatique au Palais fédéral.",
25: "Pendant ce temps, il garde son département. Ignazio Cassis reste chef des affaires étrangères. Une année de présidence, ce sont donc deux fonctions à la fois.",
26: "Pour l'épauler, un service présidentiel existe depuis 2015. Il est rattaché à la Chancellerie fédérale.",
27: "Que peut-il décider seul ? En règle générale, les décisions appartiennent au collège. Mais la loi donne au président quelques compétences pour agir seul.",
28: "La principale, c'est l'urgence, à l'article 26 de la loi sur l'organisation du gouvernement. Le président peut alors ordonner des mesures provisionnelles, c'est-à-dire des mesures provisoires.",
29: "Et si le Conseil fédéral ne peut pas être réuni, le président décide à sa place.",
30: "Mais il y a une contrepartie. Les décisions prises dans ces situations doivent ensuite être soumises à la ratification du Conseil fédéral.",
31: "Le collège peut aussi lui confier une affaire importante qui relève d'un autre département. Mais jamais au-delà de la fin de son année.",
32: "L'inverse existe. En situation extraordinaire, si l'affaire relève de son propre département, le collège peut confier la direction des débats au vice-président.",
33: "Et s'il est empêché ? Le vice-président le remplace, et il assume alors toutes ses obligations.",
34: "Voici le piège classique. Le mot président fait penser à un chef d'État. En Suisse, ce n'est pas le cas.",
35: "Le chef de l'État, c'est le Conseil fédéral tout entier. Quand un chef d'État étranger est reçu en visite officielle, c'est le Conseil fédéral qui l'accueille.",
36: "Le président n'est pas non plus un chef de gouvernement. Il ne nomme pas ses collègues, et il ne dirige pas leurs départements.",
37: "C'est pourquoi on dit de lui qu'il est primus inter pares : le premier parmi ses pairs.",
38: "Autre particularité : du point de vue suisse, le président ne part pas en visite d'État, mais en visite présidentielle. Et ces voyages officiels à l'étranger ne sont devenus la règle que depuis les années 1990.",
39: "Bien avant cela, un déplacement est resté dans les mémoires. En 1906, le Conseil fédéral se rend en corps à Domodossola, en Italie, pour l'inauguration du tunnel du Simplon.",
40: "Et combien gagne-t-il ? Le même traitement que ses six collègues : environ 478 000 francs brut par an, en 2026.",
41: "S'y ajoute une indemnité présidentielle : douze mille francs pour l'année.",
42: "Cette indemnité est prévue par la loi sur les traitements des magistrats. Son montant est fixé dans le budget de la Confédération.",
43: "Pour compléter cette vidéo sur le président de la Confédération, j'ai décidé de compiler pour vous quelques faits intéressants sur cette position. Le premier président de la Confédération s'appelait Jonas Furrer. C'était en 1848.",
44: "Le record appartient à Karl Schenk et à Emil Welti : six présidences chacun.",
45: "À l'inverse, une vingtaine de conseillers fédéraux n'ont jamais été présidents.",
46: "Un seul président est mort pendant son année : Wilhelm Hertenstein, en 1888. Et aucun n'a jamais démissionné en cours de mandat.",
47: "La première présidente s'appelle Ruth Dreifuss, en 1999. Au total, dix présidences ont été exercées par une femme.",
48: "Autre curiosité : jusqu'en 1920, le président dirigeait le plus souvent les affaires étrangères. Des conseillers fédéraux changeaient donc de département d'une année à l'autre.",
49: "Retenons maintenant cinq éléments essentiels.",
50: "Premièrement, le président de la Confédération est un membre du Conseil fédéral, élu par le Parlement pour un an.",
51: "Deuxièmement, il ne peut pas être réélu pour l'année suivante. Et selon une règle non écrite, la présidence revient à chacun, à tour de rôle.",
52: "Troisièmement, il dirige le Conseil fédéral et il le représente. Mais il garde son département.",
53: "Quatrièmement, il peut décider seul dans quelques cas, surtout en cas d'urgence. Ses décisions d'urgence doivent ensuite être soumises au collège pour ratification.",
54: "Cinquièmement, il n'est ni chef de l'État, ni chef du gouvernement. Il est le premier parmi ses pairs.",
55: "Terminons par un petit cas pratique. Une nuit, une crise grave éclate. Le président de la Confédération tente de réunir le Conseil fédéral. C'est impossible : ses collègues sont injoignables.",
56: "Il prend alors, seul, une décision qui revient normalement au gouvernement tout entier.",
57: "Le lendemain, un conseiller fédéral proteste. Selon lui, cette décision ne vaut rien : en Suisse, le gouvernement décide en collège.",
58: "Question : a-t-il raison ? Et que doit faire le président, une fois le collège réuni ?",
59: "Écrivez votre réponse en commentaire.",
60: "Pensez à mettre un pouce bleu, à vous abonner à la chaîne et à activer la cloche pour ne pas manquer les prochaines vidéos.",
61: "Et si vous étudiez le droit en Suisse, vous retrouverez également nos fiches de révision, avec les articles essentiels, les schémas et les cas pratiques corrigés. Le lien est dans la description.",
62: "N'hésitez pas à partager cette vidéo avec quelqu'un qu'elle pourrait intéresser.",
63: "À bientôt sur L'étude du droit !",
}
# Liaisons marquées par règle, comme dans l'épisode 05 : seulement les liaisons obligatoires.
_AVANT = "les des ces ses mes tes nos vos leurs aux un son mon ton certains certaines plusieurs quelques deux trois six nous vous ils elles on en dans sans très".split()
def _lier(t):
    return re.sub(r"(?<![\w'’-])(" + "|".join(_AVANT) + r") (?=[aâàeéèêiîoôuûœAÂÀEÉÈÊIÎOÔUÛŒ])(?!(?:et|ou|où|un|une|onze|oui|à|au|aux|en)\b)",
                  lambda m: m.group(1) + "‿", t, flags=re.IGNORECASE)
T = {n: _lier(t) for n, t in _T.items()}
def _e(n):
    return _E[max(k for k in _E if k <= n)]
# Base légale de chaque passage, affichée en marge de la feuille (demande de l'autrice : « où sont les dispositions légales dans le texte ? »).
# À l'image, elle s'affiche en bloc « Art. … » en bas de l'écran, comme le prévoit la charte.
_LOI = {2: "art. 176 al. 2 et 3 Cst.", 3: "art. 175 al. 2 Cst. ; loi sur les traitements des magistrats, art. 1 al. 3", 6: "art. 176 al. 2 Cst. ; art. 134 LParl",
        7: "art. 176 al. 2 Cst.", 8: "art. 130 al. 1 à 3 LParl", 9: "art. 176 al. 2 et 3 Cst.", 10: "art. 176 al. 2 et 3 Cst. ; art. 134 LParl", 12: "art. 176 al. 2 et 3 Cst.",
        13: "aucune : règle non écrite", 14: "aucune : règle non écrite", 15: "aucune : règle non écrite", 18: "art. 25 al. 1 et 2 et 18 al. 1 LOGA",
        19: "art. 25 al. 2 let. b et bbis LOGA", 20: "art. 19 al. 3 LOGA", 21: "art. 28 LOGA", 22: "art. 9 Org CF", 23: "art. 29 LOGA", 24: "aucune : traditions",
        25: "art. 35 al. 2 LOGA", 27: "art. 177 al. 1 Cst. ; art. 26 LOGA", 28: "art. 26 al. 1 LOGA", 29: "art. 26 al. 2 LOGA", 30: "art. 26 al. 3 LOGA",
        31: "art. 10 Org CF", 32: "art. 11 let. a Org CF", 33: "art. 27 al. 1 LOGA", 35: "aucune : formule de la Confédération", 36: "art. 175 al. 2 Cst. ; art. 37 al. 1 LOGA",
        40: "ordonnance sur les traitements des magistrats, art. 1", 41: "loi sur les traitements des magistrats, art. 1 al. 3", 42: "loi sur les traitements des magistrats, art. 1 al. 3",
        50: "art. 176 al. 2 Cst.", 51: "art. 176 al. 3 Cst.", 52: "art. 25, 28 et 35 al. 2 LOGA", 53: "art. 26 LOGA", 58: "art. 26 al. 2 et 3 LOGA"}
S = [(n, _e(n)[0], _e(n)[1], ("Base légale : " + _LOI[n].rstrip(".") + ".") if n in _LOI else "", T[n]) for n in range(1, 64)]
VOIX = [("fiches de révision, avec", "fiches de révision. Avec"), ("les schémas et les cas pratiques corrigés", "les schémas. Et les cas pratiques corrigés"), ("Autre particularité : du point de vue suisse", "Autre particularité. Du point de vue suisse"), ("interdit de l'enchaîner : le président", "interdit de l'enchaîner. Le président"), ("article 176", "article cent septante-six"), ("article 26", "article vingt-six"), ("le 9 décembre", "le neuf décembre"), ("les années 1990", "les années nonante"), ("478 000 francs", "quatre cent septante-huit mille francs"),
        ("2027", "deux mille vingt-sept"), ("2026", "deux mille vingt-six"), ("2015", "deux mille quinze"), ("2011", "deux mille onze"), ("1917", "mille neuf cent dix-sept"),
        ("1999", "mille neuf cent nonante-neuf"), ("1979", "mille neuf cent septante-neuf"), ("1920", "mille neuf cent vingt"),
        ("1919", "mille neuf cent dix-neuf"), ("1918", "mille neuf cent dix-huit"), ("1906", "mille neuf cent six"),
        ("1890", "mille huit cent nonante"), ("1888", "mille huit cent huitante-huit"), ("1848", "mille huit cent quarante-huit")]
NOTES = [
 "PROPOSITION de l'agent, à la demande de l'autrice (11 décembre 2026). Rien n'est à enregistrer avant sa validation ; elle peut réécrire chaque passage, c'est son texte qui sera monté.",
 "Textes ouverts sur Fedlex le 11 décembre 2026 : Constitution fédérale (état le 3 mars 2024), art. 175 et 176 ; loi sur le Parlement (état le 2 mars 2026), art. 130, 133 et 134 ; loi sur l'organisation du gouvernement et de l'administration, LOGA (état le 1er mai 2025), art. 16, 18, 19, 25 à 29 et 35 ; ordonnance sur l'organisation du Conseil fédéral, Org CF (état le 1er mars 2025), art. 1, 9, 10 et 11 ; loi fédérale concernant les traitements et la prévoyance professionnelle des magistrats (état le 1er janvier 2007), art. 1 ; ordonnance de l'Assemblée fédérale du même nom (état le 1er janvier 2002), art. 1.",
 "Pages officielles lues le 11 décembre 2026 par l'outil de lecture de pages, deux fois chacune (lecture, puis contrôle fait par fait) : Confédération, « La fonction de la présidence de la Confédération » et « Histoire de la présidence de la Confédération » ; Confédération, « Revenu, voiture, voyages » (extrait de recherche) ; Services du Parlement, page et fiche « Élection du président ou de la présidente de la Confédération » ; DFAE, page de la présidence 2027. À relire par la relectrice : l'agent n'a pas eu le texte brut de ces pages.",
 "Suite des épisodes 03 (l'élection, partie 09) et 05 (le fonctionnement, partie 07), sans les répéter : le scrutin lui-même n'est pas refait (passage 11), les tâches sont développées, et l'usage, la rémunération et l'histoire sont nouveaux.",
 "Passages 01 à 03 : accroche d'actualité, comme l'autrice l'a demandée pour l'épisode 05. Élection du 9 décembre 2026 : Ignazio Cassis président pour 2027, 155 voix sur 201 bulletins valables, Albert Rösti vice-président (page de la Confédération « Élection au Conseil fédéral : 9 décembre 2026 », DFAE, Keystone-ATS). « Il ne peut pas les renvoyer » : aucun texte lu ne donne ce pouvoir au président ; les membres sont élus par l'Assemblée fédérale pour quatre ans (art. 175 al. 2 et 3 Cst.). « Douze mille francs » : voir passages 40 à 42.",
 "Passages 06 à 10 : art. 176 al. 2 et 3 Cst. ; art. 134 et 130 al. 1 à 3 LParl. Chambres réunies : art. 157 al. 1 let. a Cst., cité par les Services du Parlement et vérifié pour l'épisode 04, non rouvert aujourd'hui. « En décembre, pendant la session d'hiver » : le mercredi de la deuxième semaine, selon les Services du Parlement (ce n'est pas dans la loi).",
 "Passages 12 à 16 : règle non écrite selon les Services du Parlement et la Confédération ; imposée vers 1890 ; dernière entorse en 1918 (Gustave Ador, président pour 1919) selon la page d'histoire de la Confédération. Cette page dit « quelques mois » après son entrée ; or il est entré au Conseil fédéral le 26 juin 1917 (encyclopédie 1914-1918-online, fiche de la Confédération sur ses départements dès 1917) : le passage 16 dit donc « un an et demi ». « Sauf le président sortant » : art. 176 al. 3 Cst. L'élection contestée de 1858 n'est pas racontée : la Confédération et le Parlement n'en donnent pas le même récit.",
 "Passage 17 : 155 voix (sources du passage 01) ; 106 voix pour la présidence 2011, résultat le plus faible depuis 1979 selon la fiche des Services du Parlement (l'élection a eu lieu en décembre 2010). Aucun record de voix n'est dit : les sources donnent des records différents selon la période et la taille de l'Assemblée. Aucun parti n'est nommé. À l'autrice de dire si elle garde ce nom.",
 "Passages 18 à 20 : art. 25 al. 1 et al. 2 let. b et bbis, art. 18 al. 1 et art. 19 al. 3 LOGA.",
 "Passages 21 à 23 : art. 28 LOGA ; art. 9 Org CF (programme de la législature, objectifs annuels ; le rapport de gestion n'est pas dit) ; art. 29 LOGA.",
 "Passage 24 : traditions décrites par la Confédération et par le DFAE, sans base légale. Passage 25 : art. 35 al. 2 LOGA ; Ignazio Cassis garde le DFAE (répartition du 10 décembre 2026). Passage 26 : page de la Confédération sur l'année présidentielle 2026.",
 "Passages 27 à 30 : art. 26 al. 1 à 3 LOGA. Non dit : l'al. 4 (affaires de nature essentiellement formelle que le président peut régler seul sur autorisation). Le passage 27 parle de « quelques compétences », ce qui réserve cet al. 4 ; les passages 30 et 53 limitent la ratification aux décisions d'urgence (al. 1 à 3) ; comme chef de département, le président décide dans son département comme ses collègues.",
 "Passages 31 à 33 : art. 10 al. 1 et al. 2 let. a Org CF ; art. 11 let. a Org CF (let. b non dite : l'affaire peut aussi être confiée à un autre membre) ; art. 27 al. 1 LOGA.",
 "Passages 34 à 37 : page « La fonction de la présidence » de la Confédération (pas le chef de l'État ; le Conseil fédéral dans son ensemble accueille les chefs d'État étrangers ; primus inter pares). « Il ne nomme pas ses collègues » : art. 175 al. 2 Cst. « Il ne dirige pas leurs départements » : art. 37 al. 1 LOGA.",
 "Passages 38 et 39 : même page (le président ne se rend pas en visite d'État, mais un pays peut le recevoir à ce titre ; la Suisse parle de visite présidentielle ; depuis les années 1990, la règle veut qu'il entreprenne des voyages officiels à l'étranger ; Domodossola, 1906). « Restée dans les mémoires » est une formule de l'agent.",
 "Passages 40 à 42 : 478 166 francs brut par an au 1er janvier 2026 et 12 000 francs d'indemnité présidentielle (page de la Confédération) ; art. 1 al. 3 de la loi sur les traitements des magistrats. Le traitement est adapté au renchérissement : le chiffre change en principe au 1er janvier 2027, d'où « environ » et « en 2026 ». Non dit : le forfait de 30 000 francs pour frais, commun aux sept membres.",
 "Passages 43 à 48 : page d'histoire de la Confédération (Furrer, 1848 et 1849 ; Schenk et Welti, six fois ; une vingtaine sur 119 ; Hertenstein, 1888 ; aucune démission ; Dreifuss, 1999 ; dix présidences féminines jusqu'en 2025 ; présidence et Département politique réunis jusqu'en 1920, avec des interruptions). Le Dictionnaire historique de la Suisse parle de « permutations annuelles ».",
 "Passages 55 à 58 et correction : art. 26 al. 2 et 3 LOGA. Cas fictif.",
 "Relecture croisée du 11 décembre 2026 (rapport d'un autre assistant sur les épisodes 05 et 06, transmis par l'autrice) : chaque remarque a été vérifiée ; passages 13, 16, 27, 28, 30, 38, 39, 47 et 53 retouchés, marqués d'un trait ambre. Détail dans audit.md.",
 "Bases légales : chaque passage qui énonce une règle porte sa base légale en marge (« Base légale : … ») ; elle s'affichera à l'écran, en bloc « Art. … ». Quand la marge dit « aucune », le passage décrit un usage, pas une règle de droit. Deux articles sont dits à voix haute (passages 09 et 28) et la loi sur les traitements des magistrats est nommée (passage 42). Abréviations : Cst. = Constitution fédérale ; LParl = loi sur le Parlement ; LOGA = loi sur l'organisation du gouvernement et de l'administration ; Org CF = ordonnance sur l'organisation du Conseil fédéral.",
 "Liaisons marquées par règle (déterminant ou pronom sujet devant voyelle, « en », « dans », « sans », « très »). À compléter ou à retirer à ta guise. Les années sont écrites en chiffres ; tts.txt les donne à la manière romande (nonante, huitante).",
 "La promotion des fiches et l'appel à l'abonnement figurent uniquement à la fin (passages 60 et 61).",
]
DIRECTION_GENERALE = "Direction générale : ton clair et calme, phrases détachées, une respiration entre deux passages. Les nombres et les dates se disent en toutes lettres (voir tts.txt)."
