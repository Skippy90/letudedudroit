"""Respirations audibles dans les pauses de la narration montée : un son soutenu (0,25 s au moins), entre -58 et -42 dB,
qui commence au moins 0,15 s après la fin de la voix (ce n'est donc ni une queue de mot ni une consonne finale).
Usage : souffles.py narration.wav [seuil_dB]   → liste (début, fin, maximum) en secondes de la narration."""
import sys, json, numpy as np, soundfile as sf
x, fr = sf.read(sys.argv[1]); x = x if x.ndim == 1 else x[:, 0]
h = int(0.01 * fr); n = len(x) // h
e = (x[:n * h].reshape(n, h) ** 2).mean(1); es = 10 * np.log10(np.convolve(e, np.ones(5) / 5, "same") + 1e-12)
gros = 10 * np.log10(np.convolve(e, np.ones(10) / 10, "same") + 1e-12) > -38     # la voix
out = []; k = 0
while k < n:
    if gros[k]: k += 1; continue
    j = k
    while j < n and not gros[j]: j += 1
    a = k + 15; b = j - 3                       # 150 ms après la voix, 30 ms avant la reprise
    i = a
    while i < b:
        if -58 < es[i] < -42:
            q = i
            while q < b and -58 < es[q] < -42: q += 1
            if (q - i) >= 25: out.append([round(i * 0.01, 2), round(q * 0.01, 2), round(float(es[i:q].max()), 1), round(k * 0.01, 2), round(j * 0.01, 2)])
            i = q
        else: i += 1
    k = j
print(json.dumps(out))
