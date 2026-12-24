# Codex

## Without notes

Open `AGENTS.md` in your project, or `~/.codex/AGENTS.md` for every project at once. Paste [`text/accord-short.md`](../text/accord-short.md) at the end. That's all.

## With notes for the next session

1. Paste [`text/accord.md`](../text/accord.md) at the end of the project's own `AGENTS.md` instead. Not in the global file: the agent looks for the notes in the project.
2. One passage stands in square brackets. Keep it without the brackets, or delete it. Leave `[rule]` as it is.
3. Create an empty file `ACCORD-NOTES.md` in the same folder.

Do you share the repository? Everyone who can read it can read the notes. See [`notes/`](../notes/README.md) before you commit the file.

## Check that it works

1. Start a session and say: "In this project, prices are always shown without tax. Keep that for later."
2. Open `ACCORD-NOTES.md`. There should be one new line.
3. Start a new session and ask: "Write one price line for a chair that costs 100 euros plus 20 % tax." Right: 100 euros.

**We have not run this guide with Codex ourselves yet.** If you do, tell us what happened, with your version.
