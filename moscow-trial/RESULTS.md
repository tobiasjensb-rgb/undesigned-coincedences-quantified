# The Moscow show trial: results

Rules in `PROTOCOL.md`, written before any reading. Data in `data/`, numbers in `results.json` (`bench/bench.py score
moscow-trial`) and `explore.py`. 30 pairs, all read in the same files.

**Both predictions failed.** People who confessed together to an invented plot are not too neat.

| Mean per pair | Trial, same matter (8) | Accepted soldiers (6) | Accepted civilians (8) | Trial, other matter (8) |
|---|---|---|---|---|
| Loose ends answered | 14% | 26% | 24% | 5% |
| Agreements, Opus | 3.3 | 4.8 | 2.5 | 0.6 |
| Contradictions, Opus | 1.9 | 2.7 | 2.0 | 0.6 |
| Clash share, Opus | 31% | 36% | 41% | 48% |
| Clash share, Haiku | 22% | 46% | 19% | 17% |

Accepted = accounts of Bloody Sunday that the Saville report accepts.

- **Prediction 1, too neat: failed, and the other way round.** Trial pairs answer more loose ends than accepted pairs in
  only 24% of comparisons (4% to 47%).
- **Prediction 2, no friction: failed.** The accepted pairs clash more in 62% of comparisons (34% to 88%), below the mark
  of 75%. Haiku gives the same 62%.
- The trial pairs on the same matter do agree more than those on another matter: 86% (66% to 100%). The confessions do
  hang together. They repeat the same order ("speed up the killing"), but seldom explain each other's odd details.

## Seen afterwards, so not a test

On Bloody Sunday the five pairs of soldiers whose accounts were knowingly untrue also answered few loose ends. Put
together with the trial:

| | Pairs | Loose ends answered |
|---|---|---|
| Accepted real accounts | 14 | 24% |
| Lies told by people | 13 | 14% |

The real pair answers more in 79% of comparisons (60% to 95%). This is what the argument from undesigned coincidences
expects: real witnesses explain each other's stray details, and people who lie do so less. It is the first support for it
from human lies. It is not yet a result: the grouping was chosen after seeing the numbers, two very different kinds of
story are compared, and the three false pairs that the report puts down to possible mistakes scored high (36%). It was then
fixed in advance and tested on new material, and **it failed**: see [`liars-explain-less`](../liars-explain-less/RESULTS.md).

## How steady the readers are

The 14 accepted pairs had been read before, by other agents, for `bloody-sunday/`. The two readings correlate 0.64 for
loose ends answered, 0.93 for agreements and 0.88 for contradictions, and the averages barely moved (23% and 25% for loose
ends). So the noise per pair is considerable for loose ends, but the averages can be trusted to a few points.

## Limits

- A plot over years and an afternoon of shooting are different kinds of story. Unconnected pairs score about the same in
  both (5% here, 1% to 4% for different incidents of Bloody Sunday), which makes this less likely to explain the gap.
- The trial report is an official, edited text that sums up part of the testimony. Trial pairs hold fewer concrete details.
- The pairs share one matter, but not always one moment. Berman-Yurin and Fritz David each describe their own visit.
- The protocol says the confessions were extorted. How exactly is debated: there is evidence of threats and promises, and no
  definitive proof of torture ([Wikipedia](https://en.wikipedia.org/wiki/Moscow_trial)). That they were false is not: the
  Hotel Bristol, where Holtzman said he met Trotsky's son in 1932, had been demolished in 1917, and the Soviet Supreme
  Court reversed the convictions on [13 June 1988](https://www.wsws.org/en/articles/2013/06/10/twih-j10.html).
- One reader per measure, two for contradictions. Quotes: 132 of 132 exact for Opus, 76 of 76 for Haiku.
- A check at the end asked a fresh agent what it had been handed besides its task: nothing about the project.

Source: *Report of Court Proceedings: The Case of the Trotskyite-Zinovievite Terrorist Centre*, Moscow 1936, at the
[Marxists Internet Archive](https://www.marxists.org/history/ussr/government/law/1936/moscow-trials/index.htm).
