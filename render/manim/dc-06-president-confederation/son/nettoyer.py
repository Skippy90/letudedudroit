"""Nettoyage de la voix avant l'égalisation : réverbération de la pièce, queues de mots, bruit de fond.

Demande du 2 décembre 2026 (ATF 123 I 296, « passablement d'écho », puis à l'écoute de cinq extraits : « 4, mais il y a encore des bruits
parasites derrière ») : l'enregistrement était très faible (−37 LUFS, téléphone loin de la bouche), la pièce et le bruit de fond remontent
quand on le met au niveau. Trois étages, sur voix.wav (48 kHz, mono), qui est remplacé :
  1. réduction de la réverbération (WPE, nara_wpe), par blocs de 30 s fondus l'un dans l'autre ;
  2. queues de mots abaissées plus vite (D296_QUEUE, 0,5 par défaut ; 0 pour l'éteindre) ;
  3. bruit de fond : soustraction spectrale douce, profil pris dans les silences, 12 dB au plus (D296_BRUIT ; 0 pour l'éteindre).
D296_NETTOYAGE=0 saute tout. L'agent n'entend pas le résultat : c'est l'oreille de l'autrice qui tranche, sur extraits."""
import os, sys
import numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d, maximum_filter1d
from scipy.signal import stft as sstft, istft as sistft

if os.environ.get("D296_NETTOYAGE", "1") == "0": print("nettoyage : sauté"); sys.exit(0)
src = sys.argv[1] if len(sys.argv) > 1 else "voix.wav"; dst = sys.argv[2] if len(sys.argv) > 2 else src
x, sr = sf.read(src)
if x.ndim > 1: x = x.mean(1)


def rms(v): return 20 * np.log10(np.sqrt((v ** 2).mean()) + 1e-9)


# 1. réverbération
from nara_wpe.wpe import wpe
from nara_wpe.utils import stft, istft
size, shift = 2048, 512; bloc, fondu = 30 * sr, 1 * sr
z = np.zeros_like(x); poids = np.zeros_like(x)
for a in range(0, len(x), bloc - fondu):
    s = x[a:a + bloc]
    if len(s) < size * 4: z[a:a + len(s)] += s; poids[a:a + len(s)] += 1; continue
    Y = stft(s[None, :], size=size, shift=shift).transpose(2, 0, 1)
    d = istft(wpe(Y, taps=14, delay=3, iterations=4, statistics_mode="full").transpose(1, 2, 0), size=size, shift=shift)[0]
    d = np.pad(d, (0, max(0, len(s) - len(d))))[:len(s)]
    w = np.ones(len(s)); n = min(fondu, len(s) // 2); w[:n] = np.linspace(0.001, 1, n); w[-n:] = np.linspace(1, 0.001, n)
    z[a:a + len(s)] += d * w; poids[a:a + len(s)] += w
z /= np.maximum(poids, 1e-3)
print("réverbération : niveau", round(rms(x), 1), "→", round(rms(z), 1), "dB")

# 2. queues de mots
force = float(os.environ.get("D296_QUEUE", "0.5"))
if force > 0:
    e = np.sqrt(uniform_filter1d(z ** 2, int(0.012 * sr))) + 1e-7
    tenu = maximum_filter1d(e, int(0.18 * sr), origin=int(0.09 * sr) - 1)   # maximum des 180 ms passées
    z = z * uniform_filter1d(np.clip(e / tenu, 1e-3, 1) ** force, int(0.02 * sr))

# 3. bruit de fond
maxi = float(os.environ.get("D296_BRUIT", "12"))
if maxi > 0:
    f, t, Z = sstft(z[:240 * sr], sr, nperseg=2048, noverlap=1536); P = np.abs(Z) ** 2
    en = 10 * np.log10(P.sum(0) + 1e-12); calme = en < np.percentile(en, 12)   # les trames les plus calmes
    N = np.median(P[:, calme], 1, keepdims=True)
    # Le montage ferme une porte dans les silences : le bruit n'y est plus, alors qu'il reste derrière la voix. Le profil du bruit est donc
    # pris dans les silences de l'enregistrement brut (D296_BRUT, wav 48 kHz), remis au niveau de la narration (D296_GAIN, en dB).
    brut = os.environ.get("D296_BRUT")
    if brut and os.path.exists(brut):
        b, srb = sf.read(brut, frames=240 * sr, dtype="float32"); assert srb == sr   # quatre minutes suffisent (et tiennent en mémoire)
        _, _, B = sstft(b, sr, nperseg=2048, noverlap=1536); PB = np.abs(B) ** 2; eb = 10 * np.log10(PB.sum(0) + 1e-12)
        N = np.median(PB[:, eb < np.percentile(eb, 15)], 1, keepdims=True) * 10 ** (float(os.environ.get("D296_GAIN", "13")) / 10)
        print("profil du bruit : enregistrement brut,", round(10 * np.log10(N.sum() + 1e-12), 1), "dB")
    def debruite(v):
        _, _, Zv = sstft(v, sr, nperseg=2048, noverlap=1536); Pv = np.abs(Zv) ** 2
        G = np.sqrt(np.clip(1 - 2.5 * N / np.maximum(Pv, 1e-14), 10 ** (-maxi / 10), 1))
        G = uniform_filter1d(uniform_filter1d(G, 5, axis=0), 3, axis=1)
        _, yv = sistft(Zv * G, sr, nperseg=2048, noverlap=1536); return np.pad(yv, (0, max(0, len(v) - len(yv))))[:len(v)]
    del Z, P
    y = np.zeros_like(z); poids = np.zeros_like(z); bl, fd = 60 * sr, sr // 2   # par blocs d'une minute : la mémoire reste petite
    for a in range(0, len(z), bl - fd):
        v = z[a:a + bl]; d = debruite(v); w = np.ones(len(v)); n = min(fd, len(v) // 2)
        w[:n] = np.linspace(0.001, 1, n); w[-n:] = np.linspace(1, 0.001, n); y[a:a + len(v)] += d * w; poids[a:a + len(v)] += w
    y /= np.maximum(poids, 1e-3)
    e_ = uniform_filter1d(z ** 2, 2048); sil = e_ < np.percentile(e_[::100], 12)
    print("bruit de fond dans les silences :", round(rms(z[sil]), 1), "→", round(rms(y[sil]), 1), "dB ; voix :", round(rms(z[~sil]), 1), "→", round(rms(y[~sil]), 1), "dB")
    z = y
sf.write(dst, z, sr)
print("nettoyage : fait")
