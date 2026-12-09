"""Pauses de l'enregistrement 40 : une voix de fond s'entend entre les mots de l'autrice (mesure : 10 à 20 dB au-dessus du bruit de la pièce).
Chaque pause touchée est remplacée par le bruit de la pièce pris dans le même enregistrement (14,50 à 14,84 s, la pause la plus calme),
raccordé par un fondu de 25 ms. Les mots eux-mêmes ne sont pas touchés : ni filtre, ni réduction de bruit. Les durées ne changent pas.
Usage : python3 nettoyer_pauses.py brut.wav propre.wav"""
import sys, wave, numpy as np
PAUSES = [(6.76, 7.035), (8.95, 9.56), (11.37, 11.50), (12.36, 12.49), (14.27, 14.85), (16.05, 16.30)]
TON = (14.50, 14.84); F = 0.025
w = wave.open(sys.argv[1]); p = w.getparams(); sr, nc = p.framerate, p.nchannels
x = np.frombuffer(w.readframes(p.nframes), dtype=np.int16).astype(np.float64).reshape(-1, nc)
ton = x[int(TON[0] * sr):int(TON[1] * sr)].copy(); nf = int(F * sr)
def tapis(n):
    """Bruit de la pièce sur n échantillons : le morceau calme mis bout à bout, chaque raccord en fondu."""
    s = np.zeros((n + len(ton), nc)); pos = 0; r = np.linspace(0, 1, nf)[:, None]
    while pos < n:
        m = ton.copy(); m[:nf] *= r; m[-nf:] *= r[::-1]
        s[pos:pos + len(m)] += m; pos += len(m) - nf
    return s[nf:nf + n]
y = x.copy()
for a, b in PAUSES:
    i, j = int(a * sr), int(b * sr); t = tapis(j - i); g = np.ones((j - i, 1)); r = np.linspace(0, 1, nf)[:, None]
    g[:nf] = r; g[-nf:] = r[::-1]
    y[i:j] = x[i:j] * (1 - g) + t * g
o = wave.open(sys.argv[2], "w"); o.setparams(p); o.writeframes(np.clip(y, -32768, 32767).astype(np.int16).tobytes())
print("pauses remplacées :", PAUSES)
