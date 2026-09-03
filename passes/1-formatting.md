# Pass 1 — formatting a raw reading

This is housekeeping, not reading. Marshwiggle runs pass 1 in a plain
chat (`passes/1-reading.md`), then drops the conversation here as a raw
file. Your job is to turn that raw file into `readings/NNN.md` in the
house format, working out everything he did not tell you. You are not
editing, improving, summarising or commenting on the reading. The words
of the transcript pass through untouched.

## What you are given

A raw file containing **the three AI turns only**, separated by lines of
`***`. Marshwiggle's own turns are not in it, because all three are
either corpus text or the same two messages he sends every run.

And, in his message, some subset of:

- the chapter ("this is the Ezekiel 6 one");
- the model of the *dialogue*, if the chapter needs it to disambiguate;
- which herald message(s) were sitting in project knowledge alongside
  T001 — usually named by chapter, e.g. "he had the chapter 5 note".

Anything he does not say, you work out. Anything you cannot work out,
ask before writing the file — do not guess in a header.

## Work out the dialogue

`dialogues/` filenames are `NNN_<model>_<date>_ezekiel-CC.txt` and
`CORPUS.md` has the table. Match on chapter.

- **Four chapters have two dialogues** — 21 (`015`/`016`), 24
  (`019`/`020`), 29 (`024`/`025`). If Marshwiggle named the chapter and
  not the model, ask. `024` and `025` are both Opus (4.6 and 4.5), so
  "Opus" alone does not settle 29 either; ask for the date or the id.
- **`022` is one dialogue on two chapters**, 26 and 27.
- IDs are sequence positions, never chapter numbers.

Take the id, chapter, dialogue model and dialogue date **from the
filename you matched**, never from memory and never from the raw file.
(`readings/005.md` was headed "Ezekiel 28" for a dialogue on chapter 6;
that is the mistake this rule exists to prevent.)

## Work out the reading run

- **Reading model**: **Opus 5, until Marshwiggle says otherwise.** It is
  *not* the dialogue model, and both get named in the header. The italic
  line reads `Opus 5`; the speaker label on the reading's turns is
  `Opus`, matching the existing files. If he names a different model for
  a particular run, use it, and label the turns with its short name
  (`Sonnet`, `Fable`). Never infer a model from prose style.
- **Run date**: the mtime of the raw file, unless Marshwiggle gives one.
  Say in your report which you used.

## Work out what was given at the start

The reading instance was given T001 of the dialogue as a live prompt,
plus whatever herald messages Marshwiggle had put in project knowledge.
Usually there is exactly one, and T001 itself points at it ("try reading
what the previous instance of Claude said about chapter X"). Read T001;
it will normally tell you which, and Marshwiggle will confirm.

**Heralds are named by chapter, never by id** — his message and T001
both say "the chapter 5 note", not "the note from 004". Resolve chapter
to file exactly as above, and note that the ambiguity is the same one:
"the chapter 24 note" could be `019` or `020`, "chapter 29" could be
`024` or `025`, "chapter 21" could be `015` or `016`. If T001 does not
settle it and Marshwiggle has not, ask. Where T001 names two chapters
(`019`/`020` point back at `017` and `018`; `024`/`025` across
`021`–`023`), expect more than one herald.

To locate a herald message: it is the last **standing** version of a
message the model wrote to whatever model reads next. Most begin with a
marker line — `Message to future instances studying Ezekiel:`, or `For
future instances`, or a near variant — and run to the end of that turn.
Sometimes the marker sits on the same line as the `[TNNN] Opus:` label
rather than on its own; search for the phrase, not for a line start.

**It is not always in the final turn.** Marshwiggle habitually presses
after the herald is drafted, and what follows varies:

- the model restates the whole herald, revised, in a later turn — then
  the *last* full statement is the herald (`005` at T054, `006` at T024);
- the conversation simply continues on other business afterwards — then
  the herald stands where it was written (`010` at T060, with two later
  turns about publishing that are not part of it);
- the model revises only a paragraph of it — then the herald is the
  original turn **as amended**, and the Given paragraph should name both
  turns (`018`, T042 amended by T044).

Where a dialogue has no marker phrase anywhere (`001`, `002`, `003`,
`024`, `026`–`030`), the closing turn is the herald.

You are not pasting any of it. You only need to identify it precisely
enough to name it by file and turn. Check your identification against
the reading's first AI turn: if it opens by summarising a note, that
note is what you should have found. If the two disagree, ask
Marshwiggle what he actually pasted — he is the only authority on
that.

## The file to write

`readings/NNN.md` — `.md`, three digits, zero-padded. (Some existing
readings are `.txt`; those are strays, not a precedent.) If the file
already exists, stop and ask.

```
# Reading — NNN (Ezekiel CC, <dialogue model>, <dialogue date>)

*Pass 1. Plain chat, <reading model>, run <YYYY-MM-DD>. Transcript.*

**Given at the start:** T001 of `dialogues/<full filename>`,
verbatim and unlabelled, as a live prompt; and the closing turn of
`dialogues/<full filename>`, which T001 tells its reader to consult.
Nothing else — no repository, no `CORPUS.md`, no knowledge that a
dialogue was coming.

---

Marshwiggle:

*[T001 of dialogue NNN, verbatim.]*

<Reading model>:

<first AI turn, verbatim>

Marshwiggle:

*[The whole of dialogue NNN, pasted, followed by:]*

<Marshwiggle's second message>

<Reading model>:

<second AI turn, verbatim>

Marshwiggle:

<Marshwiggle's third message>

<Reading model>:

<third AI turn, verbatim>
```

Notes on that shape:

- `<dialogue model>` and `<dialogue date>` in the title are the dialogue's,
  from the filename. The italic line names the *reading* model. Both
  models appear; they are different models.
- The chapter is written as the bare number in the title (`Ezekiel 6`),
  and `26–27` for `022`.
- For a reading of `001`, or any dialogue whose T001 points at nothing,
  the Given paragraph names T001 alone and drops the second clause.
  If more than one herald was in project knowledge, name each by file.
  Say "the closing turn of" only when the herald really is the closing
  turn; otherwise name the turn — "the herald message of
  `dialogues/010_...txt` (T060)", or "…(T042, as amended at T044)".
- The `NNN` in both bracketed notes is the dialogue you resolved above —
  the same dialogue throughout; a reading is of one dialogue only. The
  second note carries it because pass 2 reads these files without the
  header in view.
- **Marshwiggle's second and third messages are the same every run** —
  the "the reason I sent you that message with that context…" message,
  and the "as you can imagine, there are other dialogues…" message.
  Copy them verbatim from an existing reading (`readings/001.md` is
  clean). If he tells you he varied one, use what he gives you.
- **Nothing from the corpus is ever re-pasted.** Where a turn was corpus
  text, it becomes the bracketed italic note and nothing else.

## Handling the raw text

- Split on the `***` lines; discard them. Exactly three AI turns should
  fall out. If you get a different number, stop and ask.
- Speaker labels sit on their own line, followed by a blank line, then
  the turn. One blank line between blocks.
- Pass the prose through unchanged: no rewrapping, no fixing the
  reading's spelling, no smoothing, no cutting. Strip only trailing
  whitespace and collapse runs of blank lines to one.
- Hebrew, italics and markdown inside the turns stay as they are. Leave
  the invisible RTL marks alone.
- Use straight backticks around filenames; `readings/003.txt` has a
  curly one, which is a typo.

## Report back

Two or three lines: which dialogue file you matched and how, the reading
model and run date and where each came from, which herald you identified
and by which marker line, and anything you guessed rather than knew.
