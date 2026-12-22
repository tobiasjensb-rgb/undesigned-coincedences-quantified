The input file holds pairs of statements by two people from the same lifeboat. In each pair, change B in one place so
that it plainly contradicts one specific detail in A: both could no longer be true. Pick an ordinary detail, not the
most striking one, and change as few words as possible. Everything else in B stays exactly as it is. Vary the kind of
detail from pair to pair.

Write two files. First output path, with no other text: every altered B as
=== <pair id>
<statement>
Second output path, JSON: {"<pair id>":{"a":"exact words in A","b":"the changed words in B"}}
