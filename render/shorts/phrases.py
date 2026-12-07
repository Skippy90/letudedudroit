import re, sys
def lire(f):
    out = []
    for b in open(f, encoding="utf-8").read().strip().split("\n\n"):
        L = b.split("\n"); m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", L[1]) if len(L) >= 3 else None
        if m:
            g = list(map(int, m.groups())); out.append((g[0]*3600+g[1]*60+g[2]+g[3]/1000, g[4]*3600+g[5]*60+g[6]+g[7]/1000, " ".join(L[2:])))
    return out
def phrases(f):
    P = []; cur = None
    for a, b, t in lire(f):
        if cur is None: cur = [a, b, t]
        else: cur[1] = b; cur[2] += " " + t
        if re.search(r"[.?!»]\s*$", t): P.append(tuple(cur)); cur = None
    if cur: P.append(tuple(cur))
    return P
if __name__ == "__main__":
    f = sys.argv[1]; a0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0; b0 = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9; n = int(sys.argv[4]) if len(sys.argv) > 4 else 100
    for a, b, t in phrases(f):
        if a0 <= a < b0: print(f"{a:.1f}-{b:.1f} {t[:n]}")
