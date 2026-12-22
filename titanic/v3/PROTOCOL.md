# Version 3: twelve unused lifeboats

Committed before any account in this run was prepared. Boats 1, 2, 4, 5, 6, 9, 10, 11, 13, 14, 16 and collapsible B; the
witnesses are those fixed before the first pilot. Statements carry no names of people, headcounts, boat numbers, side
of the ship, launch order or clock times, because those give the boat away without any coincidence.

Types of pair are as before: same boat, different boats, separate, informed, planted (12 of each). Invented first and
second accounts share only a general brief, the same for every boat, plus the speaker's role.

## A. Matching test

A fresh reader gets witness 1 from four boats and witness 2 from the same four boats, and picks the most likely partner
for each. Six readers see the real accounts in different groupings, two see the separately invented ones. For each pick
the reader says whether it rests on the same fact in both accounts or on different details that fit.

**Passes if** real accuracy is above 25% and its 95% interval, resampling boats, stays above 25%. Reported with and
without collapsible B, whose survivors stood on an upturned boat and are easy to match.

## B. Links weighted by rarity

Links are found and judged with the version 2 rules, now frozen, by two Opus judges. Two further readers then see each
counted link and all 24 real statements, and list every statement holding a detail that would fit as well. With k such
statements among the M from other boats, a link is worth log2((M + 2) / (k + 1)) bits. This estimates how much likelier
the fit is for people who shared the event than for a random survivor. A pair's score is the sum over its links.

**Separates** a type if a same-boat pair outscores it at least 75% of the time, with a 95% interval above 50%.

## C. Too neat

The share of one account's loose ends that the other account answers. The pilot suggested that real pairs leave more
unanswered. **Passes** for a made-up type if its share is higher than for same-boat pairs at least 75% of the time, with
an interval above 50%.

## D. Broken links

For counted links in real same-boat pairs, an editor changes the one detail that makes the link work. Judges then score
originals and broken versions, mixed, without being told. **Passes if** broken links count less than half as often.

## Limits known in advance

The AI knows the Titanic. The invented accounts are written by AI. Twelve boats give wide intervals. Matching shows that
two people shared an event, not that they are honest.

## Added after the matching readers ran, before their answers were scored

Two matching readers said that they recognised witnesses and boats from memory, which would let them match without any
coincidence. So a separate reader now names the speaker and boat of each statement from memory. Matching is reported
apart for boats where that reader placed both witnesses, one or neither. The main result counts only if it also holds
where at most one was placed.

## Added after the matching was scored

The Opus reader placed all 24 real witnesses in the right boat from memory, so the matching result (72 of 72) says
nothing about coincidences. Two follow-ups, planned with that result known: the same matching and recognition tasks for
Haiku, a smaller model that may remember less, and a script that matches on shared uncommon words and has no memory.

## Added after the "too neat" result was known

Opus recognised the real witnesses, so it may have answered their questions from memory too. Haiku, which placed none of
them, repeats the answers step on the same loose ends. The same pass mark applies.
