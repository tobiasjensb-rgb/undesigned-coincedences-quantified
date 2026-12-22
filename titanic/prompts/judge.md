The input file is a JSON list. Each item has a quote from one person's account (q), a question it leaves open (question)
and a quote from another person's account (x). Judge each item on its own by reading, not with a script:
- reject: true if x only restates the same fact as q, or if x answers the question only with a guess or outside facts.
- fit, 1-5: how specifically x answers the question. 1 = unrelated, 3 = could be relevant but vague, 5 = answers directly.
- casual, 1-5: how unplanned x looks. 1 = seems written to answer the question, 5 = mentioned in passing for its own reasons.
Many items may not fit; use the whole scale.
Write JSON to the output path: {"<item id>":[reject,fit,casual], ...} covering every item.
