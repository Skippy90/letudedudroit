import json, sys
sys.path.insert(0, "/home/claude/cf5")
from temps import *
import temps as _t
json.dump({f"{l}.{p}": [round(M(S(l, p)), 3), round(M(E(l, p)), 3), _t.PH[(l, p)]["texte"][:40]] for (l, p) in _t.PH}, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(_t.PH), round(M(FIN), 2))
