"""Source unique du script « L'État peut-il limiter nos libertés ? » (droits fondamentaux, épisode 01, article 36 Cst.).
Lu par tools/script_arret_annote.py. Texte de l'autrice (6 décembre 2026) ; M = passage modifié par l'agent, à valider.
Audit achevé le 6 décembre 2026 contre le texte intégral de l'arrêt 1C_122/2025 (copie entscheidsuche.ch indiquée par l'autrice)."""
TITRE = "L'État peut-il limiter nos libertés ? L'article 36 de la Constitution | Droit suisse"
SOUS_TITRE = "Droits fondamentaux · Épisode 01 · 49 passages · texte enregistré le 20 décembre 2026 (passages 1 et 10 complétés)"
REF = "Article 36"
ENTETE = "L’ÉTUDE DU DROIT / DROITS FONDAMENTAUX · SCRIPT DE VOIX OFF · VERSION REVUE"
PARTIES = [(1, '01 — Les faits : une manifestation interdite'), (9, '02 — Les droits fondamentaux en jeu'), (13, '03 — Première condition : la base légale'), (18, "04 — Deuxième condition : l'intérêt public ou les droits d'autrui"), (22, '05 — Troisième condition : la proportionnalité'), (35, "06 — Quatrième condition : l'essence du droit fondamental"), (38, '07 — Les pièges classiques'), (41, "08 — Conclusion : ce qu'il faut retenir"), (44, '09 — La question pour toi'), (46, '10 — Conclusion de la chaîne')]
TEXTE_MODIFIE = {1, 2, 5, 7, 8, 10, 14, 26, 27, 31, 32, 41, 42, 43, 44, 47}
DIRECTION_MODIFIEE = set()
_E = {1: ('LES FAITS', 'récit, posé'), 9: ('LES DROITS', 'clair, pédagogique'), 13: ('BASE LÉGALE', 'pas à pas'), 18: ('INTÉRÊT PUBLIC', 'pas à pas'), 22: ('PROPORTIONNALITÉ', 'précis, sans hâte'), 35: ('ESSENCE', 'net'), 38: ('PIÈGES', 'vif, détaché'), 41: ('À RETENIR', 'détaché, un point à la fois'), 44: ('QUESTION', 'direct, souriant'), 46: ('CONCLUSION', 'chaleureux')}
T = {
1: "Peut-on interdire une manifestation au nom de la sécurité routière ? Et si l'interdiction est prévue par la loi, cela suffit-il à la rendre constitutionnelle ? Je vous propose de faire quelque chose d'un petit peu différent aujourd'hui, en‿analysant l'article 36 de la Constitution au travers d'un‿exemple pratique, cet‿exemple pratique étant tiré d'un‿arrêt rendu par le Tribunal fédéral. Sa référence s'affiche à l'écran. Vous la retrouverez aussi dans la description.",
2: "En juillet 2023, une organisation demande l'autorisation de manifester sur un tronçon de l'autoroute, à l'entrée de Lausanne, entre la Bourdonnette et la Maladière.",
3: "Son‿objectif : protester contre la politique d'élargissement des‿autoroutes. Elle prévoit une journée de rassemblement, des cortèges et des‿activités ouvertes au public.",
4: "La manifestation devait avoir lieu le 20 avril 2024, de sept heures à minuit, avec des‿activités ouvertes au public jusqu'à vingt-deux‿heures. Environ mille personnes étaient‿attendues. Pour l'organiser, il aurait fallu fermer une partie de l'autoroute.",
5: "L'Office fédéral des routes refuse. Il invoque les‿intérêts publics touchés, notamment la circulation et la sécurité. Le Tribunal administratif fédéral confirme ensuite ce refus.",
6: "Mais, le 4 mars 2026, le Tribunal fédéral donne raison aux‿organisateurs sur un point fondamental : le refus était disproportionné.",
7: "La date prévue pour la manifestation était déjà passée. Les juges ne délivrent donc pas‿une autorisation rétroactive. En revanche, ils constatent que le refus violait les libertés constitutionnelles concernées.",
8: "Comment une décision destinée à protéger la circulation peut-elle violer la Constitution ? Bienvenue sur L'étude du droit. Pour répondre, il faut examiner l'article 36 de cette dernière.",
9: "La Constitution fédérale protège la liberté d'opinion et d'information à l'article 16. Elle garantit aussi la liberté de réunion, à l'article 22.",
10: "Ces libertés permettent de défendre publiquement une idée et de se réunir pour l'exprimer. Elles peuvent même fonder un droit conditionnel d'utiliser le domaine public pour manifester. Mais elles ne donnent pas‿un droit illimité à occuper n'importe quelle route. Pourquoi ? Parce que vous n'êtes pas seul. En face, il y a les droits des‿autres. Et l'intérêt de tous : la sécurité, par exemple. L'État peut donc limiter une liberté. Toute la question, c'est : jusqu'où ? C'est‿à cela que sert l'article 36. Il ne dit pas quelles libertés vous‿avez. Il dit à quelles conditions l'État peut les restreindre. Voyez-le un peu comme un contrôle en quatre points. Si un seul manque, la restriction est contraire à la Constitution. Et ce contrôle revient sans cesse. Chaque fois qu'une autorité restreint une liberté de ce genre, on lui pose les mêmes quatre questions.",
11: "Quand l'État limite l'exercice d'un droit fondamental, on doit d'abord identifier le droit protégé et l'atteinte. Puis vérifier les conditions de l'article 36.",
12: "Quatre exigences : une base légale ; un‿intérêt public ou la protection des droits d'autrui ; la proportionnalité ; et le respect de l'essence du droit fondamental.",
13: "Première question : sur quel texte l'autorité s'appuie-t-elle ? Une restriction ne peut pas‿être imposée simplement parce qu'un responsable politique la juge opportune.",
14: "L'article 36 précise même que les restrictions graves doivent‿être prévues par une loi, au sens formel, c'est-à-dire un texte adopté par le législateur.",
15: "Il réserve toutefois les situations de danger sérieux, direct et imminent. Cette exception d'urgence ne constitue pas‿une permission générale d'agir sans base légale.",
16: "Dans notre affaire, la législation sur les routes nationales et la circulation réserve en principe l'autoroute aux véhicules autorisés et en‿interdit l'accès aux piétons. C'est sur ce cadre légal que les juges s'appuient.",
17: "Le Tribunal fédéral admet que l'exigence d'une base légale est satisfaite. Cela ne signifie pas pour autant que toute manifestation sur une autoroute doit automatiquement être refusée.",
18: "Deuxième question : pourquoi restreindre la liberté ? L'article 36 exige un‿intérêt public ou la protection d'un droit fondamental appartenant à quelqu'un d'autre.",
19: "Ici, fermer l'autoroute pouvait perturber le trafic, reporter des véhicules sur d'autres routes et compliquer certains déplacements, notamment pour les secours.",
20: "La sécurité et la circulation sont de véritables‿intérêts publics. Le Tribunal fédéral ne les nie pas. Mais leur existence ne termine pas l'analyse.",
21: "Un droit fondamental ne disparaît pas dès que son‿exercice dérange. Les‿autorités doivent‿encore examiner jusqu'où elles peuvent le limiter.",
22: "C'est le cœur de l'article 36, alinéa 3. Une mesure peut avoir une base légale et poursuivre un‿objectif légitime, tout‿en‿étant inconstitutionnelle parce qu'elle va trop loin.",
23: "La proportionnalité se vérifie en trois temps : l'aptitude, la nécessité, puis la proportionnalité au sens étroit, c'est-à-dire la pesée des‿intérêts.",
24: "L'aptitude : la mesure peut-elle atteindre son‿objectif ? Refuser la manifestation empêche évidemment la fermeture de l'autoroute. Sur ce point, la mesure était‿apte.",
25: "La nécessité : existe-t-il une solution moins restrictive qui protège suffisamment les mêmes‿intérêts ? C'est là que les difficultés commencent.",
26: "Le programme prévoyait des concerts, des jeux et des‿activités pour enfants. Les juges reconnaissent que laisser circuler des voitures sur une voie, juste à côté des manifestants, aurait‿été trop dangereux. Mais fallait-il pour autant tout refuser ?",
27: "Les‿autorités auraient pu examiner une fermeture de quelques‿heures. Ou maintenir ouvert le giratoire de la Maladière. Elles‿auraient aussi pu supprimer certaines‿activités pour ne conserver qu'un cortège. Ou envisager le dimanche, lorsque le trafic est plus faible.",
28: "Le Tribunal fédéral note aussi qu'en 2022, le passage du Tour de France avait‿entraîné la fermeture du même secteur pendant plusieurs‿heures. Cela prouvait qu'une fermeture était techniquement possible, pas qu'il fallait forcément autoriser cette manifestation. Les‿autres solutions devaient‿être examinées concrètement.",
29: "Au-delà des solutions possibles, vient la pesée des‿intérêts : quels sacrifices le refus impose-t-il aux manifestants ? Et quels‿intérêts de la collectivité protège-t-il ?",
30: "Le lieu avait‿une force symbolique : protester contre l'élargissement des‿autoroutes, sur une autoroute. L'affaire s'inscrivait dans le débat précédant la votation fédérale du 24 novembre 2024. Les juges soulignent aussi que l'effet d'appel d'une manifestation dépend de sa résonance médiatique, pas seulement du nombre de passants qui la voient.",
31: "En face, le tronçon concerné accueillait environ vingt mille véhicules un samedi. Sa fermeture pouvait perturber la circulation et les déplacements d'autres‿usagers. Ces‿intérêts comptaient réellement, eux‿aussi. Mais les juges relèvent que ce tronçon est nettement moins fréquenté que d'autres‿autoroutes de la région. Et des‿itinéraires de report existaient.",
32: "Et surtout, la circulation automobile n'a pas‿automatiquement priorité sur la liberté de réunion. Une autorité doit chercher une conciliation concrète entre les‿intérêts en présence.",
33: "Le Tribunal fédéral conclut que le refus pur et simple violait la proportionnalité : des mesures moins‿incisives n'avaient pas‿été suffisamment examinées.",
34: "Attention à la nuance : le Tribunal fédéral n'a pas proclamé un droit absolu de manifester sur toutes les‿autoroutes. Il a censuré la manière dont cette demande précise avait‿été refusée.",
35: "Quatrième exigence : l'essence des droits fondamentaux est‿inviolable. Même une mesure fondée sur une loi, poursuivant un‿intérêt public, ne peut pas supprimer le noyau intangible d'un droit.",
36: "Certaines garanties, comme l'interdiction de la torture, sont‿absolues. Pour les‿autres droits, il faut distinguer les limitations possibles de ce qui ne peut jamais être sacrifié.",
37: "Dans notre affaire, la décision du Tribunal fédéral repose avant tout sur la proportionnalité. Il ne constate pas‿une violation distincte de l'essence de la liberté de réunion.",
38: "Premier piège : « C'est‿un droit fondamental, donc on ne peut jamais le restreindre. » C'est faux pour les droits susceptibles de limitations.",
39: "Deuxième piège : « Il y a une loi et un‿intérêt public, donc l'interdiction est légale. » Faux également : il reste la proportionnalité et le noyau intangible.",
40: "Et troisième piège : confondre l'aptitude et la nécessité. Une interdiction totale peut‿être efficace, sans‿être nécessaire si une mesure moins restrictive suffit.",
41: "Retenons la méthode. D'abord, identifier le droit fondamental touché et l'atteinte. Ensuite, on regarde sa base légale, s'il y a un motif légitime, la proportionnalité et l'essence inviolable du droit.",
42: "Et dans la proportionnalité : aptitude, nécessité, pesée des‿intérêts. C'est d'ailleurs souvent là que se joue la solution d'un cas pratique.",
43: "Dans l'affaire de Lausanne, la base légale et l'intérêt public ne suffisaient pas. Le Tribunal fédéral exigeait encore un véritable examen des restrictions moins‿incisives.",
44: "Une question pour finir. Une ville invoque la sécurité pour interdire toute manifestation sur une place pendant six mois. Pourtant, un‿encadrement des‿horaires et du parcours pourrait suffire. Quel élément de l'article 36 pose surtout problème ?",
45: "Écrivez votre réponse en commentaire. Vous trouverez la correction, les liens vers l'article 36 et vers l'arrêt du Tribunal fédéral dans la description.",
46: "Si cette vidéo vous‿a aidé à mieux comprendre vos droits fondamentaux, pensez à mettre un pouce bleu, à vous‿abonner à la chaîne et à activer la cloche pour ne pas manquer les prochaines vidéos.",
47: "Et si vous‿étudiez le droit en Suisse, vous retrouverez également nos fiches de révision, avec les‿articles essentiels, les schémas et les cas pratiques corrigés. Le lien est dans la description.",
48: "N'hésitez pas à partager cette vidéo avec quelqu'un qu'elle pourrait intéresser.",
49: "À bientôt sur L'étude du droit !",
}
def _e(n):
    return _E[max(k for k in _E if k <= n)]
S = [(n, _e(n)[0], _e(n)[1], "", T[n]) for n in range(1, 50)]
# Relectures partielles du 6 décembre 2026 : le texte de voix est coupé à la ponctuation pour que le montage garde la dernière prise de chaque partie
VOIX = [('les schémas et les cas pratiques corrigés', 'les schémas. Et les cas pratiques corrigés'), ('force symbolique : protester', 'force symbolique. Protester'), ('fiches de révision, avec', 'fiches de révision. Avec'), ('exemple pratique, cet exemple', 'exemple pratique. Cet exemple'), ('Quatrième exigence : l\'essence', 'Quatrième exigence. L\'essence'), ('Deuxième piège : « Il y a', 'Deuxième piège. « Il y a'), ('Et dans la proportionnalité : aptitude', 'Et dans la proportionnalité. Aptitude'),
        ('juillet 2023', 'juillet deux mille vingt-trois'), ("l'autoroute, à l'entrée de Lausanne", "l'autoroute. À l'entrée de Lausanne"), ('20 avril 2024', 'vingt avril deux mille vingt-quatre'), ('4 mars 2026', 'quatre mars deux mille vingt-six'),
        ('24 novembre 2024', 'vingt-quatre novembre deux mille vingt-quatre'), ("qu'en 2022", "qu'en deux mille vingt-deux"),
        ('article 36, alinéa 3', 'article trente-six, alinéa trois'), ('article 36', 'article trente-six'), ('article 16', 'article seize'), ('article 22', 'article vingt-deux')]
NOTES = [
 "Texte enregistré le 20 décembre 2026. Passage 1 : la phrase « Je vous propose… rendu par le Tribunal fédéral » est de l'autrice, ajoutée en fin de prise ; les deux phrases suivantes renvoient à la référence de l'arrêt (à l'écran : arrêt 1C_122/2025 du 4 mars 2026 ; numéro d'ATF à vérifier). Passage 10, à partir de « Pourquoi ? » : bloc proposé par l'agent le 20 décembre et enregistré par l'autrice (à quoi sert l'article 36). Mots de liaison des passages 5, 7, 32 et 43 : proposés le 20 décembre, enregistrés.",
 "Audit achevé le 6 décembre 2026 contre le texte intégral de l'arrêt 1C_122/2025 du 4 mars 2026 (copie entscheidsuche.ch indiquée par l'autrice ; le site du Tribunal fédéral reste fermé à l'agent par un contrôle de sécurité). Lecture faite par extraction ciblée, considérant par considérant, et recoupée avec le relevé de l'autrice.",
 "Passage 31 : deux phrases ajoutées à la demande de l'autrice. Le tronçon est nettement moins fréquenté que d'autres tronçons de routes nationales de la région, et des itinéraires de report existaient (consid. 5.4.4.2).",
 "Passages 26, 27 et 44 : phrases longues scindées pour la voix, sens inchangé. À valider.",
 "Passages 02 à 04 : état de fait A. Demande du 18 juillet 2023 ; de la jonction de la Bourdonnette au giratoire de la Maladière compris ; samedi 20 avril 2024, de 7 h à minuit, activités ouvertes au public jusqu'à 22 h ; environ 1000 personnes.",
 "Passage 05 : refus de l'Office fédéral des routes du 28 septembre 2023 ; arrêt du Tribunal administratif fédéral du 21 janvier 2025 (état de fait B).",
 "Passages 06, 07 et 33 : consid. 5.4.5 et dispositif, chiffre 1. Recours admis, arrêt du Tribunal administratif fédéral annulé, violation des libertés de réunion, d'opinion et d'information constatée ; pas de renvoi, la date étant passée.",
 "Passage 10 : droit conditionnel à l'usage accru du domaine public (consid. 3.2).",
 "Passages 16 et 17 : consid. 5.2 (art. 2 LRN, art. 43 al. 3 LCR, art. 35 al. 1 OCR). L'accès des piétons est en principe interdit ; une autorisation reste concevable après pesée des intérêts. Base légale admise.",
 "Passages 19 et 20 : consid. 5.3. Passage 24 : aptitude non contestée (consid. 5.4.2).",
 "Passage 26 : consid. 5.4.3. Une voie ouverte au trafic à côté des participants serait trop dangereuse, vu les activités prévues et la présence d'enfants.",
 "Passage 27 : consid. 5.4.4.3 et 5.4.4.4. Cortège seul, fermeture d'une demi-journée ou de quelques heures, activités limitées, dimanche, giratoire laissé ouvert.",
 "Passage 28 : Tour de France du 9 juillet 2022, fermeture de midi à dix-huit heures, giratoire compris (consid. 5.4.4.4).",
 "Passage 30 : consid. 5.4.4.1. Symbolique du lieu, votation du 24 novembre 2024, effet d'appel et résonance médiatique. L'arrêt relève aussi le 60e anniversaire de l'autoroute, non repris dans le script.",
 "Passage 37 : l'arrêt statue sur la proportionnalité (art. 36 al. 3 Cst.) et n'examine pas l'essence du droit (al. 4).",
 "Passages 09, 12, 14, 15, 18, 22, 35 : art. 16, 22 et 36 Cst. Passage 36 : art. 10 al. 3 Cst. Textes ouverts sur Fedlex le 6 décembre 2026 : Constitution (état le 3 mars 2024), loi sur la circulation routière (état le 1er juillet 2026). La loi sur les routes nationales et l'ordonnance sur les règles de la circulation routière n'ont pas été ouvertes sur Fedlex : elles sont citées d'après l'arrêt.",
 "Passage 14 : « au sens formel » vient de la jurisprudence et de la doctrine ; l'art. 36 al. 1 dit seulement « prévues par une loi ».",
 "Passage 02 : « N01 » retiré du texte. L'autrice ne l'a pas lu à l'enregistrement du 6 décembre 2026 (« sur un tronçon de l'autoroute, à l'entrée de Lausanne »). L'arrêt parle de la N01.",
 "Passage 30 : à l'enregistrement, la dernière prise dit « 24 octobre 2024 » ; la prise précédente, complète, dit bien « 24 novembre 2024 » : c'est elle qui est montée.",
 "Passages 08, 28, 30, 39 à 44 : les lignes non numérotées du texte remis sont rattachées au passage qui les précède ; la numérotation est conservée.",
 "Passage 39 : à l'enregistrement, « Deuxième piège » est dit une fois, puis la citation est relue seule ; le texte de voix est coupé après « Deuxième piège. » pour que le montage garde l'annonce et la relecture complète (table VOIX).",
]
DIRECTION_GENERALE = "Direction générale : ton clair et calme, phrases détachées, une respiration entre deux passages. Les numéros d'articles et les dates se disent en toutes lettres (voir tts.txt)."
