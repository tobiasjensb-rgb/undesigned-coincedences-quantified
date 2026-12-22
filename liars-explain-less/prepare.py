"""Prepared statements (=== <code> blocks) to data/statements.json and data/pairs.json."""
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).parent
DROPPED = {"F7"}  # one statement under 120 words, see the amendment in PROTOCOL.md
codes = json.loads((HERE / "codes.json").read_text())
texts = {}
for path in sorted((HERE / "data").glob("s[0-3].txt")):
    parts = re.split(r"^===\s*(\w+)\s*$", path.read_text(), flags=re.M)
    texts.update((k, v.strip()) for k, v in zip(parts[1::2], parts[2::2]))
rows = [("lies" if k[0] == "F" else "real", k[:-1], codes[k][0], codes[k[:-1] + "b"][0]) for k in codes
        if k[-1] == "a" and k[:-1] not in DROPPED]
random.Random(4).shuffle(rows)
pairs = [dict(id=f"P{n:02d}", type=t, unit=u, a=a, b=b) for n, (t, u, a, b) in enumerate(rows, 1)]
(HERE / "data" / "statements.json").write_text(json.dumps(texts, indent=1, ensure_ascii=False))
(HERE / "data" / "pairs.json").write_text(json.dumps(pairs, indent=1))
size = {c: len(t.split()) for c, t in texts.items()}
for t in ("lies", "real"):
    print(t, sorted(size[c] for r in rows if r[0] == t for c in r[2:]))
