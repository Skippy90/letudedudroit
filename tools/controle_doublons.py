"""Faux départ très court, redit aussitôt (« Cette indem… cette indemnité est prévue »).

Usage : python tools/controle_doublons.py droit-constitutionnel/<slug>
Remarque de l'autrice du 20 décembre 2026 (épisode 06, « 5:56, bug de reprise sur l'indemnité ») : ni la retranscription de la phrase
entière ni controle_departs.py ne le voyaient (la suite, retranscrite seule, ne redonnait pas le début). Ici, chaque phrase de
narration.wav est découpée aux silences de 60 ms (mesurés au-dessus de 120 Hz) ; les deux premiers morceaux, puis chaque paire de
morceaux voisins de moins de 1,3 s, sont retranscrits à part et comparés : deux morceaux qui se ressemblent (même sons, donc même
erreur de la machine) sont un mot ou un début de mot dit deux fois. À vérifier sur l'enregistrement, puis à isoler dans une zone."""
import difflib, json, os, re, sys, unicodedata
from pathlib import Path
import numpy as np, soundfile as sf, sherpa_onnx
from scipy.signal import resample_poly, butter, sosfilt
R = Path(__file__).resolve().parent.parent; V = R / "voice" / sys.argv[1]; T_ = os.environ.get("TAILLE", "base")
M = Path.home() / "modeles" / f"sherpa-onnx-whisper-{T_}"; fr = 16000
x, fr0 = sf.read(V / "narration.wav"); x = (x.mean(1) if x.ndim > 1 else x); x = resample_poly(x, fr, fr0).astype(np.float32)
h = sosfilt(butter(4, 120, "hp", fs=fr, output="sos"), x)
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=str(M / f"{T_}-encoder.int8.onnx"), decoder=str(M / f"{T_}-decoder.int8.onnx"), tokens=str(M / f"{T_}-tokens.txt"), language="fr", task="transcribe", num_threads=2)
def dire(s):
    st = rec.create_stream(); st.set_option("max_tokens_per_second", "16"); st.accept_waveform(fr, np.concatenate([np.zeros(1600, np.float32), s, np.zeros(1600, np.float32)])); rec.decode_stream(st); return st.result.text.strip()
def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn"); return re.sub(r"[^a-z0-9]+", "", t)
def morceaux(a, b):
    """Plages de voix entre a et b (échantillons), séparées par au moins 60 ms sous −38 dB."""
    n = int(0.01 * fr); e = np.array([20 * np.log10(np.sqrt(np.mean(h[i:i + n] ** 2)) + 1e-9) for i in range(a, b, n)]); v = e > -38; out = []; i = 0
    while i < len(v):
        if v[i]:
            j = i
            while j < len(v) and (v[j] or (j + 6 <= len(v) and v[j:j + 6].any())): j += 1
            out.append((a + i * n, a + j * n)); i = j
        else: i += 1
    return [(p, q) for p, q in out if q - p > 0.12 * fr]
T = json.loads((V / "timings.json").read_text(encoding="utf-8")); n = 0
for L in T["lignes"]:
    for k, p in enumerate(L["phrases"], 1):
        ms = morceaux(max(0, int((p["debut"] - 0.1) * fr)), int((p["fin"] + 0.1) * fr))
        for (a1, b1), (a2, b2) in zip(ms, ms[1:]):
            if b1 - a1 > 1.3 * fr or a1 > (p["debut"] + 4.0) * fr: continue
            t1, t2 = norm(dire(x[a1 - 800:b1 + 800])), norm(dire(x[a2 - 800:min(b2, a2 + int(1.3 * fr)) + 800]))
            if len(t1) < 4 or len(t2) < 4: continue
            r = max(difflib.SequenceMatcher(None, t1, t2[:len(t1) + 3]).ratio(), difflib.SequenceMatcher(None, t1[:len(t2) + 3], t2).ratio())
            if r >= 0.62: n += 1; print(f"? {L['ligne']}.{k} (narration {a1 / fr:.1f} s) deux morceaux voisins se ressemblent ({r:.2f}) : « {t1} » puis « {t2} » — {p['texte'][:60]}", flush=True)
print(f"{n} signalement(s)")
