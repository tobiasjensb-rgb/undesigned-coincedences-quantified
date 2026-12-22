# Bloody Sunday results: people who gave false accounts

Rules in PROTOCOL.md, written before the report was opened and amended twice before anything was read for scoring.
`python3 bench/bench.py score bloody-sunday` recomputes the numbers. 44 witnesses, 22 pairs about one incident each:
8 false (both soldiers' accounts rejected by the Saville report), 6 accepted soldiers and police, 8 accepted civilians.

**Both predictions failed.** People who gave false accounts of one incident are not "too neat". On these measures their
pairs look like those of accepted witnesses.

| Mean per pair, same incident | False | Accepted soldiers, police | Accepted civilians |
|---|---|---|---|
| Loose ends answered | 21% | 26% | 22% |
| Agreements, Opus | 3.4 | 4.5 | 2.3 |
| Contradictions, Opus | 2.0 | 2.5 | 2.0 |
| Clash share, Opus | 36% | 37% | 43% |
| Clash share, Haiku | 70% | 44% | 28% |

Pairs from different incidents answer 1% to 4% of each other's loose ends.

- **Main, loose ends answered:** false pairs score higher than accepted ones 48% of the time (23% to 73%; mark 75%).
  Against accepted soldiers alone 42%.
- **Second, clash share:** accepted pairs clash more than false ones 59% of the time (32% to 83%). With Haiku it is the
  other way round: 17% (0% to 40%).
- **The measure does see a shared event.** Pairs about one incident answer more loose ends than pairs about different
  incidents: 93% of the time for accepted witnesses (81% to 100%), 91% for false ones (73% to 100%).

- **Single links** (added later with the rules of `titanic/v2`; 86 answered loose ends judged): 0.25 counted links per
  false pair, 0.17 per accepted soldiers' pair, 0.25 per accepted civilians' pair, none between different incidents.
  Too few to tell the groups apart.

## Seen afterwards, so not a test

The false pairs fall into two groups that behave differently:

| Mean per pair | Knowingly untrue (5 pairs) | Did not happen, perhaps mistaken (3 pairs) | Accepted (14 pairs) |
|---|---|---|---|
| Loose ends answered | 13% | 36% | 23% |
| Agreements, Opus | 1.4 | 6.7 | 3.2 |
| Contradictions, Haiku | 2.6 | 2.3 | 0.9 |

Accepted pairs answer more loose ends than the knowingly untrue ones 72% of the time (49% to 93%). That is the direction
the argument from undesigned coincidences expects: soldiers who each invented their own reason for shooting explain each
other less than witnesses do. It rests on 5 pairs and was picked after seeing the numbers. A separate test on new
material [failed](../liars-explain-less/RESULTS.md).

## Reading

Earlier versions found that stories made with knowledge of each other are too neat. These soldiers did not tell one
agreed story. Each defended his own shots, often at a different target, and that leaves no trace of agreement. A low
score therefore does not clear a witness, and a normal score does not confirm one.

## Limits

- 22 pairs is few, and the intervals are wide.
- The labels are the report's findings. The report quotes what matters to its argument, and that can shape the material.
- "One incident" is looser for the false pairs: two soldiers in one courtyard may describe different targets.
- With two files per round, some accounts appeared twice in one reader's file, in different pairs.
- The readers' only outside information was the owner's message about looking at the gospels, Acts and Roman myths.
