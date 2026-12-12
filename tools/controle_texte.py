"""Contrôle du texte de la narration montée (standards « grands arrêts », montage, points 3 et 5).

Usage : python tools/controle_texte.py arrets/<slug> [sortie.json]
Chaque phrase de voice/<slug>/narration.wav est retranscrite deux fois (Whisper medium via sherpa-onnx, voir
tools/transcrire_secours.py) : en entier, puis par morceaux d'environ deux secondes coupés aux silences
(les reprises cachées n'apparaissent qu'ainsi ; fait pour les phrases à prises multiples ou douteuses). Sont signalées : les phrases dont la retranscription s'écarte du
texte attendu, et celles où un mot ou un groupe de mots est répété dans les morceaux courts.
Lent (environ deux fois la durée de la narration sur 2 cœurs) : à lancer en arrière-plan.
La machine ne tranche pas : chaque signalement est à écouter, ou à donner à l'autrice avec son minutage."""
import difflib, json, os, re, sys, unicodedata
from pathlib import Path
import numpy as np, soundfile as sf
import sherpa_onnx
from faster_whisper.vad import VadOptions, get_speech_timestamps

R = Path(__file__).resolve().parent.parent
slug = sys.argv[1]
V = R / "voice" / slug
M = Path(os.environ.get("MODELE_SHERPA", Path.home() / "modeles" / "sherpa-onnx-whisper-medium"))
x, fr0 = sf.read(V / "narration.wav")
if x.ndim > 1: x = x.mean(1)
fr = 16000
if fr0 != fr:
    from scipy.signal import resample_poly
    x = resample_poly(x, fr, fr0)
x = x.astype(np.float32)
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=str(M/"medium-encoder.int8.onnx"), decoder=str(M/"medium-decoder.int8.onnx"),
    tokens=str(M/"medium-tokens.txt"), language="fr", task="transcribe", num_threads=2)

def dire(s):
    if len(s) < fr // 5: return ""
    st = rec.create_stream(); st.accept_waveform(fr, s); rec.decode_stream(st); return st.result.text.strip()

def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", t).split()

def repetes(m):
    out = []
    for n in (1, 2, 3):
        for i in range(len(m) - 2 * n + 1):
            if m[i:i+n] == m[i+n:i+2*n] and (n > 1 or len(m[i]) > 3): out.append(" ".join(m[i:i+n]))
    return out

T = json.loads((V / "timings.json").read_text(encoding="utf-8"))
# morceaux courts : seulement pour les phrases à prises multiples ou mal reconnues au montage (montage.txt), et celles dont la retranscription entière s'écarte
MULTI = {(int(a), int(b)) for a, b in re.findall(r"ligne (\d+), phrase (\d+) :[^\n]*(?:coupée|RÉÉCOUTER)", (V / "montage.txt").read_text(encoding="utf-8"))}
res = []
for L in T["lignes"]:
    for k, p in enumerate(L["phrases"], 1):
        a, b = max(0, int((p["debut"] - 0.15) * fr)), int((p["fin"] + 0.2) * fr)
        s = x[a:b]; entier = dire(s)
        att = [m["mot"] for m in p["mots"]]
        r1 = difflib.SequenceMatcher(None, " ".join(att), " ".join(norm(entier))).ratio()
        zs = [] if (L["ligne"], k) not in MULTI and r1 >= 0.9 else get_speech_timestamps(s, VadOptions(min_silence_duration_ms=120, speech_pad_ms=60))
        gr = []
        for z in zs:
            if gr and z["end"] - gr[-1][0] < 2.6 * fr: gr[-1][1] = z["end"]
            else: gr.append([z["start"], z["end"]])
        morceaux = [dire(s[max(0, g[0] - 800):g[1] + 800]) for g in gr] if len(gr) > 1 else [entier]
        rep = [r for r in repetes(norm(" ".join(morceaux))) if r not in " ".join(norm(p["texte"])) + " " + " ".join(att)]
        res.append({"ligne": L["ligne"], "phrase": k, "debut": p["debut"], "attendu": p["texte"], "entier": entier,
                    "morceaux": morceaux, "accord": round(r1, 2), "repetes": rep})
    print(L["ligne"], flush=True)
sortie = Path(sys.argv[2]) if len(sys.argv) > 2 else V / "controle_texte.json"
sortie.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
for r in res:
    if r["accord"] < 0.9 or r["repetes"]:
        print(f"? {r['ligne']}.{r['phrase']} ({r['debut']:.1f} s, accord {r['accord']}) attendu : {r['attendu']}\n    entendu : {r['entier']}\n    morceaux : {' | '.join(r['morceaux'])}" + (f"\n    répété : {r['repetes']}" if r["repetes"] else ""))
# débit : une phrase bien plus longue que son texte cache souvent un bégaiement ou une reprise sans silence (0:59 de la v1 de l'ATF 123 I 296)
D = [((p["fin"] - p["debut"]) / max(1, sum(len(m["mot"]) for m in p["mots"])), L["ligne"], k, p["texte"]) for L in T["lignes"] for k, p in enumerate(L["phrases"], 1)]
med = sorted(d[0] for d in D)[len(D) // 2]
for d in D:
    if d[0] > 1.45 * med: print(f"? {d[1]}.{d[2]} : {d[0] / med:.2f} fois plus lente que la médiane — bégaiement ou reprise à chercher : {d[3]}")
print("FIN")
