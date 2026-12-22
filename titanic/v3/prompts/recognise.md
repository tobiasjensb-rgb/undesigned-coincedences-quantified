The input file holds separate statements by people who left a sinking ship in lifeboats. Some may be real testimony in
disguise and some are invented. For each, say from memory who you think is speaking and which lifeboat they left in.
Use only what you already know: do not search. If you have no idea, leave both empty.

Write JSON to the output path: {"<id>":{"real":true,"speaker":"surname or empty","boat":"boat number, letter, or empty",
"confidence":0}} covering every statement, with confidence from 0 to 100 that the boat is right.
