"""Joins the prepared trial statements with the accepted accounts of Bloody Sunday; writes statements.json and pairs.json."""
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
BLOODY = HERE.parent / "bloody-sunday" / "data"
codes = json.loads((HERE / "codes.json").read_text())
parts = re.split(r"^===\s*(\w+)\s*$", Path(sys.argv[1]).read_text(), flags=re.M)
texts = {k: v.strip() for k, v in zip(parts[1::2], parts[2::2])}
rows = []
matters = sorted({k[:-1] for k in codes})
for n, m in enumerate(matters):
    after = matters[(n + 1) % len(matters)]
    rows.append(("trial, same matter", m, codes[m + "a"][0], codes[m + "b"][0]))
    rows.append(("trial, other matter", m, codes[m + "a"][0], codes[after + "b"][0]))
old = json.loads((BLOODY / "statements.json").read_text())
for p in json.loads((BLOODY / "pairs.json").read_text()):
    if p["type"] in ("accepted civilians", "accepted soldiers"):
        rows.append((p["type"], p["unit"], p["a"], p["b"]))
        texts.update({c: old[c] for c in (p["a"], p["b"])})
random.Random(3).shuffle(rows)
pairs = [dict(id=f"P{n:02d}", type=t, unit=u, a=a, b=b) for n, (t, u, a, b) in enumerate(rows, 1)]
(HERE / "data").mkdir(exist_ok=True)
(HERE / "data" / "statements.json").write_text(json.dumps(texts, indent=1, ensure_ascii=False))
(HERE / "data" / "pairs.json").write_text(json.dumps(pairs, indent=1))
print(len(pairs), "pairs", {k: len(v.split()) for k, v in sorted(texts.items())})
