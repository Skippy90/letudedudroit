#!/bin/bash
# usage : rendre.sh [-ql|-qh] "s_a A a" ...   (D296_TIMINGS : instants de la narration, estimés avant l'enregistrement)
cd /home/claude/cf5
export D296_TIMINGS=${D296_TIMINGS:-/tmp/cf5v/timings_estimes.json}
PY=/home/claude/letudedudroit/.venv/bin/python
Q=$1; shift
for x in "$@"; do
  set -- $x
  nice -n 19 $PY -m manim render $Q --fps 30 --disable_caching --progress_bar none --media_dir /tmp/cf5v -o $3 $1.py $2 > /tmp/cf5v-$3.log 2>&1
  echo "$3 $(ls /tmp/cf5v/videos/$1/*/$3.mp4 2>&1 | tail -1) $(grep -c 'DEPASSEMENT\|INTROUVABLE\|TEXTE DEBORDE' /tmp/cf5v-$3.log) $(grep -h 'Error\|DEPASSEMENT\|INTROUVABLE\|TEXTE DEBORDE' /tmp/cf5v-$3.log | head -3 | cut -c1-200)"
done
