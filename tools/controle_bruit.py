"""Bruit de fond qui monte pendant un moment (un appareil, un véhicule, la pluie) : les autres contrôles ne le voient pas.

Usage : python tools/controle_bruit.py droit-constitutionnel/<slug>
Remarque de l'autrice du 21 décembre 2026 (épisode 06, « vers 3 min il y a un grésillement chelou qui dure un moment ») : le bruit était
dans l'enregistrement (plancher de 1 à 5 kHz monté de 10 dB pendant deux minutes), et ni le niveau, ni le timbre, ni les coupes ne le
montraient. Ici, le plancher des pauses réelles de narration.wav (10e centile de trames de 20 ms, hors silence numérique des raccords)
est mesuré par tranches de 2 s dans trois bandes, et comparé à sa médiane sur toute la narration. Une suite d'au moins trois tranches
à plus de 5 dB au-dessus est signalée, avec le minutage de narration. L'agent n'entend pas : c'est une alerte à donner à l'autrice
avant le rendu, pas un verdict."""
import sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
V = Path(__file__).resolve().parent.parent / "voice" / sys.argv[1]
x, sr = sf.read(V / "narration.wav", always_2d=True); x = x.mean(1); n = int(0.02 * sr); B = {"300 Hz-1 kHz": [300, 1000], "1-4 kHz": [1000, 4000], "4-10 kHz": [4000, 10000]}; E = {}
for k, v in B.items():
    y = sosfilt(butter(4, v, "bp", fs=sr, output="sos"), x); m = len(y) // n; E[k] = 10 * np.log10(np.mean(y[: m * n].reshape(m, n) ** 2, 1) + 1e-13)
fps = sr / n; W = 2; rows = []
for s in range(0, int(len(x) / sr) - W, W):
    fr = np.stack([E[k][int(s * fps): int((s + W) * fps)] for k in B]); reel = fr[:, fr[1] > -92]
    if reel.shape[1] >= 8: rows.append((s, *[float(np.percentile(reel[j], 10)) for j in range(3)]))
a = np.array(rows); med = np.median(a[:, 1:], 0); d = a[:, 1:] - med; haut = (d[:, 1] > 5) | (d[:, 2] > 5)
print("plancher médian des pauses :", ", ".join(f"{k} {v:.0f} dB" for k, v in zip(B, med))); i = 0; nb = 0
while i < len(a):
    if haut[i]:
        j = i
        while j + 1 < len(a) and (haut[j + 1] or (j + 2 < len(a) and haut[j + 2])): j += 1
        if j - i >= 2:
            nb += 1; print(f"? narration {int(a[i, 0]) // 60}:{int(a[i, 0]) % 60:02d} à {int(a[j, 0] + W) // 60}:{int(a[j, 0] + W) % 60:02d} : bruit de fond plus fort de {d[i:j + 1, 1].mean():+.0f} dB (1-4 kHz) et {d[i:j + 1, 2].mean():+.0f} dB (4-10 kHz) pendant {int(a[j, 0] + W - a[i, 0])} s")
        i = j + 1
    else: i += 1
print(f"{nb} passage(s) signalé(s)" if nb else "✓ aucun passage où le bruit de fond monte durablement")
