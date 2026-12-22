"""Chosen after the results: all human lies so far (5 "knowingly untrue" pairs of Bloody Sunday and the 8 trial pairs)
against the 14 accepted pairs, on loose ends answered. Accepted pairs were read twice; the mean of both readings is used."""
import random
import sys
from pathlib import Path
from statistics import correlation, mean

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "bench"))
import bench

old, new = bench.Event(ROOT / "bloody-sunday"), bench.Event(ROOT / "moscow-trial")
one, two = old.measure(), new.measure()
first = {(p["a"], p["b"]): one[p["id"]] for p in old.pairs}
twice = [(first[p["a"], p["b"]], two[p["id"]]) for p in new.pairs if p["type"].startswith("accepted")]
for name in ("answered", "agreements", "contradictions"):
    print("same pairs read twice,", name, round(correlation([a[name] for a, _ in twice], [b[name] for _, b in twice]), 2))
real = [(a["answered"] + b["answered"]) / 2 for a, b in twice]
lies = [one[p["id"]]["answered"] for p in old.pairs if p["type"] == "false" and p["unit"] in {"F1", "F2", "F3", "F4", "F5"}]
lies += [two[p["id"]]["answered"] for p in new.pairs if p["type"] == "trial, same matter"]
rng = random.Random(7)
runs = sorted(bench.wins(rng.choices(real, k=len(real)), rng.choices(lies, k=len(lies))) for _ in range(4000))
print(len(real), "real", round(mean(real), 3), len(lies), "lies", round(mean(lies), 3), "real above lies",
      [round(x, 2) for x in (bench.wins(real, lies), runs[100], runs[3899])])
