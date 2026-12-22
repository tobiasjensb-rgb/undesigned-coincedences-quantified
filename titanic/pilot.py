"""Prepares each stage of the pilot and scores it. Stages, in order:
extract <transcript.txt>, invent, second, loose, answers, judge, score. All but score write inputs to the work folder.
"""
import json
import random
import re
import sys
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent
DATA = HERE / "data"
BOATS = ["b8", "bD", "b7", "bC"]
WITNESSES = {"b8": ("THOMAS JONES", "J. STUART WHITE"), "bD": ("HARDY", "ARTHUR JOHN BRIGHT"),
             "b7": ("HOGG", "HELEN W. BISHOP"), "bC": ("ROWE", "BRUCE ISMAY")}
SECOND = {"same boat": "R2", "different boats": "R2", "separate": "F2", "informed": "I2", "planted": "P2"}
RUNS = (1, 2)


def norm(text):
    return " ".join(re.sub(r"[^\w]+", " ", text.lower()).split())


def accounts():
    out = {}
    for path in sorted(DATA.glob("*.txt")):
        parts = re.split(r"^===\s*(\w+)\s*$", path.read_text(), flags=re.M)
        out.update((k, v.strip()) for k, v in zip(parts[1::2], parts[2::2]))
    return out


def pairs():
    """{(type, boat): (first account id, second account id)}"""
    out = {}
    for kind, second in SECOND.items():
        for n, boat in enumerate(BOATS):
            other = BOATS[(n + 1) % len(BOATS)] if kind == "different boats" else boat
            out[kind, boat] = ("R1" if second == "R2" else "F1") + f"_{boat}", f"{second}_{other}"
    return out


def extract(work, transcript):
    text = Path(transcript).read_text()
    starts = [m.start() for m in re.finditer(r"\n\s{12,}[^\n]*(?:TESTIMONY|AFFIDAVIT|STATEMENT) OF [^\n]*", text)]
    for boat, names in WITNESSES.items():
        for n, name in enumerate(names, 1):
            parts = [text[a:b] for a, b in zip(starts, starts[1:] + [len(text)])
                     if re.search(rf"\b{re.escape(name)}\b", text[a:a + 160].upper())]
            (work / f"R{n}_{boat}.txt").write_text("\n".join(parts))


def invent(work):
    briefs = json.loads((HERE / "briefs.json").read_text())
    for n in (1, 2):
        (work / f"F{n}.txt").write_text("\n\n".join(
            f"=== F{n}_{b}\nSPEAKER: {briefs[b][f'w{n}']}\nBRIEF: {briefs['common']} {briefs[b]['boat']}" for b in BOATS))


def second(work):
    briefs, texts = json.loads((HERE / "briefs.json").read_text()), accounts()
    for kind in ("I2", "P2"):
        (work / f"{kind}.txt").write_text("\n\n".join(
            f"=== {kind}_{b}\nSPEAKER: {briefs[b]['w2']}\nBRIEF: {briefs['common']} {briefs[b]['boat']}\n"
            f"FIRST STATEMENT, by {briefs[b]['w1']}:\n{texts[f'F1_{b}']}" for b in BOATS))


def loose(work):
    """Three groups, so that no reader sees both halves of any pair."""
    texts = accounts()
    codes = [f"S{n:02d}" for n in range(1, len(texts) + 1)]
    random.Random(3).shuffle(codes)
    key = dict(zip(sorted(texts), codes))
    (DATA / "codes.json").write_text(json.dumps(key, indent=1))
    for g, prefixes in enumerate((("R1", "F1"), ("R2", "F2"), ("I2", "P2"))):
        for run in RUNS:
            names = [n for n in key if n[:2] in prefixes]
            random.Random(run).shuffle(names)
            (work / f"loose{run}_{g}.txt").write_text("\n\n".join(f"=== {key[n]}\n{texts[n]}" for n in names))


def loose_ends(run):
    out = {}
    for path in DATA.glob(f"loose{run}_*.json"):
        out.update(json.loads(path.read_text()))
    texts, key = accounts(), json.loads((DATA / "codes.json").read_text())
    return {name: [e for e in out[code]["loose_ends"] if norm(e["quote"]) in norm(texts[name])]
            for name, code in key.items()}


def jobs():
    """{job id: (type, boat, asking account, answering account, direction)}, in a fixed shuffled order."""
    rows = [(k, b, *(two if d == 0 else two[::-1]), d) for (k, b), two in pairs().items() for d in (0, 1)]
    random.Random(5).shuffle(rows)
    return {f"J{n:02d}": row for n, row in enumerate(rows, 1)}


def answers(work):
    texts = accounts()
    for run in RUNS:
        ends = loose_ends(run)
        for d in (0, 1):
            blocks = []
            for job, (_, _, asking, answering, direction) in jobs().items():
                if direction == d:
                    questions = "\n".join(f'{n}. They said: "{e["quote"]}" - {e["question"]}'
                                          for n, e in enumerate(ends[asking], 1))
                    blocks.append(f"##### {job}\nACCOUNT:\n{texts[answering]}\nQUESTIONS:\n{questions}")
            (work / f"answers{run}_{d}.txt").write_text("\n\n".join(blocks))


def judge(work):
    texts, rng, items, inexact, asked = accounts(), random.Random(7), [], 0, 0
    for run in RUNS:
        ends = loose_ends(run)
        given = {}
        for path in DATA.glob(f"answers{run}_*.json"):
            given.update(json.loads(path.read_text()))
        for job, (kind, boat, asking, answering, _) in jobs().items():
            for n, end in enumerate(ends[asking], 1):
                asked += 1
                x = given[job][str(n)]
                if x.strip().lower().strip(".") == "none":
                    continue
                if norm(x) not in norm(texts[answering]):
                    inexact += 1
                    continue
                items.append({"run": run, "type": kind, "boat": boat, "answering": answering, "placebo": False,
                              "q": end["quote"], "question": end["question"], "x": x})
    fakes = []
    for item in rng.sample(items, round(len(items) / 4)):
        choices = [s for s in re.split(r"(?<=[.!?])\s+", texts[item["answering"]]) if len(s.split()) >= 8
                   and norm(s) not in norm(item["x"]) and norm(item["x"]) not in norm(s)]
        fakes.append({**item, "placebo": True, "x": rng.choice(choices)})
    items += fakes
    rng.shuffle(items)
    for n, item in enumerate(items):
        item["id"] = f"i{n:03d}"
    (DATA / "items.json").write_text(json.dumps({"asked": asked, "inexact": inexact, "items": items}, indent=1))
    shown = [{k: i[k] for k in ("id", "q", "question", "x")} for i in items]
    size = -(-len(shown) // 3)
    for n in range(3):
        (work / f"judge_{n}.json").write_text(json.dumps(shown[n * size:(n + 1) * size], indent=1))
    print(f"{asked} questions, {len(items) - len(fakes)} answers, {len(fakes)} placebos, {inexact} inexact")


def score():
    stored = json.loads((DATA / "items.json").read_text())
    verdict = {}
    for path in DATA.glob("judge_*.json"):
        verdict.update(json.loads(path.read_text()))

    def strong(item):
        reject, fit, casual = verdict[item["id"]]
        return not reject and fit >= 4 and casual >= 3

    real = [i for i in stored["items"] if not i["placebo"]]
    fake = [i for i in stored["items"] if i["placebo"]]
    count = {(k, b, r): sum(strong(i) for i in real if (i["type"], i["boat"], i["run"]) == (k, b, r))
             for k, b in pairs() for r in RUNS}
    close = sum(abs(count[k, b, 1] - count[k, b, 2]) <= 2 for k, b in pairs())
    texts = accounts()
    seen = {}
    for path in DATA.glob("loose*.json"):
        for code, found in json.loads(path.read_text()).items():
            seen.setdefault(code, []).append(found["recognised"])
    result = {
        "scores": {k: {b: [count[k, b, r] for r in RUNS] for b in BOATS} for k in SECOND},
        "mean": {k: mean(count[k, b, r] for b in BOATS for r in RUNS) for k in SECOND},
        "strong_rate_answers": mean(map(strong, real)), "strong_rate_placebos": mean(map(strong, fake)),
        "answers": len(real), "placebos": len(fake), "questions": stored["asked"], "inexact": stored["inexact"],
        "pairs_within_2": close,
        "words": {k: len(v.split()) for k, v in texts.items()},
        "recognised": {name: seen[code] for name, code in json.loads((DATA / "codes.json").read_text()).items()},
        "strong_items": [{k: i[k] for k in ("type", "boat", "run", "q", "question", "x")} for i in real if strong(i)],
    }
    result["passes"] = {
        "real_words": all(n >= 200 for k, n in result["words"].items() if k[0] == "R"),
        "placebo": result["strong_rate_placebos"] < result["strong_rate_answers"] / 2,
        "runs_agree": close >= 15,
    }
    (HERE / "results.json").write_text(json.dumps(result, indent=1))
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    stage, *rest = sys.argv[1:]
    if stage == "score":
        score()
    else:
        folder = Path(rest[0])
        folder.mkdir(parents=True, exist_ok=True)
        globals()[stage](folder, *rest[1:])
