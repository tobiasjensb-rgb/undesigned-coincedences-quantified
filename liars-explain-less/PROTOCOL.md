# Do people who lie explain each other's details less?

Written before any statement was prepared or read. The Bloody Sunday and Moscow 1936 runs both failed their predictions, but
seen together they gave one lead: pairs of people who lied answered 14% of each other's loose ends (13 pairs), pairs of
real witnesses 24% (14 pairs). That grouping was made after seeing the numbers. Here the lead is tested once, on material
that has not been used, with the rule fixed in advance.

## Material

All are word-for-word records of hearings with questions and answers, so the two groups are alike in form.

**Lies: the show trials of January 1937 and March 1938.** Accused and witnesses confess to crimes that did not happen. The
Soviet Supreme Court reversed the convictions in 1988 (except Yagoda's). One detail is known to be impossible: Pyatakov's flight to Oslo
in December 1935, when no foreign plane landed there. Pairs who confess to the same event:

| Pair | Event |
|---|---|
| F1 Pyatakov, Bukhartsev | the flight to Oslo |
| F2 Radek, Romm | letters to and from Trotsky |
| F3 Shestov, Arnold | the staged car accident |
| F4 Drobnis, Norkin | sabotage at the Kemerovo works |
| F5 Knyazev, Turok | train wrecks for Japan |
| F6 Hrasche, Pushin | papers for a German agent |
| F7 Bulanov, Yagoda | murders by poison |
| F8 Kazakov, Levin | the killing of Menzhinsky |
| F9 Kryuchkov, Pletnev | the killing of Gorky |
| F10 Bessonov, Krestinsky | the meeting with Trotsky in Meran |

**Real: the hearings of the US House committee on the Katyn massacre, 1952.** Its main finding was confirmed by Moscow in 1990.

| Pair | Event |
|---|---|
| R1 Stewart, Van Vliet | prisoners of war taken to see the graves, 1943 |
| R2 Tramsen, Naville; R3 Orsos, Palmieri | the doctors' commission, 1943 |
| R4 Goetel, Kawecki | the first Polish delegation, 1943 |
| R5 Bedenk, Ahrens; R6 Eichborn, Oberhaeuser | the regimental staff in the country house, 1941 to 1943 |
| R7 Mlynarski, Czapski | the camp at Starobelsk |
| R8 Furtek, Witness B; R10 Grobicki, Felsztyn | the camp at Kozelsk |
| R9 Pfeiffer, Vogelpoth | guarding and opening the graves, 1943 |

Each person is used once. A script (`passages.py`) picks per witness the 2,000 words in which they speak most about the
event. Four agents turn these into statements, each getting half real and half false witnesses and never both of a pair.

## Prediction and mark

One measure, one prediction: **real pairs answer a larger share of each other's loose ends than lying pairs.** It holds if
the real pair wins at least 75% of comparisons, and the 95% interval stays above 50%. One reading, no second try. If it
fails, the lead is dropped.

## Known problems

- Witnesses in 1952 could have read about Katyn or heard each other. That can raise their score.
- Some real pairs shared a camp or a house, not one moment. So do some false pairs.
- The false accounts were fitted to each other by the prosecution. The lead says that this shows as less explaining, not more.
- The AI may recognise the trials or Katyn, although names, places and dates are taken out.

## Sources

Report of Court Proceedings in the Case of the Anti-Soviet Trotskyite Centre (Moscow 1937) and in the Case of the
Anti-Soviet "Bloc of Rights and Trotskyites" (Moscow 1938); The Katyn Forest Massacre: Hearings, 82nd Congress (Washington
1951-1952), parts 1 to 5. All from the Internet Archive. A set of false Soviet witnesses on Katyn (Burdenko commission, 1944) was
looked at first and left out: only three pairs were long enough.

## Amendment, before any reading

Yagoda's statement came out at 50 words: the stretch picked for him held little of his own. As on Bloody Sunday, statements
under 120 words are not used, so pair F7 is dropped. Keeping it would have favoured the prediction. That leaves 9 pairs
of lies and 10 real pairs. All other statements have 255 to 330 words.
