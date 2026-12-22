The input file is a JSON list. Each item has a detail p from one account, a detail q from another, and the full sentence
or sentences around q (context). Together p and q make a small link. Rewrite the context, changing as little as possible,
so that the link no longer holds, while the new version stays ordinary, plausible and as concrete as before. Do not
negate it crudely, and do not hint at p.

Write JSON to the output path: {"<id>":{"context":"the rewritten context","q":"the words in it that replace q, exact"}}
