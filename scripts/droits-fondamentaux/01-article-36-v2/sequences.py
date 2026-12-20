"""Proposition de réécriture du script « L'État peut-il limiter nos libertés ? » (droits fondamentaux, épisode 01, article 36 Cst.).
Lu par tools/script_arret_annote.py. Texte proposé par l'agent le 20 décembre 2026, à réécrire ou à valider par l'autrice.
Pourquoi : à la relecture de la vidéo montée, l'autrice note que l'arrêt n'est pas cité, que le texte est « trop écrit pour de l'oral »,
que l'article 36 est peu expliqué et qu'on ne dit pas à quoi il sert. Cette version garde les faits et le droit du script du 6 décembre
(mêmes sources, même audit) et change l'ordre et la langue : accroche, à quoi sert l'article 36, ses quatre conditions en bref,
puis l'arrêt, cité, comme cas d'application. Le script du 6 décembre reste intact dans le dossier 01-article-36."""
TITRE = "L'État peut-il limiter nos libertés ? L'article 36 de la Constitution | Droit suisse"
SOUS_TITRE = "Droits fondamentaux · Épisode 01 · 54 passages · proposition de réécriture du 20 décembre 2026, à valider"
REF = "Article 36 v2"
ENTETE = "L’ÉTUDE DU DROIT / DROITS FONDAMENTAUX · SCRIPT DE VOIX OFF · PROPOSITION DE RÉÉCRITURE"
PARTIES = [(1, "01 — Accroche : l'autoroute fermée"), (7, "02 — À quoi sert l'article 36 ?"), (13, "03 — Les quatre conditions, en bref"), (19, "04 — Le cas : une autoroute à Lausanne"),
           (26, "05 — Les quatre questions, appliquées au cas"), (44, "06 — Trois pièges"), (47, "07 — La méthode à retenir"), (49, "08 — La question pour vous"), (51, "09 — Conclusion de la chaîne")]
TEXTE_MODIFIE = set()
DIRECTION_MODIFIEE = set()
_E = {1: ("ACCROCHE", "vif, intrigué ; on raconte, on ne récite pas"), 5: ("ACCUEIL", "souriant"), 6: ("LE PLAN", "simple, trois doigts"), 7: ("À QUOI ÇA SERT", "on parle à quelqu'un, calme"),
      13: ("LES QUATRE CONDITIONS", "pas à pas, une question à la fois"), 19: ("LE CAS", "récit, posé"), 26: ("L'APPLICATION", "précis, sans hâte"),
      44: ("PIÈGES", "vif, détaché"), 47: ("À RETENIR", "détaché, un point à la fois"), 49: ("QUESTION", "souriant, on tend la question"), 51: ("SORTIE", "chaleureux")}
D = {19: "À l'écran : « Tribunal fédéral, arrêt 1C_122/2025 du 4 mars 2026 ». La référence ne se lit pas à voix haute."}
T = {
1: "Fermer une autoroute pour y manifester. Mille personnes, des cortèges, des concerts, au milieu des voies.",
2: "L'État refuse. Et on se dit : évidemment. Une autoroute, c'est fait pour rouler.",
3: "Pourtant, le Tribunal fédéral a jugé que ce refus violait des libertés garanties par la Constitution.",
4: "Comment est-ce possible ? La réponse tient dans‿un seul article : l'article 36.",
5: "Bienvenue sur L'étude du droit.",
6: "Aujourd'hui, on voit trois choses. À quoi sert l'article 36. Ses quatre conditions. Et comment les juges les‿ont‿appliquées à cette autoroute.",
7: "Partons du problème. La Constitution vous garantit des droits fondamentaux. Par exemple, la liberté d'opinion, à l'article 16. Ou la liberté de réunion, à l'article 22.",
8: "Mais vous n'êtes pas seul. En face, il y a les droits des‿autres. Et l'intérêt de tous : la sécurité, par exemple.",
9: "L'État peut donc limiter une liberté. Toute la question, c'est : jusqu'où ?",
10: "C'est‿à cela que sert l'article 36. Il ne dit pas quelles libertés vous‿avez. Il dit à quelles conditions l'État peut les restreindre.",
11: "Voyez-le comme un contrôle en quatre points. Si un seul manque, la restriction est contraire à la Constitution.",
12: "Et ce contrôle revient sans cesse. Chaque fois qu'une autorité restreint une liberté de ce genre, on lui pose les mêmes quatre questions.",
13: "Première question : sur quel texte l'autorité s'appuie-t-elle ? Il faut une base légale. L'avis d'un responsable politique ne suffit pas.",
14: "Et si la restriction est grave, il faut une loi : un texte adopté par le législateur. Exception : un danger sérieux, direct et imminent.",
15: "Deuxième question : pourquoi restreindre ? Il faut un‿intérêt public. Ou la protection d'un droit fondamental de quelqu'un d'autre.",
16: "Troisième question : la mesure va-t-elle trop loin ? C'est la proportionnalité. On‿y revient dans‿un‿instant : c'est souvent là que tout se joue.",
17: "Quatrième question : que reste-t-il du droit ? Son‿essence, son noyau, est‿inviolable.",
18: "Base légale. Intérêt public. Proportionnalité. Essence. Gardez ces quatre mots : on va les‿utiliser tout de suite.",
19: "Passons au cas. Il est réel. C'est‿un‿arrêt du Tribunal fédéral du 4 mars 2026. Sa référence s'affiche à l'écran, et vous la retrouvez dans la description.",
20: "En juillet 2023, une organisation demande à manifester sur l'autoroute, à l'entrée de Lausanne. Entre la Bourdonnette et la Maladière.",
21: "Son but : protester contre l'élargissement des‿autoroutes. La date choisie : le 20 avril 2024, de sept‿heures à minuit. Environ mille personnes sont‿attendues.",
22: "Pour cela, il faudrait fermer un tronçon. L'Office fédéral des routes refuse. Le Tribunal administratif fédéral confirme ensuite ce refus.",
23: "L'organisation saisit alors le Tribunal fédéral. Et les juges reprennent nos quatre questions.",
24: "D'abord, quelles libertés sont touchées ? La liberté d'opinion et d'information, et la liberté de réunion. Elles peuvent même donner un droit, sous conditions, d'utiliser le domaine public pour manifester.",
25: "Mais pas‿un droit illimité d'occuper n'importe quelle route.",
26: "Première question : la base légale. La loi réserve en principe l'autoroute aux véhicules, et l'interdit aux piétons. Le Tribunal fédéral l'admet : la base légale existe.",
27: "Mais cela ne veut pas dire que toute manifestation sur une autoroute doit‿être refusée d'office.",
28: "Deuxième question : l'intérêt public. Fermer l'autoroute perturbe le trafic et reporte des véhicules sur d'autres routes. La sécurité et la circulation sont de vrais‿intérêts publics.",
29: "Jusqu'ici, l'autorité a deux bonnes réponses sur deux. Beaucoup s'arrêteraient là. C'est justement l'erreur à ne pas faire.",
30: "Troisième question : la proportionnalité. Elle se vérifie elle-même en trois temps.",
31: "Un : la mesure atteint-elle son but ? C'est l'aptitude. Ici, oui : refuser la manifestation évite de fermer l'autoroute.",
32: "Deux : existait-il une solution moins sévère ? C'est la nécessité. Et c'est là que les difficultés commencent.",
33: "Les juges le reconnaissent : laisser rouler des voitures juste à côté des manifestants aurait‿été trop dangereux. Mais fallait-il pour autant tout refuser ?",
34: "L'autorité aurait pu examiner une fermeture de quelques‿heures. Ou laisser ouvert le giratoire de la Maladière. Ou ne garder qu'un cortège. Ou choisir un dimanche, quand le trafic est plus faible.",
35: "D'ailleurs, en 2022, le Tour de France avait fait fermer ce même secteur pendant plusieurs‿heures. Une fermeture était donc possible. Cela ne veut pas dire qu'il fallait autoriser. Cela veut dire qu'il fallait examiner.",
36: "Trois : qu'est-ce qui pèse le plus lourd ? C'est la pesée des‿intérêts.",
37: "D'un côté, les manifestants. Le lieu avait une force symbolique : protester contre les‿autoroutes, sur une autoroute. Et l'affaire s'inscrivait dans le débat d'une votation fédérale, celle du 24 novembre 2024.",
38: "De l'autre côté, les‿automobilistes. Environ vingt mille véhicules passent sur ce tronçon un samedi. Cela compte. Mais il est moins fréquenté que d'autres‿autoroutes de la région, et des‿itinéraires de report existaient.",
39: "Conclusion du Tribunal fédéral : refuser purement et simplement, c'était disproportionné. Les solutions moins sévères n'avaient pas‿été suffisamment examinées.",
40: "Quatrième question : l'essence du droit. Ici, le Tribunal fédéral ne constate pas de violation distincte. Sa décision repose sur la proportionnalité.",
41: "Pour vous donner un repère : certaines garanties, comme l'interdiction de la torture, sont‿absolues. Elles ne se limitent jamais.",
42: "Résultat. La date était déjà passée : les juges ne délivrent donc pas d'autorisation après coup. En revanche, ils constatent que le refus violait les libertés de l'organisation.",
43: "Attention à ne pas faire dire à cet‿arrêt ce qu'il ne dit pas. Il ne crée pas‿un droit de manifester sur toutes les‿autoroutes. Il sanctionne la manière dont cette demande précise a été refusée.",
44: "Trois pièges, maintenant. Premier piège : « C'est‿un droit fondamental, donc on ne peut jamais le restreindre. » Faux. On vient de le voir : une liberté peut‿être limitée, aux quatre conditions.",
45: "Deuxième piège : « Il y a une loi et un‿intérêt public, donc l'interdiction est valable. » Faux aussi : il reste la proportionnalité et l'essence.",
46: "Troisième piège : confondre efficace et nécessaire. Une interdiction totale peut‿être efficace. Elle n'est pas nécessaire si une mesure moins sévère suffit.",
47: "Retenons la méthode. D'abord : quelle liberté est touchée ? Ensuite, quatre questions : base légale, intérêt public, proportionnalité, essence.",
48: "Et dans la proportionnalité, trois temps : aptitude, nécessité, pesée des‿intérêts. C'est souvent là que se joue un cas pratique.",
49: "À vous, maintenant. Une ville invoque la sécurité pour interdire toute manifestation sur une place pendant six mois. Pourtant, encadrer les‿horaires et le parcours pourrait suffire. Laquelle des quatre questions pose problème ?",
50: "Écrivez votre réponse en commentaire. La correction, l'article 36 et la référence de l'arrêt sont dans la description.",
51: "Si cette vidéo vous‿a aidé à mieux comprendre vos droits fondamentaux, pensez à mettre un pouce bleu, à vous‿abonner à la chaîne et à activer la cloche pour ne pas manquer les prochaines vidéos.",
52: "Et si vous‿étudiez le droit suisse, vous retrouverez également nos fiches de révision, avec les‿articles essentiels, les schémas et les cas pratiques corrigés. Le lien est dans la description.",
53: "N'hésitez pas à partager cette vidéo avec quelqu'un qu'elle pourrait intéresser.",
54: "À bientôt sur L'étude du droit !",
}
def _e(n):
    return _E[max(k for k in _E if k <= n)]
S = [(n, _e(n)[0], _e(n)[1], D.get(n, ""), T[n]) for n in range(1, 55)]
VOIX = [('juillet 2023', 'juillet deux mille vingt-trois'), ('20 avril 2024', 'vingt avril deux mille vingt-quatre'), ('4 mars 2026', 'quatre mars deux mille vingt-six'),
        ('24 novembre 2024', 'vingt-quatre novembre deux mille vingt-quatre'), ('en 2022', 'en deux mille vingt-deux'),
        ('article 36', 'article trente-six'), ('article 16', 'article seize'), ('article 22', 'article vingt-deux')]
NOTES = [
 "Proposition de l'agent du 20 décembre 2026, à réécrire ou à valider. Elle répond à quatre remarques de l'autrice sur la vidéo montée : l'arrêt n'était pas cité ; le texte était trop écrit pour l'oral ; l'article 36 était peu expliqué ; on ne disait pas à quoi il sert.",
 "Ce qui change : l'accroche part du cas, sans date (passages 1 à 4) ; une partie « à quoi sert l'article 36 » (7 à 12) ; les quatre conditions expliquées une première fois sans le cas (13 à 18) ; l'arrêt présenté comme tel, avec sa référence à l'écran (19) ; puis les quatre mêmes questions appliquées au cas (26 à 43). Phrases courtes, questions posées au spectateur, « vous » partout.",
 "Ce qui ne change pas : les faits, les articles et les considérants sont ceux du script du 6 décembre 2026, audités ce jour-là (Constitution, état le 3 mars 2024 ; loi sur la circulation routière, état le 1er juillet 2026 ; arrêt 1C_122/2025 lu sur la copie entscheidsuche.ch). Aucun article nouveau n'est cité ; Fedlex n'a pas été rouvert le 20 décembre.",
 "Passage 19 : la référence est l'arrêt 1C_122/2025 du 4 mars 2026 (Ire Cour de droit public). Aucun numéro d'ATF trouvé le 20 décembre 2026. À VÉRIFIER par l'autrice : l'arrêt est-il destiné à la publication au recueil officiel ? Si un numéro d'ATF existe, il remplace la référence à l'écran.",
 "Passage 3 : dispositif, chiffre 1 (violation des libertés de réunion, d'opinion et d'information constatée). Passage 42 : pas de renvoi, la date étant passée.",
 "Passage 11 : « si un seul manque » résume le caractère cumulatif des quatre alinéas de l'art. 36 Cst. ; formulation de l'agent, à valider. Passage 12 : « une liberté de ce genre » réserve les garanties absolues (passage 41).",
 "Passage 14 : « un texte adopté par le législateur » explicite la loi au sens formel (jurisprudence et doctrine ; l'art. 36 al. 1 dit « prévues par une loi »). La réserve du danger sérieux, direct et imminent est celle de l'art. 36 al. 1, 3e phrase.",
 "Passages 20 à 22 : état de fait A et B (demande du 18 juillet 2023 ; refus du 28 septembre 2023 ; arrêt du Tribunal administratif fédéral du 21 janvier 2025). Passage 24 : consid. 3.2. Passages 26 et 27 : consid. 5.2. Passage 28 : consid. 5.3 ; les secours ne sont plus mentionnés (l'arrêt juge l'argument insuffisant, consid. 5.4.4.3).",
 "Passages 31 à 35 : consid. 5.4.2 à 5.4.4.4 (Tour de France du 9 juillet 2022). Passage 37 : consid. 5.4.4.1. Passage 38 : consid. 5.4.4.2. Passage 39 : consid. 5.4.5. Passage 40 : l'arrêt statue sur la proportionnalité et n'examine pas l'essence. Passage 41 : art. 10 al. 3 Cst.",
 "Passage 29 : transition de l'agent, sans contenu juridique propre. Les mots « sévère » (pour « restrictive », « incisive ») et « va trop loin » (pour « disproportionnée ») sont des équivalents oraux ; les termes exacts suivent toujours dans la même phrase ou la suivante.",
 "Conséquence pour la vidéo déjà montée : les images des passages 19 à 43 reprennent les scènes existantes, dans un autre ordre ; les passages 1 à 18 demandent des scènes nouvelles.",
]
DIRECTION_GENERALE = "Direction générale : on parle à quelqu'un, on ne lit pas. Phrases détachées, une respiration entre deux passages, les questions sont de vraies questions. Les numéros d'articles et les dates se disent en toutes lettres (voir tts.txt). La référence de l'arrêt ne se lit pas : elle s'affiche."
