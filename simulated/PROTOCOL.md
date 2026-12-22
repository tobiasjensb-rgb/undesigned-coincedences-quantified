# Protocol: simulated-events test

Written and committed before any event, account or score in this run existed.
An earlier one-event trial (a village hall fire) was used to shape the method and is not included.

## Question

An undesigned coincidence is a detail in one account that raises a question, which a *different* detail in the other
account answers without seeming to intend to. Do pairs of accounts drawn from one shared event contain more of them
than pairs that were made up?

## Material

16 invented events. Each has a hidden log, a short public brief, and two named witnesses.
Every event gives four pairs of accounts, each account about 300 words:

| Type | First account | Second account |
| --- | --- | --- |
| shared | from witness 1's partial view of the log | from witness 2's partial view of the log |
| separate | invented from the brief | invented from the brief, without seeing the first |
| informed | the same invented first account | invented by an author who read the first, asked to back it up |
| planted | the same invented first account | invented by an author who read the first, asked to plant fits |

Partial views are written by separate agents that are not told what the test is about.
The two accounts in every pair come from two different AI models, with the models swapped for half the events.

## Scoring

1. Two fresh readers see each pair, in random order and with no type label. They list coincidences with exact quotes.
   No reader sees two pairs from the same event. A script drops any coincidence whose quotes are not in the texts.
2. Fresh judges see only the two quotes and the question, not the reader's explanation. They rate `fit`
   (how specifically it answers, 1-5) and `casual` (how unplanned it seems, 1-5).
3. Placebos are mixed in: a real question paired with a random other sentence from the answering account.
4. A coincidence is **strong** if fit >= 4 and casual >= 3.

**Main score of a pair:** the number of strong coincidences, averaged over its two readers.

## Comparison

For each made-up type: the chance that a random shared pair outscores a random made-up pair, ties counting half
(AUC; 50% is chance). 95% intervals come from resampling whole events.

## Rules fixed in advance

- **Separates** a type: AUC >= 75% and the interval stays above 50%.
- **Does not separate** a type: anything else. If the interval includes 75%, the result is also called uncertain.
- Placebo check: passes if placebos are rated strong less than half as often as the coincidences readers found.

| Result | Conclusion |
| --- | --- |
| separates all three types | supports truthfulness, in simulated accounts |
| separates `separate` only | shows a common source, not truth |
| separates none, or the placebo check fails | does not work as measured |
| any other mix | reported type by type |

Secondary, exploratory only: raw counts, contradictions, reader agreement, account length, and results by model order.
