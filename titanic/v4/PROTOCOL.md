# Version 4: contradictions, and the middle ground

Tobias's hypothesis: real accounts share a few coincidences and a few contradictions. Made-up accounts show too many
contradictions, or none, and too many coincidences, or none. Committed before any reader in this version ran.

Known in advance: version 3 already showed the middle pattern for loose ends answered, and a side count of
contradictions (same boat 0.83 per pair, separate 0.17, others 0). That reader was never told that both speakers claimed
the same boat, so it could not see contradictions between unconnected accounts. Hence the twelve boats of version 3 are
used only to choose limits, and new pairs to test them.

## Counting contradictions

Readers are told that both speakers of every pair claim to have been in the same lifeboat. They list every contradiction
and grade it: 2 = both cannot be true, 1 = could be reconciled with some effort. They also list the points on which both
report the same specific fact. Quotes must be exact. A pair's count is its number of grade 2 contradictions, averaged
over two Opus readers. Haiku, which could not name the witnesses in version 3, repeats it on the first set.

Check on the reader: in twelve extra pairs an editor has changed one detail so that it contradicts the other account.
The count is trusted only if the readers find at least 9 of the 12.

## First set: choosing limits (twelve boats of version 3)

Each measure gets a lower and upper limit; a pair inside is called real. Measures: share of loose ends answered (from
version 3) and contradictions. Limits are those with the best balanced accuracy, the mean of the share of real pairs
kept and the share of the other pairs rejected. The combination calls a pair real if both are inside, with its limits
chosen together. Of equally good limits, the widest are kept.

## New set: testing them

Ten same-boat pairs with at least one witness not used before (boats 2, 4, 5, 6, 7, 8, 9, 10, B, D), and as many of each
other type. The made-up accounts are written by Sonnet instead of Opus. Everything else is prepared as in version 3.

**The hypothesis passes if**, on the new set, the combination has a balanced accuracy of at least 75%, with a 95%
interval (resampling boats) above 50%, and beats each measure on its own.

Reported beside it: how often same-boat pairs have more contradictions than copied pairs, and fewer than unconnected
pairs.

## Limits known in advance

Names, headcounts, times, boat numbers and sides of the ship were removed to hide the boats. Those are common places for
real contradictions, so real counts will be low. Different-boats pairs are true accounts of two boats, and count as
"unconnected". Witnesses from five boats partly overlap with the first set.

## Added after the first set was read, before any reading of the new set

The readers found the changed detail in 11 and 12 of the 12 extra pairs, so the count is trusted. On the first set the
hypothesis looks right, but grade 2 contradictions alone are too rare: half the same-boat pairs had none. Three further
rules were therefore fixed on the first set and stored in data/limits.json: contradictions of both grades; the same
combined with answered loose ends; and the clash share, which is contradictions of both grades divided by those plus
agreements, or how often two accounts disagree where they touch the same matter. The original combination stays the
main test. The others must meet the same mark and are reported as chosen later.

One type is added to the new set, outside every accuracy figure: a **careful forger**, who has read the first statement,
plants links and also adds a few small disagreements to look independent. It shows whether the rule can be beaten by
someone who knows it.

## Amendment 2: the readers were not blind (written before the new set was scored)

After the loose-end and contradiction readings of the new set came back, and before any of them was scored, one reader
reported that it had seen the hypothesis. A check with three further agents confirmed it: every subagent started from this
session is handed a copy of the project owner's latest messages, including the one that proposes the sweet spot ("real
stories should have a few contradictions, made-up ones very many or none"). The working folder's name also gives away the
topic. The text is added by the system that starts the agents, so it cannot be removed from the prompt, and agents cannot
start agents of their own.

What follows from this:

- All version 4 readings, first set and new set, were made by readers who knew the expected direction. The frozen limits
  rest on such readings too. They stay as they are, and nothing is re-fitted.
- The labels of the pairs were never shown, but Opus recognises the real Titanic witnesses, so it could have told many
  real pairs from invented ones.
- The new set is still scored by the rules above, as a provisional result. A fail counts, since the leak pushed towards a
  pass. A pass does not confirm the hypothesis. That needs a repeat of both sets with readers that get only the prompt.
- Versions 1 to 3 used the same kind of agents. What those readers were handed was not recorded, so their blindness
  cannot be claimed either. The messages of that time said that real and made-up accounts were being compared, but
  gave no expected direction for contradictions.

After scoring, the smaller model (Haiku) was added as a second reader of the new set, because the clash share was the only
rule to pass and Opus recognises the real witnesses. It uses the frozen limits and is reported as added later.
