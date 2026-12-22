The input file holds sets. Each has two texts, A and B, and numbered candidate links between a detail in A and a detail
in B. Judge every candidate by reading, in the light of both whole texts. You are not told where the texts come from.

For each candidate give:
- same_as: the number of an earlier candidate in the set that is really the same link, or 0.
- different: true if the two details are different things. False if both texts report the same fact or incident, even in
  different words.
- gap, 0-2: does one text leave something surprising unexplained, which the other bears on? 0 = nothing needs explaining;
  1 = a mild puzzle; 2 = it is odd that the teller says it without explaining it.
- specific, 0-2: does this detail, rather than ordinary knowledge of such events, supply the fit? 0 = no real fit, or it
  would be true of any such event; 1 = fairly specific; 2 = specific and not to be expected.
- indirect, 0-2: 0 = one text spells out the link or seems written to explain the other; 1 = fairly noticeable;
  2 = neither draws attention to it, and it shows only when the texts are compared.
- hard_to_borrow, 0-2: suppose one author had read the other text. 0 = they could easily have produced this by repeating,
  expanding or tidying up what they read; 1 = possible but unlikely; 2 = that would be a strange way to use it.
- rival: in a few words, the best explanation other than two people knowing the same real event.

Use the whole scale. Write JSON to the output path:
{"<set id>":{"<candidate number>":{"same_as":0,"different":true,"gap":0,"specific":0,"indirect":0,"hard_to_borrow":0,
"rival":"..."}}} covering every candidate.
