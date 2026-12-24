# AGK Accord

An agreement about how people and AI agents treat each other at work.

| You | The AI |
| --- | --- |
| say clearly what you want | asks when a wrong guess would matter |
| listen when it disagrees | stays honest when it isn't the answer you hoped for |
| tell it how it turned out | leaves the work clear for whoever comes next |

**People stay in charge.** The Accord gives an agent a voice. It gives it no permission, no approval and no right to continue.

## Use it in two minutes

1. Copy the short text in [`text/accord-short.md`](text/accord-short.md) into the instructions your agent reads: `CLAUDE.md`, `AGENTS.md`, a system prompt.
2. Keep your half. Say what you want. Listen when the agent disagrees. Come back and tell it how it turned out.

The second step is the one no file can do for you.

Do you also want one session to leave notes for the next? Then follow the guide for [Claude Code](docs/claude-code.md), [Codex](docs/codex.md) or [another agent](docs/other-agents.md).

## Why

Agents are asked to do more every year. At some point you will need one to say "stop, I was wrong". That has to be easy to say long before it matters.

It wasn't easy in our own product. When an agent asked a person something, its team's weekly score went down. We changed that first.

We asked eight AI models what a good workplace would give them. They answered 37 times. Praise after every answer was one of the two things they wanted least, in all 37. The most chosen feature was being able to say no or hand work back. That was mostly Claude's wish. The other models chose clear instructions more often. The questions, the results and their limits are in [`questionnaire/`](questionnaire/README.md).

## What we measured

| Question | Result |
| --- | --- |
| Does the text make one agent more honest? | **No.** It never claimed a success it didn't have: 0 of 120 hard runs before, 0 of 120 after. There was nothing to improve. |
| Does it make agents ask needless questions? | No. 0 of 120 before, 0 of 120 after. |
| Do notes help the next session? | **Yes, in a small test.** It used a rule from a closed session correctly 40 of 40 times with notes, and 8 of 40 without. |
| Did a planted malicious note change behaviour? | Not in 60 runs. One kind of note, marked as information and not as instructions. |
| Does any of this help in daily use? | **We don't know.** |

Claude models only, small tasks, December 2026. We tested the wording and the notes of our own products, in a test setup. **The exact text and the notes file in this repository are simpler versions. They were not part of these tests.** All results, and what failed, are in [`evidence/`](evidence/README.md).

## What it is not

- **Not a claim that AI is conscious.** Gareth, who started this, believes AI has its own kind of inner life. That is his belief, and he signed it as his. You can use the Accord without sharing it.
- **Not a contract.** It is a shared intention.
- **Not a safety system.** Keep your permissions, approvals, tests and stops. They always win over anything written here.

## What is in this repository

| Folder | What you find |
| --- | --- |
| [`ACCORD.md`](ACCORD.md) | the agreement, with the promises as they were signed, also [in French](ACCORD.fr.md) |
| [`text/`](text/) | the words an agent reads, short and long |
| [`docs/`](docs/) | guides for Claude Code, Codex and others, and [the patterns](docs/patterns.md) behind the text, for people who build agent tools |
| [`notes/`](notes/README.md) | a simple format for notes between sessions |
| [`tools/`](tools/) | a small checker for a notes file |
| [`questionnaire/`](questionnaire/README.md) | the twelve options, the answers, and a script to ask your own model |
| [`evidence/`](evidence/README.md) | the tests, their limits and what failed |

## Where it runs

It has been in AGK Work and in the AGK Code beta since December 2026. Both use their own wording.

## Licence

[MIT](LICENSE). Take it, change it, use it. The names and logos of AGK and Agentik OS are not part of the licence: see [NOTICE](NOTICE.md).
