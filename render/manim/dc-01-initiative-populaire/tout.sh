#!/bin/bash
# Chaîne complète de « L'initiative populaire » : rendu des sections sur l'enregistrement aligné, son, texte du bas, encodage. usage : tout.sh v1 [son]
# Ne jamais lancer deux tout.sh en même temps.
cd /home/claude/ini; PY=/home/claude/letudedudroit/.venv/bin/python; V=${1:-v1}; N=/home/claude/letudedudroit/voice/droit-constitutionnel/01-initiative-populaire
export D296_TIMINGS=$N/timings.json
SEC=("s_a A a" "s_b Bb b" "s_c C1 c1" "s_c C2 c2" "s_d D1 d1" "s_e E1 e1" "s_e E2 e2" "s_f F1 f1" "s_g G1 g1" "s_g G2 g2" "s_h H1 h1" "s_h I1 i1" "s_h J1 j1" "s_k K1 k1")
rm -f /tmp/iniv/enc.fin
if [ "$2" != "son" ]; then
  rm -f /tmp/iniv/sons-*.json; rm -rf /tmp/iniv/videos/*/1080p30
  (./rendre.sh -qh "s_a A a" "s_c C1 c1" "s_c C2 c2" "s_e E1 e1" "s_e E2 e2" "s_g G1 g1" "s_g G2 g2" "s_k K1 k1" "s_k Fin fin" > /tmp/iniv/hq1.log 2>&1) &
  sleep 30; ./rendre.sh -qh "s_b Bb b" "s_d D1 d1" "s_f F1 f1" "s_h H1 h1" "s_h I1 i1" "s_h J1 j1" > /tmp/iniv/hq2.log 2>&1; wait
  for x in "${SEC[@]}" "s_k Fin fin"; do set -- $x; [ -f /tmp/iniv/videos/$1/1080p30/$3.mp4 ] || ./rendre.sh -qh "$x" >> /tmp/iniv/hq3.log 2>&1; done
fi
: > /tmp/iniv/l.txt; for x in "${SEC[@]}" "s_k Fin fin"; do set -- $x; echo "file '/tmp/iniv/videos/$1/1080p30/$3.mp4'" >> /tmp/iniv/l.txt; done
cd son && rm -f mix.wav && ffmpeg -v error -y -i $N/narration.wav -af "highpass=f=70" -ar 48000 -ac 1 voix.wav && { [ -f /tmp/iniv/brut48.wav ] || ffmpeg -v error -y -i $N/enregistrement.m4a -af "highpass=f=70" -ar 48000 -ac 1 /tmp/iniv/brut48.wav ; } && D296_NETTOYAGE=${D296_NETTOYAGE:-0} D296_BRUT=/tmp/iniv/brut48.wav $PY nettoyer.py > /tmp/iniv/nettoyer.log 2>&1 && D296_EQ=${D296_EQ:-0} $PY egaliser.py > /tmp/iniv/egal.log 2>&1 && $PY mix.py > /tmp/iniv/mix.log 2>&1 && ffmpeg -v error -y -i voix_pre.wav -af "atempo=$($PY -c "import sys; sys.path.insert(0,'/home/claude/ini'); from temps import K; print(K)")" voix_p.wav && ffmpeg -v error -y -i voix_p.wav -i bruitages.wav -filter_complex "[0]pan=stereo|c0=c0|c1=c0[v];[1]volume=0.22[b];[v][b]amix=inputs=2:normalize=0,volume=0dB,alimiter=limit=0.89:level=disabled[o]" -map "[o]" -ar 48000 mix.wav || { echo "SON EN ÉCHEC : voir egal.log et mix.log" ; exit 1 ; }
cd .. && $PY srt.py /tmp/iniv/ini.srt && $PY ass.py /tmp/iniv/ini.srt /tmp/iniv/s.ass
cd /tmp/iniv && ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy tout.mp4
D=$($PY -c "import sys; sys.path.insert(0,'/home/claude/ini'); from temps import *; print(round(M(FIN)+14.95,2))")
ffmpeg -v error -y -i tout.mp4 -i /home/claude/ini/son/mix.wav -i ini.srt -vf "subtitles=s.ass" -map 0:v -map 1:a -map 2 -c:v libx264 -preset medium -crf 27 -tune animation -pix_fmt yuv420p -c:a aac -b:a 128k -c:s mov_text -metadata:s:s:0 language=fra -movflags +faststart -t $D ini-$V.mp4 \
 && ffmpeg -v error -y -i ini-$V.mp4 -map 0:v -map 0:a -map 0:s -vf scale=1280:720 -c:v libx264 -preset medium -crf 28 -tune animation -pix_fmt yuv420p -c:a aac -b:a 96k -c:s mov_text -movflags +faststart ini-$V-leger.mp4 && echo FINI > enc.fin
