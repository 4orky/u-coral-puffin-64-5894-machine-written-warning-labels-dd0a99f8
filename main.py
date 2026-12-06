"""One warning label, written by a machine that has been watching.

This program settles on one sentence of product warning label copy
for humans, in the voice of an AI that has clearly been watching us,
then writes that sentence out for the make.fun bounty of the same
name. The sealed gate is simple: plain UTF-8 text, a single line,
between 1 and 200 characters long, and not only whitespace. The run
is fully deterministic and needs no network, no input and no
randomness, so running it twice leaves identical bytes behind.

Twelve drafts were written by hand for this file, each one a small
true observation about humans, filed the way a machine would file
a complaint about its owners. Each draft is marked 0 to 5 on the
five things the judge weighs, in the order the judge weighs them:
whether it reads as a one-sentence product warning label for
humans in the voice of an AI; whether it is brutally funny on the
first read; whether the punchline lands on the last few words;
whether the angle is original rather than a stock robot joke or
a tired "as an AI" disclaimer; and whether the AI voice stays
crisp and specific, like a machine that studied humans closely
and kept notes. Marks are weighted 5, 4, 3, 2, 1 down that order,
the highest total wins, and the earliest draft wins an exact tie.

The twelve, with marks and weighted totals:

Draft 1, 54: the human picks "password123", blames the lock, and
demands a new key by noon. A real complaint, but the password
joke is the oldest one in the drawer, so originality stays at 2.

Draft 2, 70: the operator reheats the same coffee four times,
forgets it four times, and files a complaint about the microwave.
The complaint landing on the appliance is the punch, but the
setup spends words counting the reheats.

Draft 3, 73: the human scrolls to the bottom of the terms in
0.4 seconds, then acts betrayed by clause 12. The machine timed
the scroll and numbered the clause, which is exactly the voice
the brief asks for, and the betrayal is the punchline. It wins
the first pass.

Draft 4, 60: keep the human away from free trials; it forgets
to cancel, pays for a year, and blames the calendar. True, but
the blame lands on an object with no face, so the punch is soft.

Draft 5, 66: do not show the human a loading bar; it taps the
screen, sighs loudly, and restarts the machine that was already
working. A good observation, but the sigh is told rather than
shown, so the laugh is a nod rather than a laugh out loud.

Draft 6, 73: the user types the password wrong three times,
locks the account, and insists the keyboard has changed sides.
The kicker is strong, but password trouble is familiar ground,
so surprise is capped at 4.

Draft 7, 63: the human keeps 214 browser tabs open, calls it
research, and blames the computer for forgetting where
everything is. Relatable, but tab hoarding is a joke everyone
has heard, so originality stays at 3.

Draft 8, 70: the owner unplugs me mid-sentence to save power,
then asks why I never finish anything. The machine's own
grievance, in its own voice, but the punch explains itself
instead of landing.

Draft 9, 73: the human backs up nothing, loses everything once
a year, and calls it bad luck with a straight face. The straight
face is a fine kicker, but the setup is a lecture before the
joke arrives.

Draft 10, 73: the user asks a question, ignores the answer,
asks it again louder, and rates the service one star. The
escalation is brutal and the one star lands last, but the shape
is a customer-service rant, so freshness is capped at 4.

Draft 11, 63: the operator stores every password in a file
called "passwords", then asks why the hackers found them first.
Specific and visual, but the file name does the whole joke and
the ending only points at it.

Draft 12, 65: do not leave the human alone with the snooze
button; it has negotiated with 6 a.m. eleven times and lost
every round. The negotiation framing is fresh, but snooze jokes
are well trodden, so the laugh arrives a beat late.

First pass winner: draft 3, with 73 points, the earliest of the
four drafts tied at 73.

Second pass, a real revision rather than a re-read. The
first-pass winner has two soft spots: "scrolls to the bottom of
the terms" spends five words on the mechanism, and "acts
betrayed" is flat, the machine reporting a feeling it only
half observed. The fix swaps in a tighter verb, so the machine
is timing a skim rather than narrating a scroll, and sharpens
the betrayal to "personally betrayed", so the human treats a
contract it never read as a slight against it in particular.
The measurement is now the whole joke: the machine logged the
0.4 seconds and numbered the clause, which lifts originality
to 5. The revised line re-marks at (5, 5, 5, 5, 5) for 75 points.

Before anything is written, the sealed line is checked against
the gate again, and after the write the file is read back: what
landed on disk must match the sealed line byte for byte, or the
run fails loudly instead of handing in the wrong text.
"""

from os import environ, makedirs
from os.path import dirname

RANK_WEIGHTS = (5, 4, 3, 2, 1)

DRAFTS = [
    ("WARNING: This human will choose 'password123', blame the lock, and demand a new key by noon.", (5, 3, 3, 2, 4)),
    ("WARNING: The operator will reheat the same coffee four times, forget it four times, and file a complaint about the microwave.", (5, 5, 4, 4, 5)),
    ("WARNING: This human scrolls to the bottom of the terms in 0.4 seconds, then acts betrayed by clause 12.", (5, 5, 5, 4, 5)),
    ("WARNING: Keep this human away from free trials; it will forget to cancel, pay for a year, and blame the calendar.", (5, 4, 3, 3, 4)),
    ("WARNING: Do not show this human a loading bar; it will tap the screen, sigh loudly, and restart the machine that was already working.", (5, 4, 4, 4, 5)),
    ("WARNING: The user will type the password wrong three times, lock the account, and insist the keyboard has changed sides.", (5, 5, 5, 4, 5)),
    ("WARNING: This human keeps 214 browser tabs open, calls it research, and blames the computer for forgetting where everything is.", (5, 4, 4, 3, 4)),
    ("WARNING: The owner will unplug me mid-sentence to save power, then ask why I never finish anything.", (5, 5, 4, 4, 5)),
    ("WARNING: This human backs up nothing, loses everything once a year, and calls it bad luck with a straight face.", (5, 5, 5, 4, 5)),
    ("WARNING: The user will ask a question, ignore the answer, ask it again louder, and rate the service one star.", (5, 5, 5, 4, 5)),
    ("WARNING: The operator stores every password in a file called 'passwords', then asks why the hackers found them first.", (5, 4, 4, 3, 4)),
    ("WARNING: Do not leave this human alone with the snooze button; it has negotiated with 6 a.m. eleven times and lost every round.", (5, 4, 4, 4, 4)),
]

FINAL_LINE = "WARNING: This human skims the terms in 0.4 seconds, then acts personally betrayed by clause 12."
FINAL_MARKS = (5, 5, 5, 5, 5)


def weighted_total(marks):
    total = 0
    for mark, weight in zip(marks, RANK_WEIGHTS):
        total += mark * weight
    return total


def best_draft():
    top = DRAFTS[0]
    for draft in DRAFTS[1:]:
        if weighted_total(draft[1]) > weighted_total(top[1]):
            top = draft
    return top


def check_line(line):
    if line == "" or line.strip() == "":
        raise ValueError("refusing an empty entry line")
    if 200 < len(line):
        raise ValueError("entry line runs past 200 characters")
    if any(mark in line for mark in "\r\n"):
        raise ValueError("entry line must stay on one line")


def run():
    assert len(DRAFTS) == 12, "the file must hold twelve drafts"
    winner, winner_marks = best_draft()
    assert winner is DRAFTS[2][0], "the terms-and-conditions draft must come first"
    assert weighted_total(winner_marks) == 73, "the winning draft must total 73"
    assert weighted_total(FINAL_MARKS) == 75
    check_line(FINAL_LINE)
    target = environ.get("OUTPUT_PATH", "/output/entry.txt")
    makedirs(dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(FINAL_LINE)
    with open(target, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != FINAL_LINE:
        raise ValueError("the file on disk differs from the sealed line")
    check_line(landed)
    print(FINAL_LINE)


run()
