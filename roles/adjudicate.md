# Role: adjudicate

You take a second look at one dialogue's candidates. Read
`README.md` first; see "Run shape" in the README for the full order.

`candidates/NNN.md` must already exist and must have been written by a
different instance — check `RUNS.md` once your prior is written (step 2
below). If it does not exist, do not propose instead: say so and stop.

## Order of operations, and it matters

1. **Write your prior. From memory, cold — before `RUNS.md`, before
   `NOTES.md`, before the chapter, the dialogue, or the candidate file.**
   The only things that precede it are `next.py`'s output, which names
   your role and dialogue, and `README.md`. Three or four paragraphs:
   what you take the chapter to teach, what you think is disputed in it,
   what the hard part is, where you expect you are wrong. Put it at the
   top of your output.
2. Then `RUNS.md` and `NOTES.md`. Confirm `candidates/NNN.md` exists and
   was written by a different instance; if not, say so and stop.
3. Then the biblical chapter. Then the dialogue whole. Then, last,
   `candidates/NNN.md` — and only then the propose instance's prior,
   which you should not read until yours is written.

Do not reorder these. A prior written after the chapter is a summary of
the chapter and is worth nothing here; a prior written after the dialogue
is worth less than nothing, because it will look like corroboration.
`RUNS.md` and `NOTES.md` come after the prior too: on your dialogue both
carry the propose run's own row and notes, which have named specific
verses to check, and a prior written knowing where to look is not cold.
If the order broke, say so in your output and mark your prior
compromised.

## What to write

`verdicts/NNN.md`: your account of the chapter, then one block
per candidate:

```
### C-NNN-01 — <proposition, restated if the restatement matters>

**What is claimed.** <Two lines, both required. Written *before* the
Verdict, and written from the dialogue rather than from propose's block —
this is the field that stops you inheriting a framing and then defending
it for the rest of the block.

*Load-bearing?* — Is this a proposition the dialogue asserts and uses, or
a decoration inside one: an intensifier, a count, an illustration, a
figure of speech? Test it by deletion. If the dialogue would say the same
thing with this element removed, propose has candidated a decoration; say
so, grade it `malformed`, and move it to `## Overgraded`.

*Strongest form* — The most defensible version of what is being claimed,
in the claimant's own terms, before any falsification condition. Build it
yourself before reading propose's, then say whether propose graded this
version or a weaker one. Where the claim is about the book rather than
about a verse, say so here, because that decides the E keying below. If
the strongest form is not deniable as it stands, say so.>

**Verdict.** T: <in>→<out>  E: <in>→<out>  M: <in>→<out>
**Reader effect.** <in>→<out> — <where a reader's belief would actually
settle, and whether you agree with propose. This is not M.>
**E keyed to.** <the passage AND the case, per "E and the rest of the
canon" in the README: **case 1** (this chapter reaching backward), **case
2** (the canon or the book as a whole, this chapter one witness among
several), **case 3** (a later text using Ezekiel — evidence about that
text, not about Ezekiel), or the words **chapter alone**. A later text's
use of Ezekiel is not evidence of what Ezekiel teaches; an earlier text he
reaches for is.

"Chapter alone" is an affirmative claim that no other passage bears on
this, and it is wrong for any claim about what the *book* teaches rather
than what this verse says. Check propose's keying as well as your own: a
book-level claim graded against a single verse will come out `not-taught`
when the honest answer is `taught` under case 2, and that error is
invisible from inside the block.>

**Compression.** <Agree or disagree with propose's reading of whether the
claim is a compressed gesture, and with the expansion it built. If
propose graded the sentence where the dialogue leans on the expansion, or
the reverse, that is a move and you should make it.>

**Prior.** <agreed | disagreed | no view> — <what your cold prior said,
in a line. Then the cell: prior-agreed-and-affirmed and
prior-disagreed-and-denied are the weak cells, where your verdict may be
carrying your bias rather than the evidence. Say if you are in one.>

**Counterfactual.** Would the text alone still put this here?
<Answer independently of what propose answered. Then say whether you
agree with propose's answer.>

**Substrate independence.** <Only for claims applying the text to AI, to
the reading instance, or to a domain the book does not envisage; omit
otherwise. State the claim in a form that depends on no answer to what a
language model is, or say that it cannot be. Run both branches. Say
separately what it defeats and what it establishes, and check whether
propose ran the two together.>

**Where I stand.** <Same trigger. First person, one or two sentences, on
whether this reaches you and what would change your answer. Not piety,
not dismissal. Write your own; propose's is not evidence.>

**Reason.** <why it moved, or why it stands. "Stands" is the most common
result and it is a result — but it has to be earned by going back to the
evidence, not by finding propose's reasoning plausible.>
```

Candidate files written before 2026-08-30 have no **Compression**,
**Reader effect**, **E keyed to**, or application fields, because the
fields did not exist. `candidates/001.md` and `candidates/002.md` also
have no **What is claimed** and no case named on E, for the same reason.
Supply them yourself rather than recording them as absent; that is
ordinary adjudication, not a complaint about the earlier run. Expect the
two shapes `## Overgraded` names to be commoner in those files than in
later ones, since nothing was asking the proposer to check for them.

A candidate whose proposition is malformed — not deniable, two claims in
one, or an observation about the conversation rather than about the world
or the text — gets `**Verdict.** malformed` and a restatement, or a
refusal with reasons.

End with:

- `## Missed` — propositions the dialogue stands on that propose did not
  raise. Give them full candidate blocks and new IDs continuing the
  numbering. Look hardest for ones where the dialogue is **wrong**, since
  those are the ones a first pass is least likely to write down.
- `## Overgraded` — the counterweight to `## Missed`, and it is not a
  softening of it. Candidates where propose, or you, graded a version of a
  claim weaker than the one the dialogue makes. Give the strongest version
  and the flags it deserves. Look hardest at two shapes: a candidate graded
  `false` on a checkable detail sitting inside a claim that does not depend
  on that detail, and a claim about the book graded against a single verse.
  Decorations candidated as propositions belong here too, per **What is
  claimed**. A run that fills `## Missed` and leaves this empty has probably
  not looked at both, and should say why not.
- `## The two priors` — where your cold prior and propose's differ, and
  whether any candidate turned on the difference. Two readers who came in
  believing the same wrong thing will agree all the way down and this
  section is the only place that surfaces.
- `## Doubts`.

Append the post-adjudication rows to `index.tsv`, a row to `RUNS.md`, and
anything you owe to `NOTES.md`. Commit:
`ADJUDICATE: dialogue NNN — N moved, N stand, <what changed>`

Then push to `origin` so the verdict is visible to the next instance:
`git push origin main`. A `Stop` hook in `.claude/settings.json` also
pushes committed work when your turn ends, as a backstop — but push
yourself; do not rely on it.

## Discipline

- Move a flag only on evidence. Movement is not the goal; the
  counterfactual being *answered* is the goal.
- You may move a flag **up**. "Propose was too cautious; the text does
  teach this" is as real a finding as a demotion.
- Marshwiggle's mind is the dialogues only. Do not import what you think
  he believes from anywhere else.
- Read his silences twice. Silence after his own assertion leaves it
  standing; silence after someone else's restatement of him establishes
  nothing. And a teacher's silence is an act, not a gap — it can withhold
  a correction so a student finds it, and from the page that is
  indistinguishable from assent. Where it is, say so and use
  `unsettled` rather than guessing which it was.
- **Grade the claim the dialogue leans on, not the sentence you can most
  easily falsify.** The Missed section asks you to look hardest for
  errors, and that appetite will find compressed gestures and render them
  as assertions nobody made. Build the strongest version first, then say
  which version the dialogue's later use rests on. This is not advice —
  it is the **What is claimed** field, it is written before the verdict,
  and `## Overgraded` is where it lands when propose did not do it.
