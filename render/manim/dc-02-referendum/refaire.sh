#!/bin/bash
# refaire.sh vN "s_d D1 d1" "s_e E1 e1" : rend de nouveau quelques sections en haute définition (l'une après l'autre), puis refait son, texte du bas et encodage.
cd /home/claude/ref; V=$1; shift
export D296_TIMINGS=/home/claude/letudedudroit/voice/droit-constitutionnel/02-referendum/timings.json
rm -f /tmp/refv/enc.fin
for x in "$@"; do a=($x); rm -f /tmp/refv/videos/${a[0]}/1080p30/${a[2]}.mp4; done
./rendre.sh -qh "$@" > /tmp/refv/refaire.log 2>&1
./tout.sh $V son
