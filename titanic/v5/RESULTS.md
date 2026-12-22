# Version 5 results: blind readers and the Lusitania

Rules in PROTOCOL.md, written first. Full numbers in results.json; `python3 run.py score` recomputes them.

**The sweet spot is not confirmed.** On a new event the clash share could not tell real witnesses from people who each
made up their own story. What does hold on both ships is narrower: stories made with knowledge of each other are too neat.

## Blinding

An agent with no task was asked before and after the readings what it had been handed. Both times it reported only the
project owner's message "Can you do it again with your new ideas and insights?", with no hypothesis in it.

## Part 1: the Titanic again, with blind readers

Clash share = contradictions / (contradictions + agreements), mean per pair:

| | Same boat | Different boats | Separate | Second author read the first | Planted |
|---|---|---|---|---|---|
| First 12 boats, blind | 45% | 92% | 87% | 2% | 0% |
| First 12 boats, version 4 | 39% | 88% | 79% | 1% | 0% |
| Next 10 boats, blind | 37% | 94% | 68% | 0% | 2% |
| Next 10 boats, version 4 | 36% | 91% | 64% | 0% | 3% |

With limits fitted on the first 12 boats, balanced accuracy on the next 10 is 80% (65% to 94%); version 4 had 88%. Knowing
the hypothesis therefore did not produce the pattern. This is a repeat on the same boats, not new evidence.

## Part 2: the Lusitania

24 witnesses in 12 pairs. Two errors were found and fixed when the statements were checked against the transcript.

| Mean per pair | Same place | Different place | Separate | Second author read the first | Planted | Careful forger |
|---|---|---|---|---|---|---|
| Contradictions, Opus | 1.1 | 0.5 | 1.3 | 0.1 | 0.2 | 1.8 |
| Agreements, Opus | 1.0 | 0.1 | 3.0 | 8.3 | 5.9 | 6.6 |
| Clash share, Opus | 48% | 33% | 36% | 1% | 2% | 21% |
| Clash share, Haiku | 54% | 45% | 39% | 14% | 28% | 43% |
| Loose ends answered, Opus | 9% | 3% | 14% | 37% | 35% | 38% |
| Inside the Titanic limits, Opus | 7/12 | 0/12 | 9/12 | 0/12 | 0/12 | 8/12 |

- **Test A, limits: failed.** Balanced accuracy 70% (55% to 83%), mark 75%. Haiku gives the same 70% (63% to 76%).
- **Test B, order: half passed.** Real pairs clash more than copied ones 86% of the time (72% to 100%); with Haiku 85%
  (71% to 97%). Unconnected pairs do not clash more than real ones: 38% (22% to 55%); with Haiku 37%.
- **Too neat holds.** Copied pairs answer more of each other's loose ends than real pairs 98% of the time (95% to 100%).
  The careful forger does so 99% of the time, although 8 of 12 such pairs passed on clash share.
- **Real witnesses do not explain each other better than separate inventions do.** They answer fewer of each other's
  loose ends: a real pair scores higher only 37% of the time (19% to 57%). On the last ten Titanic boats the same measure
  gave 69% (47% to 86%), read by readers who were not blind. Real pairs do beat real people from different places, 75%
  of the time (63% to 90%).

## Reading

Across both events the measures detect whether one author knew the other's story. They do not detect truth: people who
each invent their own account can look just like real witnesses.

## Limits

- One AI wrote all invented Lusitania accounts from one brief, so separate inventions share its habits: they agree on 3.0
  matters per pair, against 0.4 to 0.8 on the Titanic. Separate human inventors may agree less.
- People at one part of a ship share less than people in one boat. Real pairs touched only 2.1 matters in common.
- Different-place pairs had no common matter in 7 of 12 cases, which counts as a clash share of 0. Counting those as 100%
  instead leaves test A at 70% and gives 59% for the order against unconnected pairs, so both still fail. This check and
  the careful forger's loose ends were computed after scoring.
- Opus called all 24 real statements real and all 24 separate inventions invented, and named 19 of the 24 witnesses. The
  event is less famous but not unknown to it.
- Loose ends answered is a rough count of coincidences. Single links were not scored here for being specific, indirect
  and hard to borrow, as in versions 2 and 3.
- All false accounts are by AI. Whether people who agree on a lie are also too neat is untested.
