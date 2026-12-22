"""One test bench for every event.

An event is a folder with event.json (sentences for the prompts) and data/ holding statements.json {code: text} and
pairs.json [{"id", "type", "unit", "a", "b"}]. "a" and "b" are codes; "type" is what is compared; "unit" is the incident
or story that is resampled for the intervals.

    bench.py inputs  <event> <work folder>   writes the loose-end and contradiction files for the readers
    bench.py answers <event> <work folder>   writes the answer files, once the loose ends are in
    bench.py judge   <event> <work folder>   writes the answered loose ends for the judge, once the answers are in
    bench.py score   <event>                 prints and saves the means per type

Readers' answers go to data/ (Opus) and data/haiku/, under the name of the input file with .json."""
import json
import random
import re
import sys
import unicodedata
from pathlib import Path
from statistics import mean

PROMPTS = Path(__file__).parent / "prompts"
MARKS = ("gap", "specific", "indirect", "hard_to_borrow")


def norm(text):
    text = unicodedata.normalize("NFKC", text).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return " ".join(re.sub(r"[^\w\s]", " ", text.lower()).split())


def read(path):
    return json.loads(Path(path).read_text())


class Event:
    def __init__(self, folder):
        self.folder = Path(folder)
        self.data = self.folder / "data"
        self.about = read(self.folder / "event.json")
        self.texts = read(self.data / "statements.json")
        self.pairs = read(self.data / "pairs.json")
        self.files = self.about.get("files", 2)

    def split(self):
        """[[pairs of one file]]: no file holds an account twice, and the types are spread evenly."""
        files = [[] for _ in range(self.files)]
        order = sorted(self.pairs, key=lambda p: p["type"])
        for pair in order:
            free = [f for f in files if not any({pair["a"], pair["b"]} & {q["a"], q["b"]} for q in f)] or files
            min(free, key=lambda f: (sum(q["type"] == pair["type"] for q in f), len(f))).append(pair)
        for n, f in enumerate(files):
            random.Random(n).shuffle(f)
        return files

    def load(self, stem, reader=""):
        out = {}
        for path in sorted((self.data / reader).glob(f"{stem}_*.json")):
            out.update(read(path))
        return out

    def quoted(self, words, code):
        return bool(norm(words)) and norm(words) in norm(self.texts[code])

    def loose_ends(self):
        return {code: [e for e in given["loose_ends"] if self.quoted(e["quote"], code)]
                for code, given in self.load("loose").items()}

    def inputs(self, work):
        codes = sorted({c for p in self.pairs for c in (p["a"], p["b"])})
        random.Random(1).shuffle(codes)
        groups = self.about.get("loose_files", 2)
        for g in range(groups):
            write(work / f"loose_{g}.txt", [f"=== {c}\n{self.texts[c]}" for c in codes[g::groups]])
        for f, pairs in enumerate(self.split()):
            write(work / f"contra_{f}.txt", [f"##### {p['id']}\n--- A ---\n{self.texts[p['a']]}\n\n--- B ---\n"
                                             f"{self.texts[p['b']]}" for p in pairs])
        for path in PROMPTS.glob("*.md"):
            text = path.read_text()
            for key, value in self.about["prompts"].items():
                text = text.replace("{" + key + "}", value)
            (work / f"p_{path.name}").write_text(text)

    def answers(self, work):
        ends = self.loose_ends()
        for f, pairs in enumerate(self.split()):
            for side in "ab":
                blocks = []
                for p in pairs:
                    asking, answering = (p["a"], p["b"]) if side == "a" else (p["b"], p["a"])
                    questions = "\n".join(f'{n}. They said: "{e["quote"]}" - {e["question"]}'
                                          for n, e in enumerate(ends[asking], 1))
                    blocks.append(f"##### {p['id']}{side}\nACCOUNT:\n{self.texts[answering]}\nQUESTIONS:\n{questions}")
                write(work / f"answers_{f}{side}.txt", blocks)

    def answered(self):
        """{pair id: [(words in A, words in B) or None for every loose end]}, exact quotes only"""
        ends, answers, out = self.loose_ends(), self.load("answers"), {}
        for p in self.pairs:
            out[p["id"]] = []
            for side, asking, answering in (("a", p["a"], p["b"]), ("b", p["b"], p["a"])):
                for n, end in enumerate(ends[asking], 1):
                    words = str(answers[p["id"] + side].get(str(n), "none"))
                    found = words.strip().lower().strip(".") != "none" and self.quoted(words, answering)
                    fit = (end["quote"], words) if side == "a" else (words, end["quote"])
                    out[p["id"]].append(fit if found else None)
        return out

    def judge(self, work):
        """Candidate links per pair, in files that hold no text twice."""
        links = self.answered()
        for f, pairs in enumerate(self.split()):
            blocks = []
            for p in pairs:
                listed = "\n".join(f'{n}. A: "{a}" / B: "{b}"' for n, (a, b) in
                                   enumerate((x for x in links[p["id"]] if x), 1))
                if listed:
                    blocks.append(f"##### {p['id']}\n--- A ---\n{self.texts[p['a']]}\n\n--- B ---\n{self.texts[p['b']]}"
                                  f"\n\nCANDIDATES:\n{listed}")
            write(work / f"judge_{f}.txt", blocks)

    def measure(self, reader=""):
        """{pair id: {measure: value}}, counting only exact quotes."""
        links, judged, contra, out = self.answered(), self.load("judge"), self.load("contra", reader), {}
        for p in self.pairs:
            out[p["id"]] = {"answered": mean(x is not None for x in links[p["id"]])}
            if judged:
                out[p["id"]]["links"] = sum(counts(v) for v in judged.get(p["id"], {}).values())
            if not contra:  # an event may leave out the contradictions
                continue
            good = {part: [x for x in contra[p["id"]][part]
                           if self.quoted(x["a"], p["a"]) and self.quoted(x["b"], p["b"])]
                    for part in ("contradictions", "agreements")}
            c, a = len(good["contradictions"]), len(good["agreements"])
            out[p["id"]] |= {"contradictions": c, "agreements": a,
                             "clear contradictions": sum(x.get("grade") == 2 for x in good["contradictions"]),
                             "clash share": c / (c + a) if c + a else None}
        return out

    def table(self, reader=""):
        rows, out = self.measure(reader), {}
        for p in self.pairs:
            for name, value in rows[p["id"]].items():
                if value is not None:
                    out.setdefault(name, {}).setdefault(p["type"], {}).setdefault(p["unit"], []).append(value)
        return out


def counts(verdict):
    """The rule of titanic/v2: different details, not a double, no mark of 0 and at least 6 of 8 points."""
    marks = [verdict[m] for m in MARKS]
    return bool(verdict["different"]) and not verdict["same_as"] and min(marks) >= 1 and sum(marks) >= 6


def write(path, blocks):
    path.write_text("\n\n".join(blocks))


def wins(ones, others):
    return mean(1 if x > y else 0.5 if x == y else 0 for x in ones for y in others)


def higher(table, first, second, draws=4000):
    """Share of comparisons in which a pair of the first types scores above one of the second, with a 95% interval from
    resampling the units of both groups."""
    def groups(types):
        return [values for t in types for values in table.get(t, {}).values()]

    one, two, rng = groups(first), groups(second), random.Random(7)

    def flat(rows):
        return [x for values in rows for x in values]

    runs = sorted(wins(flat(rng.choices(one, k=len(one))), flat(rng.choices(two, k=len(two)))) for _ in range(draws))
    return [round(x, 3) for x in (wins(flat(one), flat(two)), runs[int(draws * .025)], runs[int(draws * .975) - 1])]


def score(event):
    result = {}
    readers = [""] + ["haiku"] * bool(event.load("contra", "haiku"))
    for reader in readers:
        table = event.table(reader)
        result[reader or "opus"] = {
            "means": {name: {t: round(mean(x for v in units.values() for x in v), 3) for t, units in types.items()}
                      for name, types in table.items()},
            "higher": {f"{name}: {' + '.join(a)} > {' + '.join(b)}": higher(table[name], a, b)
                       for name, a, b in event.about.get("compare", [])}}
    result["pairs"] = {t: sum(p["type"] == t for p in event.pairs) for t in sorted({p["type"] for p in event.pairs})}
    result["loose ends per statement"] = round(mean(len(v) for v in event.loose_ends().values()), 1)
    (event.folder / "results.json").write_text(json.dumps(result, indent=1))
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    stage, where, *rest = sys.argv[1:]
    this = Event(where)
    if stage == "score":
        score(this)
    else:
        folder = Path(rest[0])
        folder.mkdir(parents=True, exist_ok=True)
        getattr(this, stage)(folder)
