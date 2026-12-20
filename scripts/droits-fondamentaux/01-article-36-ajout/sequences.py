"""Bloc à ajouter au script du 6 décembre 2026 (article 36), pour un enregistrement de complément.
Proposition de l'agent du 20 décembre 2026, à valider. Lu par tools/script_arret_annote.py.
Le bloc A s'insère après les deux phrases d'introduction que l'autrice a ajoutées à la fin de l'enregistrement du 20 décembre ;
le bloc B s'insère entre les passages 10 et 11 du script du 6 décembre. Le reste du script n'est pas touché."""
TITRE = "Article 36 : le bloc à ajouter à l'enregistrement du 20 décembre"
SOUS_TITRE = "Droits fondamentaux · Épisode 01 · 6 passages, environ 45 secondes · proposition du 20 décembre 2026, à valider"
REF = "Article 36 ajout"
ENTETE = "L’ÉTUDE DU DROIT / DROITS FONDAMENTAUX · COMPLÉMENT D'ENREGISTREMENT"
PARTIES = [(1, "A — Après vos deux phrases d'introduction (« … tiré d'un arrêt rendu par le Tribunal fédéral. »)"),
           (2, "B — Entre le passage 10 (« … n'importe quelle route. ») et le passage 11 (« Quand l'État limite… »)")]
TEXTE_MODIFIE = set()
DIRECTION_MODIFIEE = set()
T = {
1: "Sa référence s'affiche à l'écran. Vous la retrouvez aussi dans la description.",
2: "Pourquoi ? Parce que vous n'êtes pas seul. En face, il y a les droits des‿autres. Et l'intérêt de tous : la sécurité, par exemple.",
3: "L'État peut donc limiter une liberté. Toute la question, c'est : jusqu'où ?",
4: "C'est‿à cela que sert l'article 36. Il ne dit pas quelles libertés vous‿avez. Il dit à quelles conditions l'État peut les restreindre.",
5: "Voyez-le comme un contrôle en quatre points. Si un seul manque, la restriction est contraire à la Constitution.",
6: "Et ce contrôle revient sans cesse. Chaque fois qu'une autorité restreint une liberté de ce genre, on lui pose les mêmes quatre questions.",
}
_E = {1: ("L'ARRÊT", "simple, en passant"), 2: ("À QUOI ÇA SERT", "on parle à quelqu'un, calme")}
def _e(n):
    return _E[max(k for k in _E if k <= n)]
D = {1: "BLOC A. À dire juste après vos deux phrases ajoutées : « … tiré d'un arrêt rendu par le Tribunal fédéral. »",
     2: "BLOC B (passages 2 à 6). S'insère après « … n'importe quelle route. » et avant « Quand l'État limite… »"}
S = [(n, _e(n)[0], _e(n)[1], D.get(n, ""), T[n]) for n in range(1, 7)]
VOIX = [('article 36', 'article trente-six')]
NOTES = [
 "Pour que les raccords ne s'entendent pas : même micro, même distance, même pièce que l'enregistrement du 20 décembre. Avant chaque bloc, redites la phrase qui le précède, puis le bloc, puis la phrase qui le suit ; seul le bloc est gardé.",
 "Bloc A : à dire après « … cet exemple pratique est tiré d'un arrêt rendu par le Tribunal fédéral. » À l'écran : « Tribunal fédéral, arrêt 1C_122/2025 du 4 mars 2026 ». Numéro d'ATF : aucun trouvé le 20 décembre 2026, à vérifier.",
 "Bloc B : phrase d'avant, « Mais elles ne donnent pas un droit illimité à occuper n'importe quelle route. » ; phrase d'après, « Quand l'État limite l'exercice d'un droit fondamental, on doit d'abord identifier le droit protégé et l'atteinte. »",
 "Passages 2 à 4 : art. 36 al. 2 de la Constitution (intérêt public, droit fondamental d'autrui) et art. 36 dans son ensemble. Passage 5 : « si un seul manque » résume le caractère cumulatif des quatre alinéas ; formulation de l'agent, à valider. Passage 6 : « de ce genre » réserve les garanties absolues, dont le script parle plus loin.",
 "Sources : Constitution fédérale ouverte sur Fedlex le 6 décembre 2026 (état le 3 mars 2024) ; rien n'a été rouvert le 20 décembre. Ce complément ne change pas le style du reste du texte.",
]
DIRECTION_GENERALE = "Direction générale : même ton et même débit que le reste de l'enregistrement. « Article 36 » se dit en toutes lettres. La référence de l'arrêt ne se lit pas : elle s'affiche."
