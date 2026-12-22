The input file holds numbered STATEMENTS by survivors of one shipwreck, then LINKS. A link is a detail P from one account
and a detail Q from another that seem to fit together.

For each link, go through all the statements and list the ids of every one containing a detail that would fit with P at
least as well as Q does. Then do the same the other way round: statements with a detail that would fit with Q at least
as well as P does. Count the statement that P or Q itself comes from if it is there. Judge by meaning, by reading, not
with a script. Be fair in both directions: neither stretch a match nor miss an ordinary one.

Write JSON to the output path: {"<link id>":{"fits_p":["..."],"fits_q":["..."]}} covering every link.
