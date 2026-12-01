# FR-01 Morsang-sur-Orge — production des images

- `base.py` : briques (kit du style rouge passé au bleu du drapeau français avant chargement ; section « FRANCE »). Chemins de travail : `/home/claude/fr01`, kit commun `/home/claude/proto` (voir `docs/passation-grands-arrets.md`).
- `temps.py` : instants. `FR01_TIMINGS=timings_estimes.json` avant l'enregistrement ; ensuite le `timings.json` de l'enregistrement aligné.
- `muet.sh v1` : version muette 1080p (sections, texte du bas, piste silencieuse).
- `europe_ouest.json` : contours de la France métropolitaine et de la Suisse, extraits de world-atlas 2.0.2 (Natural Earth, domaine public), avec topojson-client.
- `tout.sh v1` : chaîne complète sur la voix (sections, son, texte du bas, encodage) ; `tout.sh v1 son` : son et encodage seulement. Ne jamais lancer deux rendus au même instant sans décalage (le cache des textes de Manim se télescope).
- `son/` : `egaliser.py` (timbre vers la vidéo 25 ; `PLUS = 9.0` pour −16,0 LUFS, la narration étant montée à −24), `mix.py`.
- `kit_publication.py` : fiche de publication avec les minutages. Ne pas l'appeler `kit.py` : ce nom est celui du kit visuel importé par `base.py`.
- `fiche_fr01.py` : fiche de cours en bleu ; `miniature/m.html` : miniature (porte de discothèque barrée).
- Version 1 avec la voix : 9 min 42 s, −16,0 LUFS, 275 lignes de texte du bas.
