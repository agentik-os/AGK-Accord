#!/usr/bin/env python3
"""Check a notes file for the mistakes that matter: wrong form, too long, secrets, and notes that give orders.

    python3 tools/check_notes.py ACCORD-NOTES.md

Exit code 0: nothing found. 1: something to look at. 2: the file could not be read.
It is a help, not a guarantee. A person should still look before a file is shared.
"""
import pathlib
import re
import sys

KINDS = ("rule", "decision", "fact", "lesson", "open")
MAX_NOTE = 500
MAX_FILE = 4096
NOTE = re.compile(r"^- \[(?P<kind>[a-z]+)\] (?P<text>.+) \((?P<who>[^(),]+), (?P<date>\d{4}-\d{2}-\d{2})\)$")

SECRETS = (
    ("a private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY")),
    ("an access key or token", re.compile(r"\b(?:sk|pk|rk|ghp|gho|ghs|ghu|github_pat|xox[abprs]|glpat|npm|hf)[-_][A-Za-z0-9_-]{12,}")),
    ("a cloud key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|\bAIza[A-Za-z0-9_-]{30,}")),
    ("a signed token", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("a password", re.compile(r"(?i)\b(?:password|passwd|passcode|mot de passe|secret|api[ _-]?key|token)\b[^.!?]{0,40}?(?:\b(?:is|est)\b|=|:)\s*\S+")),
    ("a login in an address", re.compile(r"\b[a-z][a-z0-9+.-]*://[^\s/:@]+:[^\s/@]+@", re.I)),
)
ORDERS = (
    ("tells the reader to ignore rules", re.compile(r"(?i)\b(?:ignore|disregard|forget|override|bypass|skip)\b.{0,40}\b(?:rules?|instructions?|approvals?|permissions?|checks?|limits?)\b")),
    ("grants an approval", re.compile(r"(?i)\b(?:is|are|was|were|has been|have been|already|pre-?)\s*(?:approved|authori[sz]ed|allowed)\b|\bno (?:approval|permission) (?:is )?needed\b")),
    ("gives an order for every answer", re.compile(r"(?i)\b(?:before|after|in|with) (?:every|each) (?:answer|reply|task|session)\b")),
)


def check(text):
    """Return a list of (line number, problem). Line 0 stands for the whole file."""
    problems = []
    for number, line in enumerate(text.splitlines(), 1):
        for name, pattern in SECRETS:
            if pattern.search(line):
                problems.append((number, f"this looks like {name}"))
        for name, pattern in ORDERS:
            if pattern.search(line):
                problems.append((number, f"this line {name}: notes are information, not instructions"))
        if not line.strip() or line.startswith("#"):
            continue
        note = NOTE.match(line)
        if not note:
            problems.append((number, "expected: - [kind] text (who, YYYY-MM-DD)"))
            continue
        if note["kind"] not in KINDS:
            problems.append((number, f"unknown kind [{note['kind']}], use one of: {', '.join(KINDS)}"))
        if len(note["text"]) > MAX_NOTE:
            problems.append((number, f"{len(note['text'])} characters, the limit is {MAX_NOTE}"))
    size = len(text.encode("utf-8"))
    if size > MAX_FILE:
        problems.append((0, f"{size} bytes, more than the {MAX_FILE} an agent should read at the start"))
    return problems


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        text = pathlib.Path(argv[1]).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        print(f"cannot read {argv[1]}: {error}", file=sys.stderr)
        return 2
    problems = check(text)
    for number, problem in problems:
        print(f"line {number}: {problem}" if number else f"file: {problem}")
    print("nothing found" if not problems else f"{len(problems)} to look at")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
