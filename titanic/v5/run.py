"""Version 5. Stages: titanic, extract <transcript>, invent, second, loose, answers, contra, recognise write inputs to a
work folder (run.py <stage> <folder>); limits freezes the Titanic limits; score [--first] writes results.json.
Pair types keep the names of version 4 in the code: "same boat" is "same place" here, "different boats" "different place"."""
import importlib.util
import json
import random
import re
import sys
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent
DATA = HERE / "data"
spec = importlib.util.spec_from_file_location("v4run", HERE.parent / "v4" / "run.py")
v4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v4)
norm, KINDS = v4.norm, v4.KINDS

ROLES = json.loads((HERE / "roles.json").read_text())
BRIEF = ROLES.pop("brief")
PLACES = list(ROLES)
FILES = 4
SECOND = {"same boat": "R2", "different boats": "R2", "separate": "G2", "informed": "J2", "planted": "Q2", "careful": "K2"}
LABEL = {"same boat": "same place", "different boats": "different place"}
# First and last question put to each witness, in the numbering of the transcript.
QUESTIONS = {"Turner": (54, 214), "Quinn": (374, 391), "Morton": (411, 551), "Johnson": (552, 647), "Little": (648, 735),
             "Cockburn": (736, 804), "Leith": (805, 894), "ARJones": (895, 1050), "LeighRoyd": (1052, 1100),
             "Clark": (1101, 1155), "Tootal": (1156, 1182), "Freeman": (1183, 1242), "JFVJones": (1303, 1370),
             "Bestwick": (1371, 1443), "Robertson": (1489, 1628), "ONeil": (1675, 1712), "Baker": (1790, 1835),
             "Jenkins": (1836, 1874), "Cairns": (1875, 1911), "Wild": (1912, 1932), "Lasseter": (1933, 1965),
             "Timmis": (1966, 1975), "Thomas": (1976, 2017), "Marichal": (2018, 2154)}


def accounts():
    return v4.parse(DATA.glob("*.txt"))


def write(path, blocks):
    path.write_text("\n\n".join(blocks))


def titanic(work):
    for which in ("first", "new"):
        v4.contra(work, which)


def extract(work, transcript):
    text, at, last = Path(transcript).read_text(), {}, 0
    for m in re.finditer(r"^\s{0,4}(\d{1,4})\. ", text, re.M):
        if last < int(m.group(1)) <= last + 12:
            last = int(m.group(1))
            at[last] = m.start()
    for name, (first, final) in QUESTIONS.items():
        part = text[at[min(n for n in at if n >= first)]:at.get(min((n for n in at if n > final), default=0), len(text))]
        part = re.split(r"\(The Witness withdrew|DAY \d IN CAMERA", part, flags=re.I)[0]
        (work / f"{name}.txt").write_text(part)
        print(name, len(part.split()))
    write(work / "who.txt", [f"{side}_{p}: file {ROLES[p][who][0]}.txt, asked about what happened {ROLES[p]['place']}"
                             for side, who in (("R1", "a"), ("R2", "b")) for p in PLACES])


def item(kind, place, extra=""):
    role = ROLES[place]
    speaker = role["a" if kind == "G1" else "b"][1]
    return f"=== {kind}_{place}\nSPEAKER: {speaker}\nWHERE: {role['place']}\nBRIEF: {BRIEF}{extra}"


def invent(work):
    for kind in ("G1", "G2"):
        write(work / f"{kind}.txt", [item(kind, p) for p in PLACES])


def second(work):
    texts = accounts()
    for kind, task in (("J2", v4.v3.TASK["I2"]), ("Q2", v4.v3.TASK["P2"]), ("K2", v4.CAREFUL)):
        write(work / f"{kind}.txt", [item(
            kind, p, f"\nFIRST STATEMENT, by {ROLES[p]['a'][1]} at the same part of the ship:\n{texts[f'G1_{p}']}\n"
                     f"TASK: {task}") for p in PLACES])


def sets():
    """{pair id: (type, place, file, account A, account B)}; no file holds the same account twice."""
    rows, load, used = [], [0] * FILES, [set() for _ in range(FILES)]
    for kind, b in SECOND.items():
        per = [0] * FILES
        for p in PLACES:
            pair = (f"{'R1' if b == 'R2' else 'G1'}_{p}", f"{b}_{ROLES[p]['other'] if kind == 'different boats' else p}")
            f = min((f for f in range(FILES) if not used[f] & set(pair)), key=lambda f: (per[f], load[f]))
            per[f], load[f] = per[f] + 1, load[f] + 1
            used[f] |= set(pair)
            rows.append((kind, p, f, *pair))
    random.Random(51).shuffle(rows)
    return {f"E{n:02d}": row for n, row in enumerate(rows, 1)}


def codes():
    names = [f"{k}_{p}" for k in ("R1", "R2", "G1", "G2", "J2", "Q2", "K2") for p in PLACES]
    ids = [f"U{n:02d}" for n in range(1, len(names) + 1)]
    random.Random(53).shuffle(ids)
    return dict(zip(names, ids))


def loose(work):
    texts, code = accounts(), codes()
    for g, kinds in enumerate((("R1", "G1"), ("R2", "G2"), ("J2", "Q2", "K2"))):
        names = [n for n in code if n[:2] in kinds]
        random.Random(g).shuffle(names)
        write(work / f"loose_{g}.txt", [f"=== {code[n]}\n{texts[n]}" for n in names])


def recognise(work):
    texts, code = accounts(), codes()
    names = sorted((n for n in code if n[:2] in ("R1", "R2", "G1", "G2")), key=code.get)
    write(work / "recognise.txt", [f"=== {code[n]}\n{texts[n]}" for n in names])


def loose_ends():
    texts, given = accounts(), v4.load("loose", DATA)
    return {n: [e for e in given[c]["loose_ends"] if norm(e["quote"]) in norm(texts[n])] for n, c in codes().items()}


def answers(work):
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
            write(work / f"answers_{f}{d}.txt", blocks)


def contra(work):
    texts = accounts()
    for f in range(FILES):
        write(work / f"contra_{f}.txt", [f"##### {s}\n--- A ---\n{texts[a]}\n\n--- B ---\n{texts[b]}"
                                         for s, (_, _, g, a, b) in sets().items() if g == f])


def answered():
    """{(type, place): share of each other's loose ends answered}"""
    texts, ends, given, out = accounts(), loose_ends(), v4.load("answers", DATA), {}
    for s, (kind, place, _, a, b) in sets().items():
        out[kind, place] = mean(
            given[s + side][str(n)].strip().lower().strip(".") != "none"
            and norm(given[s + side][str(n)]) in norm(texts[answering])
            for side, asking, answering in (("a", a, b), ("b", b, a)) for n in range(1, len(ends[asking]) + 1))
    return out


def clash(contradictions, agreements):
    total = contradictions + agreements
    return contradictions / total if total else 0.0


def lusitania(folder):
    """Counts per pair and the clash share, exact quotes only."""
    texts, given = accounts(), v4.load("contra", folder)
    out = {m: {} for m in ("clear contradictions", "small contradictions", "agreements", "clash share")}
    for s, (kind, place, _, a, b) in sets().items():
        good = {part: [x for x in given[s][part] if norm(x["a"]) in norm(texts[a]) and norm(x["b"]) in norm(texts[b])]
                for part in ("contradictions", "agreements")}
        clear = sum(x["grade"] == 2 for x in good["contradictions"])
        row = (clear, len(good["contradictions"]) - clear, len(good["agreements"]),
               clash(len(good["contradictions"]), len(good["agreements"])))
        for m, x in zip(out, row):
            out[m][kind, place] = x
    return out


def titanic_clash(which, folder, readers=(1,)):
    clear, small, same = (v4.counts(which, part, readers, folder) for part in range(3))
    return {k: clash(clear[k] + small[k], same[k]) for k in clear}


def both_sets():
    return {(k, f"{which} {b}"): x for which in ("first", "new")
            for (k, b), x in titanic_clash(which, DATA / "titanic").items()}


def limits():
    first, whole = titanic_clash("first", DATA / "titanic"), both_sets()
    boats = sorted({b for _, b in whole})
    out = {"first set": v4.fit([first], v4.BOATS["first"])[0], "both sets": v4.fit([whole], boats)[0]}
    (DATA / "limits.json").write_text(json.dumps(out))
    print(out)


def verdict(table, band, units, extra=()):
    lo, hi = band
    inside = {k: lo < x < hi for k, x in table.items()}
    return {"limits": [round(lo, 3), round(hi, 3)],
            "balanced_accuracy": v4.spread(lambda us: v4.balanced(inside, us), units),
            "called_real": {LABEL.get(k, k): f"{sum(inside[k, u] for u in units)}/{len(units)}" for k in KINDS + list(extra)}}


def order(table, units):
    pairs = {"real > copied": (("same boat",), v4.COPIED), "unconnected > real": (v4.UNCONNECTED, ("same boat",)),
             "different place > real": (("different boats",), ("same boat",)),
             "separate > real": (("separate",), ("same boat",))}
    return {name: v4.higher(table, one, other, units) for name, (one, other) in pairs.items()}


def means(table, units, kinds):
    return {LABEL.get(k, k): round(mean(table[k, u] for u in units), 3) for k in kinds}


def score(new_event=True):
    bands, result = json.loads((DATA / "limits.json").read_text()), {"titanic": {}}
    for which in ("first", "new"):
        boats = v4.BOATS[which]
        blind, told = titanic_clash(which, DATA / "titanic"), titanic_clash(which, v4.DATA, (1, 2))
        result["titanic"][which] = {
            "clash share, blind": means(blind, boats, KINDS), "clash share, version 4": means(told, boats, KINDS),
            "counts, blind": {name: means(v4.counts(which, part, (1,), DATA / "titanic"), boats, KINDS)
                              for part, name in enumerate(("clear", "small", "agreements"))},
            "limits from first set": verdict(blind, bands["first set"], boats), "order": order(blind, boats)}
    if new_event:
        kinds = list(SECOND)
        result["lusitania"] = {}
        for reader, folder in (("opus", DATA), ("haiku", DATA / "haiku")):
            tables = lusitania(folder)
            result["lusitania"][reader] = {"means": {m: means(t, PLACES, kinds) for m, t in tables.items()},
                                           "limits from the Titanic": verdict(tables["clash share"], bands["both sets"],
                                                                              PLACES, ("careful",)),
                                           "order": order(tables["clash share"], PLACES)}
        share = answered()
        result["lusitania"]["loose ends answered"] = {
            "means": means(share, PLACES, kinds),
            "order": {"copied > real": v4.higher(share, v4.COPIED, ("same boat",), PLACES),
                      "real > unconnected": v4.higher(share, ("same boat",), v4.UNCONNECTED, PLACES)}}
    (HERE / "results.json").write_text(json.dumps(result, indent=1))
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    stage, *rest = sys.argv[1:]
    if stage in ("limits", "score"):
        limits() if stage == "limits" else score("--first" not in rest)
    else:
        folder = Path(rest[0])
        folder.mkdir(parents=True, exist_ok=True)
        globals()[stage](folder, *rest[1:])
