"""Source unique du script « Comment fonctionne le Conseil fédéral ? » (droit constitutionnel, épisode 05).
Lu par tools/script_arret_annote.py. Texte PROPOSÉ par l'agent le 11 décembre 2026, à la demande de l'autrice
(« une vidéo sur le fonctionnement du Conseil fédéral et la répartition des départements ») : ce n'est pas encore son texte.
Tout est à réécrire ou à valider par elle avant l'enregistrement ; c'est sa version qui sera montée."""
import re

TITRE = "Comment fonctionne le Conseil fédéral ? | Droit suisse"
SOUS_TITRE = "Droit constitutionnel · Épisode 05 · 62 passages · proposition du 11 décembre 2026, version 6, enregistrée par l'autrice le 11 décembre 2026 (enregistrements 49 et 51)"
REF = "Fonctionnement Conseil federal"
ENTETE = "L’ÉTUDE DU DROIT / DROIT CONSTITUTIONNEL · SCRIPT DE VOIX OFF · PROPOSITION À VALIDER"
PARTIES = [(1, "01 — Introduction : un nouvel élu, un département déjà attribué"), (6, "02 — Que fait le Conseil fédéral ?"),
           (11, "03 — Sept membres, sept départements"), (18, "04 — Qui reçoit quel département ?"),
           (30, "05 — Comment sept personnes prennent une décision"), (38, "06 — La collégialité : défendre une décision que l'on a combattue"),
           (44, "07 — Que fait le président de la Confédération ?"), (49, "08 — Les cinq choses à retenir"), (55, "09 — La question pour vous")]
TEXTE_MODIFIE = {1, 2, 3, 6, 8, 10, 20, 24, 27, 28, 29, 30, 32, 41, 47, 48}   # 8, 24, 29, 30, 32, 41 : après la relecture externe ; 1 à 3, 27, 28, 48 : accroche d'actualité demandée par l'autrice et renvoi vers la vidéo sur le président (11 décembre 2026)
DIRECTION_MODIFIEE = set()
_E = {1: ("ACCROCHE", "intrigant, posé"), 6: ("LE RÔLE", "clair, pédagogique"), 11: ("LES DÉPARTEMENTS", "net, un élément à la fois"),
      18: ("LA RÉPARTITION", "pas à pas"), 30: ("LA DÉCISION", "précis, chiffres détachés"), 38: ("LA COLLÉGIALITÉ", "posé, nuancé"),
      44: ("LA PRÉSIDENCE", "clair, comparatif"), 49: ("À RETENIR", "un point à la fois"), 55: ("CAS PRATIQUE", "posé, puis chaleureux")}
_T = {
1: "Marco Chiesa vient d'être élu au Conseil fédéral. Dès le lendemain, on sait déjà quel département il dirigera en 2027 : l'économie, la formation et la recherche.",
2: "Ce n'est pas le Parlement qui l'a décidé. Ce n'est pas son parti non plus. Et lui-même n'avait pas le droit de refuser.",
3: "Qui décide, alors ? Le Conseil fédéral lui-même. Sept personnes dirigent chacune un département, mais elles décident ensemble. Au point de devoir parfois défendre une décision contre laquelle elles ont voté. Comment est-ce possible ?",
4: "Bienvenue sur L'étude du droit.",
5: "Dans la vidéo sur l'élection du Conseil fédéral, nous avons vu comment ses membres sont choisis. Aujourd'hui, nous regardons la suite : comment le gouvernement travaille, une fois élu.",
6: "La Constitution définit le Conseil fédéral en une phrase, à l'article 174. Il est l'autorité directoriale et exécutive suprême de la Confédération.",
7: "Directoriale : il fixe le cap. Il détermine les buts de sa politique. Il planifie et il coordonne les activités de l'État.",
8: "Exécutive : il veille à la mise en œuvre de la législation. Et il dirige l'administration fédérale.",
9: "Il a encore d'autres tâches. Il prépare les projets de loi soumis au Parlement. Il élabore le projet du budget. Il est chargé des affaires étrangères. Et il édicte des ordonnances, quand la Constitution ou une loi l'y autorise.",
10: "Pour accomplir tout cela, la Constitution pose deux principes, à l'article 177. Le Conseil fédéral décide en collège. Et ses affaires sont réparties entre ses membres, par département.",
11: "Commençons par les départements. L'administration fédérale est divisée en départements. Chacun est dirigé par un membre du Conseil fédéral.",
12: "Sept membres, donc sept départements. Les affaires étrangères. L'intérieur. La justice et la police. La défense, la protection de la population et les sports. Les finances. L'économie, la formation et la recherche. Et l'environnement, les transports, l'énergie et la communication.",
13: "Chaque département regroupe des offices. L'Office fédéral de la santé publique, par exemple, est rattaché au Département de l'intérieur. L'OFROU est rattaché au département chargé des transports.",
14: "La personne placée à la tête d'un département est souvent appelée ministre. La loi, elle, parle de chef de département.",
15: "Le chef de département dirige son département sous sa propre responsabilité politique. Il peut donner des instructions, procéder à des contrôles et intervenir lui-même dans une affaire.",
16: "À côté des sept départements, il y a la Chancellerie fédérale. C'est l'état-major du Conseil fédéral. Elle est dirigée par le chancelier ou la chancelière de la Confédération.",
17: "Le chancelier prend part aux séances du gouvernement. Mais il n'est pas un huitième conseiller fédéral. Sa voix est consultative : il donne son avis, il ne vote pas.",
18: "Reste une question : qui reçoit quel département ?",
19: "Ce n'est pas le Parlement qui décide. Le Parlement élit les membres du gouvernement. Il n'élit pas un chef des finances, ni une cheffe de la justice.",
20: "Ce ne sont pas non plus les partis politiques. L'article 35 de la loi sur l'organisation du gouvernement est clair : le Conseil fédéral répartit lui-même les départements entre ses membres.",
21: "Quand ? Après chaque renouvellement intégral, et après chaque élection d'un nouveau membre. C'est le Conseil fédéral, dans sa nouvelle composition, qui procède à la répartition.",
22: "Comment ? Les membres s'expriment par ordre d'ancienneté. Celui qui siège depuis le plus longtemps dit en premier ce qu'il souhaite : garder son département, ou en changer. Le nouvel élu s'exprime en dernier.",
23: "L'ancienneté ne dépend pas de l'âge. Elle dépend de la date de la première élection au Conseil fédéral.",
24: "Attention : l'ancienneté donne un ordre de parole, pas un droit. La répartition reste une décision du collège. Faute d'accord, le collège peut voter.",
25: "Autre règle, plus surprenante. Chaque membre est tenu d'accepter le département qui lui est attribué. Il ne peut pas le refuser.",
26: "Et rien n'est figé. Le Conseil fédéral peut modifier la répartition des départements en tout temps.",
27: "Revenons à l'exemple du début. Le 9 décembre 2026, l'Assemblée fédérale élit Marco Chiesa au Conseil fédéral. Dès le lendemain, le gouvernement, dans sa nouvelle composition, répartit les départements.",
28: "Résultat : les six membres déjà en place gardent leur département. Le nouvel élu reprend celui qui se libère. Cette répartition vaut dès le premier janvier 2027.",
29: "Chaque chef de département a aussi un suppléant, choisi parmi les autres membres. Et lors de sa première séance ordinaire, le Conseil fédéral confirme formellement la répartition.",
30: "Passons au second principe : le Conseil fédéral décide en collège. Chaque département prépare ses dossiers. Mais les affaires importantes sont tranchées par le collège.",
31: "Le gouvernement se réunit, en règle générale, une fois par semaine. Le président de la Confédération dirige la séance. Et les délibérations ne sont pas publiques.",
32: "Avant d'être tranchée par le Conseil fédéral, une affaire est soumise à ses membres. C'est la procédure de co-rapport. Elle prépare la décision : le collège peut ensuite se concentrer sur l'essentiel.",
33: "Pour décider valablement, quatre membres au moins doivent être présents.",
34: "La décision se prend à la majorité des voix. L'abstention est permise. Mais attention : toute décision doit réunir au moins trois voix.",
35: "Un exemple. Les sept membres sont présents. Trois votent oui, deux votent non, deux s'abstiennent. La proposition est acceptée, par trois voix contre deux.",
36: "Autre exemple. Quatre membres seulement sont présents. Deux votent oui, un vote non, un s'abstient. Le oui est en tête, mais avec deux voix seulement. Il en faut trois : aucune décision n'est prise.",
37: "Et en cas d'égalité ? Le président vote comme les autres. Mais si les voix sont à égalité, la sienne compte double. Sauf lorsqu'il s'agit de nominations.",
38: "Une fois la décision prise, elle n'est plus celle d'une majorité. Elle devient la décision du Conseil fédéral tout entier.",
39: "La loi le dit expressément : les membres du Conseil fédéral défendent les décisions prises par le collège. Tous. Y compris ceux qui ont voté contre.",
40: "Imaginons une conseillère fédérale opposée à un projet. Elle est mise en minorité. Devant le Parlement, puis devant la presse, c'est pourtant ce projet qu'elle défend, au nom du gouvernement.",
41: "C'est le principe de collégialité. Le Conseil fédéral assume collégialement ses responsabilités gouvernementales. En règle générale, aucun membre ne décide seul des affaires de grande importance.",
42: "Voici le piège classique. On croit souvent qu'un conseiller fédéral décide seul dans son domaine. En réalité, il porte deux casquettes : chef de son département, et membre d'un collège de sept personnes.",
43: "Les affaires courantes peuvent être réglées dans les départements et dans leurs offices. Mais les affaires de grande importance, ou de portée politique, reviennent au collège.",
44: "Et le président de la Confédération ? Dans la vidéo sur l'élection du Conseil fédéral, nous avons vu qu'il est élu pour un an.",
45: "Son rôle : il dirige le Conseil fédéral. Il prépare les délibérations. Il établit la liste des objets à examiner. Et il cherche à concilier les points de vue.",
46: "Il représente aussi le Conseil fédéral, en Suisse et à l'étranger.",
47: "Il dispose aussi de compétences exceptionnelles, notamment en cas d'urgence.",
48: "Pour le reste, il demeure un membre du collège, et il continue de diriger son propre département. Il n'est pas un chef de gouvernement. Une vidéo sur le président de la Confédération, qui sera à venir, lui est consacrée.",
49: "Retenons maintenant cinq éléments essentiels.",
50: "Premièrement, le Conseil fédéral est l'autorité directoriale et exécutive suprême de la Confédération. Il compte sept membres.",
51: "Deuxièmement, chaque membre dirige l'un des sept départements de l'administration fédérale.",
52: "Troisièmement, le Conseil fédéral répartit lui-même les départements. Ses membres s'expriment par ordre d'ancienneté, et chacun doit accepter le département attribué.",
53: "Quatrièmement, les décisions importantes se prennent en collège, à la majorité, avec trois voix au moins. Ensuite, chaque membre défend la décision commune.",
54: "Cinquièmement, le président de la Confédération dirige le collège et le représente. Mais il n'est pas un chef de gouvernement.",
55: "Terminons par un petit cas pratique. Une nouvelle conseillère fédérale vient d'être élue. Elle annonce qu'elle veut diriger le Département des finances, et aucun autre.",
56: "Lors de la répartition, le collège lui attribue pourtant le département chargé de la défense. Elle proteste. Selon elle, le Parlement l'a élue pour son expérience des finances publiques.",
57: "Question : peut-elle refuser le département qui lui a été attribué ? Et qui a le dernier mot sur la répartition ?",
58: "Écrivez votre réponse en commentaire. Vous trouverez la correction et les références juridiques dans la description de la vidéo.",
59: "Si cette vidéo vous a aidé à mieux comprendre le Conseil fédéral, pensez à mettre un pouce bleu, à vous abonner à la chaîne et à activer la cloche pour ne pas manquer les prochaines vidéos.",
60: "Et si vous étudiez le droit suisse, vous retrouverez également nos fiches de révision, avec les articles essentiels, les schémas et les cas pratiques corrigés. Le lien se trouve dans la description.",
61: "N'hésitez pas à partager cette vidéo avec quelqu'un qu'elle pourrait intéresser.",
62: "À bientôt sur L'étude du droit !",
}
# Liaisons marquées par règle, comme dans les épisodes 03 et 04 : seulement les liaisons obligatoires
# (déterminant ou pronom sujet devant voyelle, « en », « dans », « sans », « très »). Jamais devant « et », « ou », un h ou un nombre.
_AVANT = "les des ces ses mes tes nos vos leurs aux un son mon ton certains certaines plusieurs quelques deux trois six nous vous ils elles on en dans sans très".split()
def _lier(t):
    return re.sub(r"(?<![\w'’-])(" + "|".join(_AVANT) + r") (?=[aâàeéèêiîoôuûœAÂÀEÉÈÊIÎOÔUÛŒ])(?!(?:et|ou|où|un|une|onze|oui|à|au|aux|en)\b)",
                  lambda m: m.group(1) + "‿", t, flags=re.IGNORECASE)
T = {n: _lier(t) for n, t in _T.items()}
def _e(n):
    return _E[max(k for k in _E if k <= n)]
# Base légale de chaque passage, affichée en marge de la feuille (demande de l'autrice : « où sont les dispositions légales dans le texte ? »).
# À l'image, elle s'affiche en bloc « Art. … » en bas de l'écran, comme le prévoit la charte.
_LOI = {1: "art. 35 al. 3 LOGA", 2: "art. 35 al. 3 LOGA", 3: "art. 177 al. 1 et 2 Cst. ; art. 12 al. 2 LOGA", 6: "art. 174 Cst.", 7: "art. 180 al. 1 Cst.",
        8: "art. 182 al. 2 et 178 al. 1 Cst.", 9: "art. 181, 183 al. 1, 184 al. 1 et 182 al. 1 Cst.", 10: "art. 177 al. 1 et 2 Cst.", 11: "art. 178 al. 2 Cst.",
        12: "annexe 1 OLOGA", 13: "art. 2 al. 2 LOGA ; annexe 1 OLOGA", 14: "art. 37 LOGA", 15: "art. 37 al. 1 et 38 LOGA", 16: "art. 179 Cst.", 17: "art. 18 al. 2 LOGA",
        19: "art. 35 al. 3 LOGA", 20: "art. 35 al. 3 LOGA", 21: "art. 2 al. 1 Org CF", 22: "art. 1 Org CF", 23: "art. 1 al. 1 Org CF", 24: "art. 35 al. 3 et 19 al. 2 LOGA",
        25: "art. 35 al. 3 LOGA", 26: "art. 35 al. 4 LOGA", 29: "art. 22 al. 1 LOGA ; art. 2 al. 2 Org CF", 30: "art. 177 al. 1 Cst. ; art. 13 al. 1 LOGA",
        31: "art. 1 al. 1 OLOGA ; art. 18 al. 1 et 21 LOGA", 32: "art. 15 al. 1 LOGA", 33: "art. 19 al. 1 LOGA", 34: "art. 19 al. 2 LOGA", 35: "art. 19 al. 2 LOGA",
        36: "art. 19 al. 1 et 2 LOGA", 37: "art. 19 al. 3 LOGA", 38: "art. 12 LOGA", 39: "art. 12 al. 2 LOGA", 41: "art. 4 et 12 LOGA", 43: "art. 177 al. 3 Cst. ; art. 13 LOGA",
        44: "art. 176 al. 2 Cst.", 45: "art. 25 al. 1 et 2 LOGA", 46: "art. 28 LOGA", 47: "art. 26 LOGA", 48: "art. 35 al. 2 LOGA", 50: "art. 174 et 175 al. 1 Cst.",
        51: "art. 178 al. 2 Cst.", 52: "art. 35 al. 3 LOGA ; art. 1 Org CF", 53: "art. 12 et 19 LOGA", 54: "art. 25 et 28 LOGA", 57: "art. 35 al. 3 et 4 LOGA"}
S = [(n, _e(n)[0], _e(n)[1], ("Base légale : " + _LOI[n].rstrip(".") + ".") if n in _LOI else "", T[n]) for n in range(1, 63)]
VOIX = [("9 décembre 2026", "neuf décembre deux mille vingt-six"), ("janvier 2027", "janvier deux mille vingt-sept"), ("en 2027", "en deux mille vingt-sept"),
        ("article 174", "article cent septante-quatre"), ("article 177", "article cent septante-sept"), ("article 35", "article trente-cinq"),
        ("deux casquettes :", "deux casquettes."),   # 42 : l'autrice a repris la fin de la phrase ; le texte de voix est coupé là pour garder sa reprise
        ("prépare la décision :", "prépare la décision."),
        ("Exécutive :", "Exécutive.")]   # 08 : « Exécutive » dit une fois, puis « il veille… » repris sept fois ; sans cette coupe, la dernière reprise était montée sans le mot « Exécutive »   # 32 : « le collège peut ensuite » dit deux fois de suite ; même coupe, pour ne garder que la seconde
NOTES = [
 "PROPOSITION de l'agent, à la demande de l'autrice (11 décembre 2026). Rien n'est à enregistrer avant sa validation ; elle peut réécrire chaque passage, c'est son texte qui sera monté.",
 "Textes ouverts sur Fedlex le 11 décembre 2026 : Constitution fédérale (état le 3 mars 2024), art. 174 à 187 ; loi sur l'organisation du gouvernement et de l'administration, LOGA (état le 1er mai 2025), art. 1, 2, 4, 10, 12 à 30, 35 à 38, 43, 60 et 61 ; ordonnance sur l'organisation du gouvernement et de l'administration, OLOGA (état le 1er octobre 2026), art. 1, 4, début de l'art. 5 et annexe 1 ; ordonnance sur l'organisation du Conseil fédéral, Org CF (état le 1er mars 2025), art. 1 à 5.",
 "Fiche d'information des Services du Parlement « Élection du Conseil fédéral » (état le 1er avril 2025), ch. I.8, lue le 11 décembre 2026 : la répartition des départements revient à l'ensemble du Conseil fédéral ; ses membres s'expriment par ordre d'ancienneté.",
 "Passage 48 : renvoi nommé vers la vidéo sur le président de la Confédération (épisode 06, en préparation). Sans répéter l'épisode 03 (l'élection) : ses passages 95 à 97 disaient en trois phrases que chaque membre dirige un département, que le Conseil fédéral les répartit lui-même et qu'il décide de manière collégiale. Cet épisode développe ces trois phrases.",
 "Passages 01 à 03 : accroche d'actualité demandée par l'autrice le 11 décembre 2026 (« accroche actu, la répartition a été faite déjà pour 2027 »). Elle déroge à la règle de l'accroche sans date des vidéos généralistes : la vidéo est datée dès sa première phrase. Faits : élection du 9 décembre 2026, répartition du 10 décembre (chapeau du communiqué officiel, presse) ; art. 35 al. 3 LOGA (le Conseil fédéral répartit, obligation d'accepter) ; art. 12 al. 2 LOGA (défendre les décisions du collège). « Ce n'est pas son parti » : la loi ne donne aucun rôle aux partis dans la répartition.",
 "Passages 06 à 09 : art. 174 Cst. (citation exacte au passage 06) ; art. 180 al. 1 (buts et moyens de la politique gouvernementale, planification, coordination) ; art. 182 al. 2 (mise en œuvre de la législation) ; art. 178 al. 1 (direction de l'administration) ; art. 181 (projets soumis à l'Assemblée fédérale) ; art. 183 al. 1 (projet du budget) ; art. 184 al. 1 (affaires étrangères, sous réserve des droits de participation de l'Assemblée fédérale, non dit à l'oral) ; art. 182 al. 1 (ordonnances).",
 "Passage 10 : art. 177 al. 1 et 2 Cst.",
 "Passages 11 à 13 : art. 178 al. 2 Cst. ; noms des sept départements et rattachement des deux offices cités : annexe 1 OLOGA (OFSP au DFI, OFROU au DETEC). Le passage 12 donne les domaines, pas les noms officiels complets.",
 "Passages 14 et 15 : art. 35 al. 2, 37 al. 1 et 38 LOGA.",
 "Passages 16 et 17 : art. 179 Cst. ; art. 18 al. 2 LOGA (le chancelier prend part aux délibérations avec voix consultative).",
 "Passages 19 à 21 : art. 35 al. 3 LOGA ; art. 2 al. 1 Org CF (en vigueur depuis le 1er mars 2025). « Ce n'est pas le Parlement » : fiche des Services du Parlement, ch. I.8.",
 "Passages 22 et 23 : fiche des Services du Parlement (« ils s'expriment par ordre d'ancienneté ») ; art. 1 Org CF : l'ordre de préséance suit l'ordre chronologique de la première élection et s'applique à la prise de parole au sein du Conseil fédéral. « Le plus ancien en premier, le nouvel élu en dernier » : aucun texte de loi lu ne le dit mot pour mot ; la presse le décrit ainsi pour la répartition du 10 décembre 2026 (blue News).",
 "Passage 24 : « Faute d'accord, le collège peut voter » : rapporté par la presse (blue News, 10 décembre 2026 : « un vote a lieu ») et conforme aux règles générales (la répartition est une décision du Conseil fédéral, art. 35 al. 3 LOGA ; il décide à la majorité des voix, art. 19 al. 2). Aucun texte de loi lu ne règle expressément le désaccord sur la répartition : la phrase ne parle donc plus de majorité. À relire par la relectrice.",
 "Passages 25 et 26 : art. 35 al. 3 et 4 LOGA.",
 "Passages 27 et 28 : élection du 9 décembre 2026 (tableau des Services du Parlement, déjà vérifié pour le short sur l'élection) ; répartition décidée le jeudi 10 décembre 2026, valable dès le 1er janvier 2027 : Keystone-ATS reprise par Watson, Le Nouvelliste, La Liberté, Le Matin, et RTS, consultés le 11 décembre 2026. Communiqué officiel du 10 décembre 2026 (« Le Conseil fédéral a procédé à la répartition des départements ») : son titre et son chapeau ont été lus dans la liste des communiqués d'admin.ch (répartition des sept départements en vigueur dès le 1er janvier 2027, suppléances réglées) ; le texte complet n'a pas été ouvert par l'agent. Seul Marco Chiesa est nommé ; aucun parti.",
 "Passage 29 : art. 22 al. 1 LOGA (suppléant désigné au sein du Conseil fédéral) ; art. 2 al. 2 Org CF (confirmation formelle à la première séance ordinaire). Le passage ne dit plus quand les suppléants sont désignés : le 10 décembre 2026, les suppléances ont été réglées en même temps que la répartition, et la confirmation formelle est annoncée pour le 13 janvier 2027 (Keystone-ATS).",
 "Passages 30 à 32 : art. 177 al. 1 et 2 Cst. ; art. 13 al. 1 LOGA (affaires de grande importance ou de portée politique) ; art. 1 al. 1 OLOGA (une séance par semaine en règle générale) ; art. 18 al. 1 et 21 LOGA ; art. 15 LOGA et art. 5 al. 1 OLOGA (co-rapport).",
 "Passages 33 à 37 : art. 19 LOGA. Exemples chiffrés contrôlés : 3 oui, 2 non, 2 abstentions = 7 présents, majorité des voix et trois voix réunies, décision prise ; 2 oui, 1 non, 1 abstention = 4 présents (quorum atteint), majorité des voix mais deux voix seulement, pas de décision. Les deux exemples sont fictifs.",
 "Passages 38 à 41 : art. 12 al. 2 et art. 4 LOGA. L'exemple du passage 40 est fictif. Passage 41 : « en règle générale » réserve les décisions présidentielles de l'art. 26 LOGA, dites au passage 47.",
 "Relecture externe du 11 décembre 2026 (rapport d'un autre assistant, transmis par l'autrice) : chaque remarque a été vérifiée ; passages 02, 08, 24, 29, 30, 32 et 41 retouchés, marqués d'un trait ambre. Détail dans audit.md.",
 "Passage 43 : art. 177 al. 3 Cst. ; art. 13 al. 1 et 2 LOGA. « Affaires courantes » est un raccourci pour les affaires dont le règlement est confié aux départements ou aux unités qui leur sont subordonnées.",
 "Passages 44 à 48 : art. 176 Cst. (élu pour un an, vu dans l'épisode 03) ; art. 25 al. 1 et al. 2 let. b, art. 26, art. 28 et art. 35 al. 2 LOGA. Passage 47 raccourci après la relecture croisée : le détail des décisions présidentielles est dans l'épisode 06. « Il n'est pas un chef de gouvernement » reprend le passage 89 du script validé de l'épisode 03.",
 "Passages 55 à 57 et correction : art. 35 al. 3 et 4 LOGA ; art. 2 Org CF. Cas fictif, aucune personne réelle.",
 "Enregistré par l'autrice le 11 décembre 2026 (enregistrements 49 et 51) : le texte de la version 5 est donc le sien. Passage 48 : elle a dit trois versions de la dernière phrase ; la dernière est montée (« Une vidéo sur le président de la Confédération, qui sera à venir, lui est consacrée »), puisque cette vidéo n'est pas encore en ligne.",
 "Texte ajusté sur ce que l'autrice a dit : passage 09, « le projet du budget » (c'est le mot de l'art. 183 al. 1 Cst.) ; passage 25, « qui lui est attribué ».",
 "Passage 13, troisième phrase : l'autrice l'a dite quatre fois. Deux prises et la dernière commencent par le sigle (reconnu par la machine comme « FFER », « FFDR » : très probablement « L'OFROU ») ; la seule prise avec « L'Office fédéral des routes » s'arrête avant « des transports ». La dernière prise complète est montée et le texte suit ce qu'elle dit : « L'OFROU est rattaché au département chargé des transports. » À l'image, l'étiquette donne le nom entier. À confirmer à l'oreille ; pour la forme longue, redire les trois phrases du passage 13.",
 "Bases légales : chaque passage qui énonce une règle porte sa base légale en marge (« Base légale : … ») ; elle s'affichera à l'écran, en bloc « Art. … ». Trois articles sont dits à voix haute (passages 06, 10 et 20), comme dans les épisodes 03 et 04 ; les autres ne se lisent pas. Abréviations : Cst. = Constitution fédérale ; LOGA = loi sur l'organisation du gouvernement et de l'administration ; OLOGA = son ordonnance ; Org CF = ordonnance sur l'organisation du Conseil fédéral.",
 "Liaisons marquées par règle (déterminant ou pronom sujet devant voyelle, « en », « dans », « sans », « très »). À compléter ou à retirer à ta guise.",
 "La promotion des fiches et l'appel à l'abonnement figurent uniquement à la fin (passages 59 et 60).",
]
DIRECTION_GENERALE = "Direction générale : ton clair et calme, phrases détachées, une respiration entre deux passages. Les nombres et les dates se disent en toutes lettres (voir tts.txt)."
