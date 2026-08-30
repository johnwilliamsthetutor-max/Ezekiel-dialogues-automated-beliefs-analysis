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
