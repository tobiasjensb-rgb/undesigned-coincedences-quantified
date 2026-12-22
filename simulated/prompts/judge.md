The input file is a JSON list. Each item has a quote from one account of an event (q), a question it leaves open (question),
and a quote from another person's account of the same event (x). Rate each item on its own:
- fit, 1-5: how specifically x answers the question. 1 = unrelated, 3 = could be relevant but vague, 5 = answers it directly.
- casual, 1-5: how unplanned x looks. 1 = seems written to answer the question, 5 = mentioned in passing for its own reasons.
Some items may not fit at all; use the whole scale. Judge by reading, not with a script.
Write a JSON object to the output path: {"<item id>":[fit,casual], ...} covering every item.
