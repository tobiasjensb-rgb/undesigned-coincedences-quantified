# Version 4 results: contradictions and the sweet spot

Hypothesis: real accounts have some coincidences and some contradictions, while made-up ones have very many
contradictions or none, so a combination should separate them. Rules in PROTOCOL.md, full numbers in results.json,
`python3 run.py score` recomputes them. The limits were fitted on the 12 boats of version 3 and frozen before the new set
of 10 boats was read.

## The readers were not blind

Every AI reader was handed the hypothesis along with its task, because the system that starts the readers copies in the
project owner's latest messages. This was found after the new set was read and before it was scored (PROTOCOL.md,
amendment 2). It pushes towards the hypothesis, so a fail counts and a pass proves nothing.

## Outcome: the combination fails

Balanced accuracy on the new set; 50% is chance and the mark is 75%.

| Rule | First set (fitted) | New set | 95% interval |
|---|---|---|---|
| **Combination: loose ends answered + clear contradictions (main test)** | 80% | **55%** | 36% to 74% |
| Loose ends answered | 78% | 53% | 35% to 71% |
| Clear contradictions | 69% | 66% | 50% to 83% |
| Clear and small contradictions (chosen later) | 77% | 69% | 51% to 85% |
| Loose ends + clear and small contradictions (chosen later) | 90% | 61% | 45% to 78% |
| Clash share, Opus (chosen later) | 91% | 88% | 80% to 94% |
| Clash share, Haiku (added after scoring) | 56% | 70% | 59% to 80% |

Clash share is contradictions divided by contradictions plus agreements: how often two accounts disagree where they
touch the same matter. The Haiku row uses the limits fitted on Opus readings. Haiku knew the hypothesis too, but did not
recognise the real witnesses in version 3, which Opus did.

## What each type looks like on the new set (Opus, mean per pair)

| | Same boat | Different boats | Separate | Second author read the first | Planted | Careful forger |
|---|---|---|---|---|---|---|
| Clear contradictions | 0.4 | 2.0 | 0.55 | 0 | 0.05 | 0.1 |
| Clear and small | 2.4 | 4.4 | 1.85 | 0.05 | 0.3 | 0.3 |
| Agreements | 4.55 | 0.6 | 1.15 | 12.1 | 9.6 | 11.6 |
| Clash share, Opus | 36% | 91% | 64% | 0% | 3% | 3% |
| Clash share, Haiku | 29% | 64% | 35% | 5% | 9% | 11% |
| Loose ends answered | 18% | 5% | 7% | 31% | 45% | 36% |
| Called real by the main test | 4/10 | 2/10 | 2/10 | 7/10 | 1/10 | 6/10 |
| Called real by clash share, Opus | 10/10 | 3/10 | 5/10 | 0/10 | 2/10 | 2/10 |
| Called real by clash share, Haiku | 8/10 | 4/10 | 3/10 | 4/10 | 5/10 | 6/10 |

- **"None at all" holds for copied stories.** A same-boat pair has more contradictions of both grades than a pair whose
  second author read the first 98% of the time (interval 89% to 100%).
- **"Very many" does not hold for separately invented stories.** They have about as many as real pairs: more only 45% of
  the time for clear ones and 39% for both grades. Real witnesses of different boats do have many. What marks separate
  inventions is that they seldom touch the same matter at all.
- **The order is stable, the limits are not.** On average real pairs fall between unconnected and copied ones, for the
  clash share (both sets, both models) and for the share of loose ends answered (both sets with Opus, first set with
  Haiku). Single pairs vary too much for limits from one set to sort another.
- **"Too neat" holds up again.** Pairs whose second author read the first answer more loose ends than same-boat pairs 80%
  of the time (55% to 100%), planted pairs 91% (71% to 100%). That is the mark of version 3, met on new boats, though by
  readers who were not blind.
- **A careful forger** who plants links and adds small disagreements passes the main test in 6 of 10 cases.

## Limits

- Reader check: a contradiction inserted on purpose was found in 11 and 12 of 12 pairs, so readers do find them.
- Names, headcounts, times, boat numbers and side of ship were removed. Real witnesses often disagree there, so real
  counts are too low.
- The made-up accounts are by AI, Opus in the first set and Sonnet in the new one. People who lie may slip more often.
- Five of the ten new same-boat pairs reuse one statement from version 3. The boat of one witness (McGough, boat 7) is
  inferred, not stated.
- All 16 usable Titanic boats have now been read, so a confirmation needs blind readers and preferably another event.
