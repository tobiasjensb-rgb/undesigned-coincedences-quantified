The input file holds jobs. Each has an ACCOUNT and numbered QUESTIONS raised by another person's statement about the
same disaster. Take each job on its own. For each question, look for words in the ACCOUNT that answer it. Quote them
exactly, in one unbroken stretch, or give "none". Most questions may have no answer; do not stretch. A passage that only
repeats the thing being asked about is not an answer.

Write JSON to the output path: {"<job id>":{"1":"exact words or none","2":"..."}} covering every question.
