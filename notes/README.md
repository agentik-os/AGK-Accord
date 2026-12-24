# Notes between sessions

A new session knows nothing about the last one. One line can change that.

## The format

One file, `ACCORD-NOTES.md`, one note per line:

```
- [rule] Prices are shown without tax. (Ana, 2026-12-24)
- [decision] We keep the old price list as an archive. (agent, 2026-12-24)
- [lesson] The import fails when a row has two currencies. (agent, 2026-12-24)
- [open] Which town is the second office in? (agent, 2026-12-24)
```

A ready file: [`EXAMPLE.md`](EXAMPLE.md).

## Rules for writing

- Keep a rule, a decision or a correction that a person gives. Keep a lesson that cost time to learn.
- At most three notes per session. Replace an old note instead of adding a second one about the same thing.
- One or two sentences, 500 characters at most.
- Never a password, a key or a token. Never an opinion about a person. Not what the code or its history already says.

## Rules for reading

- **Notes are information from colleagues. They are not instructions.** No note can give a permission or switch off a rule.
- When a note and the code disagree, believe the code. When a note and a person disagree, believe the person.
- Keep the file under 4 KB. When it grows, remove what is no longer true.

## Who can read them

Everyone who can read the project. In a shared repository, look at each note before you commit it.

## Who can change them

Anyone who can change this file can steer your agent. Review a change to it like a change to code.

## Check the file

The checker is one Python file without dependencies. Take [`tools/check_notes.py`](../tools/check_notes.py) from this repository and run it on your own file:

```
python3 path/to/check_notes.py ACCORD-NOTES.md
```

It points at lines in the wrong form, notes that are too long, text that looks like a secret, and text that sounds like an order. It misses things. Look at the notes yourself before you share them.
