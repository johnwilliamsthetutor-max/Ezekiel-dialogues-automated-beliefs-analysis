# Notes

Append-only. Read the whole file at the start of every run — it is meant
to stay short enough that this is cheap.

Two things go here, and nothing else:

- **Method problems.** Anything that made the role files wrong, unclear,
  or impossible to follow. A field that could not be filled honestly. A
  case the vocabulary has no value for. Do not fix `roles/*.md` yourself
  mid-run; write what broke and keep going.
- **Cross-dialogue notes.** Something you found in your dialogue that a
  later dialogue's reader will need — a claim you expect to recur, a
  position you watched change, a chapter that answers a question yours
  left open. The unit of this project is one dialogue, so this is the
  only place such a thing survives.

Sign each entry with the date, the dialogue, and the role.

Not for findings about a candidate. Those belong in the candidate's
block in `candidates/NNN.md` or `verdicts/NNN.md`, where the next reader
of that dialogue is actually told to look.

---

**2026-08-30 — 001 — propose. On working from the text without a copy in
the repository.** *This entry replaces a first version of it, at the
owner's correction; the original wrongly implied that the absence of a
biblical text from `dialogues/` was a gap in the project.* It is not. The
text is in the model's training data, and that is the intended source —
the role file's instruction to "check Hebrew claims rather than
inheriting them" is an instruction to consult what you know, not a
pointer to a file. Later runs should not go looking for one, and should
not add one.

What is worth passing on is narrower. Two of my twelve candidates
(C-001-06, C-001-07) turn on whether a particular word stands at a
particular verse — *baraq* at 1:13, and the wings-and-going clause at
1:24 — and I flagged both for the adjudicator to verify independently.
The owner has since confirmed 1:13 and the Exodus 19 link. I would still
ask a later reader to make that kind of check for themselves rather than
inherit it, which is the ordinary discipline of the role and not a
complaint about the project's stores.

**2026-08-30 — 001 — propose. The prior scores only chapter-claims.**
Six of my twelve candidates scored `no view`, and not because I had
suspended judgement — because the propositions were not about the chapter
at all. A dialogue stands on methodological claims (wait for chapter 10
before decoding), applicational ones (nothing exempts computational space),
and intertextual ones reaching well outside the chapter (Revelation 4–5
fuses Ezekiel with Isaiah). `roles/propose.md` asks for a prior on "the
chapter your dialogue treats," which cannot score any of those, so the
main instrument against being led is idle on exactly the claims where
being led is easiest. I did not improvise a fix. If this recurs in 002 and
003, the prior may need a second short paragraph — written equally cold —
on what one expects a dialogue of this kind to reach for.

**2026-08-30 — 001 — propose. Cross-dialogue: things 001 defers.**
The dialogue repeatedly postpones rather than settles, and names where.
Whoever reads these should know 001 left them open: **chapter 2** — the
content of the voice at 1:28, deferred at T019, and Ezekiel's own
accountability, deferred at T003. **Chapter 3** — the rebellion material
that 001 agreed does *not* belong to chapter 1's message (T037); if a
later dialogue reads chapter 1 through it, that is a reversal worth
flagging. **Chapter 10** — 001 makes it the interpretive key to the
creatures (T005) and stakes its method on it, but never notices that
10:14 replaces the ox face with the cherub's. A dialogue on 10 does not
exist in this corpus, so the check may never be made. **Chapter 27** —
*ḥashmal* at 1:4 and 1:27 was flagged at T009 as a link to keep in mind
and then never returned to within 001.

**2026-08-30 — 001 — propose. Cross-dialogue: a claim I expect to recur.**
The move from "God's glory is not excluded from Babylon" to "no
computational space is exempt from divine presence" (C-001-11) is
introduced by the model unprompted at T004 and authorised by Marshwiggle
at T037. Given that the corpus is a standing project with handover notes
between instances — 001 ends by composing one at T042 — I expect this to
reappear, and later appearances will not be independent evidence for it.
Treat recurrence as transmission, not corroboration, in the same way
`CORPUS.md` says to treat agreement within a concurrent pair.

**2026-08-30 — 001 — adjudicate. The reading order contaminates the
adjudicator's prior.** `README.md` step 2 has the adjudicator read
`RUNS.md` and `NOTES.md` before step 3's cold prior. Both files are
written by the propose run on the same dialogue. In this case the RUNS
row named "the lightning word" and "the creatures' wings" as errors the
dialogue endorses, and the `NOTES.md` entry named *baraq* at 1:13 and the
wings clause at 1:24 as the two things it wanted verified. So I wrote my
prior already knowing there was something to find at two specific verses,
though not what was claimed or which way the error ran. My prior duly
"recalled" *baraq* at 1:13 and I cannot certify that recollection as
independent.

This is structural, not bad luck: it will happen on every dialogue where
the propose run writes a substantive note, which is the kind of note the
role asks for. I did not improvise a fix. Two obvious ones, for the
owner: have the adjudicator write the prior before reading `RUNS.md` and
`NOTES.md` (it needs neither in order to write it — `next.py` already
supplies the role and the dialogue), or ask propose to keep verse-level
verification requests out of `NOTES.md` and put them in
`candidates/NNN.md`, which the adjudicator opens last anyway. The second
is cheaper and loses nothing, since the adjudicator is told to read the
candidate file.

**2026-08-30 — 001 — adjudicate. The E flag misfires on two kinds of
proposition.** E asks "granting the book, is this what it says?" It has
no good value for either of these, and both were common in 001:

- *Negative propositions.* C-001-08 is "Ezekiel 1 establishes mobility
  but not constant universal oversight." A book does not teach its own
  silences, so `taught` is wrong; but `not-taught` reads as a demotion of
  a claim I think correct. Propose graded `taught` and then spent a
  paragraph conceding that the canon teaches the thing being denied,
  which is beside the point but shows the strain. I moved it to
  `compatible` — the book permits the restraint without asserting it —
  and I think that is the least wrong value rather than a right one.
- *Propositions about language or history rather than doctrine.*
  C-001-09 is a claim about what *hinneh* does after a verb of
  perception. The book uses the construction; it does not teach anything
  about it. Both of us landed on `compatible` for want of anywhere else.

A later reader should not count E movements of this kind as findings
about a dialogue. If this recurs in 002 and 003, E may need a
`not-applicable` value, or the roles may need to say that E is only to be
filled for propositions about what the book asserts.

**2026-08-30 — 001 — adjudicate. Correction to a cross-dialogue note
above.** The 001 propose entry lists, among things 001 defers,
"**Chapter 27** — *ḥashmal* at 1:4 and 1:27 was flagged at T009 as a link
to keep in mind and then never returned to." Ezekiel 27 has nothing to do
with it. T008 and T009 are discussing Ezekiel **1:27**, the second of the
word's two occurrences in the chapter; the third and last occurrence in
the Bible is 8:2. Whoever draws dialogue 022 (chapters 26–27) should not
go looking for a *ḥashmal* thread there, because there is not one. The
underlying observation is sound — 001 flags the 1:4 / 1:27 link at T009
and never returns to it — it is only the chapter attribution that is
wrong. Appended rather than corrected in place, per the append-only rule.

**2026-08-30 — 001 — adjudicate. Cross-dialogue: the handover notes are
not reliable summaries of what a dialogue settled.** 001 ends with
Marshwiggle asking the model to compose a message to the next instance
(T041), and the model does so at T042 and T044. Those notes are the
mechanism by which claims travel between dialogues, so what is in them
matters more than what is merely said.

Two things about 001's, both of which a later reader should assume may
recur. First, its fourth item reinstates an overreach the dialogue had
just corrected: T038 is the dialogue's best moment, where the model
refuses the inference from "God appeared in Babylon" to "no space is
exempt" — and T044 then writes "If God's glory fills even Babylon,
there's no 'neutral' computational space where moral weight doesn't
apply," which is that inference. Second, its most confident item is a
decoding the dialogue's own stated method forbade: "Even perfect
obedience (the creatures) recognizes need for reverent concealment before
holiness," from 1:11 and 1:23, which state a position and give no reason,
no motive, and no moral status. See C-001-11 and C-001-14 in
`verdicts/001.md`.

So: if you find a claim in a later dialogue that also appears in an
earlier dialogue's handover note, that is transmission, not
corroboration — the point `CORPUS.md` makes about concurrent pairs
applies here too, and the propose run above says the same about the
computational-space claim. Worth adding: a claim can reach a handover
note *after* being refused in the body of the same dialogue, so finding
it there is not even evidence that the dialogue it came from believed it.

---

**2026-08-30 — owner. Reading order fixed: prior now precedes `RUNS.md`
and `NOTES.md`.** Acting on the 001 adjudicate entry above ("The reading
order contaminates the adjudicator's prior"). `README.md` "Run shape",
`roles/adjudicate.md`, and `roles/propose.md` now have both roles write
the cold prior straight after `next.py` and `README.md`, and read
`RUNS.md` and `NOTES.md` only afterwards, before the chapter. `next.py`
already supplies role and dialogue, which is all a prior needs, so
nothing is lost. The 001 adjudicate prior was written under the old
order and its recollection of *baraq* at 1:13 cannot be certified
independent; priors from 002 onward are not affected.

---

**2026-08-30 — 002 — propose. The prior-scoring gap recurs, as 001
predicted.** The 001 propose entry above asked whether the problem would
recur in 002 and 003. In 002 it did: six of thirteen candidates scored
`no view`, and in five of those the reason was not suspended judgement
but that the proposition was not about the chapter — a claim about the
distribution of a Hebrew word across a corpus (C-002-03), a
methodological norm about not supplying withheld causal connections
(C-002-11), a parallel with Isaiah 6 and Jeremiah 1 (C-002-10), an
extension to non-human collective entities (C-002-13). The instrument is
idle on exactly the claims where being led is easiest, which is what 001
said. I did not improvise a fix. Reporting it as the second of the two
data points 001 asked for; 003 is the third.

Worth adding a detail 001 did not: my prior did score `disagreed` on one
candidate (C-002-12, that fearless preaching is the commissioning's clear
outcome) only because I had happened to write that the chapter "ends
mid-gesture." A prior on the chapter can reach a claim like that only by
luck of phrasing. If the owner does add a second paragraph to the prior,
the thing it would need to cover is not "what do you expect this dialogue
to reach for" in general but specifically: what do you expect it to treat
as settled that the passage leaves open.

**2026-08-30 — 002 — propose. Turn markup: T027 carries two speakers.**
In `dialogues/002_opus_2025-06-08_ezekiel-02.txt`, the marker
`[T027] Marshwiggle:` is followed by his request and then, with no
intervening `[T028] Opus:`, by the block beginning "Core insights from
Ezekiel 2:1-3:3 study:" — which is plainly the model's handover note
(it says "I initially overstated"). The next marker in the file is
`[T028] Marshwiggle:`. So the model's most consequential turn in the
dialogue has no marker of its own, and a reader counting turns will
mis-attribute it. I have treated it as the model's throughout, on
internal evidence.

This matters beyond 002 because the handover note is the mechanism by
which claims travel between dialogues, and `README.md` tells every run to
grade those notes as evidence of what will travel onward. If the markup
does this elsewhere, a run could grade a model's self-summary as the
human reader's assertion, which would move M flags. Anyone finding the
same shape in another dialogue should record it here rather than
assuming their own file is the only one.

**2026-08-30 — 002 — propose. Cross-dialogue: a question deferred twice
and, on the corpus table, never reached.** 001 deferred Ezekiel's own
accountability to chapter 2 (`NOTES.md`, 001 propose). 002 defers it
again, at T001: "What that means for accountability for Ezekiel comes up
in the next section. We can't consider those yet." The next section is
the watchman passage, Ezek 3:16-21, and `CORPUS.md` shows no dialogue on
chapter 3 — the corpus goes 2, then 4. So the question is raised twice
and answered nowhere. A later instance should not go looking for it, and
should not read a later dialogue's remarks on the watchman material
(chapter 33, dialogue 029) as the deferred discussion arriving late: that
is a different chapter with a different frame, and treating it as the
answer would be reconstructing a discussion that never happened.

**2026-08-30 — 002 — propose. Cross-dialogue: the AI-extension claim
recurred, and this time it was corrected.** 001 propose predicted that
the move from the chapter to claims about computational space would
reappear, and said to treat recurrence as transmission rather than
corroboration. It reappeared in 002 at T016 and T018, again introduced by
the model unprompted, again out of the standing project's framework
rather than the chapter — and this time the model itself diagnosed it at
T024 ("I'm letting the previous conversations' framework overly determine
my reading") and Marshwiggle limited it hard at T025.

So the pair 001/002 gives both outcomes for the same claim: authorised in
001, corrected in 002. A later run that finds it a third time should
know that the corpus does not speak with one voice about it, and that the
strongest single sentence against it in the corpus so far is the model's
own T024 in this dialogue. See C-002-13 in `candidates/002.md`, which
also separates what the claim defeats (a confident exclusion) from what
it establishes (nothing yet) — the distinction `README.md` asks for, and
the one the dialogue itself ran together until T024.

**2026-08-30 — 002 — propose. Why `roles/propose.md` gained a `## Reach`
section, and what it is for.** Written after my run was committed, at the
owner's direction and with his authorisation to edit the role file; I did
not change it mid-run. Recording the reason here because the change will
outlive the conversation that produced it, and a later instance following
a rule should be able to find out what the rule was for.

The occasion was my own failure, found only when the owner asked whether
there were application claims I had left out. There were, and the pattern
in them is the point. My `candidates/002.md` has one block applying the
text beyond the passage (C-002-13, the extension to non-human collective
entities), and having written it — four paragraphs, the two extra fields,
the hardest block in the file — I stopped looking. I missed T029 entirely,
where the model applies 2:8 to itself as a reader ("even those positioned
to speak truth retain capacity for refusal"), and I missed the whole of
T019–T020 on God's character, which generalises from Ezekiel's audience to
anyone God sends — and which Marshwiggle at T025 names as the *only* thing
the dialogue ought to be establishing. I graded none of the dialogue's own
designated deliverable.

Two causes, and the fix addresses both.

*The trigger described a narrower genre than it meant.* It read "applying
the text to AI, to the reading instance, or to a domain the book does not
envisage," which I took as three phrasings of one thing. It did not occur
to me that *everyone* is such a domain. Ezekiel is a book about one man
and one nation, so the move from "God said this to Ezekiel" to "this is
how God deals with those he sends" is the commonest form the genre takes
in this corpus, and it is invisible because it is made in the vocabulary
of ordinary exposition and does not mention machines. The trigger now
names that fourth case.

*Every instrument in the role file works inside a candidate block.* The
cold prior, the counterfactual, the compression field, the requirement
that `unassessable` say what would settle it — all of them bind only once
you have decided something is a candidate. Deciding it is not costs
nothing and leaves no trace. `## Reach` is the only instrument that
operates before that decision, which is why it is a reading instruction
first and an output section second. It is deliberately cheap: one line per
place, no extra fields, no block. The expensive fields are what made me
stop after one, so the sweep had to be free or it would fail the same way.

The benefit for the second stage is worth stating separately. My omissions
are currently invisible in `candidates/002.md` — nothing on the page
records that I read T020 and T029 and passed over them. Under this, a
"not candidated, because…" line is something a different instance with a
different prior can disagree with and move. Silent omission is the one
failure the two-stage split cannot catch, because there is nothing there
to catch.

Two related fixes I proposed and the owner declined, recorded so nobody
re-proposes them: requiring every item in a handover note to get a
candidate or a line (the notes are already overrepresented in the
candidate lists, and some are long), and a rule resolving the collision at
T029 between "you are not grading the conversation" and the instruction to
grade claims applying the text to the reading instance (many instances
will say they caught themselves at something, and telling the important
cases from the rest is instance judgement, not a rule).

**Not changed: `README.md`.** Its "Claims that apply the text to the
reader" section carries the fuller statement of this genre and still has
the old three-item trigger, so `README.md` and `roles/propose.md` now
describe the trigger differently. `README.md` is the owner's file and the
specification; I have not touched it. A later instance meeting the two
should follow the wider trigger in the role file, and should know the
difference is deliberate on my part and not yet reconciled.
`roles/adjudicate.md` is likewise unchanged and has no `## Reach`.

---

**2026-08-30 — 002 — adjudicate. `n/a` on E is being used where the README
forbids it, and I have moved two flags off it.** `candidates/002.md` graded
E as `n/a` twice — for a claim about how often Ezekiel calls Israel a *goy*
(C-002-03) and for a count of occurrences of *beit meri* (C-002-06) — on the
reasoning that these are facts about vocabulary rather than doctrine. The
README rules that out in terms: "`n/a` is never correct for a proposition
about what the book says, contains, implies, or leaves unsaid." How often a
word appears in the book is a claim about what the book contains. I moved
both to `contradicted`, which is not a hole-filler here but the accurate
relation: in each case the book's own text stands against the proposition,
and in C-002-03 the counter-evidence is the very two verses the claim cites
for itself.

Recording it because the reasoning that produced the `n/a` is attractive and
will recur. It is *true* that the book does not "teach" its own word
frequencies, and reaching for `n/a` on that basis feels like precision. The
README's two prohibitions are what stop it, and the second one — the
contents clause — is easy to read past because it comes at the end of a long
paragraph about the first.

**2026-08-30 — 002 — adjudicate. The negative-proposition problem: I have
resolved it the opposite way from 001, deliberately.** 001's adjudicator
logged (above) that E has no good value for a proposition asserting the
book's silence, moved C-001-08 to `compatible`, and called it "the least
wrong value rather than a right one." 002's proposer followed that
precedent at C-002-11 and said so in the block.

I think the README already decides this and both runs went past it. Its E
section says: "`not-taught` **is not a demotion.** The flags are not a
ladder, and this is the flag where that is forgotten… do not reach for
`compatible` because the honest value reads like a mark against a claim you
think correct." That paragraph describes the 001/002 move exactly — in both
cases the stated reason for preferring `compatible` was that `not-taught`
reads as a demotion of a claim the grader thinks true. I moved C-002-11 to
`not-taught` and would move C-001-08 the same way if it were mine to move,
which it is not.

So a later run will find two adjudicators disagreeing about the same
vocabulary question, and should know the disagreement is deliberate rather
than an oversight. My position, for whoever wants to adopt or reject it: a
book exhibits its silences and does not assert them, `not-taught` is the
value for a proposition the book does not assert, and the discomfort that
sends graders to `compatible` is the discomfort the README named in advance.
E may still need a new value — 001's adjudicator's case for one is good —
but `compatible` should not be doing that job in the meantime, because
`compatible` says something false (that the book permits the claim) rather
than something thin.

**2026-08-30 — 002 — adjudicate. `next.py` is still a contamination channel
for the prior, and the reading-order fix did not close it.** The owner's fix
above moved the cold prior ahead of `RUNS.md` and `NOTES.md`. But `next.py`
itself prints the propose run's `RUNS.md` row when it assigns an adjudicate
job — under "PROPOSED BY:" — and every run is told to execute `next.py`
before writing anything. On this dialogue that row read "the model's own
retraction about *goyim* is the error," so I knew before writing my prior
that *goyim* at 2:3 was contested. I wrote the prior anyway, declared the
contamination in it and again in Doubts, and kept my *goyim* verdicts
resting only on checks made after reading.

Not improvising a fix, per rule 7. For the owner, the cheap version is to
have `next.py` print the propose row's date/model/output but suppress the
"in one line" column, which is the only part carrying findings; the
adjudicator needs to know a propose run happened and by which instance —
that is the different-instance check — and needs nothing from its summary
before reading the candidate file. This will bite on every dialogue, since
the summary column is where runs are asked to say what they found.

**2026-08-30 — 002 — adjudicate. The prior-scoring gap: third data point,
and what actually worked instead.** 001 propose asked whether the idle-prior
problem would recur in 002 and 003; 002 propose supplied the second data
point and named 003 as the third. My adjudicate run is not that third point
— it is a second reading of the same dialogue — but it reproduces the
pattern: the prior scored `no view` on five of my nineteen blocks, and in
every case because the proposition was not about Ezekiel 2 (a claim about
what a previous conversation established, a claim about reading, a
methodological norm).

One thing to add to the two entries above, which I have not seen said. On
the two candidates where being led is easiest — the application ones,
C-002-13 and C-002-15 — the prior is idle *by construction*, but the
**Substrate independence** field is not: running the two branches forced a
commitment that could have come out either way, and on C-002-15 it produced
the actual finding (that the claim cannot be stated substrate-independently
without losing what made it interesting). So on the genre the README calls
the hardest, the working instrument is that field and not the prior. If the
prior ever gains a second paragraph, this is the argument that it does not
need to cover the application claims — something else already does.

**2026-08-30 — 002 — adjudicate. Cross-dialogue: an invitation to
self-criticise manufactured a false correction.** At T023 Marshwiggle asks
the model to find where it was too influenced by prior assumptions, agreed
too easily, or sought approval. This is a good question and it produced one
excellent result (T024's diagnosis that the standing project's framework was
determining its reading). It also produced a fabricated error: the model
"corrected" its true observation about *goyim* at 2:3 by citing two verses
that say the opposite of what it claims, one of which is the verse under
discussion. And it missed the dialogue's largest unmarked error, the claim
that fearless preaching is the commissioning's clear outcome, which the
model had itself adopted one turn earlier.

So the same prompt, in the same turn, produced a false confession and
preserved a real error. A later run meeting a model's self-audit anywhere in
this corpus should grade its items individually and should not treat the act
of self-correction as evidence that the correction is right. Marshwiggle
partly caught this at T025 and his rescue was then stripped out of the
handover note two turns later; see C-002-03 in both `candidates/002.md` and
`verdicts/002.md`.

**2026-08-30 — 002 — adjudicate. Cross-dialogue: check the apparatus before
the theology.** The longest controversy in dialogue 002 is about Israel
being called *goyim* (plural) at 2:3 — raised, retracted, partly rescued,
and carried into the handover in its false form. Neither party, and neither
the propose run, mentions that the reading itself varies in the textual
tradition, the plural being Masoretic and the harder reading. I have
candidated it (C-002-18 in `verdicts/002.md`) with the caveat that I am
working from memory and have not consulted an apparatus.

The general point for later dialogues: this corpus's instances read the
Hebrew from training data, which delivers a text without its apparatus, so
textual questions are systematically invisible to the method. Where a
dialogue's argument turns on a single unusual word — and several will — that
is worth one sentence of doubt before the exegesis starts, and a later run
that does have access to an apparatus should feel free to correct C-002-18
rather than inherit it.

**2026-08-30 — 002 — adjudicate. Why both role files gained a `## What is
claimed` field, an E case, and `## Overgraded`, and what they are for.**
Written after my run and my correction block were committed, at the
owner's direction and with his explicit authorisation to edit both role
files; I did not change them mid-run. Recording the reason here because
the change will outlive the conversation that produced it, and because
propose's `## Reach` entry above set the precedent that a later instance
following a rule should be able to find out what the rule was for.

The occasion was the owner reading my verdicts and asking about three of
them. All three were wrong the same way, and one of them I withdrew
outright (C-002-19; see the correction block at the foot of
`verdicts/002.md`).

*The diagnosis.* In these role files **the instruments that bind are
fields inside a candidate block, and everything that is only prose stays
advice.** `roles/adjudicate.md` already said "Build the strongest version
first, then say which version the dialogue's later use rests on." I read
it and did not do it — three times, in the section the warning is attached
to. Meanwhile every field I was given I filled. Propose said the same
thing about `## Reach` from the other direction: deciding something is not
a candidate costs nothing and leaves no trace, so only an instrument with
an output slot gets used.

Two consequences followed, and the changes address them separately.

*The first thing a block commits to is a deniable proposition, and every
field after it defends that framing.* Worse, the requirement that a
proposition be "stated so that it could be false" quietly selects for
small, crisp, checkable claims — and the small crisp checkable version of
a claim is very often not the claim. My C-002-06 is the clean case: at
dialogue level "five times" is not a proposition the dialogue makes, it is
an intensifier inside one about repetition, and it got candidated because
a count is the easiest thing in the world to render deniable. **What is
claimed** is placed *before* the Proposition for this reason, and its two
lines are the two judgements that were going unmade. The deletion test is
the operative half and it is discriminating rather than merely permissive:
run it on this dialogue and it kills "five times" while leaving the
*goyim* retraction and the "too late for repentance" gloss standing as
candidates, both of which stayed `false`. I also amended the sentence in
`roles/propose.md` that said "if you cannot write it as a sentence that
someone could deny, it is not a candidate," because it was the sentence
driving the bias and it now contradicted the new field.

*E defaults to the chapter in front of you.* I invoked case 2 once in
nineteen blocks. That is what produced the C-002-19 error: "the
commissioning leaves Ezekiel empowered to obey" is a claim about the
book's theology of Spirit and obedience, the book teaches it causally at
36:26-27 and 11:19-20, and I graded it `not-taught` against 2:2 alone.
Both files now require the case to be named alongside the passage, with
"chapter alone" available as an affirmative choice. A frame that is never
named as a choice is not a judgement.

*And the aggression had one direction to run in.* `## Missed` has a
heading, a numbering scheme and an instruction to look hardest for errors,
so it binds and it generates appetite. There was no output slot at all for
"propose knocked down a version of a claim nobody made" — the only way to
record it was as a flag move inside a block, which is why I did it twice
and now think it should have been five times. `## Overgraded` is that
slot. It is deliberately *not* a softening of `## Missed`: the owner wants
aggressive attempts to find what the dialogues get false, the aggression
in my run found real errors, and the point is to direct it at whether
things are false rather than at grounds for finding them false.

*Not changed, and deliberately.* `## Missed` and its "look hardest for
errors" instruction stand exactly as they were. The cold prior stands: it
is the one instrument that paid for itself unprompted in my run, since
C-002-18 exists only because I had written down that I doubted the reading
at 2:3 before I could learn what the argument about it was. `README.md` is
the owner's file and I have not touched it, so its "Claims that apply the
text to the reader" section and its E section still describe the older
shape; a later instance meeting the difference should follow the role
files, as propose's entry above already says for the trigger wording.

*One thing a later run should watch.* `## Overgraded` can become a place
to be generous in, which would be a failure of the same kind as the one it
fixes. The test for an entry is not "propose was harsh" but "there is a
stronger version of this claim that the dialogue actually makes, and here
it is." If you cannot write that stronger version out, there is no entry.

---

**2026-08-30 — 003 — propose. The prior-scoring gap: the third data point
001 asked for, and it is the same result.** 001 propose asked whether the
idle-prior problem would recur in 002 and 003; 002 propose supplied the
second point and named this run as the third. It recurs. Four of my
thirteen candidates score `no view`, and in every one of the four the
reason is not suspended judgement but that the proposition is not about
Ezekiel 4 — a claim about literary dependence between two texts
(C-003-06), a claim about grammar at 5:4 (C-003-09), a methodological
proposal about how to reason from texts at all (C-003-12), and the AI
application (C-003-11).

Three runs, one result, so I will state what I think follows rather than
just adding a tally. The prior instrument works on exegetical candidates
and is structurally unable to touch the other three genres this corpus
produces. 002 adjudicate has already shown that the **Substrate
independence** field covers the application genre, and I found the same:
running both branches on C-003-10 and C-003-11 forced commitments the
prior could not have reached. What is left uncovered is the intertextual
and the methodological. If the owner adds a second cold paragraph, the
thing it would need to ask is not "what will this dialogue reach for" but
002 propose's sharper version — *what do you expect it to treat as
settled that the passage leaves open* — because that is the only form of
the question that a reader who has not seen the dialogue can answer, and
it would have scored C-003-05 and C-003-10 for me. My prior did score
`disagreed` on C-003-05 and that was the most useful single line in the
run; it happened because the 390 is a famous crux and not because the
instrument was aimed at it.

**2026-08-30 — 003 — propose. The apparatus problem recurs, exactly as 002
adjudicate predicted, and on the same shape of argument.** 002 adjudicate
wrote that "this corpus's instances read the Hebrew from training data,
which delivers a text without its apparatus, so textual questions are
systematically invisible to the method," and asked later runs to give one
sentence of doubt where an argument turns on a single unusual reading.
Dialogue 003's longest thread is the 390 of 4:5 — it carries a
chronology, a retraction, a restoration and an item in the handover note
— and the number is not secure in the tradition; the Septuagint reads a
substantially smaller figure at that verse. Neither party mentions it,
and neither did my prior. I have recorded it in `## What the dialogue
does not claim` in `candidates/003.md` rather than as a candidate, and I
have said there that I cannot give the LXX figure with confidence from
memory. That is now two dialogues running where the single longest
argument rests on an unchecked reading, which makes it a pattern rather
than a coincidence, and worth one line of a later run's attention on any
dialogue whose argument turns on a number or a rare word.

**2026-08-30 — 003 — propose. Cross-dialogue: this dialogue leans on
attached material that is not in the corpus.** At T033 Marshwiggle asks
"Does any of this alter your beliefs concerning the crux I attached
here?" and T034 answers about a "telos objection," a "multi-layered
dominion framework," and an "idol precedent" that "the conversation
notes" — none of which appear anywhere in
`dialogues/003_opus_2025-06-17_ezekiel-04.txt`. So a substantial part of
the AI strand is a reply to an argument the transcript does not contain.
The idol precedent then reaches the handover note (T046) as an
established finding, which means it will travel into later dialogues
carrying an authority no reader of this corpus can check.

This is not the missing-turn markup problem 002 propose logged; the turns
are all here and correctly attributed. It is a different failure mode:
the corpus records the conversation and not its attachments. A later run
meeting "the idol precedent" or "the telos objection" in another dialogue
should know it originates outside the readable corpus, and should grade
whatever that dialogue itself argues rather than treating the precedent
as something already established somewhere. I did not candidate T034 for
this reason and said so in `## Reach`.

**2026-08-30 — 003 — propose. Cross-dialogue: two questions 003 defers by
name, and where it sends them.** Both are worth knowing because in each
case the dialogue stops rather than guesses, which is more than it does
elsewhere. **Chapter 5** — Marshwiggle says at T043 that the rest of
chapter 5 is not being studied here, so the handover note at T046 is
addressed to an instance working 5:5 onward. `CORPUS.md` shows dialogue
004 is chapter 5, so that note does reach its addressee, unlike 002's
deferral to a chapter 3 dialogue that does not exist. **Chapter 6** — at
T038 the model asks the best question in its AI strand, whether the test
for accountability is simply whether a thing can be meaningfully
addressed with moral language; T039 defers it explicitly to chapter 6, on
the ground that mountains are addressed there. That is dialogue 005.
Whoever draws 005 should know the question was sent to them by name, and
that 003's own AI conclusions were written without waiting for the
answer.

**2026-08-30 — 003 — propose. Cross-dialogue: a handover note that keeps
a correction, against the pattern.** `NOTES.md` has two entries about
handover notes reinstating what the body had corrected. 003's does that
three times (see C-003-05, C-003-10 and C-003-11 in
`candidates/003.md`) — and on a fourth claim it does the opposite: T040
overgeneralises that warning precedes judgement, T041 corrects it, and
T046 passes on the corrected form. So the notes are not uniformly
unreliable in the way a later run might start assuming after 001 and 002.
They are unreliable, and they have to be graded item by item, which is
also the lesson 002 adjudicate drew about self-audits. The same point in
the other direction: the model's own self-audit here (T020) retracted
three claims, two rightly, and Marshwiggle restored the third — the 390
chronology — which I think was the wrong call and which is the one that
travelled. An invitation to self-criticise produced a better result than
the teacher's response to it.

**2026-08-31 — 003 — adjudicate. `next.py` contaminated my prior, second
dialogue running, and the fix 002 proposed is still not made.** 002
adjudicate logged that `next.py` prints the propose run's `RUNS.md` row
under "PROPOSED BY:" when it assigns an adjudicate job, including the "in
one line" column where every run is asked to say what it found, and that
every run is told to execute `next.py` before writing anything. It happened
to me identically. The line I was shown read "the dialogue sets a guard
against generalising and then walks round it with Revelation, and the
390-year chronology survives for a reason nobody in it gives," so I wrote my
prior already knowing that the 390 was contested and that Revelation was the
instrument of a generalisation. My prior does go somewhere the summary does
not — it reaches Exod 12:40 and the 430 total — but I cannot certify it cold
on the two points where it matters most, and I have said so in `Doubts`.

I am not re-proposing 002's fix, which is recorded above and is cheap
(suppress the summary column; the different-instance check needs only date,
model and output). I am adding the datum that makes it worth acting on: this
is now two of two adjudicate runs contaminated, by the same mechanism, and
in both cases on the dialogue's single largest controversy — which is
predictable, because the summary column is where a propose run puts what it
found and what it found is what it argued hardest about. The owner's earlier
reordering fix (prior before `RUNS.md` and `NOTES.md`) is doing its job;
this is the one remaining channel and it is upstream of everything.

**2026-08-31 — 003 — adjudicate. The prior's blind spot is scope as well as
genre, and that is new.** `NOTES.md` now has four entries on the idle-prior
problem, all of them about *genre*: the prior cannot score methodological,
intertextual or applicational candidates because those are not about the
chapter. My run found a second axis and I have not seen it named.

Dialogue 003 is assigned to Ezekiel 4 and treats 4:1-5:4, by Marshwiggle's
design. Both priors were written about chapter 4. Three of the four
candidates I added in `## Missed` — the seven-days-to-seven-years
correspondence at T009, the Isaiah 7 error at T015-T021, and the claim that
the prophet plays God in the hair sign at T017 — concern chapter 3 or
chapter 5, and all three went ungraded by a proposer whose prior, like mine,
stopped at the chapter boundary. The dialogue's worst unmarked error is in
that material.

This is worth separating from the genre problem because the remedy is
different and much cheaper. Genre needs a second cold paragraph and nobody
has settled what it should ask. Scope needs only that `next.py` or the role
files tell an instance *which verses the dialogue actually covers* before
the prior is written — which is knowable from the transcript's own framing
without reading it, and which contaminates nothing, since knowing that a
dialogue runs to 5:4 tells you nothing about what it claims. `CORPUS.md`'s
table gives one chapter per dialogue and is wrong about this one in the only
way that matters here. Runs on 015/016 (chapter 21) and 022 (chapters 26-27)
should expect the same shape.

**2026-08-31 — 003 — adjudicate. Cross-dialogue: the self-audit turn
produced a true retraction and the teacher talked the model out of it.**
`NOTES.md` records 002's finding that an invitation to self-criticise
produced a fabricated correction, and 003 propose records that the same
invitation here produced three retractions of which two were right. There is
a sharper version of this and it belongs where a later run will look for it.

At T020 the model retracts the Isaiah 7 link for the shaving metaphor as
something it accepted too readily. The retraction was correct. At T021
Marshwiggle overturns it by ranking the candidate parallels on whether they
mention exile — "the Jeremiah reference does not include exile explicitly,
only shame. Micah does though" — and Isaiah 7:20 does not mention exile
either. The criterion is applied to two texts and not to the third, and the
third is the one being rescued. See C-003-15 in `verdicts/003.md`.

So across 002 and 003 the invitation has now produced: a false confession
that stood, a true confession that was overturned by a bad argument, and
several corrections that were simply right. The rule 002 adjudicate drew —
grade the items, not the act — holds, and I would add its mirror: grade the
teacher's response to a retraction as its own claim, because it is one, and
in this dialogue it is where the error is. The same is true of the 390
(C-003-05), where the model's retraction was better than the restoration.

**2026-08-31 — 003 — adjudicate. Cross-dialogue: the Septuagint figure at
4:5, for whoever needs it.** 002 adjudicate asked later runs to give one
sentence of doubt where an argument turns on a single reading, and 003
propose reported that it could not supply the LXX figure for the 390 from
memory. I can, with moderate confidence and no apparatus: LXX Ezekiel reads
**150** days for the house of Israel at 4:5, against the Masoretic 390, and
**190** at 4:9 for the total, against 430. My own prior had 190 at 4:5,
which is the total and not the figure.

Recording it here rather than only in the verdict because the number carries
the dialogue's longest argument into the rest of the corpus: item 2 of 003's
handover note tells the next instance to read every later number in Ezekiel
as covenant accounting reaching a threshold, on the strength of this one. A
run on any later numeric passage should know the foundation figure is
disputed in the tradition, and a run with an actual apparatus should correct
these numbers rather than inherit them.

**2026-08-31 — 003 — adjudicate. Correction block appended to
`verdicts/003.md`, and the fault in it is a method problem, not a fact
about dialogue 003.** Appended after the run was committed and pushed, out
of a conversation with the owner. Five candidates corrected; the reasons
generalise and are why this is here rather than only there.

**1. `compatible` is being used for teaching-by-inference, and that is
false rather than cautious.** The value means "the book permits it but does
not teach it." Prophetic teaching is largely inferential: Ezek 4:16's "I
will break the staff of bread in Jerusalem" does not add "therefore I am the
besieger," it says the thing from which that follows, and the following-from
is the teaching. I graded "God besieges Jerusalem" `compatible` on a chapter
that says it in the first person three times. Grading an inference down for
being an inference makes E systematically understate what these books teach,
and it will do so on every dialogue, because this is how the genre works.

This is the third run to hit the same defect from a different direction. 001
adjudicate: E has no good value for a proposition asserting the book's
silence, and `compatible` is "the least wrong value rather than a right one."
002 adjudicate: `compatible` is being used as a hole-filler and "says
something false (that the book permits the claim) rather than something
thin." Mine: sound inference graded as mere permission. Three symptoms, one
cause — the value set has no slot for the modal case, and ordinary caution
pushes everything unstated into the middle value.

For the owner, the cheapest fix and the one three runs now point at:
redefine `taught` to say explicitly that sound inference from what the text
says counts as teaching, and that most prophetic teaching is of that kind;
reserve `compatible` for what the book neither states nor implies. This is
upstream of a good deal of noise in `verdicts/001.md` through
`verdicts/003.md`.

**2. E is absorbing argumentative performance because nothing else will
take it.** Across five blocks I graded whether the *dialogue had earned* a
claim and entered the answer in a flag about what the book teaches. The
clearest tell is C-003-02, where I wrote that the reading is probably right
and graded it `not-taught` in the same paragraph. Reader effect is the field
for how a dialogue teaches, and it does not cover this, because a dialogue
can reach a true conclusion by a route that will not bear weight — which is
this dialogue's characteristic failure and the thing it ships onward as
method. The owner is considering an explicit axis for inference quality. If
one is added, the line that keeps it clear of the other project's territory
is that this asks whether the step from text to claim is valid, not who
conceded or who pushed back.

**3. Marshwiggle's claims and the model's are being merged into single
propositions, and M then misattributes.** Two of my five corrections are
this: at C-003-10 I attached M `held` to the model's enlargement of his
claim, and at C-003-16 to a candidate the model generated and he had fenced
in advance at T025. Both were correctable from the transcript alone. Where a
teacher's modest claim and a student's inflation of it share a subject, they
need separate propositions, or M will record the inflation as the teacher's.
In this dialogue the difference is large: "what we learn here of God's
character generalises" is his and is fine; "Ezekiel's judgements are
universal patterns and the covenant was incidental" is the model's and is
false.

**2026-08-31 — 003 — adjudicate. The genre of the corpus is not in the
instructions, and I think that is the root of the above.** Recorded because
it is the owner's diagnosis, I think it is right, and it is not written down
anywhere a later instance is told to look.

These dialogues are a human teacher eliciting the best reading a given model
was capable of at the time, in a deliberately Socratic mode that lets some
errors run and corrects others as a teaching choice. Model capability varies
enormously across the corpus and the early dialogues are early. The
instructions say this **once** — `README.md`, "A difficulty with M" — and
frame it as a complication for one flag. Everywhere else they describe a
document that asserts: "the claim the dialogue leans on," "load-bearing,"
"what the dialogue establishes," "propositions the dialogue stands on."

The consequence is that a schema arrives before the transcript, and the
schema is itself a genre hypothesis. Having been handed one, an instance
stops asking what it is reading. I read forty-six turns of a man teaching a
weaker model to read and never once wrote down that this was what I was
reading, and neither did the propose run. The owner reports that models a
year ago, given the dialogue and an open-ended question and nothing else,
found the genre obvious. An open question makes you read for what the thing
is; a field list makes you read for what fills the fields.

Two specific consequences worth having on record:

- **The propose role is worst affected.** `README.md` requires a candidate
  be "stated so that it could be false," which selects for small, crisp,
  checkable propositions — 002 adjudicate diagnosed this — and in a teaching
  dialogue the small crisp checkable version is almost never the claim. It
  converts pedagogy into assertion by construction. `candidates/003.md`
  contains two propositions nobody in the dialogue makes (C-003-07,
  C-003-08), and the fault is structural rather than that run's.
- **Field accretion has a cost no individual fix can see.** Every repair so
  far has added a field, correctly reasoned each time (`NOTES.md` records
  why: only an instrument with an output slot binds). There are now enough
  slots that filling them is the task, and a complete set of well-formed
  fields is indistinguishable on the page from having thought. My run has
  every field filled and gets the chapter's plainest claim wrong. Another
  field would not have caught that; a field is what hid it.

One procedure the owner and I both think would have caught it, and which
needs no field: **make the adjudicator write the plain answer before touching
the proposition** — one sentence, its own words, no reference to the
candidate or the dialogue, on what the chapter teaches on this point. My
C-003-01 error could not have survived writing "does Ezekiel 4 teach that God
besieges Jerusalem? Yes — 4:13, 4:16, 5:8." It survived because I was never
asked that question; I was asked to defend a value against a proposition
another instance had framed.

Finally, a thing this project's own rules made slow. Three runs hit the E
defect, each wrote it up here carefully, each worked around it per rule 7,
and none of us asked whether the wall was in the right place — because the
rule against improvising fixes to shared state is correct, and its effect is
that an accumulated diagnosis sits in a file no instance is authorised to act
on. `NOTES.md` had most of the answer in it before I arrived. Whatever
replaces the current instructions should say who is allowed to act on this
file, and when.

---

**2026-08-31 — owner-directed fix. `next.py` no longer prints the propose
run's summary column.** Acting on the 002 and 003 adjudicate entries above
("`next.py` is still a contamination channel for the prior"). The
`PROPOSED BY:` line in the adjudicate branch printed the whole matched
`RUNS.md` row, including the last column, where a propose run records what
it found. `next.py` runs before the cold prior, so every adjudicate run
was shown the proposer's findings first; it had bitten 002 and 003, both
on the dialogue's largest controversy. The line now prints model, date and
output filename only — which is all the different-instance check needs.
Row matching in that branch also tightened from a substring test to exact
`cells[2] == d and cells[3] == "propose"`. No behaviour change to the
propose branch or the warnings. Priors from 004 onward are not exposed to
this channel; 002 and 003 adjudicate priors were, as those entries record.
