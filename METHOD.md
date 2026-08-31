# Method

## What this project is for

The corpus is thirty teaching dialogues on Ezekiel between Marshwiggle
and a succession of Claude models. The deliverable is **a record for
future AI readers**: something a later model can read alongside or
instead of four hundred thousand words, in which the teaching still
operates. Not a summary, not an audit, not a ledger of graded claims.

Everything else — whether the dialogues got Ezekiel right, how the models
changed over thirteen months, what to make of the paired chapters — waits
until the record works for a few dialogues. Read `CORPUS.md` before
reading any dialogue; it holds the facts about ids, chapters and pairs
that you will otherwise get wrong.

## Three passes

**1. The reading** (`passes/1-reading.md`) → `readings/NNN.md`
Plain chat, not Claude Code. No repository, no tools, no output format.
The instance answers Marshwiggle's opening turn cold before reading any
further, then reads the dialogue whole and writes prose about what
happened and what it teaches.

**2. The proposal** (`passes/2-proposal.md`) → `proposals/NNN.md`
Claude Code, with the reading in context. An essay on what the dialogue
teaches a reader who understood it, preserving the order of discovery.

**3. The reply** (`passes/3-reply.md`) → `replies/NNN.md`
Claude Code, fresh instance, with everything in context. A reply to the
proposal, in the register of the corpus itself. Its first question is
whether the proposal flattened the reading.

Three documents per dialogue, in the same register the dialogues are in.
A record made of reading, essay and reply is dialogic, which is the only
form in which a Socratic teaching survives being written down. A ledger
would hand forward conclusions to be absorbed — precisely the reception
these dialogues warn against.

## Rules that hold across all three

- **No forms, no fields, no grids, no numbered claims.** Everything is
  prose. The distinctions that matter — who is committed to a claim, and
  what the claim is about — are held in the writing, never as headings.
  A form protects the instance against being taught, and being taught is
  the method.
- **Output is shorter than input.** Each pass produces less than the
  dialogue it reads. The first attempt inverted this and died at three
  dialogues of thirty.
- **No coverage requirement.** Four things carried forward beat twelve.
- **No driver script.** Not until the method has survived several
  dialogues run by hand. `next.py` existed before the method was stable
  and the driver became the thing being maintained.
- **The corpus is read-only.** Nothing writes to `dialogues/`.

## What killed the first two attempts

Both are preserved on the tag `v1-deprecated-methods`; recover any part
with `git checkout v1-deprecated-methods -- <path>`.

The second attempt had the right instinct — one instance proposing a
read, another checking it — and one fatal feature: the reading role had a
form. Seven required fields per candidate meant attention went to filling
fields rather than to reading. It produced eight hundred lines of
candidates and fifteen hundred lines of verdicts for a single dialogue,
which then made every subsequent dialogue more expensive than the last.
It stopped at 003.

Its cold prior was aimed at a real bias — Ezekiel and a shelf of
contradictory commentary sit heavily in the training data, along with a
settled posture that the right relation to this text is to stand outside
it with only academic business there. Naming that bias did not dislodge
it. In pass 1 the prior survives with a different trigger: answer
Marshwiggle's actual opening question first, and let the dialogue work on
the answer.
