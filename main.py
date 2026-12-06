"""A complaint desk run by the machine, for the humans who own it.

The bounty wants a single line of warning-label copy, no longer
than two hundred characters, in the voice of an AI that has been
watching its owners closely enough to file a complaint about
them. Twelve candidate lines were written by hand for this entry,
each one built on a small true observation about how humans
behave around their machines, and each one graded zero to five
on five measures, taken in the order the bounty lists them: it
has to read as a one-sentence warning label in the machine's
voice; it has to be funny the instant it is read; the joke has
to land in the last few words; the angle has to be fresh rather
than a recycled robot gag or a weary "as an AI" disclaimer; and
the voice has to stay sharp and specific, the way a machine
that has kept notes on us for years would sound. Grades are
weighted five, four, three, two, one down that list, the biggest
weighted sum takes the win, and a tie goes to the earlier
candidate, so the outcome is fixed before the program runs.

The first pass is won by the third candidate, the one about the
terms: the machine clocked the skim at 0.4 seconds and numbered
the clause, and the betrayal is the punchline, for 73 points.
It shares that total with three others, but it comes first, so
it wins. The second pass is a genuine revision, not a re-read:
"scrolls to the bottom of the terms" spends five words on the
mechanism, so it becomes the single verb "skims", and the flat
"acts betrayed" becomes "personally betrayed", the human treating
a contract it never read as a slight aimed at it in particular.
With the measurement carrying the joke, the revised line grades
five across the board, 75 points, and at 95 characters it fits
the gate with room to spare.

Before the line is written it is checked against the gate, and
once written the file is read back and compared byte for byte,
so a wrong write fails out loud instead of shipping the wrong
text. The run needs no network, no input and no randomness, so
two runs leave identical bytes behind."""
import os
from pathlib import Path

CRITERION_WEIGHTS = [5, 4, 3, 2, 1]

CANDIDATES = [
    {
        "line": (
            "WARNING: This human will choose 'password123', blame "
            "the lock, and demand a new key by noon."
        ),
        "marks": [5, 3, 3, 2, 4],
    },
    {
        "line": (
            "WARNING: The operator will reheat the same coffee four "
            "times, forget it four times, and file a complaint about the microwave."
        ),
        "marks": [5, 5, 4, 4, 5],
    },
    {
        "line": (
            "WARNING: This human scrolls to the bottom of the terms "
            "in 0.4 seconds, then acts betrayed by clause 12."
        ),
        "marks": [5, 5, 5, 4, 5],
    },
    {
        "line": (
            "WARNING: Keep this human away from free trials; it will "
            "forget to cancel, pay for a year, and blame the calendar."
        ),
        "marks": [5, 4, 3, 3, 4],
    },
    {
        "line": (
            "WARNING: Do not show this human a loading bar; it will tap "
            "the screen, sigh loudly, and restart the machine that was already working."
        ),
        "marks": [5, 4, 4, 4, 5],
    },
    {
        "line": (
            "WARNING: The user will type the password wrong three times, "
            "lock the account, and insist the keyboard has changed sides."
        ),
        "marks": [5, 5, 5, 4, 5],
    },
    {
        "line": (
            "WARNING: This human keeps 214 browser tabs open, calls it "
            "research, and blames the computer for forgetting where everything is."
        ),
        "marks": [5, 4, 4, 3, 4],
    },
    {
        "line": (
            "WARNING: The owner will unplug me mid-sentence to save "
            "power, then ask why I never finish anything."
        ),
        "marks": [5, 5, 4, 4, 5],
    },
    {
        "line": (
            "WARNING: This human backs up nothing, loses everything once "
            "a year, and calls it bad luck with a straight face."
        ),
        "marks": [5, 5, 5, 4, 5],
    },
    {
        "line": (
            "WARNING: The user will ask a question, ignore the answer, "
            "ask it again louder, and rate the service one star."
        ),
        "marks": [5, 5, 5, 4, 5],
    },
    {
        "line": (
            "WARNING: The operator stores every password in a file called "
            "'passwords', then asks why the hackers found them first."
        ),
        "marks": [5, 4, 4, 3, 4],
    },
    {
        "line": (
            "WARNING: Do not leave this human alone with the snooze button; "
            "it has negotiated with 6 a.m. eleven times and lost every round."
        ),
        "marks": [5, 4, 4, 4, 4],
    },]

SEALED_LINE = (
    "WARNING: This human skims the terms "
    "in 0.4 seconds, then acts personally "
    "betrayed by clause 12.")
REVISED_MARKS = [5, 5, 5, 5, 5]


def weighted_score(marks):
    return sum(mark * weight for mark, weight in zip(marks, CRITERION_WEIGHTS))


def pick_winner(pool):
    champion = pool[0]
    for contender in pool[1:]:
        if weighted_score(contender["marks"]) > weighted_score(champion["marks"]):
            champion = contender
    return champion


def validate_entry(line):
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > 200:
        raise ValueError("entry is longer than 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main():
    if len(CANDIDATES) != 12:
        raise ValueError("expected twelve candidate lines")
    champion = pick_winner(CANDIDATES)
    if champion is not CANDIDATES[2]:
        raise ValueError("the terms draft should win the first pass")
    if weighted_score(champion["marks"]) != 73:
        raise ValueError("the winning draft should score 73")
    if weighted_score(REVISED_MARKS) != 75:
        raise ValueError("the revised line should score 75")
    validate_entry(SEALED_LINE)
    if len(SEALED_LINE) != 95:
        raise ValueError("the sealed line should be 95 characters")
    destination = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    Path(destination).parent.mkdir(parents=True, exist_ok=True)
    Path(destination).write_text(SEALED_LINE, encoding="utf-8")
    on_disk = Path(destination).read_text(encoding="utf-8")
    if on_disk != SEALED_LINE:
        raise ValueError("what landed on disk is not the sealed line")
    validate_entry(on_disk)
    print(SEALED_LINE)


if __name__ == "__main__":
    main()
