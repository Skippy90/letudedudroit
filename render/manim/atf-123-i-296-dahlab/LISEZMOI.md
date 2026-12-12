# ATF 123 I 296 (affaire Dahlab) — production des images

- `base.py` : briques du style rouge ; section « ATF 123 I 296 » : institutrice et élève (foulard), chapeau et écharpe, enfants, tableau noir, école, drapeaux de Genève et de Saint-Gall (vérifiés), lettre, journal, pétition, couvre-chef interdit, question, `sursaut` (petit mouvement pour qu'aucun plan ne reste fixe plus de quatre secondes). Chemins de travail : `/home/claude/d296`, sorties dans `/tmp/d296v`, kit commun `/home/claude/proto` (voir `docs/passation-grands-arrets.md`).
- `temps.py` : instants. `D296_TIMINGS=timings_estimes.json` avant l'enregistrement ; ensuite le `timings.json` de l'enregistrement aligné. La séquence 52 (sortie) n'a pas été enregistrée : `"absentes": [52]` dans `voice/arrets/atf-123-i-296-dahlab/reglages.json`, sortie muette dans `s_f.py`.
- `tout.sh v1` : chaîne complète sur la voix ; `tout.sh v1 son` : son, texte du bas et encodage seulement ; `refaire.sh v1 "s_d D1 d1"` : quelques sections puis le son. La chaîne s'arrête si le son échoue (elle a une fois encodé une ancienne piste).
- `son/` : `nettoyer.py` (réverbération, queues de mots, bruit de fond ; profil du bruit pris dans l'enregistrement brut, `/tmp/d296v/brut48.wav`), `egaliser.py` (timbre à moitié vers la vidéo 25, filtre à phase minimale, limiteur à anticipation ; `PLUS = 8.5`, la narration étant montée à −24), `mix.py`.
- Texte de voix coupé à une reprise : séquence 25 (« Deuxième question. Que signifie… »), table `VOIX` de `sequences.py`.
- `kit_publication.py` : fiche de publication avec les minutages ; `fiche.py` : fiche de cours ; `mini.py` et `miniature/m.html` : miniature.
- Contrôle du texte de la narration : `tools/controle_texte.py` (retranscription phrase par phrase et par morceaux courts).
- Version 2 (2 décembre 2026) : bégaiement de 0:59 retiré, visage sympathique de l'institutrice et de l'élève, voix nettoyée ; 10 min 45 s, −15,5 LUFS.
- Version 3 (2 décembre 2026) : rupture de timbre à la phrase 13.3 (2:31) corrigée dans `son/egaliser.py` ; −15,6 LUFS.
- Version 4 (4 décembre 2026) : **nouvel enregistrement complet** (timbre stable), sortie dite par l'autrice (séquence 52 réécrite), texte de voix coupé à la reprise de la séquence 49 ; `D296_RUPTURE` vide, `PLUS = 7.5` ; 10 min 54 s, −15,4 LUFS.
- Version 5 (4 décembre 2026) : faux départs retirés aux phrases 11.2 (2:17) et 32 (texte de voix coupé à « argument. ») ; 10 min 55 s, −15,3 LUFS.
- Version 6 (4 décembre 2026) : cheveux pour les femmes et les filles (`cheveux`), expressions de l'institutrice qui suivent le récit, davantage d'interactions (bras tendus, mains levées, juges qui désignent, intérêts posés sur la balance), audit complet de la voix (`tools/audit_voix.py`).
- Version 7 (4 décembre 2026) : étoiles retirées (remplacées par `tenue_religieuse`, sans symbole), couverture de la Convention et vignette de la séquence 45 corrigées, répertoire minuté des choix liés à la religion (`religion.md`).
- Version 8 (4 décembre 2026) : l'homme « d'une autre confession » porte la robe d'un moine bouddhiste (`tenue_bouddhiste`), choix de l'autrice.
