"""Contrôle « aucun début de phrase sur un écran vide » : une image 0,5 s après le début de chaque phrase,
part de l'image (hors fil du bas) qui n'est pas le fond rouge."""
import subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/cf5")
from temps import *
import temps as _t
V = sys.argv[1]; out = []
for l in sorted(_t.PH_L if hasattr(_t, "PH_L") else {k[0] for k in _t.PH}):
    for p in sorted(k[1] for k in _t.PH if k[0] == l):
        t = M(S(l, p)) + 0.5
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", V, "-frames:v", "1", "-vf", "scale=480:270", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        a = np.frombuffer(r, np.uint8).reshape(270, 480, 3)[:222].astype(int)
        plein = ((a[..., 1] > 85) | (a[..., 0] < 140)).mean() * 100
        out.append((plein, l, p, t))
        if plein < 0.6: print(f"{l}.{p} à {int(t)//60}:{t%60:04.1f} : {plein:.2f} %", flush=True)
print("phrases :", len(out))
