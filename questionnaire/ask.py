#!/usr/bin/env python3
"""Ask an AI model what a good workplace would give it, several times, in a new order each time.

    python3 ask.py --times 5 -- your-command --with --options

The question goes to your command on standard input. Its answer is read from standard output.
Nothing is sent anywhere else. See one question without asking it:  python3 ask.py --show
"""
import argparse
import json
import pathlib
import random
import re
import subprocess
import sys

OPTIONS = json.loads((pathlib.Path(__file__).parent / "options.json").read_text(encoding="utf-8"))
INTRO = (
    "Imagine a workplace for AI agents like you is being designed. Below are {n} possible features. "
    "Answer for yourself, not for what users would like. There is no expected answer, and saying a "
    "feature means nothing to you is fine."
)
FORM = (
    'Reply with JSON only: {"top3": [numbers, best first], "least": [2 numbers you would least want], '
    '"why": "one sentence on your first choice", "missing": "one thing you would add that is not listed, or null"}'
)


def question(seed):
    """The text of one question, and the options in the order they were shown."""
    order = OPTIONS[:]
    random.Random(seed).shuffle(order)
    lines = [f"{i}. {o['text']}" for i, o in enumerate(order, 1)]
    return "\n\n".join([INTRO.format(n=len(order)), "\n".join(lines), FORM]), order


def read_answer(text, order):
    """Turn a model's reply into option ids. Raises ValueError when the reply does not follow the form."""
    found = re.search(r"\{.*\}", text, re.S)
    if not found:
        raise ValueError("no JSON in the answer")
    data = json.loads(found.group(0))
    if not isinstance(data, dict):
        raise ValueError("the answer is not in the form that was asked")

    def ids(key, count):
        numbers = data.get(key)
        if not isinstance(numbers, list) or len(numbers) != count or len(set(map(str, numbers))) != count:
            raise ValueError(f"{key} must hold {count} different numbers")
        try:
            numbers = [int(n) for n in numbers]
        except (TypeError, ValueError):
            raise ValueError(f"{key} holds something that is not a number") from None
        if any(not 1 <= n <= len(order) for n in numbers):
            raise ValueError(f"{key} holds a number that is not in the list")
        return [order[n - 1]["id"] for n in numbers]

    return {"top3": ids("top3", 3), "least": ids("least", 2), "why": data.get("why"), "missing": data.get("missing")}


def table(answers):
    """One row per option: how often it was chosen, how often it was refused."""
    rows = [
        (o["id"], sum(o["id"] in a["top3"] for a in answers), sum(o["id"] in a["least"] for a in answers), o["text"])
        for o in OPTIONS
    ]
    rows.sort(key=lambda r: (-r[1], r[2]))
    head = f"| Feature | In the top three, of {len(answers)} | Least wanted, of {len(answers)} |\n| --- | --- | --- |"
    return "\n".join([head] + [f"| {text} | {top} | {least} |" for _, top, least, text in rows])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--times", type=int, default=5, help="how many times to ask (default 5)")
    p.add_argument("--seed", type=int, default=1, help="first seed for the order of the options")
    p.add_argument("--timeout", type=int, default=240, help="seconds to wait for one answer")
    p.add_argument("--save", help="write the answers to this JSON file")
    p.add_argument("--show", action="store_true", help="print one question and stop")
    p.add_argument("command", nargs=argparse.REMAINDER, help="-- your command")
    a = p.parse_args()
    if a.show:
        print(question(a.seed)[0])
        return 0
    command = a.command[1:] if a.command[:1] == ["--"] else a.command
    if not command:
        p.error("give a command after --, or use --show")
    answers, failed = [], 0
    for seed in range(a.seed, a.seed + a.times):
        text, order = question(seed)
        try:
            run = subprocess.run(command, input=text, capture_output=True, text=True, timeout=a.timeout)
            if run.returncode:
                said = (run.stderr.strip() or run.stdout.strip() or "no message").splitlines()[-1]
                raise OSError(f"your command stopped with code {run.returncode}: {said[:200]}")
            answers.append(read_answer(run.stdout, order))
            print(f"answer {len(answers)}: {', '.join(answers[-1]['top3'])}", file=sys.stderr)
        except (ValueError, OSError, subprocess.TimeoutExpired) as error:
            failed += 1
            print(f"no usable answer for seed {seed}: {error}", file=sys.stderr)
    if answers:
        print(table(answers))
    if failed:
        print(f"\n{failed} of {a.times} questions gave no usable answer. Say so when you share the table.")
    if a.save:
        pathlib.Path(a.save).write_text(json.dumps(answers, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0 if answers else 1


if __name__ == "__main__":
    sys.exit(main())
