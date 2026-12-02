#!/bin/bash
# refaire.sh vN "s_d D1 d1" "s_e E1 e1" : rend de nouveau quelques sections en haute définition (l'une après l'autre), puis refait son, texte du bas et encodage.
cd /home/claude/d296; V=$1; shift
export D296_TIMINGS=/home/claude/letudedudroit/voice/arrets/atf-123-i-296-dahlab/timings.json
rm -f /tmp/d296v/enc.fin
for x in "$@"; do a=($x); rm -f /tmp/d296v/videos/${a[0]}/1080p30/${a[2]}.mp4; done
./rendre.sh -qh "$@" > /tmp/d296v/refaire.log 2>&1
./tout.sh $V son
