# Runs

Append-only. One row per completed run, added by the instance that did
it, as the last thing before its final commit. This is the answer to
"what has been done" — read it first, every run.

`next.py` parses this table, so keep the columns in the header's order
and keep `dialogue` a bare three-digit id and `role` exactly `propose` or
`adjudicate`. Anything may go in the last column.

If a row is missing but the output file exists, the run crashed after
writing and before logging: say so in `NOTES.md` and add the row.
If a row exists but the output file does not, something is badly wrong;
stop and write it up in `NOTES.md`.

| date | dialogue | role | model | output | in one line |
|---|---|---|---|---|---|
| 2026-08-30 | 001 | propose | Opus 5 | `candidates/001.md` | 12 candidates; two plain factual errors the dialogue endorses late (the lightning word, the creatures' wings) |
| 2026-08-30 | 001 | adjudicate | Opus 5 | `verdicts/001.md` | 4 flags moved, 32 stand; 4 missed candidates added, three of them errors — Rev 4:6 keeps the expanse, ch.10 gives a name not a nature, no priestly age of thirty exists |
| 2026-08-30 | 002 | propose | Opus 5 | `candidates/002.md` | 13 candidates; the model's own retraction about *goyim* is the error, and the handover note carries it forward stripped of its rescue |
| 2026-08-30 | 002 | adjudicate | Opus 5 | `verdicts/002.md` | 8 flags moved, 37 stand; 4 missed candidates, 3 of them errors — the dialogue resolves at T020 a tension it says twice the text leaves open, its collective claim drifts under restatement, and nobody checks the textual variant the whole *goyim* controversy rests on |
| 2026-08-30 | 003 | propose | Opus 5 | `candidates/003.md` | 13 candidates; the dialogue sets a guard against generalising and then walks round it with Revelation, and the 390-year chronology survives for a reason nobody in it gives |
| 2026-08-31 | 003 | adjudicate | Opus 5 | `verdicts/003.md` | 3 flags moved, 10 stand; 4 missed candidates, 3 of them errors — Isaiah 7 has no exile in it, the book contradicts the dialogue's flattest "falsification" at 18:21 and 33:11, and the hair in 5:1 is the prophet's own head |
