"""Match partners on shared uncommon words. No language model, so nothing can be remembered."""
import re
from collections import Counter
from math import log
from random import Random
from statistics import mean

from run import BOATS, accounts

TEXTS = {k: set(re.findall(r"[a-z]{3,}", v.lower())) for k, v in accounts().items()}


def overlap(a, b, common):
    return sum(common[w] for w in TEXTS[a] & TEXTS[b]) / (len(TEXTS[a]) * len(TEXTS[b])) ** 0.5


def main():
    for one, two in (("R1", "R2"), ("F1", "F2"), ("F1", "I2"), ("F1", "P2")):
        names = [f"{k}_{b}" for k in (one, two) for b in BOATS]
        seen = Counter(w for n in names for w in TEXTS[n])
        weight = {w: log(len(names) / c) for w, c in seen.items()}
        score = {(a, b): overlap(f"{one}_{a}", f"{two}_{b}", weight) for a in BOATS for b in BOATS}
        # Chance that the true partner beats three partners drawn from other boats, as in the matching test.
        rng, wins = Random(5), {}
        for a in BOATS:
            draws = [rng.sample([b for b in BOATS if b != a], 3) for _ in range(2000)]
            wins[a] = mean(all(score[a, a] > score[a, b] for b in d) for d in draws)
        print(one, two, "one in four:", round(mean(wins.values()), 2), "without B:",
              round(mean(v for b, v in wins.items() if b != "B"), 2),
              "best of twelve:", sum(max(BOATS, key=lambda b: score[a, b]) == a for a in BOATS))


if __name__ == "__main__":
    main()
