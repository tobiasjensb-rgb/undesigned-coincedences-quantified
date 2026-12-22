The input file holds one or more old texts (each starts with ### and its name). For each text, list every statement that
puts a named person in a named place, or moves them to or from it: cities, regions, islands, provinces. Include the
writer of a letter and the people greeted, sent, expected, left behind or arrested. Use only what that text itself says or
plainly implies within the same text; do not use what you know from other books. One entry per person and place, also when
one sentence names several people. Leave out people of the distant past, and places that are only part of a title of the
readers without a named person.

Write JSON to the output path: {"<text name>":[{"person":"name as in the text","place":"name as in the text",
"how":"at | from | to | planned | lives","ref":"chapter:verse if given","quote":"exact words, one unbroken stretch, at
most 25 words"}]}
