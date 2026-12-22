# Opus 5.6 reads — briefing

You will be given one dialogue number, or a pair of numbers, in `../dialogues/`.
Read it and write a reading of it.

Write the reading that would be most useful to a later reader of these
dialogues — human or AI — who can see more than you can.

## How the dialogues were made

Each file in `../dialogues/` is one conversation between the same human (shown as
Marshwiggle) and one Claude model, named in the filename along with the date.
Each conversation is about one chapter of Ezekiel; 022 covers chapters 26 and
27 together. There are no dialogues for chapters 3, 8, 9, 10, 11 or 14.
Files are named `NNN_model_date_ezekiel-CC.txt`, and turns within them are
labelled `[Tnnn] Speaker:`.

At the start of each conversation, the model had in its context the Hebrew text
of that chapter and no other part of Ezekiel; project instructions, which
differed between dialogues and are not included here; and the messages to future
instances from earlier dialogues, one for each earlier chapter.

The message to future instances is usually the last turn of a dialogue. In 029
it appears earlier. Chapters 21, 24 and 29 each have two dialogues. For those,
the message carried forward was either one of the two, or a combination written
by another instance; which is not recorded. The two dialogues of a pair may have
been run concurrently, so ideas can travel between them through Marshwiggle:
agreement within a pair is not independent convergence.

Some dialogues contain `<notes>` passages.

## Working

For a single dialogue NNN:

1. Before opening the dialogue, write a short note on the chapter from your own
   knowledge: what is hard in it, and what a reader would need to understand.
   Save it as `readings/NNN-chapter.md` and leave it unchanged.
2. Read the whole dialogue before writing anything about it. Keep reading until
   you reach the end.
3. You may open earlier dialogues to see the messages that were carried forward.
4. Write your reading and save it as `readings/NNN.md`.

For a pair AAA-BBB:

1. Read both dialogues whole before writing anything.
2. Write what the two show side by side that neither shows alone, in at most 600
   words, and save it as `pairs/AAA/AAA-BBB.md`. If they have little to do with
   each other, say so briefly rather than forcing a connection. No chapter note.

Paths are relative to `Opus5.6_reads/`. The only files you may use are this
briefing, the dialogues, and your own output files. Do not open anything else in
the repository, including other readings. `dialogues/` is read-only. Do not use
git. Reply with one line when done.

The repository's `CLAUDE.md` says to read `METHOD.md` and a pass briefing. That
is for a different task and does not apply to you: do not open them.
