"""Version 4. Set "first" is version 3's pairs, set "new" the test pairs. Stages: extract <transcript>, alter, invent,
second, loose, answers, contra <set>, freeze, score. The rest write inputs to a work folder: run.py <stage> <folder>."""
import json
import random
import re
import sys
from itertools import product
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent
DATA = HERE / "data"
sys.path[:0] = [str(HERE.parent / "v3"), str(HERE.parent)]
import run as v3  # noqa: E402
from pilot import norm  # noqa: E402

ROLES = json.loads((HERE / "roles.json").read_text())
BOATS = {"first": v3.BOATS, "new": list(ROLES)}
FILES = {"first": 4, "new": 4}
EXTRA = {"first": "altered", "new": "careful"}
KINDS = list(v3.SECOND)
UNCONNECTED, COPIED = ("different boats", "separate"), ("informed", "planted")
# Real accounts of the new set: a version 3 account, or a new one from these headings in the transcript.
KEPT = {"2": "R1_2", "4": "R1_4", "6": "R1_6", "9": "R1_9", "10": "R1_10"}
NEW = {"N2_2": ["affidavit of Mrs. Douglas is as follows"], "N2_4": ["SAMUEL S. HEMMING"],
       "N1_5": ["HERBERT JOHN PITMAN"], "N2_5": ["GEORGE A. HARDER"], "N2_6": ["FREDERICK FLEET"],
       "N1_7": ["DICKINSON H. BISHOP"], "N2_7": ["affidavit of James R. McGough"], "N1_8": ["THOMAS JONES"],
       "N2_8": ["ALFRED CRAWFORD"], "N2_9": ["JAMES WIDGERY"], "N2_10": ["FRANK OLIVER EVANS"],
       "N1_B": ["LIGHTOLLER"], "N2_B": ["JOHN COLLINS"], "N1_D": ["ARTHUR JOHN BRIGHT"], "N2_D": ["HUGH WOOLNER"]}


def parse(paths):
    out = {}
    for path in sorted(paths):
        parts = re.split(r"^===\s*(\w+)\s*$", path.read_text(), flags=re.M)
        out.update((k, v.strip()) for k, v in zip(parts[1::2], parts[2::2]))
    return out


def accounts():
    out = v3.accounts() | parse(DATA.glob("altered.txt")) | parse((DATA / "new").glob("*.txt"))
    return out | {f"N1_{b}": out[k] for b, k in KEPT.items()}


def load(stem, folder=DATA):
    return v3.load(stem, folder)


def sets(which):
    """{pair id: (type, boat, file, account A, account B)}; no file holds the same account twice."""
    if which == "first":
        first, seconds, letter = {"R2": "R1"}, v3.SECOND | {"altered": "A2"}, "C"
        shift = {"same boat": 0, "different boats": 2, "separate": 0, "informed": 1, "planted": 2, "altered": 3}
    else:
        first = {"N2": "N1"}
        seconds = dict(zip(KINDS + ["careful"], ("N2", "N2", "G2", "J2", "Q2", "K2")))
        shift = {"same boat": 0, "different boats": 2, "separate": 0, "informed": 1, "planted": 2, "careful": 3}
        letter = "D"
    boats, rows = BOATS[which], []
    for n, boat in enumerate(boats):
        for kind, second in seconds.items():
            one = first.get(second, "F1" if which == "first" else "G1")
            other = boats[(n + 1) % len(boats)] if kind == "different boats" else boat
            rows.append([kind, boat, (n + shift[kind]) % FILES[which], f"{one}_{boat}", f"{second}_{other}"])
    for f in range(FILES[which]):
        used = {}
        for row in rows:
            if row[2] == f:
                for account in row[3:]:
                    used.setdefault(account, []).append(row)
        for account, clash in used.items():
            for row in clash[1:]:
                row[2] = next(g for g in range(FILES[which]) if g != f and not any(
                    r is not row and r[2] == g and set(r[3:]) & set(row[3:]) for r in rows))
    random.Random(41).shuffle(rows)
    return {f"{letter}{n:02d}": tuple(row) for n, row in enumerate(rows, 1)}


def extract(work, transcript):
    text = Path(transcript).read_text()
    marks = r"\n\s{3,}[^\n]*(?:TESTIMONY|STATEMENT) OF [^\n]*|\n[^\n]*affidavit of [^\n]*|\n\s+Examination of "
    starts = [m.start() for m in re.finditer(marks, text)] + [len(text)]
    for name, (heading,) in NEW.items():
        found = [text[a:b] for a, b in zip(starts, starts[1:]) if heading in text[a:a + 160].split("\n\n")[0].lstrip()
                 or heading in " ".join(text[a:a + 200].split())[:110]]
        (work / f"{name}.txt").write_text("\n".join(found))
        print(name, heading, len(" ".join(found).split()))


def alter(work):
    texts = accounts()
    (work / "alter.txt").write_text("\n\n".join(
        f"##### A2_{b}\n--- A ---\n{texts[f'F1_{b}']}\n\n--- B ---\n{texts[f'I2_{b}']}" for b in BOATS["first"]))


def item(kind, boat, extra=""):
    who = 0 if kind == "G1" else 1
    return f"=== {kind}_{boat}\nSPEAKER: {ROLES[boat][who]}\nBRIEF: {v3.ROLES['brief']}{extra}"


def invent(work):
    for kind in ("G1", "G2"):
        (work / f"{kind}.txt").write_text("\n\n".join(item(kind, b) for b in BOATS["new"]))


CAREFUL = ("The speaker has read the first statement and wants the two to look like independent, truthful accounts. Plant "
           "small details that quietly explain details in the first. Real witnesses also disagree here and there, so let "
           "the speaker differ from the first statement on a few small points, without remarking on it.")


def second(work):
    texts = accounts()
    for kind, task in (("J2", v3.TASK["I2"]), ("Q2", v3.TASK["P2"]), ("K2", CAREFUL)):
        (work / f"{kind}.txt").write_text("\n\n".join(item(
            kind, b, f"\nFIRST STATEMENT, by {ROLES[b][0]} in the same boat:\n{texts[f'G1_{b}']}\nTASK: {task}")
            for b in BOATS["new"]))


def codes():
    names = [f"{k}_{b}" for k in ("N1", "N2", "G1", "G2", "J2", "Q2", "K2") for b in BOATS["new"]]
    ids = [f"T{n:02d}" for n in range(1, len(names) + 1)]
    random.Random(43).shuffle(ids)
    return dict(zip(names, ids))


def loose(work):
    texts, code = accounts(), codes()
    for g, kinds in enumerate((("N1", "G1"), ("N2", "G2"), ("J2", "Q2", "K2"))):
        names = [n for n in code if n[:2] in kinds]
        random.Random(g).shuffle(names)
        (work / f"loose_{g}.txt").write_text("\n\n".join(f"=== {code[n]}\n{texts[n]}" for n in names))


def loose_ends():
    texts, given = accounts(), load("loose")
    return {n: [e for e in given[c]["loose_ends"] if norm(e["quote"]) in norm(texts[n])] for n, c in codes().items()}


def answers(work):
    texts, ends = accounts(), loose_ends()
    for f in range(FILES["new"]):
        for d in (0, 1):
            blocks = []
            for s, (_, _, g, a, b) in sets("new").items():
                if g == f:
                    asking, answering = (a, b) if d == 0 else (b, a)
                    questions = "\n".join(f'{n}. They said: "{e["quote"]}" - {e["question"]}'
                                          for n, e in enumerate(ends[asking], 1))
                    blocks.append(f"##### {s}{'ab'[d]}\nACCOUNT:\n{texts[answering]}\nQUESTIONS:\n{questions}")
            (work / f"answers_{f}{d}.txt").write_text("\n\n".join(blocks))


def contra(work, which):
    texts = accounts()
    for f in range(FILES[which]):
        (work / f"contra_{which}_{f}.txt").write_text("\n\n".join(
            f"##### {s}\n--- A ---\n{texts[a]}\n\n--- B ---\n{texts[b]}"
            for s, (_, _, g, a, b) in sets(which).items() if g == f))


def shares(which):
    """{(type, boat): share of loose ends answered}"""
    if which == "first":
        return {v3.sets()[s][:2]: mean(x is not None for _, _, x in rows) for s, rows in v3.answered().items()}
    texts, ends, given, out = accounts(), loose_ends(), load("answers"), {}
    for s, (kind, boat, _, a, b) in sets("new").items():
        hits = []
        for side, asking, answering in (("a", a, b), ("b", b, a)):
            for n in range(1, len(ends[asking]) + 1):
                x = given[s + side][str(n)]
                hits.append(x.strip().lower().strip(".") != "none" and norm(x) in norm(texts[answering]))
        out[kind, boat] = mean(hits)
    return out


def found(which, reader, folder=DATA):
    """{pair id: (grade 2 contradictions, grade 1, agreements)}, exact quotes only."""
    texts, given, out = accounts(), load(f"contra_{which}{reader}", folder), {}
    for s, (_, _, _, a, b) in sets(which).items():
        def exact(rows):
            return [x for x in rows if norm(x["a"]) in norm(texts[a]) and norm(x["b"]) in norm(texts[b])]
        clash = exact(given[s]["contradictions"])
        out[s] = ([x for x in clash if x["grade"] == 2], [x for x in clash if x["grade"] == 1],
                  exact(given[s]["agreements"]))
    return out


def counts(which, part=0, readers=(1, 2), folder=DATA):
    runs = [found(which, r, folder) for r in readers]
    return {v[:2]: mean(len(r[s][part]) for r in runs) for s, v in sets(which).items()}


def measures(which):
    clear, loose_ones, same = (counts(which, part) for part in range(3))
    both = {k: clear[k] + loose_ones[k] for k in clear}
    return {"answered": shares(which), "contradictions": clear, "both grades": both,
            "clash share": {k: both[k] / (both[k] + same[k]) if both[k] + same[k] else 0.0 for k in both}}


def balanced(inside, boats):
    """Mean of the share of same-boat pairs kept and the share of other pairs rejected."""
    kept = mean(inside["same boat", b] for b in boats)
    return (kept + mean(not inside[k, b] for k in KINDS[1:] for b in boats)) / 2


def limits(values):
    edges = sorted(set(values))
    cuts = [-1.0] + [(x + y) / 2 for x, y in zip(edges, edges[1:])] + [edges[-1] + 1.0]
    return [(lo, hi) for lo, hi in product(cuts, cuts) if lo < hi]


def fit(tables, boats):
    """Best limits for one or two measures; of equals, the widest."""
    keys, best = [(k, b) for k in KINDS for b in boats], None
    for bands in product(*(limits([t[k] for k in keys]) for t in tables)):
        inside = {k: all(lo < t[k] < hi for t, (lo, hi) in zip(tables, bands)) for k in keys}
        rank = (round(balanced(inside, boats), 9), sum(hi - lo for lo, hi in bands))
        if best is None or rank > best[0]:
            best = (rank, bands)
    return best[1]


def spread(value, boats):
    rng = random.Random(1)
    draws = sorted(value(rng.choices(boats, k=len(boats))) for _ in range(5000))
    return {"value": round(value(boats), 3), "low": round(draws[125], 3), "high": round(draws[4874], 3)}


def higher(table, one, others, boats):
    return spread(lambda bs: v3.auc([table[k, b] for k in one for b in bs], [table[k, b] for k in others for b in bs]),
                  boats)


RULES = {"answered": ["answered"], "contradictions": ["contradictions"], "combined": ["answered", "contradictions"],
         "both grades": ["both grades"], "combined, both grades": ["answered", "both grades"],
         "clash share": ["clash share"]}


def freeze():
    """Choose every rule's limits on the first set and store them."""
    tables = measures("first")
    chosen = {name: dict(zip(names, fit([tables[m] for m in names], BOATS["first"]))) for name, names in RULES.items()}
    (DATA / "limits.json").write_text(json.dumps(chosen, indent=1))
    print(json.dumps(chosen))


def score(new_set=True):
    result, tables = {}, {}
    chosen = json.loads((DATA / "limits.json").read_text())
    for which in ("first", "new") if new_set else ("first",):
        table, boats = measures(which), BOATS[which]
        tables[which] = table
        agreements = counts(which, 2)
        kinds = KINDS + [EXTRA[which]]
        clash = table["both grades"]
        result[which] = {
            "means": {m: {k: round(mean(t[k, b] for b in boats), 3) for k in kinds if (k, boats[0]) in t}
                      for m, t in (table | {"agreements": agreements}).items()},
            "by_boat": {m: {k: [round(t[k, b], 2) for b in boats] for k in kinds if (k, boats[0]) in t}
                        for m, t in table.items()},
            "higher": {f"{m}: {label}": higher(table[m], one, other, boats)
                       for m in ("contradictions", "both grades", "clash share")
                       for label, one, other in (("different boats > same boat", ("different boats",), ("same boat",)),
                                                 ("separate > same boat", ("separate",), ("same boat",)),
                                                 ("same boat > copied", ("same boat",), COPIED))}}
    # The smaller model does not recognise the witnesses; it is scored with the same frozen limits.
    lo, hi = chosen["clash share"]["clash share"]
    for which in tables:
        kinds = KINDS + ([EXTRA[which]] if which == "new" else [])
        clear, minor, same = (counts(which, part, (1,), DATA / "haiku") for part in range(3))
        table = {"contradictions": clear, "both grades": {k: clear[k] + minor[k] for k in clear}, "agreements": same}
        table["clash share"] = {k: n / (n + same[k]) if n + same[k] else 0.0 for k, n in table["both grades"].items()}
        inside = {k: lo < v < hi for k, v in table["clash share"].items()}
        result[which]["haiku"] = {
            "means": {m: {k: round(mean(t[k, b] for b in BOATS[which]), 3) for k in kinds} for m, t in table.items()},
            "clash share": {"balanced_accuracy": spread(lambda bs: balanced(inside, bs), BOATS[which]),
                            "called_real": {k: f"{sum(inside[k, b] for b in BOATS[which])}/{len(BOATS[which])}"
                                            for k in kinds},
                            "empty pairs": sum(table["both grades"][k] + same[k] == 0 for k in inside)}}

    edits, texts = json.loads((DATA / "alterations.json").read_text()), accounts()
    caught = {1: 0, 2: 0}
    for s, (kind, boat, *_rest) in sets("first").items():
        if kind == "altered":
            words = norm(edits[f"A2_{boat}"]["b"])
            assert words in norm(texts[f"A2_{boat}"]), boat
            for r in caught:
                caught[r] += any(norm(x["b"]) in words or words in norm(x["b"])
                                 for part in found("first", r)[s][:2] for x in part)
    result["altered_found_of_12"] = caught

    result["rules"] = {}
    for name, names in RULES.items():
        entry = {"limits": {m: [round(x, 3) for x in chosen[name][m]] for m in names}}
        for which in tables:
            inside = {k: all(lo < tables[which][m][k] < hi for m, (lo, hi) in chosen[name].items())
                      for k in tables[which]["answered"]}
            entry[which] = {"balanced_accuracy": spread(lambda bs: balanced(inside, bs), BOATS[which]),
                            "called_real": {k: f"{sum(inside[k, b] for b in BOATS[which])}/{len(BOATS[which])}"
                                            for k in KINDS + [EXTRA[which]] if (k, BOATS[which][0]) in inside}}
        result["rules"][name] = entry
    (HERE / "results.json").write_text(json.dumps(result, indent=1))
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    stage, *rest = sys.argv[1:]
    if stage == "freeze":
        freeze()
    elif stage == "score":
        score("--first" not in rest)
    else:
        folder = Path(rest[0])
        folder.mkdir(parents=True, exist_ok=True)
        globals()[stage](folder, *rest[1:])
