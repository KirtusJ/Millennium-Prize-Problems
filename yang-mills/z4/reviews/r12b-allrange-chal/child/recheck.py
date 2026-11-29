"""Recheck the 2 'confirmed' candidates of results_v1.json at dps 40/100/300 (predicate: mp ratio >1+1e-25 persists at dps 300 => genuine). Exit 0 if none persists."""
import json, mpmath as mp, re, sys
src = open("search.py").read()
# reuse mpratios definition only
ns = {"mp": mp}
exec(src[src.index("def mpratios"):src.index("# control 2")], ns)
d = json.load(open("results_v1.json")); import numpy as np
bad = 0
for c in d["confirmed"]:
    for dps in (40, 100, 300):
        mp.mp.dps = dps
        m1, m2 = ns["mpratios"](np.array(c["L"]), np.array(c["q"]))
        print(dps, mp.nstr(m1, 20), mp.nstr(m2, 8))
    if m1 > 1 + mp.mpf(10)**-25: bad += 1
sys.exit(1 if bad else 0)
