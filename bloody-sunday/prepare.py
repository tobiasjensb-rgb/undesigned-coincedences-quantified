"""Turns the prepared statements (files with === <code> blocks) into data/statements.json and data/pairs.json."""
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
TYPES = {"false": "false", "accepted_soldiers": "accepted soldiers", "accepted_civilians": "accepted civilians"}
DROPPED = {"S7"}

source, codes = json.loads((HERE / "pairs.json").read_text()), json.loads((HERE / "codes.json").read_text())
texts = {}
for path in map(Path, sys.argv[1:]):  # a later file replaces an earlier one
    parts = re.split(r"^===\s*(\w+)\s*$", path.read_text(), flags=re.M)
    texts.update((k, v.strip()) for k, v in zip(parts[1::2], parts[2::2]))
rows = []
for key, kind in TYPES.items():
    pairs = {k: v for k, v in source[key].items() if k not in DROPPED}
    names = list(pairs)
    for n, k in enumerate(names):
        rows.append((kind, k, codes[k + "a"], codes[k + "b"]))
        turned = names[n:] + names[:n]
        other = next(o for o in turned[2:] + turned[1:2] if pairs[o]["incident"] != pairs[k]["incident"])
        rows.append((kind + ", other incident", k, codes[k + "a"], codes[other + "b"]))
random.Random(19).shuffle(rows)
used = {c for row in rows for c in row[2:]}
(HERE / "data").mkdir(exist_ok=True)
(HERE / "data" / "statements.json").write_text(json.dumps({c: texts[c] for c in sorted(used)}, indent=1, ensure_ascii=False))
(HERE / "data" / "pairs.json").write_text(json.dumps(
    [dict(id=f"P{n:02d}", type=t, unit=u, a=a, b=b) for n, (t, u, a, b) in enumerate(rows, 1)], indent=1))
print(len(used), "statements", len(rows), "pairs")
