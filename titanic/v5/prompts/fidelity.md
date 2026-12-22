Each statement in the input file is supposed to say only what one witness said in an old inquiry transcript. The
testimony is in the named files. Check every sentence against that witness's testimony, searching it as needed.

Expected changes, not errors: names, headcounts, boat numbers and times are left out; the sides of the ship are "the low
side" (starboard) and "the high side" (port); the ship is "the Corinth".

Write JSON to the output path, listing only real problems: something the witness did not say, or a change of meaning.
{"<statement id>":[{"quote":"exact words in the statement","testimony":"what the witness said","fix":"replacement for
the quoted words, or empty to delete them"}]} with an empty list where there are none.
