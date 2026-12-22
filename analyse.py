"""Scores each pair and applies the rules in PROTOCOL.md."""
import json
import random
from collections import defaultdict
from pathlib import Path
from statistics import mean

from pipeline import DATA, IDS, HALVES, ROOT, TYPES, load_pairs

FAKES = [t for t in TYPES if t != "shared"]
BOOTSTRAPS = 5000


def auc(true, fake):
    return mean((t > f) + (t == f) / 2 for t in true for f in fake)


def interval(score, kind):
    rng = random.Random(1)
    draws = []
    for _ in range(BOOTSTRAPS):
        events = rng.choices(IDS, k=len(IDS))
        draws.append(auc([score[e, "shared"] for e in events], [score[e, kind] for e in events]))
    draws.sort()
    return draws[int(0.025 * BOOTSTRAPS)], draws[int(0.975 * BOOTSTRAPS) - 1]


def strong(rating):
    return rating[0] >= 4 and rating[1] >= 3


def ratings(stem):
    out = {}
    for path in sorted(DATA.glob(f"{stem}_*.json")):
        out.update(json.loads(path.read_text()))
    return out


def main():
    key, texts = load_pairs()
    gathered = json.loads((DATA / "items.json").read_text())
    judged, rechecked = ratings("judge"), ratings("recheck")
    items = gathered["items"]
    missing = [i["id"] for i in items if i["id"] not in judged]
    if missing:
        raise SystemExit(f"unjudged items: {missing}")

    counts = {name: defaultdict(int) for name in ("strong", "raw")}
    for item in items:
        if item["placebo"]:
            continue
        slot = item["pair"], item["reader"]
        counts["raw"][slot] += 1
        counts["strong"][slot] += strong(judged[item["id"]])

    def by_pair(per_reader):
        return {(k["event"], k["type"]): mean(per_reader[p, r] for r in (1, 2)) for p, k in key.items()}

    clashes = {(p, r): len(v[str(r)]) for p, v in gathered["contradictions"].items() for r in (1, 2)}
    scores = {"strong": by_pair(counts["strong"]), "raw": by_pair(counts["raw"]), "contradictions": by_pair(clashes)}

    result = {"means": {}, "auc": {}, "per_event": {}}
    for name, score in scores.items():
        result["means"][name] = {t: mean(score[e, t] for e in IDS) for t in TYPES}
        result["auc"][name] = {}
        for kind in FAKES:
            low, high = interval(score, kind)
            value = auc([score[e, "shared"] for e in IDS], [score[e, kind] for e in IDS])
            result["auc"][name][kind] = {"auc": value, "low": low, "high": high}
    result["per_event"] = {e: {t: scores["strong"][e, t] for t in TYPES} for e in IDS}

    verdicts = {}
    for kind, a in result["auc"]["strong"].items():
        ok = a["auc"] >= 0.75 and a["low"] > 0.5
        verdicts[kind] = "separates" if ok else "uncertain" if a["high"] >= 0.75 else "does not separate"
    result["verdicts"] = verdicts

    found = [strong(judged[i["id"]]) for i in items if not i["placebo"]]
    placebo = [strong(judged[i["id"]]) for i in items if i["placebo"]]
    result["placebo"] = {"found_strong": mean(found), "placebo_strong": mean(placebo), "n_found": len(found),
                         "n_placebo": len(placebo), "passes": mean(placebo) < mean(found) / 2}

    readers = [(counts["strong"][p, 1], counts["strong"][p, 2]) for p in key]
    result["checks"] = {
        "dropped_quotes": gathered["dropped"],
        "judge_same_verdict": mean(strong(judged[i]) == strong(r) for i, r in rechecked.items()),
        "judge_rechecked": len(rechecked),
        "readers_within_one": mean(abs(a - b) <= 1 for a, b in readers),
        "mean_words": {t: mean(len(texts[p][s].split()) for p, k in key.items() if k["type"] == t for s in "AB")
                       for t in TYPES},
        "strong_mean_by_half": [{t: mean(scores["strong"][e, t] for e in half) for t in TYPES} for half in HALVES],
    }
    (ROOT / "results" / "results.json").write_text(json.dumps(result, indent=1))
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
