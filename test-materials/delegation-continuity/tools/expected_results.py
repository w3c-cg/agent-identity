"""Write expected-results.json for the W3C delegation-continuity folder, from each vector's own `expect`."""
import json
import os
import sys

folder = sys.argv[1]
rows = []
for sub in ("positive", "must-reject", "from-the-model"):
    d = os.path.join(folder, sub)
    if not os.path.isdir(d):
        continue
    for f in sorted(os.listdir(d)):
        if not f.endswith(".json"):
            continue
        v = json.load(open(os.path.join(d, f)))
        e = v["expect"]
        row = {"file": f"{sub}/{f}", "name": v.get("name", f[:-5]), "outcome": e["outcome"], "invariant": e.get("invariant", "-")}
        for k in ("blame", "gaps", "need"):
            if k in e:
                row[k] = e[k]
        rows.append(row)
out = {
    "about": "Expected outcome of every vector in this folder, taken from each vector's own `expect` member. "
             "Regenerate after adding a vector: python3 tools/expected_results.py .",
    "format": "AMEP 0.3 evidence packets; outcomes preserved | violated | unresolved",
    "count": len(rows),
    "vectors": rows,
}
open(os.path.join(folder, "expected-results.json"), "w").write(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(len(rows), "vectors")
