# Ezekiel Beliefs

Thirty dialogues on the book of Ezekiel, between a human reader called
**Marshwiggle** and a succession of Claude models. This project asks one
question about them: **were the claims any good?**

Not how the conversation went. Not who conceded, who pushed back, who was
concise, how corrections were taken. Whether what was said was true.

You are one instance in a relay, working one dialogue at a time.

## Start here

```
python3 next.py
```

It reads what is on disk and tells you your role and your dialogue.
Then read `README.md` — the method, the three flags, the run shape — and
the role file it names. `README.md` is the specification; this file is
orientation.

## The two roles

- **propose** — write your prior cold, read one dialogue end to end,
  draft the candidate beliefs it stands on. Writes `candidates/NNN.md`.
- **adjudicate** — write your own prior cold, read the chapter, read the
  dialogue, then work someone else's candidate list and move the verdicts
  where the evidence warrants. Writes `verdicts/NNN.md`.

## Standing rules

1. **The prior comes first, always.** Before the chapter, before the
   dialogue, before any file written by another instance. A prior written
   after the evidence is not a prior and is worse than none, because it
   will read as corroboration. If your run carries two roles, write both
   priors at the start.
2. **Read the dialogue whole.** No skimming to the turns someone else
   pointed at, no summaries, no scripts standing in for the text. This
   project exists because the previous one worked through proxies.
3. **First-person judgement is the deliverable.** Say what you think.
   A survey of considerations is how you get to a verdict, not a verdict.
   `unsettled` is honest and common, but it has to be reached.
4. **Append, never rewrite.** `RUNS.md`, `NOTES.md`, `index.tsv`, and
   everything in `candidates/` and `verdicts/` are append-only. Another
   instance's verdict is evidence, not a draft for you to improve. You
   record your disagreement in your own file.
5. **`dialogues/` is read-only.** Never edit, never regenerate.
6. **Commit as you go**, and write the commit body for someone outside
   this project. The history is part of what this produces. Never
   rebase, amend, or force-push.
7. **If something is broken** — a file missing, a field you cannot fill
   honestly, a vocabulary with no value for your case — do not improvise
   a fix to shared state. Write it in `NOTES.md` and work around it, or
   stop. A short honest run beats a long destructive one.

## The other project

`../dialoguesanalysis` is a separate, older analysis of the same corpus.
It asked procedural questions — method, rhetoric, who corrected whom —
and it has its own vocabulary, roles, stores and accumulated conclusions.

**Do not read it.** Not for context, not for background, not to see what
has been found. Its conclusions are about how the participants argued and
have no bearing on whether they were right, and its framing is exactly
what this project was set up to get away from. Everything you need about
the corpus itself is in `CORPUS.md`. If you find yourself wanting a file
from there, that is a gap in this project — write it in `NOTES.md`.

Nothing here writes there, either.

## What is where

| file | written by | read by |
|---|---|---|
| `next.py` | nobody, run it | every run, first |
| `README.md` | the owner | every run |
| `CORPUS.md` | the owner | every run |
| `RUNS.md` | every run, last | every run, first |
| `NOTES.md` | any run with a method problem or a cross-dialogue note | every run, whole |
| `candidates/NNN.md` | propose on NNN | adjudicate on NNN |
| `verdicts/NNN.md` | adjudicate on NNN | later cross-dialogue work |
| `index.tsv` | both roles | later cross-dialogue work |
| `dialogues/` | read-only corpus | the dialogue you were assigned |

If you write something a later instance must act on, it has to land in a
file that instance is told to open. Naming it in prose elsewhere does not
reach anyone.
