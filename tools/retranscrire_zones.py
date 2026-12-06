"""Retranscrit avec un modèle plus précis les zones d'une transcription de secours où l'alignement a échoué.

Usage : python tools/retranscrire_zones.py voice/<slug>/enregistrement.m4a voice/<slug>/transcription.json 868-885 930-946 …
Chaque intervalle est donné en secondes. Toutes les zones de voix qui le touchent sont relues avec le modèle
MODELE_PRECIS (défaut ~/modeles/sherpa-onnx-whisper-medium) ; leurs mots remplacent ceux de la transcription.
Les intervalles relus sont notés dans le champ « zones_relues » du fichier.
"""
import json, os, sys
from pathlib import Path
import sherpa_onnx
from faster_whisper.audio import decode_audio
src, f = Path(sys.argv[1]), Path(sys.argv[2])
inter = [tuple(float(x) for x in a.split("-")) for a in sys.argv[3:]]
M = Path(os.environ.get("MODELE_PRECIS", Path.home() / "modeles" / "sherpa-onnx-whisper-medium")); T = M.name.rsplit("-", 1)[-1]
fr = 16000; son = decode_audio(str(src), sampling_rate=fr)
d = json.loads(f.read_text(encoding="utf-8")); mots = d["reponse"]["words"]
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=str(M / f"{T}-encoder.int8.onnx"), decoder=str(M / f"{T}-decoder.int8.onnx"),
    tokens=str(M / f"{T}-tokens.txt"), language="fr", task="transcribe", num_threads=2)
zones = {}
for m in mots: zones.setdefault(m["zone"], []).append(m)
a_relire = sorted(k for k, ms in zones.items() if any(ms[0]["start"] < b and ms[-1]["end"] > a for a, b in inter))
for k in a_relire:
    a, b = zones[k][0]["start"], zones[k][-1]["end"]
    s = rec.create_stream(); s.set_option("max_tokens_per_second", "16"); s.accept_waveform(fr, son[int(a * fr): int(b * fr)]); rec.decode_stream(s)
    ws = s.result.text.strip().split()
    avant = " ".join(m["text"] for m in zones[k])
    if not ws: continue
    tot = sum(len(w) + 1 for w in ws); t = a; nouveaux = []
    for w in ws:
        e = t + (b - a) * (len(w) + 1) / tot
        nouveaux.append({"text": w, "start": round(t, 3), "end": round(e, 3), "type": "word", "zone": k}); t = e
    zones[k] = nouveaux
    print(f"[{a:.1f}–{b:.1f}] {avant}\n      → {' '.join(ws)}")
d["reponse"]["words"] = [m for k in sorted(zones) for m in zones[k]]
d["reponse"]["text"] = " ".join(m["text"] for m in d["reponse"]["words"])
d["zones_relues"] = sorted(set(d.get("zones_relues", [])) | {f"{a:g}-{b:g} ({T})" for a, b in inter})
f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
