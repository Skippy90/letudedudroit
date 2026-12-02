#!/bin/bash
# usage : rendre.sh [-ql|-qh] "s_a A a" ...   (D296_TIMINGS : instants de la narration, estimés avant l'enregistrement)
cd /home/claude/d296
export D296_TIMINGS=${D296_TIMINGS:-/tmp/d296v/timings_estimes.json}
PY=/home/claude/letudedudroit/.venv/bin/python
Q=$1; shift
for x in "$@"; do
  set -- $x
  nice -n 19 $PY -m manim render $Q --fps 30 --disable_caching --progress_bar none --media_dir /tmp/d296v -o $3 $1.py $2 > /tmp/d296v-$3.log 2>&1
  echo "$3 $(ls /tmp/d296v/videos/$1/*/$3.mp4 2>&1 | tail -1) $(grep -c 'DEPASSEMENT\|INTROUVABLE' /tmp/d296v-$3.log) $(grep -h 'Error\|DEPASSEMENT\|INTROUVABLE' /tmp/d296v-$3.log | head -3 | cut -c1-200)"
done
