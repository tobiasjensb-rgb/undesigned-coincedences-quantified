# Undesigned coincidences, quantified

An undesigned coincidence is a detail in one account that raises a question, which a different detail in another
account of the same event answers without seeming to intend to. This repository tests whether real accounts contain
more of them than made-up ones.

- `titanic/`: pilot on testimony from the 1912 US Senate inquiry. Start with [`titanic/PROTOCOL.md`](titanic/PROTOCOL.md);
  current scoring rules are in [`titanic/v2`](titanic/v2/PROTOCOL.md) and the main results, on 12 further boats, in
  [`titanic/v3`](titanic/v3/RESULTS.md). [`titanic/v4`](titanic/v4/RESULTS.md) adds contradictions and tests whether a
  combination works better; it did not, and it found that the AI readers were not blind.
  [`titanic/v5`](titanic/v5/RESULTS.md) repeats this with blind readers and tests it on the Lusitania inquiry of 1915. It
  detects stories made with knowledge of each other, not truth. **Start here for the ship results.**
- `bloody-sunday/`: real and false accounts by people, labelled by the Saville report.
  [Results](bloody-sunday/RESULTS.md): false accounts did not look different on these measures.
- `bench/`: one test bench for every event (`bench/bench.py`), used from `bloody-sunday/` on.
- `simulated/`: an earlier design using invented events. Stopped after 8 of 16 events were written; it has no results.

Sources: [Titanic Inquiry Project](https://www.titanicinquiry.org/downloads.php); [Report of the Bloody Sunday
Inquiry](https://www.gov.uk/government/publications/report-of-the-bloody-sunday-inquiry), Crown copyright, Open Government
Licence v3.0.
