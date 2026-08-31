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
