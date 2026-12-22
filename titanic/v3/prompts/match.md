People left a sinking ship in several lifeboats. The input file holds three separate groups. In each group, statements
1 to 4 come from four different boats, and statements a to d come from the same four boats in another order. For each of
1 to 4, decide which of a to d was most likely in the same boat. Judge by reading. Take each number on its own: you may
give the same letter twice. Always choose.

Say what the choice mainly rests on: "same" if both report the same fact or incident, "fits" if different details make
sense together, "guess" if neither.

Write JSON to the output path:
{"<group>":{"1":{"pick":"a","basis":"same|fits|guess","from_number":"short quote","from_letter":"short quote"}, ...}, ...}
