## Session 1 — tokens

A token is not a word. There is a fixed list of ~100k pieces.
The tokenizer reads left to right and grabs the longest piece in the
list, then carries on. It never invents a piece.

Same question, four ways (cl100k_base):
  "What is the syllabus?"        6   <- 'syll' + 'abus'
  full question (12 words)       14  (my guess: 12)
  "sylabus" (typo)               7   <- FEWER letters, MORE tokens
  "WHAT IS THE SYLLABUS?"        8   <- same letters, +33%

Surprised me: the typo cost more. Length in characters tells you
nothing about cost.
Why caps cost more: WHAT/IS/THE survive as one piece each, but
SYLLABUS shatters into SY+LL+AB+US. Common words survive caps,
rare words don't.
Open thread: typo -> different tokens -> different embedding ->
worse search. Comes back in Week 3.


## Session 1 — embeddings

model.encode() turns a sentence into 384 numbers = its address on a
map of meaning. Similar meaning -> close dots.

  "What topics are in Data Structures?"
  vs "Course content: Unit 1 covers Arrays..."   0.479   (zero shared words)
  vs "Last date for exam fee payment..."        -0.044

How does it know? The training is already baked into the 90MB file.
It knows general English. It knows NOTHING about JU. That gap is why
I need RAG.

Don't trust absolute scores - compare them against each other.
Changing the embedding model later = re-embed everything.