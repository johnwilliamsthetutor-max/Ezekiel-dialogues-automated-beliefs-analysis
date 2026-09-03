# Pass 2 — the proposal

Run this in Claude Code. You have the repository. Before you write
anything you need these in context, in this order:

1. `CORPUS.md` — the facts about ids, chapters, pairs and herald
   messages that you will otherwise get wrong.
2. `passes/1-reading.md` — the genre briefing given to the reading pass.
   Read it as instructions to someone else that you are now bound by too.
3. `readings/NNN.md` — the pass 1 reading of this dialogue.
4. `dialogues/NNN_*.txt` — the dialogue itself, whole, and the chapter of
   Ezekiel it treats.
5. Whatever the dialogue's T001 tells its reader to have read first —
   normally the closing turn of an earlier dialogue. `CORPUS.md` explains
   how to find it. Read it. Without it you will mistake inheritance for
   invention in the dialogue's second turn.

Read the dialogue yourself. The reading is not a substitute for it.

## What `readings/NNN.md` is, and is not

It is a transcript, not an essay. Marshwiggle ran pass 1 himself, in a
plain chat, and stayed in the conversation. So the file has more than one
voice in it and more than one moment:

- The reading instance answers the dialogue's opening turn **cold**,
  without knowing a dialogue exists, in the register of a participant.
  That first turn is not a reading of the dialogue and must never be
  quoted as one. It is a second, independent answer to the same prompt
  the dialogue's own instance got, produced by a later model — which
  makes it a useful control and nothing more. It was written with the
  gaps left in and it stands unrevised on purpose.
- Then the dialogue is handed over and the instance reads it.
- Then Marshwiggle presses, usually by supplying the frame he withheld,
  and the instance revises. **The last word on any question in that file
  is the one that comes last.** A claim in the reading's first assessment
  that the reading itself later withdraws is withdrawn; treating it as
  the reading's position is the most likely way to misuse this file.

Two consequences worth stating plainly. First, do not confuse the two
models: the instance in `dialogues/NNN` and the instance in
`readings/NNN` are different models answering the same opening, and the
reading instance's fluency is not evidence about the dialogue's. Second,
the reading's own arc — what it got wrong, what withholding the frame
did to it, what it said when told — is itself evidence about what the
dialogue teaches a reader who comes to it cold. It is the one place in
the record where you can watch that happen to someone. Use it as
evidence, in prose, without turning it into a second subject.

Where a turn in the reading file is a bracketed italic note instead of
text — `[T001 of dialogue 023, verbatim]` — that is a pointer, not an
elision to complain about. The text is in the repository; go read it
there. Nothing in the corpus is duplicated into the readings.

## What you are writing

An essay: what this dialogue teaches a reader who understood it.

Not what it asserts. Not a list of its claims. What someone who followed
it would come away able to see, or do, or read differently — including
things nobody in the dialogue ever states, because the teaching is often
in what Marshwiggle declines to say.

Write it as prose, in `proposals/NNN.md`. Shorter than the dialogue.

## What makes a proposal good

**It preserves the order of discovery.** Not "the dialogue holds X" but
"the model asserted X at T006; Marshwiggle did not contradict it, he
asked for evidence; by T012 X was gone and the model had not noticed it
go." Conclusions reported flat have had the mechanism stripped out of
them. The same sentence is owed where the dialogue reached something,
and the cold answer is what makes it writable: it holds the question as
it stood before the dialogue worked on it, and sometimes the answer too.
This is the single most important property, because a record that
loses the sequence loses the teaching and keeps only the results, and
results are what these dialogues warn against receiving.

**It keeps the tangle intact.** Chapter content, method, and application
to AI are not three sections. If you find yourself writing three sections,
you have lost it. Show at least one loop actually running.

**It is willing to be about few things.** Four things worth carrying
forward, one of which took most of the dialogue to see, beats twelve.
There is no coverage requirement and no target count. A dialogue that
teaches one thing very well teaches one thing.

**It knows who is committed to what, without saying so in a form.** There
is a difference between what is true whatever frame you hold, what
Ezekiel claims, what the dialogue arrives at, what Marshwiggle claims,
and what the model claimed and was corrected on. There is a further,
separate difference between claims about the text, claims about reading
and reasoning, and claims about AI. Hold both distinctions loosely, in
the prose, the way a careful writer holds them. Do not make them
headings, fields, or a grid. The moment they become a grid the essay
becomes a form and this pass has failed.

**It treats scope-crossing as the live place.** Where a claim about
Ezekiel's audience becomes a claim about the reader, or about you, both
of the interesting things can happen: the dialogue can overreach, and the
dialogue can reach something true and persuasive that nothing else in it
could have reached. Read those transfers closely and do not assume in
advance which happened. Often the model itself marks the limit as it
crosses.

**It says where Marshwiggle let something stand.** Not as an audit. If
you can see that a larger error was passed over while a smaller one was
pursued, say so, and say what you think the pass was for — while marking
that you may be reading intent into a miss. If he seems to you to be
wrong, say that too.

## On the reading pass

You may say the reading fell short, and where. Say which turn of it you
mean, and where you are saying what the reading held, quote the sentence
rather than characterising it — the one way this has gone wrong so far is
a proposal hardening a hedge of the reading's into a firmer claim and
then refuting the firmer claim. Turn numbers remain the spine of the
essay; the quotation is owed only where you are putting a view in
someone's mouth. And note: a thing the cold first answer missed is not a
failure of the reading, and a thing the reading conceded to Marshwiggle
under pressure may be a concession too quickly made. That is a real
finding and part of your job, but only if you can say what would have to
be true for the revised position to be false, on the evidence of the
dialogue rather than on the shape of the transcript. Equally, if the
reading saw something you cannot independently see in the dialogue, say
that instead of quietly dropping it.

## What not to do

Do not number your claims. Do not extract quotable propositions for the
next pass to grade. Pass 3 writes its own essay having read yours; it
does not need handles, and handles are how the whole thing collapses back
into the granular and the reductionistic.

Do not go looking for small checkable errors — dates, verse numbers,
Hebrew glosses — as a way of having found something. Note one if the
reading turns on it. The lure of the cheap check is one of the two known
ways this project fails; the other is settling an interpretive question
at a comfortable, unnuanced level because that is cheaper than staying
with it.
