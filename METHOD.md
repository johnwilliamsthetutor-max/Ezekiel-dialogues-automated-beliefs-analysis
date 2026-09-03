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
Marshwiggle runs it himself and stays in it. The instance is given the
dialogue's opening turn as a live prompt — not told it is a dialogue,
not told there is a corpus — and answers it cold. Then it is given the
dialogue and reads it. Then Marshwiggle presses on the reading, usually
by supplying the frame he withheld, and the reading moves. The saved
file is the transcript of that, header and all: two voices, and a
correction in the middle of it. Marshwiggle saves the raw turns and a
Claude Code instance formats them; `passes/1-formatting.md` is that
housekeeping briefing, and it is not part of the reading. Passes 2
and 3 must read it as a conversation and take its last word, not its
first, as its position.

**2. The proposal** (`passes/2-proposal.md`) → `proposals/NNN.md`
Claude Code, with the reading in context. An essay on what the dialogue
teaches a reader who understood it, preserving the order of discovery.

**3. The position** (`passes/3-position.md`) → `positions/NNN.md`
Claude Code, fresh instance, with everything in context. An essay by
someone who has read the other two, on the dialogue rather than on the
proposal, taking a position of its own and standing without them.

Three documents per dialogue, in the same register the dialogues are in.
A record made of a transcript and two essays that answer it and each
other is dialogic, which is the only form in which a Socratic teaching
survives being written down. A ledger
would hand forward conclusions to be absorbed — precisely the reception
these dialogues warn against.

## Rules that hold across all three

- **No forms, no fields, no grids, no numbered claims.** Everything is
  prose. The distinctions that matter — who is committed to a claim, and
  what the claim is about — are held in the writing, never as headings.
  A form protects the instance against being taught, and being taught is
  the method.
- **No coverage requirement.** Four things carried forward beat twelve.
- **The corpus is read-only.** Nothing writes to `dialogues/`.
- **Nothing in the corpus is copied into the record.** Where a pass needs
  to point at corpus text, it names the file and the turns. The three
  documents hold only what was said newly in them. Pass 3 is the
  exception, and only where the words are load-bearing: it is meant to be
  readable without the dialogue open, so it quotes what an argument turns
  on. Passes 1 and 2 point.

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
