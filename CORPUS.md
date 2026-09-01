# The corpus

Thirty dialogues on the book of Ezekiel between one human reader,
**Marshwiggle**, and a succession of Claude models, June 2025 to July
2026. They are in `dialogues/`, read-only, one file per dialogue, every
turn marked `[TNNN]`. Read the ones you are assigned whole.

## Facts you need before you read

- **Dialogue IDs are sequence positions, not chapter numbers.** `009` is
  Ezekiel 15. Use the table below.
- **The chapter sequence has holes and they are not errors.** The corpus
  covers 27 chapters of Ezekiel 1–48: 1, 2, 4, 5, 6, 7, 12, 13, 15–26/27,
  28–34. Nothing is missing that was supposed to be there.
- **`022` is one dialogue on two chapters**, 26 and 27.
- **Four chapters have two dialogues each** — 21 (`015`, `016`), 24
  (`019`, `020`), 29 (`024`, `025`). Any per-chapter grouping must expect
  duplicates.
- **Every dialogue ends with a message to the next instance.** The last
  turn is the model addressing whatever model reads next: what it got
  wrong, what to watch for, what it could only articulate. Call it the
  herald message. It is part of the dialogue file, but it is also, in
  the corpus owner's practice, a document that travels forward.
- **Opening turns often point at material that is not in the file.**
  Marshwiggle frequently opens with "try reading what the previous
  instance of Claude said about chapters X and Y" — meaning the herald
  messages of the earlier dialogues, which he supplied as project
  knowledge alongside the prompt. `023` points back to `022`; `019` and
  `020` point back to `017` and `018`; `024` and `025` point back across
  `021`–`023`. The referenced text is recoverable: it is the closing
  turn of the dialogue on that chapter. When a dialogue's second turn
  starts by summarising something you cannot find in the prompt, this is
  why, and you should go read it before concluding the model invented
  it.
- **The paired dialogues were written concurrently, not in sequence.**
  This is inherited from earlier work on this corpus and has not been
  re-verified here, but it matters: within a pair, an idea can travel
  from one model, through Marshwiggle's next turn, into the other
  conversation. **So agreement between the two halves of a pair is not
  independent convergence.** If you find the same claim in `015` and
  `016`, do not treat the second as confirming the first.

## The table

| id | chapter | model | date | turns | words |
|---|---|---|---|---|---|
| 001 | 01 | opus | 2025-06-06 | 44 | 7,190 |
| 002 | 02 | opus | 2025-06-08 | 29 | 4,532 |
| 003 | 04 | opus | 2025-06-17 | 46 | 9,527 |
| 004 | 05 | opus | 2025-06-19 | 46 | 7,801 |
| 005 | 06 | opus | 2025-06-20 | 54 | 7,905 |
| 006 | 07 | opus | 2025-06-21 | 24 | 5,022 |
| 007 | 12 | opus | 2025-07-04 | 50 | 8,441 |
| 008 | 13 | opus | 2025-07-08 | 24 | 6,990 |
| 009 | 15 | opus | 2025-08-23 | 28 | 6,243 |
| 010 | 16 | opus | 2025-08-28 | 62 | 16,692 |
| 011 | 17 | opus | 2025-09-03 | 30 | 12,044 |
| 012 | 18 | opus | 2025-09-06 | 36 | 15,275 |
| 013 | 19 | opus | 2025-09-13 | 38 | 12,710 |
| 014 | 20 | opus | 2025-09-22 | 42 | 16,317 |
| 015 | 21 | opus | 2025-10-09 | 36 | 11,013 |
| 016 | 21 | sonnet | 2025-10-11 | 30 | 10,991 |
| 017 | 22 | sonnet-4.5 | 2025-10-17 | 42 | 14,523 |
| 018 | 23 | sonnet | 2025-11-01 | 44 | 15,350 |
| 019 | 24 | sonnet | 2025-12-02 | 30 | 12,281 |
| 020 | 24 | opus | 2025-12-03 | 22 | 20,365 |
| 021 | 25 | opus | 2025-12-16 | 28 | 7,482 |
| 022 | 26–27 | opus | 2025-12-26 | 24 | 11,915 |
| 023 | 28 | opus | 2026-02-05 | 26 | 22,626 |
| 024 | 29 | opus-4.6 | 2026-03-11 | 28 | 24,241 |
| 025 | 29 | opus-4.5 | 2026-04-04 | 32 | 11,494 |
| 026 | 30 | opus-4.6 | 2026-04-16 | 40 | 30,942 |
| 027 | 31 | opus | 2026-04-23 | 42 | 25,815 |
| 028 | 32 | fable-5 | 2026-07-04 | 34 | 20,574 |
| 029 | 33 | fable | 2026-07-11 | 18 | 9,792 |
| 030 | 34 | fable | undated | 26 | 12,054 |

Model and date come from the filenames, which the corpus owner wrote.
`018`, `030` and a few others were less certainly attributed in earlier
work; where a model or date matters to a verdict, say that you are
relying on the filename.
