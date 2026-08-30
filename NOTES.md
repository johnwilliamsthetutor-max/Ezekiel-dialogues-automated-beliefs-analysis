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

**2026-08-30 — 001 — propose. No biblical text in the repository.**
There is no copy of Ezekiel anywhere in this project, so I judged E and
checked Hebrew claims from my own knowledge of the Masoretic text. Two of
my twelve candidates (C-001-06, C-001-07) turn entirely on whether a
particular word stands at a particular verse — *baraq* at 1:13, and the
wings-and-going clause at 1:24 — and they fail if my recall is wrong. I
have said so in each block and asked the adjudicator to verify. This is
not something I should fix by adding a text to shared state, but the
owner may want to decide whether `dialogues/` should be joined by a
source text, or whether working from memory is deliberate. If it is
deliberate, `README.md` should say so, because the role file's
instruction to "check Hebrew claims rather than inheriting them" reads as
though a text were available.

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
