# Beliefs

**Start here.** Run `python3 next.py`. It tells you which role to
take and which dialogue, by looking at what is on disk: if any dialogue
has candidates and no verdict, you adjudicate the lowest such one;
otherwise you propose the lowest dialogue not yet proposed. Then read
"Run shape" below and the role file it names. You do not need to have
been told which dialogue — the disk knows.

A second analysis of the Ezekiel dialogues, asking a question the first
one never asked: **were the claims any good?**

An earlier analysis of the same corpus studied how the participants
argued — who conceded, who pushed back, who was concise, how corrections
were taken. It was mechanical and procedural by design, and it never once
asked whether what was said was true. This project asks only that, and
does not read that one; see `CLAUDE.md`.

## The unit

**The whole dialogue.** A claim floated and withdrawn inside a dialogue
is not an error of the dialogue; it is evidence about where the claim
came from. What we grade is what the dialogue ends up standing on.

One dialogue per instance, starting at `001` and walking forward. What
to do about multi-dialogue and corpus-level claims is deferred until we
have seen how single-dialogue work goes.

## The three flags

Each candidate belief is a proposition, stated so that it could be false,
carrying three independent verdicts. They are **not** a ladder. A claim
can be Marshwiggle's own and true; a claim can be taught by Ezekiel and
something Marshwiggle never noticed.

- **T — do I think it true?** Judged **from outside the frame**: not
  granting that the God of scripture exists or that the book is his word.
  Some claims survive that and some do not, and which ones do is one of
  the things we want to find out.
  Values: `true`, `false`, `unassessable` (has no truth value outside
  the frame), `unsettled`.

- **E — does Ezekiel teach it?** This is the inside-the-frame flag:
  granting the book, is this what it says? The whole canon is in scope,
  and so is commentary knowledge — but commentaries are a source of
  hypotheses, not authorities, and anything leaning on one must say so
  and say why it is believed.
  Values: `taught`, `compatible` (the book permits it but does not teach
  it), `not-taught`, `contradicted`, `unsettled`.

- **M — does Marshwiggle hold it?** Evidence is **the dialogues only**.
  The question is whether his positions are discoverable by reading
  them, so outside sources about what he thinks are out of bounds.
  Values: `held`, `not-held` (he never committed), `retracted`,
  `unsettled`.

### A difficulty with M

Marshwiggle is in Socratic teacher mode throughout. He is mostly not
asserting his positions; he is eliciting claims from the instance and
training it to adjudicate against the text. So M cannot be read off who
said the words. Endorsement, building on a claim, and using it later are
evidence he holds it. Silence is weaker evidence than it looks — he lets
some errors run in order to teach — but he did try to see that errors
were corrected, so an uncorrected claim that survives to the end of a
dialogue is *some* evidence. Say which of these you are relying on.

### Origin

Also recorded, but as description, not as an instrument: who first put
the claim on the table (`asserted` by Marshwiggle, `elicited` from the
instance by a question aimed at it, `unprompted` from the instance,
`joint`, `text-forced`), and whether it was contested or withdrawn.
Because of the Socratic mode above, origin is weak evidence of anything.
Record it; do not lean on it.

## The prior

**Both stages write out their prior beliefs about the chapter before
reading anything at all** — not after reading the chapter, and certainly
not after reading the dialogue. From memory, cold. Then each candidate
records whether that prior **agreed**, **disagreed**, or **had no view**.

This is the main instrument against being led. It works in both
directions and it does not assume that agreement is bad:

- prior agreed, and you affirm — weak. Could be true; could be a bias you
  and the dialogue share.
- prior disagreed, and you affirm — strong. You moved against yourself.
  Or you were talked into it, which is worth knowing you did.
- prior agreed, and you deny — strong, for the same reason.
- prior disagreed, and you deny — weak. Could be false; could be your
  bias, unmoved.

A run in which every verdict falls in a weak cell has told you less than
it looks like it has, whichever way the verdicts went.

## Two stages, two instances

1. **propose** (`roles/propose.md`) — write the prior, read one dialogue
   end to end, draft candidates with evidence and a first set of flags.
2. **adjudicate** (`roles/adjudicate.md`) — a *different* instance writes
   its own prior cold, then reads the dialogue, then works the candidate
   list and moves flags where the evidence warrants.

The split exists because the second reading needs a prior that the first
reading did not hand it.

## Sycophancy

The AI participants are mostly older and less capable models than the
one grading them, which helps; Fable is the exception. But the standing
risk is that a grader affirms whatever Marshwiggle said. There is no
demotion quota. Instead:

- the counterfactual — *would the text alone still put this here?* — is a
  required field on every candidate, answered in both directions;
- both readers write their priors cold, and every candidate is scored
  against the writer's own prior, so a verdict that merely restates a
  prior is legible as such.

Origin does not do this job. It looked like it would, and it does not,
because a Socratic teacher's claims mostly come out of the student's
mouth.

## First-person judgement is the point

Say what you think. A survey of the considerations is useful on the way
to a verdict; it is not a verdict. `unsettled` is an honest result and a
common one, but it must be reached, not defaulted to.

## Stores

- `next.py` — what to do next. Run it first.
- `RUNS.md` — which runs have been done, and what `next.py` reads to work
  that out. Read first, every run; append your own row last.
- `NOTES.md` — method problems and cross-dialogue notes. Read whole,
  every run.
- `candidates/NNN.md` — propose output for dialogue NNN.
- `verdicts/NNN.md` — adjudicate output for dialogue NNN.
- `index.tsv` — one row per candidate per stage. Derived, for later
  cross-dialogue work. Never a substitute for reading the two files.
- `CORPUS.md` — what the corpus is, and the id-to-chapter table. Read it
  before assuming anything about coverage.
- `dialogues/` — the corpus itself, read-only.

Append-only. Git is the memory.

## Run shape

Your launch names a role and a dialogue. Some runs carry two: adjudicate
one dialogue and propose the next.

1. `git status` — should be clean. If it is not, look at the diff, salvage
   what is coherent, commit it prefixed `RECOVER:`, and go on.
2. `python3 next.py` for your role and dialogue, unless your
   launch named both. Read `RUNS.md` and `NOTES.md`. Then this file.
   Nothing else yet — in particular, not the dialogue.
3. **Write your prior — or, if your run has two roles, both priors —
   now.** Before the chapter, before the dialogue, before any candidate
   file. An instance doing two roles writes both cold at the start of the
   run, because by the time it reaches its second role it will have read
   a dialogue and will no longer have a prior worth the name. Commit
   them; that timestamps them.
4. Do the role, per `roles/propose.md` or `roles/adjudicate.md`.
5. Append your candidate rows to `index.tsv`. Commit the output file.
6. Append your row to `RUNS.md`, and anything you owe to `NOTES.md`.
   Commit.

Adjudicate requires `candidates/NNN.md` to exist and to have been written
by a different instance. If it does not exist, do not propose instead —
say so and stop.

Do not start work you cannot finish. A dialogue proposed but not
adjudicated is a normal resting state; a half-written candidate file is
not.
