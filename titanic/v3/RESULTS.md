# Version 3 results: twelve unused lifeboats

Rules in PROTOCOL.md, full numbers in results.json, `python3 run.py score` recomputes them. 24 real statements were
checked sentence by sentence against the transcript by a second reader; two errors were found and fixed before testing.

**Correction, 22 December 2026:** the readers cannot be called blind. Version 4 found that the system starting them copies
in the project owner's messages, which say that real and made-up accounts are compared. What these readers saw was not
recorded.

| Check | Same boat | Different boats | Separate | Second author read the first | Planted |
|---|---|---|---|---|---|
| Counted links per pair | 0.54 | 0.13 | 0.08 | 0 | 4.0 |
| Same, weighted by rarity (bits) | 1.1 | 0.3 | 0.2 | 0 | 12.2 |
| Loose ends answered, Opus | 23% | 7% | 5% | 41% | 49% |
| Loose ends answered, Haiku | 17% | 9% | 5% | 35% | 30% |
| Contradictions per pair | 0.83 | 0 | 0.17 | 0 | 0 |

## Against the pass marks

- **A. Matching: void for Opus, 92% for Haiku.** Opus matched 72 of 72, but it also named the boat of all 24 real
  witnesses from memory, so this shows nothing. Haiku placed none of the 24 and still matched 66 of 72 (interval 83% to
  99%, chance 25%). For invented pairs it got 7 of 24. By Haiku's own account 62 of the 72 picks rested on the same fact
  in both statements and 9 on different details that fit. A script that only compares uncommon words got 62%, and 100%
  for pairs where the second author had read the first. The Haiku and script checks were added after the Opus result.
- **B. Links: just below the mark.** A same-boat pair outscores a different-boats pair 69% of the time and a separately
  invented pair 71% (mark 75%). It outscores a pair where the second author read the first 75% of the time, which partly
  follows from the rule against borrowable links. It never outscores a planted pair. Six of the 12 same-boat pairs had
  no counted link. Weighting by rarity did not help: 68%, 72%, 75% and 0%.
- **C. Too neat: passed with Opus, half passed with Haiku.** With Opus, pairs written after reading the first statement
  answer more loose ends than same-boat pairs 86% of the time (68% to 100%), planted pairs 91% (80% to 99%). With Haiku
  the figures are 88% (67% to 100%), which passes, and 74% (50% to 92%), which narrowly does not.
- **D. Broken links: passed, on few cases.** Changing the key detail left 1 of 7 real links counted; unchanged, 5 of 7
  were counted again.

Judges agreed on 94% of 301 candidates. Placebos counted 1.3% of the time, candidates 32%.

## Reading

Real pairs sit in the middle. They answer more of each other's loose ends than unconnected accounts and fewer than
accounts written with the other in hand, and they are the ones that contradict each other. Strict undesigned
coincidences are real but rare, and a forger who sets out to plant them produces far more. So the number of
coincidences alone cannot show that accounts are genuine.

## Limits

Twelve boats, one event, one set of AI-written fakes. Opus recognised the witnesses, so the links and Opus's loose ends
were judged by a reader that was not blind to which accounts were real. Not naming a witness does not prove that Haiku
remembered nothing. The "middle" pattern was seen in the pilot and tested here, but the contradictions were not part of
a pass mark.

## False survivor stories by people

Encyclopedia Titanica's page "Unlisted Titanic Passengers and Crew" lists more than 30 false or unverified claimants
with newspaper sources, for example Catherine Hancock (Bournemouth Graphic, 10 May 1912) and James Allen (Sunderland
Daily Echo, 10 July 1912). Most are short reports in the third person that name no lifeboat, and each was made up alone.
They cannot form pairs about one boat, so they were not used. No published set was found in which several people
invented the same event.
