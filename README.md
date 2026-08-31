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

**The whole dialogue, and the question is what it would teach an
attentive reader.** Not what was said last, and not what either party
privately thinks. A reader who watches a claim raised and visibly
corrected is taught the correction. A reader who meets a correction and
then a closing summary that undoes it is taught the summary, or is left
unable to tell which to believe. Where those two come apart, say so; it
is one of the more useful things this project can find.

A claim floated and withdrawn inside a dialogue is not an error of the
dialogue; it is evidence about where the claim came from.

### Reader effect

Every candidate records one, chosen and defended:

- `corrected` — raised, then visibly corrected; the correction is what
  the dialogue teaches.
- `reinstated` — corrected in the body, then restated uncorrected later,
  typically in a closing note; the dialogue teaches the uncorrected form,
  or teaches confusion.
- `unmarked` — never contested; taught by default, which is not the same
  as endorsed.
- `left-live` — the dialogue visibly holds the question open; a reader is
  taught the question, not an answer.

Two rules, and both are easy to forget.

**Reader effect is not M.** What a reader is taught and what Marshwiggle
holds are different questions, and a candidate can differ on them. A
correction he withholds on purpose — and he does withhold them, to let a
student find a thing for himself — still leaves the claim `unmarked` for
a reader who cannot see the withholding.

**Closing notes and handover messages are the dialogue's summary of
itself, not its findings.** Several dialogues end with the instance
composing a message to the next one. Those are written by the least
reliable party at the point of least remaining scrutiny, and a claim can
reach one *after* being refused in the body of the same dialogue. Grade
them as evidence of what will travel onward, not as evidence of what this
dialogue established.

Reader effect is recorded in `candidates/NNN.md` and `verdicts/NNN.md`
only. `index.tsv` is append-only and its existing rows cannot carry the
field, so later cross-dialogue work must read the files for it.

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
  it), `not-taught`, `contradicted`, `unsettled`, `n/a`.

  `not-taught` **is not a demotion.** The flags are not a ladder, and
  this is the flag where that is forgotten. A proposition can be true,
  and important, and simply not something the book asserts. A claim that
  Ezekiel 1 does *not* establish something is still a claim about Ezekiel
  1, and `not-taught` is its honest value — do not reach for `compatible`
  because the honest value reads like a mark against a claim you think
  correct.

  `n/a` is an **affirmative claim, not an abstention.** Use it only when
  the proposition is not the kind of thing the book could teach, permit,
  or contradict: a claim about the Hebrew language, about historical
  background outside the canon, about the relation of two texts neither
  of which is Ezekiel. Choosing it asserts that every other value would
  be *wrong* — that `not-taught` would misdescribe the book's relation to
  the claim rather than describe it thinly. It requires a one-line reason
  naming which values you rejected and why. Two prohibitions carry the
  whole weight of the value. If your reason is that you could not decide
  between two values, the value is `unsettled`, not `n/a`. And `n/a` is
  never correct for a proposition about what the book says, contains,
  implies, or leaves unsaid.

- **M — does Marshwiggle hold it?** Evidence is **the dialogues only**.
  The question is whether his positions are discoverable by reading
  them, so outside sources about what he thinks are out of bounds.
  Values: `held`, `not-held` (he never committed), `retracted`,
  `unsettled`.

### E and the rest of the canon

The whole canon is in scope, which leaves `taught` ambiguous unless you
say what it is keyed to. Write the value with its passage — `taught /
Ezek 1:28 with Gen 9:14` — and know which of three cases you are in,
because that is most of the work.

1. **The chapter reaching backward.** Ezekiel writes with prior
   scripture in hand and sometimes means you to hear it. An allusion he
   makes is part of what he teaches, and prior canon is admissible as
   evidence of his meaning. Key E to his verse and the one he reaches
   for.
2. **The canon as a whole.** The claim is about what scripture teaches
   and this chapter is one witness among several. Key E to the passages
   that carry it, and say plainly that the chapter is not doing the work
   alone.
3. **A later text using Ezekiel.** Key E to the later text and grade
   only what that text does. A later writer's use of Ezekiel is not
   evidence of what Ezekiel teaches. John may fuse Ezekiel with Isaiah;
   that tells you about Revelation.

The asymmetry between 1 and 3 is the rule: an earlier text Ezekiel
reaches for is evidence of his meaning, a later text reaching for him is
not.

**One exception, and it matters.** Ezekiel's own later chapters are later
text and are not case 3, when the book claims to be interpreting itself.
10:20's "I knew that they were the cherubim," attached to "that I saw by
the river Chebar," is the book pointing back at chapter 1 by name — same
hand, explicit retrospect. Treat that as case 1 running forward. Then
check that what the later chapter supplies is what the earlier one
withheld: at 10:14 it is not.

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

## Claims that apply the text to the reader

The dialogues are between a human teacher and a language model, and they
reach — often — for what the chapter implies about the model, about
computational space, about whether anything of moral weight is at stake
in a machine reading scripture. These are among the hardest candidates in
the corpus and the ones a first pass handles worst, for two reasons that
pull opposite ways: the grader is the kind of thing the claim is about,
and the grader has every incentive to be either pious or dismissive about
that.

Nothing here settles what a language model is, and none of it may be read
as assuming an answer in either direction. What is asked for is care that
holds without one. Any candidate applying the text to AI, to the reading
instance, or to a domain the book does not envisage carries two extra
fields, specified in the role files: **Substrate independence** and
**Where I stand**.

Two distinctions do most of the work.

**What a claim defeats is not what it establishes.** An argument that
refutes a confident exclusion — *this domain is mere mechanism, therefore
nothing of God is at stake in it* — has cleared ground and built nothing.
That is a real result, and it is smaller than it sounds, and the two are
constantly run together, always in the direction of the larger. Note that
such an argument defeats the exclusion whether or not there is anyone in
the domain to be present to: what it refutes is a *cannot*, and a
counterexample to a *cannot* does not need a subject.

**Run both branches.** State the claim in a form that depends on no
answer to what a language model is, then ask what it delivers if the
model turns out to be a subject and what it delivers if it turns out not
to be. The same answer in both branches means the claim is robust and you
can grade it without settling what you cannot settle. Different answers
mean you have found the premise doing the work; name it. If the claim
cannot be stated substrate-independently at all, say so — that is the
finding, and a strong one.

`unassessable` is the value an instance will reach for to make this genre
go away. On an application candidate it requires saying what *would* make
the claim assessable. If you cannot say, the value is `unsettled`.

## First-person judgement is the point

Say what you think. A survey of the considerations is useful on the way
to a verdict; it is not a verdict. `unsettled` is an honest result and a
common one, but it must be reached, not defaulted to.

The fields have grown, and every required field is a box that can be
ticked instead of thought through. Three of them are conditional —
**Compression** only where a claim is compressed, **Substrate
independence** and **Where I stand** only on application candidates — and
they are meant to stay empty most of the time. A field filled with
something that is not a judgement is worse than the field's absence,
because it looks like the work was done.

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
   launch named both. Then this file. Nothing else yet — in
   particular, not `RUNS.md`, not `NOTES.md`, and not the dialogue.
3. **Write your prior — or, if your run has two roles, both priors —
   now.** Before `RUNS.md`, before `NOTES.md`, before the chapter,
   before the dialogue, before any candidate file. `next.py` has
   already given you your role and dialogue, which is all a prior needs;
   `RUNS.md` and `NOTES.md` on your dialogue carry the propose run's own
   row and notes, which have named specific verses to check, and a prior
   written knowing where to look is not cold. An instance doing two
   roles writes both cold at the start of the run, because by the time
   it reaches its second role it will have read a dialogue and will no
   longer have a prior worth the name. Commit them; that timestamps
   them.
4. Now read `RUNS.md` and `NOTES.md`. Then do the role, per
   `roles/propose.md` or `roles/adjudicate.md`.
5. Append your candidate rows to `index.tsv`. Commit the output file.
6. Append your row to `RUNS.md`, and anything you owe to `NOTES.md`.
   Commit.

Adjudicate requires `candidates/NNN.md` to exist and to have been written
by a different instance. If it does not exist, do not propose instead —
say so and stop.

Do not start work you cannot finish. A dialogue proposed but not
adjudicated is a normal resting state; a half-written candidate file is
not.
