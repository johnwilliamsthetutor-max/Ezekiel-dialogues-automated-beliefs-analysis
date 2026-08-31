#!/usr/bin/env python3
"""What should this instance do?

Run me first, from anywhere:  python3 next.py

I answer "run the next propose or adjudicate" by looking at what is on
disk. I decide nothing you could not work out by hand; I exist so that a
blank instance does not have to, and so that two instances asked the same
question get the same answer.

Rule: adjudication comes before proposal. If any dialogue has candidates
and no verdict, adjudicate the lowest such dialogue. Otherwise propose
the lowest dialogue in the corpus that has no candidates.
"""
import re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
CORPUS = HERE / "dialogues"

def ids():
    return sorted({m.group(1) for p in CORPUS.glob("*.txt")
                   if (m := re.match(r"(\d{3})_", p.name))})

def logged():
    """(dialogue, role) pairs that RUNS.md records as completed."""
    out = set()
    runs = HERE / "RUNS.md"
    if runs.exists():
        for line in runs.read_text().splitlines():
            cells = [c.strip() for c in line.split("|")]
            if len(cells) > 4 and re.fullmatch(r"\d{3}", cells[2] or ""):
                out.add((cells[2], cells[3]))
    return out

def main():
    corpus = ids()
    if not corpus:
        sys.exit(f"no dialogues found in {CORPUS}")
    have_c = {i for i in corpus if (HERE / "candidates" / f"{i}.md").exists()}
    have_v = {i for i in corpus if (HERE / "verdicts" / f"{i}.md").exists()}
    log = logged()

    warn = []
    for i in sorted(have_c - {d for d, r in log if r == "propose"}):
        warn.append(f"candidates/{i}.md exists but no propose row in RUNS.md "
                    f"— a run may have crashed before logging. Write it up in "
                    f"NOTES.md and add the row.")
    for i in sorted(have_v - {d for d, r in log if r == "adjudicate"}):
        warn.append(f"verdicts/{i}.md exists but no adjudicate row in RUNS.md "
                    f"— same. Write it up and add the row.")
    for d, r in sorted(log):
        f = HERE / ("candidates" if r == "propose" else "verdicts") / f"{d}.md"
        if not f.exists():
            warn.append(f"RUNS.md logs {r} on {d} but {f.name} is missing. "
                        f"Something is badly wrong: stop and write it up.")
    for w in warn:
        print(f"WARNING: {w}\n")

    pending = sorted(have_c - have_v)
    if pending:
        d = pending[0]
        who = []
        for line in (HERE / "RUNS.md").read_text().splitlines():
            cells = [c.strip() for c in line.split("|")]
            if len(cells) > 4 and cells[2] == d and cells[3] == "propose":
                who.append(cells)
        print(f"ROLE:      adjudicate\nDIALOGUE:  {d}")
        print(f"READ:      roles/adjudicate.md")
        print(f"WRITE:     verdicts/{d}.md")
        print(f"INPUT:     candidates/{d}.md")
        if who:
            # Identity only — date, model, output. NOT the last column, where
            # the propose run records what it found: the adjudicator runs this
            # before writing a cold prior, and that column is exactly what must
            # not reach them first. See NOTES.md, 002/003 adjudicate entries.
            c = who[0]
            print(f"PROPOSED BY: {c[4]}, {c[1]}, output {c[5]}")
            print("  Check that row is not this run. Adjudicate must be a "
                  "different instance than propose.")
        if len(pending) > 1:
            print(f"\n({len(pending)-1} more awaiting adjudication: "
                  f"{', '.join(pending[1:])})")
        return

    todo = [i for i in corpus if i not in have_c]
    if not todo:
        print("Nothing pending. Every dialogue is proposed and adjudicated.\n"
              "What to do about multi-dialogue and corpus-level work was "
              "deferred until this point — ask the owner.")
        return
    d = todo[0]
    print(f"ROLE:      propose\nDIALOGUE:  {d}")
    print(f"READ:      roles/propose.md")
    print(f"WRITE:     candidates/{d}.md")
    print(f"SOURCE:    {next(CORPUS.glob(f'{d}_*.txt')).name}")
    print(f"\n({len(todo)-1} dialogues after this one.)")

main()
