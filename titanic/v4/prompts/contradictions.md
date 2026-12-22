The input file holds pairs of statements, A and B. In every pair both speakers claim to have left the same sinking ship
in the same lifeboat. Take each pair on its own, by reading, and give each the same care. You are not told which
statements are honest.

List every contradiction: something in A and something in B about the same matter that do not fit together if both were
in that boat. Look at who was in the boat and in charge, loading and lowering, damage, water, lights and equipment, what
the boat did, what was seen and heard of the ship, and the rescue. Not a contradiction: one leaves something out, is
vaguer, saw it from elsewhere, or speaks of another moment.
Grade each: 2 = both cannot be true; 1 = odd together, but could be reconciled with some effort.

List also every agreement: both report the same specific fact, one that would not be true of every lifeboat that night.

Quote exact words, each in one unbroken stretch. Do not pad either list; both may be empty.
Write JSON to the output path:
{"<pair id>":{"contradictions":[{"a":"...","b":"...","grade":2}],"agreements":[{"a":"...","b":"..."}]}} for every pair.
