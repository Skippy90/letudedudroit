"""Audit complet de la narration montée : faux départs, mots répétés, mots en trop ou manquants.

Usage : python tools/audit_voix.py arrets/<slug> [sortie.json]
Demande du 4 décembre 2026 (« fais un audit à la recherche de faux départs ou autre »). Chaque phrase de narration.wav est découpée aux
silences de 80 ms et **chaque morceau est retranscrit seul** (un morceau de moins d'une demi-seconde est joint au suivant) : sur un
morceau court, la machine ne lisse pas. Les morceaux mis bout à bout sont comparés mot à mot au texte attendu, nombres mis à part
(la machine les écrit en chiffres). Sont signalés : tout mot ou groupe de mots en trop, répété ou manquant. Lent (une heure environ
sur 2 cœurs) : à lancer en arrière-plan, avant le rendu en haute définition. Chaque signalement se vérifie sur l'enregistrement brut."""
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
NOMBRES = set("zero un une deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize vingt trente quarante cinquante soixante septante huitante nonante cent cents mille et grand romain".split())
def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return [m for m in re.sub(r"[^a-z0-9]+", " ", t).split() if not m.isdigit() and m not in NOMBRES]
def proche(a, b): return a == b or difflib.SequenceMatcher(None, a, b).ratio() >= 0.7
T = json.loads((V / "timings.json").read_text(encoding="utf-8")); res = []; n = 0
for L in T["lignes"]:
    for k, p in enumerate(L["phrases"], 1):
        a, b = max(0, int((p["debut"] - 0.1) * fr)), int((p["fin"] + 0.15) * fr); s = x[a:b]
        zs = [[z["start"], z["end"]] for z in get_speech_timestamps(s, VadOptions(min_silence_duration_ms=80, speech_pad_ms=30))]
        gr = []
        for z in zs:
            if gr and gr[-1][1] - gr[-1][0] < 0.5 * fr: gr[-1][1] = z[1]
            else: gr.append(z)
        mor = [dire(s[max(0, g[0] - 1600):g[1] + 1600]) for g in gr]
        att = norm(" ".join(m["mot"] for m in p["mots"])); ent = norm(" ".join(mor)); sig = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, att, ent, autojunk=False).get_opcodes():
            if op == "equal": continue
            A, E_ = att[i1:i2], ent[j1:j2]
            if op == "replace" and len(A) == len(E_) and all(proche(u, v) for u, v in zip(A, E_)): continue
            if op == "replace" and proche("".join(A), "".join(E_)): continue          # même son, écrit autrement
            if op == "insert" or len(E_) > len(A): sig.append("en trop : « " + " ".join(E_) + " »" + (" (attendu : « " + " ".join(A) + " »)" if A else ""))
            elif op == "delete": sig.append("manque : « " + " ".join(A) + " »")
            else: sig.append("« " + " ".join(A) + " » entendu « " + " ".join(E_) + " »")
        res.append({"ligne": L["ligne"], "phrase": k, "debut": p["debut"], "attendu": p["texte"], "morceaux": mor, "signalements": sig})
        if sig: n += 1; print(f"? {L['ligne']}.{k} ({p['debut']:.1f} s) {' ; '.join(sig)}\n     {' | '.join(mor)}", flush=True)
(Path(sys.argv[2]) if len(sys.argv) > 2 else V / "audit_voix.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("FIN", n, "phrase(s) signalée(s) sur", len(res))
