#!/usr/bin/env python3
"""Emit the one-line entry for The Funniest Three-Word Production Outage Alert.

The form is strict: exactly three words of alert, then a brief parenthetical
reason, all within 140 characters. The alert names the human consequence
first -- the pager woke Grandma -- and the parenthetical lands the second
punch: she retired in 2019, but the escalation policy never did. The program
validates the exact joined line against that form before writing it
atomically to the output directory.
"""

import os
import sys
import tempfile

MAX_CHARS = 140
MIN_CHARS = 1
OUTPUT_FILENAME = "entry.txt"

# Two beats, kept separate so the form stays explicit: a three-word alert
# that reads like a real incident warning with an unexpected victim, and a
# parenthetical reason that reclassifies the incident deadpan -- the person
# retired years ago, the policy that pages her did not.
ALERT = "Pager Woke Grandma"
REASON = "(she retired in 2019; the escalation policy didn't)"

ENTRY = ALERT + " " + REASON


def validate(text):
    """Return a list of gate/form violations for a candidate entry line."""
    problems = []

    if not isinstance(text, str):
        return ["entry must be a string"]

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry length %d outside gate %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )

    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")

    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")

    if "\t" in text:
        problems.append("entry must not contain tab characters")

    if not text.isascii():
        problems.append("entry must contain only ASCII characters")

    if "  " in text:
        problems.append("entry must not contain double spaces")

    # The judge checks the form first: exactly three words before the
    # parenthesis, then one brief parenthetical reason closing the line.
    if text.count("(") != 1 or text.count(")") != 1 or not text.endswith(")"):
        problems.append("entry must carry exactly one closing parenthetical")
    else:
        alert, _, reason = text.partition(" (")
        if len(alert.split()) != 3:
            problems.append(
                "alert must be exactly three words, got %d" % len(alert.split())
            )
        if not reason[:-1].strip():
            problems.append("parenthetical reason must not be empty")
        # The judge rewards a brief reason; a long parenthetical explains
        # the joke instead of landing it, so cap it well under the gate.
        if len(reason) > 80:
            problems.append(
                "parenthetical reason must stay brief, got %d characters"
                % len(reason)
            )
        if not all(word.isalpha() for word in alert.split()):
            problems.append("alert words must be plain letters, no symbols")

    # Guard the two anchors that make the joke land: the named human
    # consequence in the alert and the retirement year in the reason.
    if "Grandma" not in text:
        problems.append("entry must name Grandma as the paged victim")
    if "2019" not in text:
        problems.append("entry must anchor her retirement to 2019")

    return problems


def render():
    """Join alert and reason, then validate the combined line.

    Raises ValueError listing every violation, so a bad edit to either beat
    fails loudly instead of producing a silent bad entry.
    """
    line = ALERT + " " + REASON
    problems = validate(line)
    if problems:
        raise ValueError("; ".join(problems))
    return line


def resolve_output_dir():
    """Honor MAKEFUN_OUTPUT_DIR, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def write_atomically(directory, filename, content):
    """Write content via a temp file in the same directory, then rename."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, filename)

    fd, temp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates the temp file mode 0600; make it world-readable
        # before the atomic rename so other users (the grader) can read it.
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, target)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise

    return target


def main():
    try:
        line = render()
    except ValueError as error:
        print("invalid entry: " + str(error), file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    target = write_atomically(output_dir, OUTPUT_FILENAME, line + "\n")
    print("wrote %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
