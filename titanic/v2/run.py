"""Version 2 stages: find, judge, calibrate (each writes inputs to a work folder), then score."""
import json
import random
import re
import sys
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import pilot  # noqa: E402
from calibration import EXAMPLES  # noqa: E402

DATA = HERE / "data"
MARKS = ("gap", "specific", "indirect", "hard_to_borrow")
FILES = 3


def sets():
    """{set id: (type, boat, file number, account A, account B)}; no file holds the same account twice."""
    rows = []
    for n, boat in enumerate(pilot.BOATS):
        for k, kind in enumerate(("separate", "informed", "planted")):
            rows.append((kind, boat, (n + k) % FILES))
        rows.append(("same boat", boat, n % FILES))
        rows.append(("different boats", boat, (n + 2) % FILES))
    random.Random(11).shuffle(rows)
    two = pilot.pairs()
    out = {f"X{n:02d}": (kind, boat, f, *two[kind, boat]) for n, (kind, boat, f) in enumerate(rows, 1)}
    for f in range(FILES):
        used = [a for v in out.values() if v[2] == f for a in v[3:]]
        assert len(used) == len(set(used)), f"file {f} repeats an account"
    return out


def find(work):
    texts = pilot.accounts()
    for f in range(FILES):
        (work / f"find_{f}.txt").write_text("\n\n".join(
            f"##### {s}\n--- A ---\n{texts[a]}\n\n--- B ---\n{texts[b]}" for s, (_, _, g, a, b) in sets().items() if g == f))


def load(stem):
    out = {}
    for path in sorted(DATA.glob(f"{stem}_*.json")):
        out.update(json.loads(path.read_text()))
    return out


def judge(work):
    texts, rng = pilot.accounts(), random.Random(13)
    first = json.loads((pilot.DATA / "items.json").read_text())["items"]
    found, inexact, shown = load("find"), 0, {}
    for s, (kind, boat, f, a, b) in sets().items():
        links = []
        for i in first:
            if (i["type"], i["boat"]) == (kind, boat) and not i["placebo"]:
                one, two = (i["x"], i["q"]) if i["answering"] == a else (i["q"], i["x"])
                links.append({"a": one, "b": two, "source": "v1"})
        links += [{**fit, "source": "v2"} for fit in found[s]["fits"]]
        good = [x for x in links if pilot.norm(x["a"]) in pilot.norm(texts[a])
                and pilot.norm(x["b"]) in pilot.norm(texts[b])]
        inexact += len(links) - len(good)
        unique = list({(pilot.norm(x["a"]), pilot.norm(x["b"])): x for x in reversed(good)}.values())
        for x in rng.sample(unique, round(len(unique) / 4)):
            lines = [t for t in re.split(r"(?<=[.!?])\s+", texts[b]) if len(t.split()) >= 8
                     and pilot.norm(x["b"]) not in pilot.norm(t) and pilot.norm(t) not in pilot.norm(x["b"])]
            unique.append({"a": x["a"], "b": rng.choice(lines), "source": "placebo"})
        rng.shuffle(unique)
        shown[s] = unique
    (DATA / "candidates.json").write_text(json.dumps({"inexact": inexact, "sets": shown}, indent=1))
    for f in range(FILES):
        (work / f"judge_{f}.txt").write_text("\n\n".join(
            block(s, texts[a], texts[b], shown[s]) for s, (_, _, g, a, b) in sets().items() if g == f))
    print({s: len(v) for s, v in shown.items()}, "inexact", inexact)


def block(name, a, b, links):
    lines = "\n".join(f'{n}. A: "{x["a"]}" | B: "{x["b"]}"' for n, x in enumerate(links, 1))
    return f"##### {name}\n--- A ---\n{a}\n\n--- B ---\n{b}\n\nCANDIDATES\n{lines}"


def order():
    codes = list(range(len(EXAMPLES)))
    random.Random(17).shuffle(codes)
    return {f"N{n:02d}": EXAMPLES[c] for n, c in enumerate(codes, 1)}


def calibrate(work):
    import pythonbible as bible

    def passage(ref):
        verses = bible.convert_references_to_verse_ids(bible.get_references(ref))
        return " ".join(bible.get_verse_text(v, version=bible.Version.KING_JAMES) for v in verses)

    blocks = []
    for name, (_, ref_a, ref_b, a, b) in order().items():
        text_a, text_b = passage(ref_a), passage(ref_b)
        for words, text in ((a, text_a), (b, text_b)):
            assert pilot.norm(words) in pilot.norm(text), f"{words!r} is not in its passage: {text}"
        blocks.append(block(name, text_a, text_b, [{"a": a, "b": b}]))
    (work / "calibration.txt").write_text("\n\n".join(blocks))


def counts(v):
    return bool(v["different"]) and min(v[m] for m in MARKS) >= 1 and sum(v[m] for m in MARKS) >= 6


def score():
    result = {"calibration": {}}
    for j in (1, 2):
        given = json.loads((DATA / f"calibration{j}.json").read_text())
        result["calibration"][f"judge {j}"] = {
            f"{ex[0]}: {ex[1]} / {ex[2]}": [counts(given[n]["1"]), [given[n]["1"][m] for m in MARKS]]
            for n, ex in order().items()}
    shown = json.loads((DATA / "candidates.json").read_text())["sets"]
    found = load("find")
    table, passed, placebo, agree, kept = {}, [], [], [], []
    for s, (kind, boat, *_rest) in sets().items():
        both = []
        for j in (1, 2):
            verdict = load(f"judge{j}")[s]
            counted, flags = set(), []
            for n, link in enumerate(shown[s], 1):
                v = verdict[str(n)]
                ok = counts(v)
                flags.append(ok)
                if link["source"] == "placebo":
                    placebo.append(ok)
                    continue
                passed.append(ok)
                link_id = v["same_as"] or n
                if ok and link_id not in counted:
                    counted.add(link_id)
                    kept.append({"type": kind, "boat": boat, "judge": j, **link, **{m: v[m] for m in MARKS}, "rival": v["rival"]})
            both.append((len(counted), flags))
        agree += [x == y for x, y in zip(both[0][1], both[1][1])]
        table.setdefault(kind, {})[boat] = {"judges": [b[0] for b in both], "contradictions": len(found[s]["contradictions"])}
    result["scores"] = table
    result["mean"] = {k: mean(x for b in v.values() for x in b["judges"]) for k, v in table.items()}
    result["contradictions"] = {k: mean(b["contradictions"] for b in v.values()) for k, v in table.items()}
    result["rate_candidates"], result["rate_placebos"] = mean(passed), mean(placebo)
    result["n"] = [len(passed) // 2, len(placebo) // 2]
    result["judges_agree"] = mean(agree)
    result["kept"] = kept
    (HERE / "results.json").write_text(json.dumps(result, indent=1))
    print(json.dumps({k: v for k, v in result.items() if k != "kept"}, indent=1))


if __name__ == "__main__":
    if sys.argv[1] == "score":
        score()
    else:
        folder = Path(sys.argv[2])
        folder.mkdir(parents=True, exist_ok=True)
        globals()[sys.argv[1]](folder)
