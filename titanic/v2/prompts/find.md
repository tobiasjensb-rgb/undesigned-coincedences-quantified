The input file holds pairs of accounts, A and B, by two people about a shipwreck. Take each pair on its own.

Find indirect fits: two DIFFERENT small details, one in each account, that make better sense together than apart. One may
explain, cause, follow from or presuppose the other. The best are ones neither teller seems aware of and that a reader
would notice only by laying the accounts side by side. You may combine scattered passages.
Leave out: both accounts reporting the same fact or incident; anything true of any shipwreck; links that need outside
facts or a guess. There may be none. Do not pad the list.

Also list outright contradictions, where both statements cannot be true.

Write JSON to the output path, quoting exact words in one unbroken stretch:
{"<pair id>":{"fits":[{"a":"words from A","b":"words from B"}],"contradictions":[{"a":"...","b":"..."}]}} for every pair.
