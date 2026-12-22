# Undesigned coincidences, quantified

An undesigned coincidence is a detail in one account that raises a question, which a different detail in another
account of the same event answers without seeming to intend to. This repository tests whether real accounts contain
more of them than made-up ones.

## What holds so far

| Question | Answer |
|---|---|
| Does the method see whether two accounts are about the same event? | Yes, most clearly on Bloody Sunday (93%); weakest in the Moscow trial (75%) |
| Does it see that a story was written with knowledge of the other? | Yes for AI stories (Titanic, Lusitania) and for Matthew and Mark; no for the accused of the Moscow trial |
| Does it tell true from false? | Not shown. False soldiers' accounts, legends and show-trial confessions did not stand out as predicted |
| Do Paul's letters and Acts agree on who was where? | Yes, 20 of 23 claims against 10 by chance |
| Do people who lie explain each other's details less? | No. It looked so on two events (14% against 24%), but a separate test with the rule fixed in advance failed: 17% against 8%. The best fit of all came from a flight that never took place |

## Contents

- `titanic/`: pilot on testimony from the 1912 US Senate inquiry. Start with [`titanic/PROTOCOL.md`](titanic/PROTOCOL.md);
  current scoring rules are in [`titanic/v2`](titanic/v2/PROTOCOL.md) and the main results, on 12 further boats, in
  [`titanic/v3`](titanic/v3/RESULTS.md). [`titanic/v4`](titanic/v4/RESULTS.md) adds contradictions and tests whether a
  combination works better; it did not, and it found that the AI readers were not blind.
  [`titanic/v5`](titanic/v5/RESULTS.md) repeats this with blind readers and tests it on the Lusitania inquiry of 1915. It
  detects stories made with knowledge of each other, not truth. **Start here for the ship results.**
- `bloody-sunday/`: real and false accounts by people, labelled by the Saville report.
  [Results](bloody-sunday/RESULTS.md): false accounts did not look different on these measures.
- `ancient/`: Mark with Matthew and John, and Livy with Plutarch on legend and on history.
  [Results](ancient/RESULTS.md): copying shows, truth does not.
- `acts-paul/`: who was where in Paul's letters and in Acts. [Results](acts-paul/RESULTS.md): far more agreement than
  chance.
- `moscow-trial/`: invented confessions from the show trial of 1936. [Results](moscow-trial/RESULTS.md): not too neat.
- `liars-explain-less/`: the lead from the runs above, tested on the show trials of 1937 and 1938 and the Katyn hearings of
  1952. [Results](liars-explain-less/RESULTS.md): it failed. **Read this one first for the main conclusion.**
- `bench/`: one test bench for every event (`bench/bench.py`), used from `bloody-sunday/` on.
  What the AI readers received was checked afterwards in the log: [bench/AUDIT.md](bench/AUDIT.md).
- `simulated/`: an earlier design using invented events. Stopped after 8 of 16 events were written; it has no results.

Sources: [Titanic Inquiry Project](https://www.titanicinquiry.org/downloads.php); [Report of the Bloody Sunday
Inquiry](https://www.gov.uk/government/publications/report-of-the-bloody-sunday-inquiry), Crown copyright, Open Government
Licence v3.0; [World English Bible](https://ebible.org/web/) (public domain); Livy, Plutarch and the apocryphal letters from
Project Gutenberg and the Internet Archive (details in each protocol); the Moscow trial report of 1936 at the [Marxists
Internet Archive](https://www.marxists.org/history/ussr/government/law/1936/moscow-trials/index.htm); the trial reports of
1937 and 1938 and the US House hearings on Katyn from the Internet Archive.
