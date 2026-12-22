# Version 2: rules taken from the New Testament literature

Committed before any version 2 scoring. It rescores the same 20 pilot pairs, so it can show whether the instructions
behave differently, not whether undesigned coincidences are valid. That needs boats not used here.

## What the literature says, and what changed

| Rule | Source | Version 1 | Version 2 |
| --- | --- | --- | --- |
| Indirect links weigh most; "broad obvious and explicit agreements prove little" | Paley, *Horae Paulinae*, ch. 1 | rewarded direct answers | scores indirectness |
| Set aside anything one author could have borrowed from the other | Paley, ch. 1 (the Lord's Supper parallel) | not checked | scores how hard it would be to borrow |
| The link is stronger when the gap itself is surprising | L. McGrew, 2011 | any loose end counted | scores the gap |
| The details should be somewhat improbable, not general knowledge | L. McGrew, *Erkenntnis* paper, note 7 | not checked | scores specificity |
| Links also occur without a question, when two details simply fit | L. McGrew, categories 1b to 3 | question and answer only | an extra search for fits |
| Consider ordinary rival explanations first | Horatio; Blais; Carrier | not checked | judges must name the best rival |
| Weight comes from many links together | Paley; L. McGrew | counted, some twice | counted once per link |

## Steps

1. Candidates are the version 1 finds plus those of a new reader who sees both accounts and looks for indirect fits.
   The new reader also lists contradictions.
2. Two judges score each pair separately. They see both full accounts but not the type of pair, and no judge file holds
   the same account twice. One placebo is added for every four candidates.
3. Judges merge candidates that are the same link and mark each as a different detail (yes or no). They then give 0, 1
   or 2 for gap, specificity, indirectness and being hard to borrow.
4. A link **counts** if the details differ, no mark is 0 and the marks total at least 6 of 8.

A pair's score is its number of counted links, averaged over both judges. Contradictions are reported separately.

## Calibration

The same judging instructions are given examples that New Testament authors accept and ones they or their critics set
aside. The instructions are usable if both judges count at least 4 of the 5 accepted examples and at most 1 of the 5
set aside. The judges will know these passages, so this tests whether the instructions match the literature's usage only.

## Change made after calibration, before scoring the pilot pairs

The first two judges were different models. Claude Opus counted 5 of 5 accepted examples and 0 of 5 set aside. Claude
Sonnet counted 3 of 5 and 0 of 5, which fails the rule above. Both judges are therefore Opus, and a second Opus judge
is calibrated before use. Sonnet's marks are kept in `data/sonnet_calibration.json`.
