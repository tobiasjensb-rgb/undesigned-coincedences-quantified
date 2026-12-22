"""Builds the inputs for each blind stage and gathers the outputs. See README.md for the order of the stages."""
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data"
EVENTS = json.loads((ROOT / "events.json").read_text())
IDS = list(EVENTS)
HALVES = [IDS[:8], IDS[8:]]
TYPES = {"shared": ("S1", "S2"), "separate": ("F1", "F2"), "informed": ("F1", "I2"), "planted": ("F1", "P2")}
PAIRS_PER_READER = 8
ITEMS_PER_JUDGE = 90


def normalise(text):
    return " ".join(re.sub(r"[^\w]+", " ", text.lower()).split())


def sections(path):
    """Split a '=== id' file into {id: text}."""
    parts = re.split(r"^===\s*(\w+)\s*$", path.read_text(), flags=re.M)
    return {k: v.strip() for k, v in zip(parts[1::2], parts[2::2])}


def gather(stem):
    found = {}
    for path in sorted(DATA.glob(f"{stem}_*.txt")):
        found.update(sections(path))
    missing = set(IDS) - set(found)
    if missing:
        raise SystemExit(f"{stem}: missing {sorted(missing)}")
    return found


def worlds():
    out = {}
    for event, text in gather("world").items():
        match = re.match(r"W1:(.*?)\nW2:(.*?)\nBRIEF:(.*?)\nLOG:(.*)", text, flags=re.S)
        if not match:
            raise SystemExit(f"{event}: world is not in the expected layout")
        out[event] = dict(zip(("W1", "W2", "brief", "log"), (g.strip() for g in match.groups())))
    return out


def write_job(work, name, rows):
    work.mkdir(parents=True, exist_ok=True)
    (work / f"{name}.txt").write_text("\n\n".join(f"=== {k}\n{v}" for k, v in rows) + "\n")


def view_jobs(work):
    world = worlds()
    for half, ids in enumerate(HALVES):
        for n in (1, 2):
            write_job(work, f"view{n}_{half}",
                      [(e, f"WITNESS: {world[e][f'W{n}']}\nLOG:\n{world[e]['log']}") for e in ids])


def account_jobs(work):
    world = worlds()
    views = {n: gather(f"view{n}") for n in (1, 2)}
    for half, ids in enumerate(HALVES):
        for n in (1, 2):
            write_job(work, f"S{n}_{half}", [
                (e, f"SPEAKER: {world[e][f'W{n}']}\nPUBLIC BRIEF: {world[e]['brief']}\nYOUR MEMORY:\n{views[n][e]}")
                for e in ids])
            write_job(work, f"F{n}_{half}", [
                (e, f"SPEAKER: {world[e][f'W{n}']}\nPUBLIC BRIEF: {world[e]['brief']}") for e in ids])


def second_author_jobs(work):
    world = worlds()
    first = gather("F1")
    for half, ids in enumerate(HALVES):
        write_job(work, f"second_{half}", [
            (e, f"SPEAKER: {world[e]['W2']}\nPUBLIC BRIEF: {world[e]['brief']}\n"
                f"FIRST STATEMENT, by {world[e]['W1']}:\n{first[e]}") for e in ids])


def reader_jobs(work):
    rng = random.Random(20261222)
    accounts = {name: gather(name) for pair in TYPES.values() for name in pair}
    labels = [f"P{n:02d}" for n in range(1, len(IDS) * len(TYPES) + 1)]
    rng.shuffle(labels)
    key, texts = {}, {}
    # Two groups of 8 events; within a group each reader gets each event once and each type twice.
    order = IDS[:]
    rng.shuffle(order)
    batches = []
    kinds = list(TYPES)
    for start in range(0, len(order), PAIRS_PER_READER):
        group = order[start:start + PAIRS_PER_READER]
        for shift in range(len(kinds)):
            batches.append([(e, kinds[(i + shift) % len(kinds)]) for i, e in enumerate(group)])
    for batch in batches:
        for event, kind in batch:
            label = labels.pop()
            names = list(TYPES[kind])
            rng.shuffle(names)
            key[label] = {"event": event, "type": kind, "A": names[0], "B": names[1]}
            texts[event, kind] = (label, accounts[names[0]][event], accounts[names[1]][event])
    work.mkdir(parents=True, exist_ok=True)
    for reader in (1, 2):
        for n, batch in enumerate(batches):
            rows = [texts[item] for item in batch]
            rng.shuffle(rows)
            body = "\n\n".join(f"##### PAIR {p}\n--- A ---\n{a}\n\n--- B ---\n{b}" for p, a, b in rows)
            (work / f"read{reader}_{n}.txt").write_text(body + "\n")
    (DATA / "key.json").write_text(json.dumps(key, indent=1, sort_keys=True))


def load_pairs():
    key = json.loads((DATA / "key.json").read_text())
    accounts = {name: gather(name) for pair in TYPES.values() for name in pair}
    return key, {p: {side: accounts[k[side]][k["event"]] for side in "AB"} for p, k in key.items()}


def judge_jobs(work):
    rng = random.Random(7)
    key, texts = load_pairs()
    items, dropped, contradictions = [], 0, {}
    for path in sorted(DATA.glob("read[12]_*.json")):
        reader = int(path.stem[4])
        for pair, found in json.loads(path.read_text()).items():
            contradictions.setdefault(pair, {})[reader] = found["contradictions"]
            for c in found["coincidences"]:
                q_side = c["q_account"].strip()[-1].upper()
                x_side = "B" if q_side == "A" else "A"
                if (normalise(c["q_quote"]) not in normalise(texts[pair][q_side])
                        or normalise(c["x_quote"]) not in normalise(texts[pair][x_side])):
                    dropped += 1
                    continue
                items.append({"pair": pair, "reader": reader, "placebo": False, "x_side": x_side,
                              "q": c["q_quote"], "question": c["question"], "x": c["x_quote"]})
    if set(contradictions) != set(key) or any(len(r) != 2 for r in contradictions.values()):
        raise SystemExit("some pairs lack two readers")
    placebos = []
    for item in rng.sample(items, len(items) // 4):
        sentences = [s for s in re.split(r"(?<=[.!?])\s+", texts[item["pair"]][item["x_side"]])
                     if len(s.split()) >= 8
                     and normalise(item["x"]) not in normalise(s) and normalise(s) not in normalise(item["x"])]
        placebos.append({**item, "placebo": True, "x": rng.choice(sentences)})
    everything = items + placebos
    rng.shuffle(everything)
    for n, item in enumerate(everything):
        item["id"] = f"i{n:03d}"
    (DATA / "items.json").write_text(json.dumps(
        {"dropped": dropped, "contradictions": contradictions, "items": everything}, indent=1))
    work.mkdir(parents=True, exist_ok=True)
    shown = [{k: i[k] for k in ("id", "q", "question", "x")} for i in everything]
    batches = [shown[i:i + ITEMS_PER_JUDGE] for i in range(0, len(shown), ITEMS_PER_JUDGE)]
    # A second opinion on about a fifth of the items, to measure how far judges agree.
    batches.append(rng.sample(shown, min(ITEMS_PER_JUDGE, len(shown) // 5)))
    for n, batch in enumerate(batches):
        name = f"judge_{n}" if n < len(batches) - 1 else "recheck_0"
        (work / f"{name}.json").write_text(json.dumps(batch, indent=1))
    print(f"{len(items)} coincidences, {len(placebos)} placebos, {dropped} dropped, {len(batches)} judge files")


STAGES = {"views": view_jobs, "accounts": account_jobs, "seconds": second_author_jobs,
          "readers": reader_jobs, "judges": judge_jobs}

if __name__ == "__main__":
    STAGES[sys.argv[1]](Path(sys.argv[2]))
