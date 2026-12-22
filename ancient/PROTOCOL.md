# Ancient texts: gospels, Roman legends and Roman history

Written before any passage was read for scoring. The argument from undesigned coincidences was made for the New Testament:
two accounts that explain each other without seeming to intend it are said to go back to real events. If so, two ancient
authors should explain each other more when they describe something that happened than when they retell a legend.

## Four kinds of pairs, 12 episodes each

| Type | A | B | Why |
|---|---|---|---|
| copied | Mark | Matthew | same episode; most scholars hold that one used the other's text |
| gospel | Mark | John | same episode; how far John knew Mark is disputed |
| legend | Livy | Plutarch | Rome's beginnings, centuries before either wrote; historians treat these stories as legend |
| history | Livy | Plutarch | the war with Hannibal and after, 218 to 183 BC, known from many sources |

Legend and history have **the same two authors**, the same kind of book and the same translations. What differs is whether
the events happened as history. That makes this pair of types the main test.

Translations: World English Bible; Livy by Spillan, Edmonds and McDevitte; Plutarch in the Dryden and Clough edition.
Gospel passages are cut at the usual headings, given in `passages.json`. For Livy and Plutarch an agent that is told
nothing about the question picks, for each episode in a fixed list, one unbroken passage of up to 450 words in each
author. A script checks that every passage is word for word in the source.

## Measures

1. **Counted links** per pair. Every loose end answered by the other text is a candidate. A judge scores it with the rules
   of `titanic/v2` (gap, specific, indirect, hard to borrow, 0 to 2 each); it counts if the details differ, no score is 0
   and the total is at least 6.
2. **Loose ends answered**: share of each other's unexplained details that the other text answers.
3. **Agreements** and **clash share**, as before.

## Predictions and marks

"Holds" means at least 75% of comparisons between pairs, with a 95% interval above 50%.

- **A, truth (main).** History pairs score higher than legend pairs on counted links, and on loose ends answered. If
  neither holds, the measures do not tell remembered events from legend, at least for these authors.
- **B, copying.** Copied pairs have more agreements and a lower clash share than gospel pairs.
- **C, gospels.** Gospel pairs score higher than legend pairs on counted links. The argument needs this, and it needs A
  too: if A fails, C shows a difference between books and not a sign of truth.

## Known problems

- The AI knows all these texts and may know published lists of coincidences in the gospels. Names are kept, because
  changing them would hide nothing. This can raise the gospel scores.
- Livy and Plutarch are not independent. Plutarch used Livy or his sources, in both types.
- "Legend" does not mean that every detail is false, nor "history" that every detail is true.
- Passages differ in length. Loose ends are capped at 8 per text, and lengths are reported.
