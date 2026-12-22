The input file holds pairs of statements, A and B. In every pair both speakers claim to have been at the same part of the
same ship when it was torpedoed and sank. Take each pair on its own, by reading, and give each the same care.

List every contradiction: something in A and something in B about the same matter that do not fit together if both were
there. Look at the hit and what followed, how the ship leaned and moved, orders and who gave them, the crew and the
passengers, the boats and their equipment, water, light and noise, how the ship went down, and the rescue. Not a
contradiction: one leaves something out, is vaguer, saw it from elsewhere, or speaks of another moment.
Grade each: 2 = both cannot be true; 1 = odd together, but could be reconciled with some effort.

List also every agreement: both report the same specific fact, one that not everyone on that ship would report.

Quote exact words, each in one unbroken stretch. Do not pad either list; both may be empty.
Write JSON to the output path:
{"<pair id>":{"contradictions":[{"a":"...","b":"...","grade":2}],"agreements":[{"a":"...","b":"..."}]}} for every pair.
