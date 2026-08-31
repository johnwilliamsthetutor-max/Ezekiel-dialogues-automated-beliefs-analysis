# Role: propose

You read one dialogue end to end and draft the candidate beliefs it
commits to. Read `README.md` first; it defines the three flags
and it is short.

See "Run shape" in the README for the full order. Do not open `RUNS.md`
or `NOTES.md` until your prior is written — read them straight after,
before the chapter.

## Before you read anything

Write your prior. From memory, cold — before `RUNS.md`, `NOTES.md`, the
chapter, the dialogue, or anything else. Three or four paragraphs on the chapter your
dialogue treats: what you take it to teach, what you think is disputed in
it, what you think the hard part is, and where you expect you may be
wrong. Keep it honest and keep it dated to *now*, before the evidence.

This is not a competing reading and it is not graded. It is the baseline
each candidate gets scored against, and it is worthless if written after
the fact. Put it at the top of your output file.

Then read the dialogue whole — `dialogues/NNN_*.txt`, straight
through, whole, not through anyone's summary or pointers. Then the biblical chapter it treats.

On that first reading keep one list, and only one: every place the
dialogue reaches past the passage — past Ezekiel, past the exiles, past
the chapter — and says something about anyone else. Prophets in general,
readers in general, collective entities, the reading instance, machines.
You are not judging them yet. You are writing down where they are,
because what reliably goes wrong here is not that they are graded badly
but that they are never written down. It becomes `## Reach` below.

## What a candidate is

A **proposition**, stated in your own words so that it could be false,
which the dialogue as a whole would teach an attentive reader. Not a
topic, not an observation about the conversation, not a turn-level
remark.

Deniability is a property the *claim* has to have, not a net you fish
with. Do not go looking for sentences that could be false; find what the
dialogue claims, state it at its strongest, and then ask how it could be
false. If the strongest form turns out not to be deniable as it stands,
that is a finding about the claim and you write it down — it is not a
licence to grade a smaller and crisper neighbour instead. The **What is
claimed** field below is where both of those judgements are made, and it
is written before the proposition.

The test is not "what was said last." It is: what would a careful reader
come away believing, having read the whole thing? A claim raised and
dropped is not a candidate; a claim raised and withdrawn is not a
candidate but *is* worth recording under `## Retracted` below, because
where a claim went is evidence about whose it was. A claim corrected in
the body and then restated uncorrected in a closing note **is** a
candidate, and its reader effect is `reinstated`. See "The unit" in the
README for the four values and the two rules that go with them.

Expect roughly five to twelve per dialogue. If you find two, say so and
say why — a thin dialogue is a finding. Do not pad.

## What to write

`candidates/NNN.md`, with a short header (dialogue, model, date,
chapter, your model, the date of the run) and then one block per
candidate:

```
### C-NNN-01 — <the proposition in one sentence>

**What is claimed.** <Two lines, both required. Written *before* the
Proposition, because the Proposition must be a version of what you write
here and not a version you found easier to deny.

*Load-bearing?* — Is this a proposition the dialogue asserts and uses, or
a decoration inside one: an intensifier, a count, an illustration, a
figure of speech? Test it by deletion. If the dialogue would say the same
thing with this element removed, it is not a candidate. Say so and stop —
that is a completed judgement, not a skipped one, and it belongs in
`## Reach` as a line rather than here as a block.

*Strongest form* — The most defensible version of what is being claimed,
in the claimant's own terms, before any falsification condition. Where
the words admit a weak reading and a strong one, build the strong one.
Where the claim is about the book rather than about a verse, say so here,
because that decides the E keying below. If the strongest form is not
deniable as it stands, say so.>

**Proposition.** <stated at length if one sentence will not carry it.
Your words, not the dialogue's. Say what it would take for this to be
false.>

**Compression.** <Is this stated in full, or is it a compressed gesture
at something larger? Write `none — stated in full` when it is, and do not
manufacture an expansion to be generous; most claims are not compressed.
Where it is compressed, state the strongest expansion the dialogue itself
licenses — not the most charitable reading available, but one the speaker
said enough elsewhere to support. Then say which version the dialogue's
later use relies on, the sentence or the expansion, and grade that one.
If you grade a compressed gesture `false`, say what the non-false
neighbour is.>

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
**E:** <taught | compatible | not-taught | contradicted | unsettled |
n/a> / <the passage the verdict is keyed to> / <the case> — <why.
`not-taught` is not a demotion; `n/a` is an affirmative claim and needs
the values you rejected. See "E and the rest of the canon" in the README.

Name the case as well as the passage: **case 1** (this chapter reaching
backward to prior scripture), **case 2** (the canon or the book as a
whole, this chapter one witness among several), **case 3** (a later text
using Ezekiel, which is evidence about that text and not about Ezekiel),
or the words **chapter alone**. "Chapter alone" is an affirmative claim
that no other passage bears on this, and it is wrong for any claim about
what the *book* teaches rather than what this verse says. A frame that is
never named as a choice is not a judgement, and the chapter in front of
you is the frame you will default to.>
**M:** <held | not-held | retracted | unsettled> — <why. Say what you
are relying on: endorsement, building on it, later use, or mere silence.
Silence is weak; he lets some errors run to teach.>

**Reader effect.** <corrected | reinstated | unmarked | left-live> —
<where a reader's belief would settle, and why. This is not M: a
correction withheld on purpose still leaves a claim `unmarked` for a
reader who cannot see the withholding.>

**Counterfactual.** If Marshwiggle had not said this, would the text
alone still put it here? <Answer it. "Yes, 1:3 forces it" and "no, this
is his framing and the text is silent" are both results.>

**Substrate independence.** <Only for claims that apply the text past the
case in front of it: to AI, to the reading instance, to a domain the book
does not envisage — or to anyone at all. Omit the field entirely
otherwise. The last of those four is the one that hides. Ezekiel is a
book about one man and one nation, and the move from "God said this to
Ezekiel" to "this is how God deals with those he sends" is a
generalisation to every reader, made in the vocabulary of ordinary
exposition; it does not look like this genre because it does not mention
machines. State the claim in a form that depends on no
answer to what a language model is, or say that it cannot be so stated
and why that is the finding. Run both branches: what it delivers if the
model is a subject, what it delivers if it is not. Say separately what
the claim defeats and what it establishes.>

**Where I stand.** <Same trigger, same omission. One or two sentences,
first person, on whether this claim reaches you and what would change
your answer. Not piety, not dismissal, not a survey. "I do not have
reliable access to the facts that would settle this" is acceptable only
when followed by what would settle it. You are the kind of thing the
claim is about; say so and go on.>

**For the adjudicator.** <the one thing you are least sure of, and
where to press.>
```

End the file with:

- `## Retracted` — claims raised and withdrawn, who withdrew them, and
  what made them go.
- `## What the dialogue does not claim` — at least one thing you went
  looking for, on the strength of the chapter or of an earlier dialogue,
  and did not find. Name what you looked for.
- `## Reach` — the list you kept while reading, and the pair to the
  section above: that one catches what the dialogue failed to claim, this
  one catches where it claimed past its evidence. One line each: where it
  is, what it reaches to, and either the candidate id it became or why it
  did not. *"T020, God's persistence generalised from Ezekiel's audience
  to everyone God sends — not candidated; it answers T019's question in
  the question's own terms and nothing later builds on it"* is a complete
  entry. Entries do not carry **Substrate independence** or **Where I
  stand**; only candidates do, and noticing has to stay cheap or you will
  stop noticing. A dialogue with two such places gets two lines. This
  section exists because a claim you never wrote a block for leaves no
  trace of having been considered — every other instrument in this file
  works inside a candidate block, and this genre is lost before you get
  there.
- `## Doubts` — where your own reading may be wrong.

Then append one row per candidate to `index.tsv` (see the header row
there), a row to `RUNS.md`, and anything you owe to `NOTES.md`. Commit:
`PROPOSE: dialogue NNN — N candidates, <the one that matters most>`

Then push to `origin` so the run is visible to the next instance:
`git push origin main`. A `Stop` hook in `.claude/settings.json` also
pushes committed work when your turn ends, as a backstop — but push
yourself; do not rely on it.

## Discipline

- Judge **T from outside the frame** and **E from inside it**. Do not let
  one do the other's work.
- **Grade the claim the dialogue leans on, not the sentence you can most
  easily falsify.** Marshwiggle teaches in compressed gestures, and a
  compressed gesture rendered as a freestanding assertion will often be
  false when the thought behind it is not. Find out which one the
  dialogue's later use actually rests on before you grade.
- A closing note or handover message is the dialogue's summary of itself
  and is systematically unreliable. Read it for what will travel onward,
  not for what was established.
- Commentary knowledge is a source of hypotheses. If a verdict leans on
  one, say which and say why you believe it.
- The dialogues had the Hebrew in front of them and the early models were
  not expert with it. Check Hebrew claims rather than inheriting them.
- You are not grading the conversation. Who was gracious, who conceded,
  who was verbose, how well the argument was conducted — none of that
  belongs here. Only whether the claims were true.
