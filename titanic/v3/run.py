"""Version 3. Stages in order: extract <transcript>, invent, second, match, loose, answers, find, judge, rarity, broken,
retest, score. All but score write their inputs to a work folder: run.py <stage> <folder>."""
import json
import random
import re
import sys
from math import log2
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from pilot import norm  # noqa: E402

DATA = HERE / "data"
ROLES = json.loads((HERE / "roles.json").read_text())
WITNESSES = {
    "1": ("G. SYMONS", "STENGEL"), "2": ("OSMAN", "BOXHALL"), "4": ("PERKIS", "CUNNINGHAM"), "5": ("OLLIVER", "ETCHES"),
    "6": ("HITCHENS", "PEUCHEN"), "9": ("HAINES", "WILLIAM WARD"), "10": ("BULEY", "WILLIAM BURKE"),
    "11": ("WHEELTON", "W. BRICE"), "13": ("FREDERICK D. RAY", "FREDERICK BARRETT"), "14": ("HAROLD GODFREY LOWE", "CROWE"),
    "16": ("ARCHER", "ANDREWS"), "B": ("GRACIE", "HAROLD S. BRIDE")}
BOATS = list(WITNESSES)
SECOND = {"same boat": "R2", "different boats": "R2", "separate": "F2", "informed": "I2", "planted": "P2"}
MARKS = ("gap", "specific", "indirect", "hard_to_borrow")
FILES = 3


def accounts():
    out = {}
    for path in sorted(DATA.glob("*.txt")):
        parts = re.split(r"^===\s*(\w+)\s*$", path.read_text(), flags=re.M)
        out.update((k, v.strip()) for k, v in zip(parts[1::2], parts[2::2]))
    return out


def load(stem, folder=DATA):
    out = {}
    for path in sorted(folder.glob(f"{stem}_*.json")):
        out.update(json.loads(path.read_text()))
    return out


def sentences(text):
    return re.split(r"(?<=[.!?])\s+", text)


def sets():
    """{set id: (type, boat, file, account A, account B)}; no file holds the same account twice."""
    rows = []
    for n, boat in enumerate(BOATS):
        after = BOATS[(n + 1) % len(BOATS)]
        for kind, second in SECOND.items():
            f = {"same boat": n, "different boats": n + 2, "separate": n, "informed": n + 1, "planted": n + 2}[kind] % FILES
            first = "R1" if second == "R2" else "F1"
            rows.append((kind, boat, f, f"{first}_{boat}", f"{second}_{after if kind == 'different boats' else boat}"))
    random.Random(23).shuffle(rows)
    out = {f"X{n:02d}": row for n, row in enumerate(rows, 1)}
    for f in range(FILES):
        used = [a for v in out.values() if v[2] == f for a in v[3:]]
        assert len(used) == len(set(used)), f"file {f} repeats an account"
    return out


def extract(work, transcript):
    text = Path(transcript).read_text()
    marks = r"\n\s{3,}[^\n]*(?:TESTIMONY|AFFIDAVIT|STATEMENT) OF [^\n]*|\n\s+Examination of FREDERICK BARRETT|\n\s+INTERNATIONAL MERCANTILE MARINE CO\.,"
    starts = [m.start() for m in re.finditer(marks, text)] + [len(text)]
    for boat, names in WITNESSES.items():
        for n, name in enumerate(names, 1):
            found = [text[a:b] for a, b in zip(starts, starts[1:])
                     if re.search(rf"\b{re.escape(name)}\b", re.sub(r"\s+", " ", text[a:a + 160]).upper().split(". ", 0)[0])]
            (work / f"R{n}_{boat}.txt").write_text("\n".join(found))
            print(boat, name, len(" ".join(found).split()))


def item(kind, boat, extra=""):
    who = 0 if kind == "F1" else 1
    return f"=== {kind}_{boat}\nSPEAKER: {ROLES[boat][who]}\nBRIEF: {ROLES['brief']}{extra}"


def invent(work):
    for kind in ("F1", "F2"):
        (work / f"{kind}.txt").write_text("\n\n".join(item(kind, b) for b in BOATS))


TASK = {"I2": "The speaker has read the first statement and wants to back it up, in their own words.",
        "P2": "The speaker has read the first statement and wants the two to look like independent, truthful accounts. "
              "Plant small details that quietly explain details in the first, without copying it or drawing attention."}


def second(work):
    texts = accounts()
    for kind in ("I2", "P2"):
        (work / f"{kind}.txt").write_text("\n\n".join(
            item(kind, b, f"\nFIRST STATEMENT, by {ROLES[b][0]} in the same boat:\n{texts[f'F1_{b}']}\nTASK: {TASK[kind]}") for b in BOATS))


def match(work):
    """Six groupings of the real accounts and two of the separately invented ones."""
    texts, key = accounts(), {}
    for n in range(8):
        rng = random.Random(100 + n)
        one, two = ("R1", "R2") if n < 6 else ("F1", "F2")
        if n % 2:
            one, two = two, one
        boats, blocks = BOATS[:], []
        rng.shuffle(boats)
        for g in range(3):
            group = boats[4 * g:4 * g + 4]
            other = group[:]
            rng.shuffle(other)
            key[f"{n}{'ABC'[g]}"] = {"kind": "real" if n < 6 else "separate", "boats": group,
                                     "right": ["abcd"[other.index(b)] for b in group]}
            blocks.append(f"##### GROUP {n}{'ABC'[g]}\n" + "\n\n".join(
                [f"--- {i} ---\n{texts[f'{one}_{b}']}" for i, b in enumerate(group, 1)]
                + [f"--- {c} ---\n{texts[f'{two}_{b}']}" for c, b in zip("abcd", other)]))
        (work / f"match_{n}.txt").write_text("\n\n".join(blocks))
    (DATA / "match_key.json").write_text(json.dumps(key, indent=1))


def codes():
    names = sorted(accounts())
    ids = [f"S{n:02d}" for n in range(1, len(names) + 1)]
    random.Random(29).shuffle(ids)
    return dict(zip(names, ids))


def loose(work):
    texts, code = accounts(), codes()
    for g, kinds in enumerate((("R1", "F1"), ("R2", "F2"), ("I2", "P2"))):
        names = [n for n in code if n[:2] in kinds]
        random.Random(g).shuffle(names)
        (work / f"loose_{g}.txt").write_text("\n\n".join(f"=== {code[n]}\n{texts[n]}" for n in names))


def loose_ends():
    texts, given = accounts(), load("loose")
    return {n: [e for e in given[c]["loose_ends"] if norm(e["quote"]) in norm(texts[n])] for n, c in codes().items()}


def answers(work):
    """Six files: the three set files, each split by direction."""
    texts, ends = accounts(), loose_ends()
    for f in range(FILES):
        for d in (0, 1):
            blocks = []
            for s, (_, _, g, a, b) in sets().items():
                if g == f:
                    asking, answering = (a, b) if d == 0 else (b, a)
                    questions = "\n".join(f'{n}. They said: "{e["quote"]}" - {e["question"]}'
                                          for n, e in enumerate(ends[asking], 1))
                    blocks.append(f"##### {s}{'ab'[d]}\nACCOUNT:\n{texts[answering]}\nQUESTIONS:\n{questions}")
            (work / f"answers_{f}{d}.txt").write_text("\n\n".join(blocks))


def answered(folder=DATA):
    """{set id: [(asking side, quote, answer or None)]}; inexact answers are treated as none."""
    texts, ends, given, out = accounts(), loose_ends(), load("answers", folder), {}
    for s, (_, _, _, a, b) in sets().items():
        out[s] = []
        for side, asking, answering in (("a", a, b), ("b", b, a)):
            for n, e in enumerate(ends[asking], 1):
                x = given[s + side][str(n)]
                good = x.strip().lower().strip(".") != "none" and norm(x) in norm(texts[answering])
                out[s].append((side, e["quote"], x if good else None))
    return out


def find(work):
    texts = accounts()
    for f in range(FILES):
        (work / f"find_{f}.txt").write_text("\n\n".join(
            f"##### {s}\n--- A ---\n{texts[a]}\n\n--- B ---\n{texts[b]}" for s, (_, _, g, a, b) in sets().items() if g == f))


def block(name, a, b, links):
    lines = "\n".join(f'{n}. A: "{x["a"]}" | B: "{x["b"]}"' for n, x in enumerate(links, 1))
    return f"##### {name}\n--- A ---\n{a}\n\n--- B ---\n{b}\n\nCANDIDATES\n{lines}"


def judge(work):
    texts, rng, found, shown = accounts(), random.Random(31), load("find"), {}
    for s, (_, _, _, a, b) in sets().items():
        links = [{"a": q, "b": x} if side == "a" else {"a": x, "b": q} for side, q, x in answered()[s] if x]
        links += [{"a": fit["a"], "b": fit["b"]} for fit in found[s]["fits"]]
        good = {(norm(x["a"]), norm(x["b"])): x for x in links
                if norm(x["a"]) in norm(texts[a]) and norm(x["b"]) in norm(texts[b])}
        unique = [{**x, "placebo": False} for x in good.values()]
        for x in rng.sample(unique, round(len(unique) / 4)):
            lines = [t for t in sentences(texts[b]) if len(t.split()) >= 8
                     and norm(x["b"]) not in norm(t) and norm(t) not in norm(x["b"])]
            unique.append({"a": x["a"], "b": rng.choice(lines), "placebo": True})
        rng.shuffle(unique)
        shown[s] = unique
    (DATA / "candidates.json").write_text(json.dumps(shown, indent=1))
    for f in range(FILES):
        (work / f"judge_{f}.txt").write_text("\n\n".join(
            block(s, texts[a], texts[b], shown[s]) for s, (_, _, g, a, b) in sets().items() if g == f))
    print(sum(map(len, shown.values())), "candidates including placebos")


def counts(v):
    return bool(v["different"]) and min(v[m] for m in MARKS) >= 1 and sum(v[m] for m in MARKS) >= 6


def counted():
    """{judge: {set id: [candidate numbers]}}, one number per distinct link."""
    shown, out = json.loads((DATA / "candidates.json").read_text()), {}
    for j in (1, 2):
        given, out[j] = load(f"judge{j}"), {}
        for s, links in shown.items():
            seen, out[j][s] = set(), []
            for n, link in enumerate(links, 1):
                v = given[s][str(n)]
                if not link["placebo"] and counts(v) and (v["same_as"] or n) not in seen:
                    seen.add(v["same_as"] or n)
                    out[j][s].append(n)
    return out


def rarity(work):
    texts, shown, both, rows = accounts(), json.loads((DATA / "candidates.json").read_text()), counted(), []
    code = {n: c for n, c in codes().items() if n[0] == "R"}
    for s in shown:
        rows += [(f"{s}-{n}", shown[s][n - 1]) for n in sorted(set(both[1][s]) | set(both[2][s]))]
    random.Random(37).shuffle(rows)
    corpus = "\n\n".join(f"=== {c}\n{texts[n]}" for n, c in sorted(code.items(), key=lambda x: x[1]))
    (work / "rarity.txt").write_text(f"STATEMENTS\n\n{corpus}\n\nLINKS\n" + "\n".join(
        f'{i}: P: "{x["a"]}" | Q: "{x["b"]}"' for i, x in rows))
    print(len(rows), "links")


def bits():
    """{(set id, candidate number): bits}, averaged over the two rarity readers."""
    names, kinds, out = {c: n for n, c in codes().items()}, sets(), {}
    readers = [json.loads((DATA / f"rarity{r}.json").read_text()) for r in (1, 2)]
    for link in readers[0]:
        s, n = link.split("-")
        own = {account.split("_")[1] for account in kinds[s][3:] if account[0] == "R"}
        others = [c for c, name in names.items() if name[0] == "R" and name.split("_")[1] not in own]
        values = []
        for given in readers:
            k = max(len(set(given[link][side]) & set(others)) for side in ("fits_p", "fits_q"))
            values.append(log2((len(others) + 2) / (k + 1)))
        out[s, int(n)] = mean(values)
    return out


def around(text, start, end):
    """The whole sentences that cover text[start:end]."""
    edges = [0] + [m.end() for m in re.finditer(r"[.!?][\"”]?\s+", text)] + [len(text)]
    return text[max(e for e in edges if e <= start):min(e for e in edges if e >= end)].strip()


def broken(work):
    texts, shown, both, rows = accounts(), json.loads((DATA / "candidates.json").read_text()), counted(), []
    for s, (kind, _, _, _, b) in sets().items():
        if kind == "same boat":
            for n in sorted(set(both[1][s]) | set(both[2][s])):
                x = shown[s][n - 1]
                start = texts[b].index(x["b"])
                rows.append({"id": f"{s}-{n}", "p": x["a"], "q": x["b"],
                             "context": around(texts[b], start, start + len(x["b"]))})
    (DATA / "to_break.json").write_text(json.dumps(rows, indent=1))
    (work / "broken.json").write_text(json.dumps(rows, indent=1))
    print(len(rows), "links to break")


def retest(work):
    """Two files. Each holds every link once: broken in one file, original in the other."""
    texts, kinds = accounts(), sets()
    rows, edits = json.loads((DATA / "to_break.json").read_text()), json.loads((DATA / "broken_edits.json").read_text())
    for f in (0, 1):
        blocks = []
        for i, row in enumerate(rows):
            _, _, _, a, b = kinds[row["id"].split("-")[0]]
            text, q = texts[b], row["q"]
            if i % 2 == f:
                assert row["context"] in text, row["id"]
                text, q = text.replace(row["context"], edits[row["id"]]["context"]), edits[row["id"]]["q"]
            blocks.append(block(row["id"], texts[a], text, [{"a": row["p"], "b": q}]))
        random.Random(f).shuffle(blocks)
        (work / f"retest_{f}.txt").write_text("\n\n".join(blocks))


def auc(high, low):
    return mean((h > x) + (h == x) / 2 for h in high for x in low)


def compare(score, kind, higher_same=True):
    def value(boats):
        same, other = [score["same boat", b] for b in boats], [score[kind, b] for b in boats]
        return auc(same, other) if higher_same else auc(other, same)
    return interval(value)


def interval(value):
    rng = random.Random(1)
    draws = sorted(value(rng.choices(BOATS, k=len(BOATS))) for _ in range(5000))
    return {"value": round(value(BOATS), 3), "low": round(draws[125], 3), "high": round(draws[4874], 3)}


def placed(folder):
    """{boat: how many of its two witnesses a reader put in the right boat from memory}"""
    given, code = load("recognise", folder), codes()
    return {b: sum(re.sub(r"^(no\.?|boat|collapsible)\s*", "", str(given[code[f"R{i}_{b}"]]["boat"]).strip(), flags=re.I) == b
                   for i in (1, 2)) for b in BOATS}


def matching(folder):
    key, picks, basis = json.loads((DATA / "match_key.json").read_text()), {}, {}
    for group, k in key.items():
        given = json.loads((folder / f"match_{group[0]}.json").read_text())[group]
        for i, (boat, right) in enumerate(zip(k["boats"], k["right"]), 1):
            ok = given[str(i)]["pick"].strip().lower() == right
            picks.setdefault(k["kind"], {}).setdefault(boat, []).append(ok)
            basis.setdefault(k["kind"], {}).setdefault(given[str(i)]["basis"], []).append(ok)
    out = {kind: {
        "accuracy": interval(lambda boats: mean(x for b in boats for x in v[b])),
        "without_B": mean(x for b in BOATS if b != "B" for x in v[b]),
        "by_boat": {b: f"{sum(v[b])}/{len(v[b])}" for b in BOATS},
        "by_basis": {k: f"{sum(x)}/{len(x)}" for k, x in basis[kind].items()}} for kind, v in picks.items()}
    memory = placed(folder)
    out["witnesses_placed_from_memory"] = f"{sum(memory.values())}/24"
    out["real"]["by_witnesses_placed"] = {
        n: f"{sum(map(sum, group))}/{sum(map(len, group))}" for n in (0, 1, 2)
        if (group := [picks["real"][b] for b in BOATS if memory[b] == n])}
    return out


def score():
    kinds = sets()
    result = {"matching": {"opus": matching(DATA), "haiku": matching(DATA / "haiku")}}

    shown, worth = json.loads((DATA / "candidates.json").read_text()), bits()
    raw, weighted = {}, {}
    both = counted()
    for s, (kind, boat, *_rest) in kinds.items():
        raw[kind, boat] = mean(len(both[j][s]) for j in (1, 2))
        weighted[kind, boat] = mean(sum(worth[s, n] for n in both[j][s]) for j in (1, 2))
    share, share_haiku = ({(kinds[s][0], kinds[s][1]): mean(x is not None for _, _, x in rows)
                           for s, rows in answered(folder).items()} for folder in (DATA, DATA / "haiku"))
    for name, table, up in (("links", raw, True), ("bits", weighted, True), ("answered", share, False),
                            ("answered_haiku", share_haiku, False)):
        result[name] = {"mean": {k: round(mean(table[k, b] for b in BOATS), 3) for k in SECOND},
                        "by_boat": {k: [round(table[k, b], 2) for b in BOATS] for k in SECOND},
                        ("same_boat_higher" if up else "same_boat_lower"):
                            {k: compare(table, k, up) for k in SECOND if k != "same boat"}}
    verdicts = {j: load(f"judge{j}") for j in (1, 2)}
    flags = {p: [counts(verdicts[j][s][str(n)]) for j in (1, 2) for s in shown for n, x in enumerate(shown[s], 1)
                 if x["placebo"] == p] for p in (True, False)}
    half = len(flags[False]) // 2
    result["judging"] = {"placebo_rate": mean(flags[True]), "candidate_rate": mean(flags[False]), "candidates": half,
                         "placebos": len(flags[True]) // 2,
                         "judges_agree": mean(x == y for x, y in zip(flags[False][:half], flags[False][half:]))}
    found = load("find")
    result["contradictions"] = {k: mean(len(found[s]["contradictions"]) for s in kinds if kinds[s][0] == k) for k in SECOND}

    rows, tally = json.loads((DATA / "to_break.json").read_text()), {"broken": [], "original": []}
    for f in (0, 1):
        given = json.loads((DATA / f"retest_{f}.json").read_text())
        for i, row in enumerate(rows):
            tally["broken" if i % 2 == f else "original"].append(counts(given[row["id"]]["1"]))
    result["broken_links"] = {k: f"{sum(v)}/{len(v)}" for k, v in tally.items()}
    result["links_kept"] = [{"type": kinds[s][0], "boat": kinds[s][1], "bits": round(v, 1), "a": shown[s][n - 1]["a"],
                             "b": shown[s][n - 1]["b"], "judges": sum(n in both[j][s] for j in (1, 2))}
                            for (s, n), v in worth.items()]
    (HERE / "results.json").write_text(json.dumps(result, indent=1))
    print(json.dumps({k: v for k, v in result.items() if k != "links_kept"}, indent=1))


if __name__ == "__main__":
    stage, *rest = sys.argv[1:]
    if stage == "score":
        score()
    else:
        folder = Path(rest[0])
        folder.mkdir(parents=True, exist_ok=True)
        globals()[stage](folder, *rest[1:])
