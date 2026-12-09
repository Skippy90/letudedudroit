"""Bruit de fond d'un passage (enregistrement 42, phrase « les citoyens suisses… », 87 à 92 s) : un bruit de pièce a monté pendant l'enregistrement
(mesure : +6 à +11 dB de 200 Hz à 5 kHz par rapport au début). Atténuation légère, sur ce seul passage : le profil du bruit est pris dans les deux
silences qui encadrent la phrase, et chaque bande est baissée de 9 dB au plus là où la voix ne dépasse pas le bruit. À faire juger par l'oreille de
l'autrice (standards : pas de réduction de bruit sans son écoute) ; sinon la phrase est à redire au calme.
Usage : python3 attenuer_bruit.py brut.wav sortie.wav"""
import sys, wave, numpy as np
A, B = 87.0, 92.3; PROFIL = [(87.2, 87.95), (91.45, 92.2)]; MAXI = 10 ** (-9 / 20); N, H = 2048, 512
w = wave.open(sys.argv[1]); p = w.getparams(); sr, nc = p.framerate, p.nchannels
x = np.frombuffer(w.readframes(p.nframes), dtype=np.int16).astype(np.float64).reshape(-1, nc)
win = np.hanning(N + 1)[:N]
def stft(s): return np.array([np.fft.rfft(s[i:i + N] * win) for i in range(0, len(s) - N, H)])
y = x.copy()
for c in range(nc):
    bruit = np.mean(np.concatenate([np.abs(stft(x[int(a * sr):int(b * sr), c])) ** 2 for a, b in PROFIL]), 0)
    i0, i1 = int(A * sr), int(B * sr); s = x[i0:i1, c]; S = stft(s); P = np.abs(S) ** 2
    g = np.maximum(1 - 2.0 * bruit / np.maximum(P, 1e-12), 0) ** 0.5          # soustraction spectrale douce
    g = np.maximum(g, MAXI)
    for k in range(1, len(g)): g[k] = np.maximum(g[k], 0.6 * g[k - 1])          # relâchement lent : pas de gazouillis
    g = (np.roll(g, 1, 1) + 2 * g + np.roll(g, -1, 1)) / 4                      # lissage entre bandes voisines
    out = np.zeros(len(s)); nor = np.zeros(len(s))
    for k, F in enumerate(S * g):
        out[k * H:k * H + N] += np.fft.irfft(F) * win; nor[k * H:k * H + N] += win ** 2
    ok = nor > 1e-3; out[ok] /= nor[ok]; out[~ok] = s[~ok]
    f = int(0.2 * sr); r = np.linspace(0, 1, f); m = np.ones(len(s)); m[:f] = r; m[-f:] = r[::-1]   # raccord progressif avec le reste
    y[i0:i1, c] = s * (1 - m) + out * m
o = wave.open(sys.argv[2], "w"); o.setparams(p); o.writeframes(np.clip(y, -32768, 32767).astype(np.int16).tobytes())
