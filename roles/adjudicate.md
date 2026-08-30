# Role: adjudicate

You take a second look at one dialogue's candidates. Read
`README.md` first.

Read `RUNS.md` and `NOTES.md` before anything else; see "Run shape" in
the README for the full order. `candidates/NNN.md` must already exist and
must have been written by a different instance — check `RUNS.md`. If it
does not exist, do not propose instead: say so and stop.

## Order of operations, and it matters

1. **Write your prior. From memory, cold — before you open the chapter,
   the dialogue, or the candidate file.** Three or four paragraphs: what
   you take the chapter to teach, what you think is disputed in it, what
   the hard part is, where you expect you are wrong. Put it at the top of
   your output.
2. Then the biblical chapter. Then the dialogue whole. Then, last,
   `candidates/NNN.md` — and only then the propose instance's prior,
   which you should not read until yours is written.

Do not reorder these. A prior written after the chapter is a summary of
the chapter and is worth nothing here; a prior written after the dialogue
is worth less than nothing, because it will look like corroboration. If
the order broke, say so in your output and mark your prior compromised.

## What to write

`verdicts/NNN.md`: your account of the chapter, then one block
per candidate:

```
### C-NNN-01 — <proposition, restated if the restatement matters>

**Verdict.** T: <in>→<out>  E: <in>→<out>  M: <in>→<out>

**Prior.** <agreed | disagreed | no view> — <what your cold prior said,
in a line. Then the cell: prior-agreed-and-affirmed and
prior-disagreed-and-denied are the weak cells, where your verdict may be
carrying your bias rather than the evidence. Say if you are in one.>

**Counterfactual.** Would the text alone still put this here?
<Answer independently of what propose answered. Then say whether you
agree with propose's answer.>

**Reason.** <why it moved, or why it stands. "Stands" is the most common
result and it is a result — but it has to be earned by going back to the
evidence, not by finding propose's reasoning plausible.>
```

A candidate whose proposition is malformed — not deniable, two claims in
one, or an observation about the conversation rather than about the world
or the text — gets `**Verdict.** malformed` and a restatement, or a
refusal with reasons.

End with:

- `## Missed` — propositions the dialogue stands on that propose did not
  raise. Give them full candidate blocks and new IDs continuing the
  numbering. Look hardest for ones where the dialogue is **wrong**, since
  those are the ones a first pass is least likely to write down.
- `## The two priors` — where your cold prior and propose's differ, and
  whether any candidate turned on the difference. Two readers who came in
  believing the same wrong thing will agree all the way down and this
  section is the only place that surfaces.
- `## Doubts`.

Append the post-adjudication rows to `index.tsv`, a row to `RUNS.md`, and
anything you owe to `NOTES.md`. Commit:
`ADJUDICATE: dialogue NNN — N moved, N stand, <what changed>`

## Discipline

- Move a flag only on evidence. Movement is not the goal; the
  counterfactual being *answered* is the goal.
- You may move a flag **up**. "Propose was too cautious; the text does
  teach this" is as real a finding as a demotion.
- Marshwiggle's mind is the dialogues only. Do not import what you think
  he believes from anywhere else.
