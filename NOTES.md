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