"""Cuts the passages and writes data/statements.json and data/pairs.json.

prepare.py <folder with the texts>: livy1-4.txt and plut.txt (Project Gutenberg 19725, 10907, 12582, 44318 and 674, from
archive.org) and web/ (World English Bible in USFM, from ebible.org). passages.json names the passages."""
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
BOOKS = {"Matthew": "70-MAT", "Mark": "71-MRK", "John": "73-JHN"}
WORK = Path(sys.argv[1])


def verses(book):
    text = (WORK / "web" / f"{BOOKS[book]}eng-web.usfm").read_text(encoding="utf-8-sig")
    text = re.sub(r"\\(f|x) .*?\\\1\*", "", text, flags=re.S)
    text = re.sub(r"\\\+?w ([^|\\]*)\|[^\\]*\\\+?w\*", r"\1", text)
    out, chapter = {}, 0
    for part in re.split(r"(?=\\c \d+|\\v \d+ )", text):
        if m := re.match(r"\\c (\d+)", part):
            chapter = int(m[1])
        elif m := re.match(r"\\v (\d+) (.*)", part, re.S):
            words = re.sub(r"\\\+?\w+\*?", " ", re.sub(r"\\(ms|s|r|d)\d? [^\n]*", " ", m[2]))
            out[chapter, int(m[1])] = " ".join(words.split())
    return out


def gospel(book, reference):
    chapter, span = reference.split(":")
    first, last = map(int, span.split("-"))
    found = verses(book)
    return " ".join(found[int(chapter), v] for v in range(first, last + 1) if (int(chapter), v) in found)


def passage(where):
    lines = (WORK / where["file"]).read_text().split("\n")[where["from"] - 1:where["to"]]
    text = " ".join(" ".join(lines).split())
    start, end = (" ".join(where[k].split()) for k in ("start", "end"))
    text = text[text.index(start):]
    text = text[:text.rindex(end) + len(end)]
    return re.sub(r"\[\d+\]|\(\d+\)", "", text).replace("_", "")


def main():
    listed = json.loads((HERE / "passages.json").read_text())
    texts, rows = {}, []
    for unit, where in listed["gospels"].items():
        for book in BOOKS:
            texts[f"{unit}_{book}"] = gospel(book, where[book])
        rows += [("copied", unit, f"{unit}_Mark", f"{unit}_Matthew"), ("gospel", unit, f"{unit}_Mark", f"{unit}_John")]
    for kind in ("legend", "history"):
        for unit, where in listed[kind].items():
            for author in ("livy", "plutarch"):
                texts[f"{unit}_{author}"] = passage(where[author])
            rows.append((kind, unit, f"{unit}_livy", f"{unit}_plutarch"))
    names = sorted(texts)
    random.Random(61).shuffle(names)
    code = {name: f"T{n:02d}" for n, name in enumerate(names, 1)}
    random.Random(67).shuffle(rows)
    (HERE / "codes.json").write_text(json.dumps(code, indent=1))
    (HERE / "data" / "statements.json").write_text(json.dumps({code[n]: texts[n] for n in names}, indent=1,
                                                              ensure_ascii=False))
    (HERE / "data" / "pairs.json").write_text(json.dumps(
        [dict(id=f"P{n:02d}", type=t, unit=u, a=code[a], b=code[b]) for n, (t, u, a, b) in enumerate(rows, 1)], indent=1))
    for name in sorted(texts):
        print(name, len(texts[name].split()), end=" | ")


main()
