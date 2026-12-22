# Bloody Sunday, 1972: real and false accounts by people

Written before the report's volumes were opened. All earlier false accounts were written by AI. This test asks whether
people who gave false accounts of one incident are also "too neat", as AI writers who knew each other's story were.

## Source and labels

The Report of the Bloody Sunday Inquiry (Saville, 2010), published on gov.uk under the Open Government Licence. It quotes
many statements made in 1972 and says which it accepts. The labels are the report's findings, not ours:

- **False**: the report says of this witness's account of this incident that it was false, knowingly untrue, or rejected
  as something that did not happen. Its principal conclusions (chapter 3) do so for, among others, Corporal A and
  Private B (3.86), Private Q (3.98), Sergeant O, Private R and Private S (3.99), Lance Corporal F (3.101, 3.113),
  Corporal P, Lance Corporal J and Corporal E (3.102), Private U (3.103) and Private G (3.110). 3.82 says that many
  soldiers "have knowingly put forward false accounts in order to seek to justify their firing".
- **Accepted**: the report relies on the witness's account of this incident for what happened.
- Anyone else is left out, also when the report doubts an account without rejecting it.

The report's finding is not a criminal verdict. Soldiers appear only under the report's ciphers, civilians only under a
code, and nobody is identified beyond what the report itself says in the cited paragraph.

## Pairs

Two people about the same incident, each person used in one same-incident pair:

| Type | First | Second |
|---|---|---|
| accepted civilians | accepted civilian | accepted civilian |
| accepted soldiers | accepted soldier | accepted soldier |
| false | soldier, false | soldier, false |
| mixed | accepted civilian | soldier, false |

The accepted soldiers matter most as a comparison, because soldiers and civilians differ in job, view and way of being
questioned. For each of the first three types there are as many pairs from different incidents, by rotating the second.

Only the witness's own words quoted in the report are used, from 1972 where there is a choice. Pairs are chosen by incident
and label, and written down with paragraph numbers, before any statement is prepared or read. Each account becomes a
first-person statement of up to 330 words in plain style, without names, ranks, places or times, and is checked against
the quoted text by a second reader. If quoted text is too short for 120 words, the witness is left out.

## Measures and marks

- **Main: loose ends answered**, the share of each other's unexplained details that the other account answers.
  Prediction from the ships: false pairs score higher than accepted pairs.
- **Second: clash share**, contradictions divided by contradictions plus agreements. Prediction: lower for false pairs.

Each prediction passes if it holds in at least 75% of comparisons with accepted pairs of both kinds together, with a 95%
interval above 50%, and in at least 60% against accepted soldiers alone. Prompts and scoring are those of
`titanic/v5`, adapted only in the sentence that describes the event. Opus reads; Haiku repeats the contradictions.

With fewer than 6 false pairs or 6 accepted pairs the result is reported as description only.

## Blinding

As in `titanic/v5`: neutral folder names, and an agent without a task is asked before and after what it was handed.

## Known problems

- The soldiers' first statements were taken by the same military police, which can make them alike without any
  agreement between the soldiers.
- The report quotes what matters to its argument, so accounts it rejects may be quoted for the parts that conflict.
- A false account can be true in most details. The label concerns the shooting it describes.
- The AI may know the report.
