"""Faux départs collés au début ou au milieu d'une phrase (« Pour la direc… Pour la direction, cela ne suffit pas »).

Usage : python tools/controle_departs.py arrets/<slug>
Demande du 4 décembre 2026 (ATF 123 I 296, « 2:17 y a un stutter ») : la reprise suit le faux départ après 0,2 s seulement ; la
retranscription de la phrase entière la lisse et le contrôle du débit ne la voit pas. Ici, chaque phrase de narration.wav est découpée
aux silences de 80 ms ; pour chaque coupure située dans les 2 premières secondes ou suivie d'un mot déjà dit, on retranscrit ce qui
suit la coupure : si cette suite redonne à elle seule le texte attendu (ou sa fin, avec les mots d'avant répétés), ce qui précède est
un faux départ. Signalements à vérifier sur l'enregistrement brut, puis à corriger dans transcription.json (zone à part)."""
import difflib, json, os, re, sys, unicodedata
from pathlib import Path
import numpy as np, soundfile as sf, sherpa_onnx
from scipy.signal import resample_poly
from faster_whisper.vad import VadOptions, get_speech_timestamps
R = Path(__file__).resolve().parent.parent; V = R / "voice" / sys.argv[1]
M = Path(os.environ.get("MODELE_SHERPA", Path.home() / "modeles" / "sherpa-onnx-whisper-medium")); fr = 16000
x, fr0 = sf.read(V / "narration.wav"); x = (x.mean(1) if x.ndim > 1 else x); x = resample_poly(x, fr, fr0).astype(np.float32)
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=str(M/"medium-encoder.int8.onnx"), decoder=str(M/"medium-decoder.int8.onnx"), tokens=str(M/"medium-tokens.txt"), language="fr", task="transcribe", num_threads=2)
def dire(s):
    st = rec.create_stream(); st.accept_waveform(fr, s); rec.decode_stream(st); return st.result.text.strip()
def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn"); return re.sub(r"[^a-z0-9]+", " ", t).split()
T = json.loads((V / "timings.json").read_text(encoding="utf-8")); n = 0
for L in T["lignes"]:
    for k, p in enumerate(L["phrases"], 1):
        a, b = max(0, int((p["debut"] - 0.1) * fr)), int((p["fin"] + 0.15) * fr); s = x[a:b]
        zs = get_speech_timestamps(s, VadOptions(min_silence_duration_ms=80, speech_pad_ms=30))
        if len(zs) < 2 or zs[0]["end"] - zs[0]["start"] > 1.6 * fr: continue      # un faux départ est court
        att = norm(p["texte"]) if not any(c.isdigit() for c in p["texte"]) else [m["mot"] for m in p["mots"]]
        suite = norm(dire(s[max(0, zs[1]["start"] - 1600):])); debut = norm(dire(s[:zs[0]["end"] + 1600]))
        r = difflib.SequenceMatcher(None, " ".join(att), " ".join(suite)).ratio()
        if debut and suite and (suite[0] == att[0] or debut[0] == suite[0]) and r > 0.8:
            n += 1; print(f"? {L['ligne']}.{k} (narration {p['debut']:.1f} s) faux départ probable : « {' '.join(debut)} » puis « {' '.join(suite)[:70]} »", flush=True)
print("FIN", n, "signalement(s)")
