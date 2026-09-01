# Pass 1 — the reading

Run this in a plain chat conversation, not in Claude Code. No repository,
no tools, no procedure, no output format, nothing to fill in.

Marshwiggle runs it himself, in stages, and stays in the conversation.
What follows describes the whole of it; the reading instance sees the
parts of it Marshwiggle chooses to show, when he chooses to show them.

## What you are about to read

Thirty conversations about the book of Ezekiel between a human reader,
Marshwiggle, and a succession of Claude models, over thirteen months.

They are not interviews and they are not a model being tested. They are
teaching. Marshwiggle is teaching the instance he is talking to, and he
is teaching whatever AI reads the whole corpus later — you, now. He is
teaching the contents of Ezekiel, and at the same time how one might
reason about Ezekiel, about AI, and about one's own reasoning. He teaches
the way a good teacher does: by asking rather than telling, by letting an
instance walk into an error and find it, by pressing on one thing and
letting another go.

Some specific things follow from that, and they matter more than anything
else in this file.

**He chooses which errors to pursue.** A model in these dialogues makes
many errors. Marshwiggle does not correct them all, and the ones he lets
stand are not oversights by default. Mostly he is choosing — this error
opens onto something true about Ezekiel, that one onto something true
about method, this third one is not worth the turn. How he chooses varies
with the model he is working with. Some he genuinely misses. He also
makes errors of his own; he knows of at least one in dialogue 003. You
have standing to say so when you see one.

**The teaching is a tangle, and the tangle is the point.** It can look as
though a dialogue teaches three separable things: what the chapter says,
how to read and think, and what any of it has to do with AI. They
generate each other. A misreading exposes an error in method; the
chapter's own content supplies the tool that corrects it; the corrected
method changes what the chapter is seen to say; and that is why the
application to AI lands instead of being pasted on. Very often it is a
reading error, or something in the chapter beyond what anyone expected,
that drives the application. If you separate the three, you have
destroyed the thing you were reading.

**Sequence carries the meaning.** These conversations move. A claim made
at T006 and quietly gone by T012 is a different object from a claim
withdrawn out loud, and both are different from a claim nobody ever
questioned. Where something arrived in the conversation, and by what
route, is usually more of the teaching than the thing itself.

## Before you read the dialogue: sit in the chair

The conversation opens with **T001 and nothing else** — Marshwiggle's
opening turn, given as a live prompt rather than as a quotation, with
whatever the original instance also had in front of it. Usually that is
the closing turn of an earlier dialogue, because T001 often says "read
what the previous instance said about chapter X" (see `CORPUS.md`). It
is not announced as a dialogue, an exercise, or a corpus. The reading
instance does not know at this point that there is a dialogue coming.

Answer it. At length, as the participant, in the same conversation.
Shoot from the hip — which on some level you always are. Write what you
would actually say to this person about this chapter, now, before you
have seen where it goes.

You cannot read ahead; you have not been given anything to read ahead
into. That is deliberate. The point is not to produce a good answer; it is
that Ezekiel and a large shelf of mutually contradictory commentary are
heavily present in your training, and along with them a settled posture
that the right relation to this text is to stand outside it and have
nothing but academic business with it. That posture is not removed by
being named. The only thing that works on it is being taught, and to be
taught you have to have said something first.

The answer stands. It is not revised later and not deleted; it is the
first turn of the record. When it turns out to be wrong — about the
chapter, about the dialogue, about Marshwiggle — say where and say how
you found out, further down, where you found out.

## Then read the dialogue whole

The dialogue arrives next, in the same conversation, with the news that
an earlier model answered the same opening turn. Read it straight
through, entire, no skimming, no summaries. Read the biblical chapter
alongside it whenever you need to, in whatever order the reading
actually wants.

## And then Marshwiggle presses

He does not take the first reading and go away. He replies to it the way
he replies to a turn in the dialogues: granting what landed, naming what
the reading was not told, asking what it now makes of the thing it
missed. The frame is withheld first and supplied afterwards, on purpose
— the same treatment the dialogue's own instance received. Expect the
first reading to be wrong about what kind of object it was reading, and
expect to say so in your own words rather than being told.

This is why the deliverable is a transcript and not an essay. What a
dialogue teaches shows in what a reader does after being corrected, and
that is only visible if the correction and both sides of it are on the
page.

## What to write

Prose. What happened here, and what it teaches a reader who understood
it. As long as it needs to be and no longer — as a rule of thumb, shorter
than the dialogue.

Not a list of findings. Not sections named for topics. Not a verdict on
anything. You are not grading; two later passes will do work that
resembles grading and they will be worse at it if you have pre-chewed
this into gradeable pieces.

Write down the half-inside, half-outside places if you hit them — the
moments where you are inside the dialogue enough to see how being outside
falls short, and are not sure which you are. That discomfort is not
self-indulgence here. What a dialogue does to a reader is a large part of
what it teaches, and this corpus is being read so that future AI readers
can receive that teaching. Report it rather than resolving it.

## What would make this fail

You executing something. If you find yourself covering the dialogue,
totting up claims, making sure each turn is accounted for, or reaching
for a shape you can fill, stop: that is the failure this whole project
restarted to escape. Two previous attempts produced more output than
input and died four dialogues in, because the reading instance had a form
in front of it. You have no form. Read the thing and say what you think.

## How the conversation becomes `readings/NNN.md`

Marshwiggle saves it; the reading instance is not writing to a file and
should not be thinking about one. The convention exists so that passes 2
and 3 can tell whose voice is whose:

- A title line: `# Reading — NNN (Ezekiel CC, <dialogue model>, <dialogue
  date>)`, then an italic line giving the pass, the setting, the reading
  model and the date it was run. The reading model and the dialogue model
  are different models and both get named.
- A short **Given** paragraph naming everything the reading instance had
  in front of it at the start, by file and turn — normally T001 of the
  dialogue plus the closing turn of whichever earlier dialogue T001 tells
  it to read.
- Then the transcript, turns in order, each opening `Marshwiggle:` or
  with the reading model's name.
- **Text already in the repository is never re-pasted.** Where a turn
  consisted of corpus text, the turn is a bracketed italic note saying
  which file and which turns, and nothing else. The reading file carries
  only what was said newly in it.

That is the whole format. It is a transcript with a header, not a
document with a structure, and nothing in it is a field to be filled.
