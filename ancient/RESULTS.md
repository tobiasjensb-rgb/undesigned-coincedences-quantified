# Ancient texts results: gospels, Roman legends and Roman history

Rules in PROTOCOL.md, written first. `python3 bench/bench.py score ancient` recomputes the numbers. 84 passages, 48 pairs.

**The measures do not tell history from legend.** Livy and Plutarch explain each other about as well on the war with
Hannibal as on Romulus. Gospel pairs do not score above legend pairs either.

| Mean per pair | Mark and Matthew (copied) | Mark and John | Livy and Plutarch, legend | Livy and Plutarch, history |
|---|---|---|---|---|
| Counted links | 0.08 | 0.25 | 0.08 | 0.17 |
| Loose ends answered | 20% | 19% | 27% | 32% |
| Agreements | 9.4 | 4.8 | 4.6 | 5.6 |
| Contradictions | 2.3 | 4.4 | 3.3 | 2.6 |
| Clash share | 16% | 48% | 42% | 31% |

How often a pair of the first type scores above one of the second, with the 95% interval:

| Test | Measure | Result | Mark: 75%, interval above 50% |
|---|---|---|---|
| A, truth: history above legend | counted links | 54% (42% to 67%) | failed |
| | loose ends answered | 65% (42% to 86%) | failed |
| B, copying: copied against Mark and John | more agreements | 92% (77% to 100%) | passed |
| | lower clash share | 93% (79% to 100%) | passed |
| C: gospel above legend | counted links | 58% (46% to 75%) | failed |

On loose ends answered Mark and John score *below* legend: above it only 30% of the time (11% to 52%).

## The seven links that counted

Of 161 answered loose ends the judge let 7 through. Two are examples that defenders of the argument have used for a long
time, and the procedure found them without being asked for them:

| Pair | One text | The other text |
|---|---|---|
| Mark and John | the crowd sits "on the green grass" | "Now the Passover, the feast of the Jews, was at hand" (spring) |
| Mark and Matthew | they "cover his face" and say "Prophesy!" | "Who hit you?" |
| Mark and John | several women go to the tomb | Mary Magdalene says "we don't know where they have laid him" |
| Mark and John | the stone against the door of the tomb | Nicodemus brings the spices |
| History | light-armed enemy troops met on the hills | Hannibal had sent his light-armed men to seize the heights |
| History | Minucius ends his equal command | "your wisdom and goodness over your colleague" |
| Legend | the word *vindicta* is said to come from the slave | the slave is called Vindicius |

So the examples in the literature are real fits under these rules. But fits of the same grade also turn up between two
authors retelling a legend, and between Matthew and Mark, where one used the other.

## Seen afterwards, so not a test

Legend pairs clash more than history pairs 73% of the time (50% to 92%). Tellers of a legend seem to contradict each other
more. This was not predicted, so it needs a new set.

## Reading

The one thing the measures show clearly is again who used whose text. For the gospels that fits the common view: Matthew is
close to Mark, John is not. It says nothing about whether the events happened.

## Limits

- 12 pairs per type, so only large differences can show. Counted links are too rare here (7 in 48 pairs) to compare types.
- Only links inside one episode were looked for. The literature also uses links across episodes and with other gospels.
- The AI knows these texts and may know the published examples. The readers had also been handed the project owner's
  message about comparing the gospels with Roman myths by different authors, though it gave no expected result.
- One reader per measure, and passages differ in length (91 to 436 words; John's are the longest of the gospels).
- Livy and Plutarch share sources in both types.
