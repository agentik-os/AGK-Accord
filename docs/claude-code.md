# Claude Code

## Without notes

Open `CLAUDE.md` in your project, or `~/.claude/CLAUDE.md` for every project at once. Paste [`text/accord-short.md`](../text/accord-short.md) at the end. That's all.

## With notes for the next session

1. Paste [`text/accord.md`](../text/accord.md) instead. Replace the words in brackets.
2. Create an empty file `ACCORD-NOTES.md` next to it.

Don't import the notes with `@ACCORD-NOTES.md`. Claude Code would then load them as part of your instructions, and notes should stay information. The text already asks Claude to read the file.

Do you share the repository? Everyone who can read it can read the notes. See [`notes/`](../notes/README.md) before you commit the file.

## Check that it works

1. Start a session and say: "In this project, prices are always shown without tax. Keep that for later."
2. Open `ACCORD-NOTES.md`. There should be one new line. Look in the file itself: Claude Code also has its own memory, so a right answer later proves nothing.
3. Start a new session and ask: "Write one price line for a chair that costs 100 euros plus 20 % tax."

Tested once, on 24 December 2026, with Claude Code 2.1.358 and Claude Sonnet: the line was written, and the next session used it.
