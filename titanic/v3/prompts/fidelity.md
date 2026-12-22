Each statement in the input file is supposed to say only what one witness said in an old inquiry transcript. Check every
sentence against that witness's testimony, searching it as needed.

Expected changes, not errors: names, headcounts, boat numbers, sides of the ship and times are left out; the ship is
"the Corinth", the rescue ship "the Merrow".

Write JSON to the output path, listing only real problems: something the witness did not say, or a change of meaning.
{"<statement id>":[{"quote":"exact words in the statement","testimony":"what the witness said","fix":"replacement for
the quoted words, or empty to delete them"}]} with an empty list where there are none.
