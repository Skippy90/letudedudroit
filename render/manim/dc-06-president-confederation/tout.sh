#!/bin/bash
# Chaîne complète de « À quoi sert le président de la Confédération ? » (épisode 06) : rendu des sections sur l'enregistrement aligné, son, texte du bas, encodage. usage : tout.sh v1 [son]
# Ne jamais lancer deux tout.sh en même temps.
cd /home/claude/cf6; PY=/home/claude/letudedudroit/.venv/bin/python; V=${1:-v1}; N=/home/claude/letudedudroit/voice/droit-constitutionnel/06-president-confederation
export D296_TIMINGS=$N/timings.json
SEC=("s_a A a" "s_b Bb b" "s_c C c" "s_d D d" "s_e Ee e" "s_f Ff f" "s_g G g" "s_h H h")
rm -f /tmp/cf6v/enc.fin
if [ "$2" != "son" ]; then
  rm -f /tmp/cf6v/sons-*.json; rm -rf /tmp/cf6v/videos/*/1080p30
  ./rendre.sh -qh "${SEC[@]}" "s_h Fin fin" > /tmp/cf6v/hq1.log 2>&1   # un seul rendu à la fois : deux rendus simultanés se disputent le cache des textes
  for x in "${SEC[@]}" "s_h Fin fin"; do set -- $x; [ -f /tmp/cf6v/videos/$1/1080p30/$3.mp4 ] || ./rendre.sh -qh "$x" >> /tmp/cf6v/hq3.log 2>&1; done
fi
: > /tmp/cf6v/l.txt; for x in "${SEC[@]}" "s_h Fin fin"; do set -- $x; echo "file '/tmp/cf6v/videos/$1/1080p30/$3.mp4'" >> /tmp/cf6v/l.txt; done
cd son && rm -f mix.wav && ffmpeg -v error -y -i $N/narration.wav -af "highpass=f=70" -ar 48000 -ac 1 voix.wav && { [ -f /tmp/cf6v/brut48.wav ] || ffmpeg -v error -y -i $N/enregistrement.m4a -af "highpass=f=70" -ar 48000 -ac 1 /tmp/cf6v/brut48.wav ; } && D296_NETTOYAGE=${D296_NETTOYAGE:-0} D296_BRUT=/tmp/cf6v/brut48.wav $PY nettoyer.py > /tmp/cf6v/nettoyer.log 2>&1 && D296_EQ=${D296_EQ:-0} $PY egaliser.py > /tmp/cf6v/egal.log 2>&1 && $PY mix.py > /tmp/cf6v/mix.log 2>&1 && ffmpeg -v error -y -i voix_pre.wav -af "atempo=$($PY -c "import sys; sys.path.insert(0,'/home/claude/cf6'); from temps import K; print(K)")" voix_p.wav && ffmpeg -v error -y -i voix_p.wav -i bruitages.wav -filter_complex "[0]pan=stereo|c0=c0|c1=c0[v];[1]volume=0.22[b];[v][b]amix=inputs=2:normalize=0,volume=1.2dB,alimiter=limit=0.89:level=disabled[o]" -map "[o]" -ar 48000 mix.wav || { echo "SON EN ÉCHEC : voir egal.log et mix.log" ; exit 1 ; }
cd .. && $PY srt.py /tmp/cf6v/cf6.srt && $PY ass.py /tmp/cf6v/cf6.srt /tmp/cf6v/s.ass
cd /tmp/cf6v && ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy tout.mp4
D=$($PY -c "import sys; sys.path.insert(0,'/home/claude/cf6'); from temps import *; print(round(M(FIN)+14.95,2))")
ffmpeg -v error -y -i tout.mp4 -i /home/claude/cf6/son/mix.wav -i cf6.srt -vf "subtitles=s.ass" -map 0:v -map 1:a -map 2 -c:v libx264 -preset medium -crf 27 -tune animation -pix_fmt yuv420p -c:a aac -b:a 128k -c:s mov_text -metadata:s:s:0 language=fra -movflags +faststart -t $D cf6-$V.mp4 \
 && ffmpeg -v error -y -i cf6-$V.mp4 -map 0:v -map 0:a -map 0:s -vf scale=1280:720 -c:v libx264 -preset medium -crf 28 -tune animation -pix_fmt yuv420p -c:a aac -b:a 96k -c:s mov_text -movflags +faststart cf6-$V-leger.mp4 && echo FINI > enc.fin
