The input file holds several numbered pairs of accounts. Each pair, A and B, concerns one event. Take each pair on its own.

Find every "undesigned coincidence": a detail in one account that raises a question or is left unexplained there, where the
other account contains a DIFFERENT detail that happens to explain it, without seeming to intend to.
Not enough: both accounts stating the same fact; an explanation already given in the same account; a link that needs facts
found in neither account. There may be none. Do not pad the list. Give every pair the same care.

Also list outright contradictions between A and B as short strings.

Write one JSON object to the output path, one key per pair id:
{"<pair id>":{"coincidences":[{"q_account":"A or B","q_quote":"exact words, one unbroken stretch","question":"what it leaves
open","x_quote":"exact words from the other account, one unbroken stretch"}],"contradictions":["..."]}}
