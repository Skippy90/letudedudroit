#!/bin/bash
# Chaîne complète de FR-01 : rendu des sections sur l'enregistrement aligné, son, texte du bas, encodage. usage : tout.sh v1 [son]
# Ne jamais lancer deux tout.sh en même temps.
cd /home/claude/fr01; PY=/home/claude/letudedudroit/.venv/bin/python; V=${1:-v1}; N=/home/claude/letudedudroit/voice/arrets-francais/fr-01-morsang-sur-orge
export FR01_TIMINGS=$N/timings.json
SEC=("s_a A a" "s_b B b" "s_c C1 c1" "s_c C2 c2" "s_d D1 d1" "s_d D2 d2" "s_e E1 e1" "s_e E2 e2" "s_f Ff f")
rm -f /tmp/fr01v/enc.fin
if [ "$2" != "son" ]; then
  rm -f /tmp/fr01v/sons-*.json; rm -rf /tmp/fr01v/videos/*/1080p30
  (./rendre.sh -qh "${SEC[0]}" "${SEC[2]}" "${SEC[3]}" "${SEC[6]}" "${SEC[7]}" > /tmp/fr01v/hq1.log 2>&1) &
  sleep 30; ./rendre.sh -qh "${SEC[1]}" "${SEC[4]}" "${SEC[5]}" "${SEC[8]}" "s_f Fin fin" > /tmp/fr01v/hq2.log 2>&1; wait
  for x in "${SEC[@]}" "s_f Fin fin"; do set -- $x; [ -f /tmp/fr01v/videos/$1/1080p30/$3.mp4 ] || ./rendre.sh -qh "$x" >> /tmp/fr01v/hq3.log 2>&1; done
fi
: > /tmp/fr01v/l.txt; for x in "${SEC[@]}" "s_f Fin fin"; do set -- $x; echo "file '/tmp/fr01v/videos/$1/1080p30/$3.mp4'" >> /tmp/fr01v/l.txt; done
cd son && ffmpeg -v error -y -i $N/narration.wav -af "highpass=f=70" -ar 48000 -ac 1 voix.wav && $PY egaliser.py > /tmp/fr01v/egal.log 2>&1 && $PY mix.py > /tmp/fr01v/mix.log 2>&1 && ffmpeg -v error -y -i voix_pre.wav -af "atempo=$($PY -c "import sys; sys.path.insert(0,'/home/claude/fr01'); from temps import K; print(K)")" voix_p.wav && ffmpeg -v error -y -i voix_p.wav -i bruitages.wav -filter_complex "[0]pan=stereo|c0=c0|c1=c0[v];[1]volume=0.22[b];[v][b]amix=inputs=2:normalize=0,volume=-1.5dB,alimiter=limit=0.89:level=disabled[o]" -map "[o]" -ar 48000 mix.wav
cd .. && $PY srt.py /tmp/fr01v/fr01.srt && $PY ass.py /tmp/fr01v/fr01.srt /tmp/fr01v/s.ass
cd /tmp/fr01v && ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy tout.mp4
D=$($PY -c "import sys; sys.path.insert(0,'/home/claude/fr01'); from temps import *; print(round(M(FIN)+14.95,2))")
ffmpeg -v error -y -i tout.mp4 -i /home/claude/fr01/son/mix.wav -i fr01.srt -vf "subtitles=s.ass" -map 0:v -map 1:a -map 2 -c:v libx264 -preset medium -crf 27 -tune animation -pix_fmt yuv420p -c:a aac -b:a 128k -c:s mov_text -metadata:s:s:0 language=fra -movflags +faststart -t $D fr01-$V.mp4 \
 && ffmpeg -v error -y -i fr01-$V.mp4 -map 0:v -map 0:a -map 0:s -vf scale=1280:720 -c:v libx264 -preset medium -crf 28 -tune animation -pix_fmt yuv420p -c:a aac -b:a 96k -c:s mov_text -movflags +faststart fr01-$V-leger.mp4 && echo FINI > enc.fin
