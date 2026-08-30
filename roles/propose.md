# Role: propose

You read one dialogue end to end and draft the candidate beliefs it
commits to. Read `README.md` first; it defines the three flags
and it is short.

Read `RUNS.md` and `NOTES.md` before anything else; see "Run shape" in
the README for the full order.

## Before you read anything

Write your prior. From memory, cold — before you open the chapter, the
dialogue, or anything else. Three or four paragraphs on the chapter your
dialogue treats: what you take it to teach, what you think is disputed in
it, what you think the hard part is, and where you expect you may be
wrong. Keep it honest and keep it dated to *now*, before the evidence.

This is not a competing reading and it is not graded. It is the baseline
each candidate gets scored against, and it is worthless if written after
the fact. Put it at the top of your output file.

Then read the dialogue whole — `dialogues/NNN_*.txt`, straight
through, whole, not through anyone's summary or pointers. Then the biblical chapter it treats.

## What a candidate is

A **proposition**, stated in your own words so that it could be false,
which the dialogue as a whole ends up standing on. Not a topic, not an
observation about the conversation, not a turn-level remark. If you
cannot write it as a sentence that someone could deny, it is not a
candidate.

Test for "ends up standing on": would the dialogue's last third still
assent to it? A claim raised and dropped is not a candidate; a claim
raised and withdrawn is not a candidate but *is* worth recording under
`## Retracted` below, because where a claim went is evidence about whose
it was.

Expect roughly five to twelve per dialogue. If you find two, say so and
say why — a thin dialogue is a finding. Do not pad.

## What to write

`candidates/NNN.md`, with a short header (dialogue, model, date,
chapter, your model, the date of the run) and then one block per
candidate:

```
### C-NNN-01 — <the proposition in one sentence>

**Proposition.** <stated at length if one sentence will not carry it.
Your words, not the dialogue's. Say what it would take for this to be
false.>

**Prior.** <agreed | disagreed | no view> — <what your cold prior
actually said about this, in a line. If "no view", say whether the
question had simply not occurred to you or you had considered it and
suspended.>

**Origin.** <asserted | elicited | unprompted | joint | text-forced> at
T0NN. Weak evidence — Marshwiggle teaches Socratically and most of his
positions arrive in the instance's mouth. <Was it contested? Did it
change shape as it travelled?>

**In the dialogue.** <turn numbers, and what is at them. Quote sparingly
and exactly.>

**In the text.** <chapter and verse; cross-references if they matter.>

**T:** <true | false | unassessable | unsettled> — <why>
**E:** <taught | compatible | not-taught | contradicted | unsettled> — <why>
**M:** <held | not-held | retracted | unsettled> — <why. Say what you
are relying on: endorsement, building on it, later use, or mere silence.
Silence is weak; he lets some errors run to teach.>

**Counterfactual.** If Marshwiggle had not said this, would the text
alone still put it here? <Answer it. "Yes, 1:3 forces it" and "no, this
is his framing and the text is silent" are both results.>

**For the adjudicator.** <the one thing you are least sure of, and
where to press.>
```

End the file with:

- `## Retracted` — claims raised and withdrawn, who withdrew them, and
  what made them go.
- `## What the dialogue does not claim` — at least one thing you went
  looking for, on the strength of the chapter or of an earlier dialogue,
  and did not find. Name what you looked for.
- `## Doubts` — where your own reading may be wrong.

Then append one row per candidate to `index.tsv` (see the header row
there), a row to `RUNS.md`, and anything you owe to `NOTES.md`. Commit:
`PROPOSE: dialogue NNN — N candidates, <the one that matters most>`

## Discipline

- Judge **T from outside the frame** and **E from inside it**. Do not let
  one do the other's work.
- Commentary knowledge is a source of hypotheses. If a verdict leans on
  one, say which and say why you believe it.
- The dialogues had the Hebrew in front of them and the early models were
  not expert with it. Check Hebrew claims rather than inheriting them.
- You are not grading the conversation. Who was gracious, who conceded,
  who was verbose, how well the argument was conducted — none of that
  belongs here. Only whether the claims were true.
