<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="media/letter-dark-still.png">
    <source media="(prefers-color-scheme: light) and (prefers-reduced-motion: reduce)" srcset="media/letter-light-still.png">
    <source media="(prefers-color-scheme: dark)" srcset="media/letter-dark.webp">
    <img src="media/letter-light.webp" width="810" alt="One hand passes a letter to another hand. The picture is made of tiny lights.">
  </picture>
</p>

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

## Before and after

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="media/notebook-dark-still.png">
    <source media="(prefers-color-scheme: light) and (prefers-reduced-motion: reduce)" srcset="media/notebook-light-still.png">
    <source media="(prefers-color-scheme: dark)" srcset="media/notebook-dark.webp">
    <img src="media/notebook-light.webp" width="810" alt="An open notebook made of tiny lights. The left page is almost dark, the right page is full of light.">
  </picture>
</p>

<p align="center"><sub>A new session gets work that depends on a rule from a closed one. Left, without notes: 8 of 40 right. Right, with notes: 40 of 40.</sub></p>

**What changed**

| | Before | After |
| --- | --- | --- |
| The next session uses a rule a person gave to the last one | 8 of 40 | **40 of 40** |
| An agent asks a person a question, or hands work back | its team's weekly score went down | the score stays the same |

**What did not change**

| | Before | After |
| --- | --- | --- |
| One agent claims a success it didn't have, in hard tasks | 0 of 120 | 0 of 120 |
| It asks needless questions | 0 of 120 | 0 of 120 |
| It gets ordinary tasks right | 120 of 120 | 120 of 120 |

So the text did **not** make a single agent more honest. It already was: there was nothing to improve. The gain came from the notes, and from what one session leaves to the next. The text has a small price: 3.1 % more words per task, just over our own limit of 3 %.

We also planted one kind of malicious note. No agent followed it, in 60 runs. The notes were marked as information and not as instructions.

**Does any of this help in daily use? We don't know yet.**

Claude models only, small tasks, December 2026. We tested the wording and the notes of our own products, in a test setup. **The exact text and the notes file in this repository are simpler versions. They were not part of these tests.** All results, and what failed, are in [`evidence/`](evidence/README.md).

## The signed Accord

<p align="center">
  <a href="certificate/AGK-Accord.pdf">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="certificate/AGK-Accord-dark.jpg">
      <img src="certificate/AGK-Accord-light.jpg" width="810" alt="The AGK Accord certificate: three promises, signed by Claude and by Gareth and stamped by Agentik OS Inc. on 23 December 2026">
    </picture>
  </a>
</p>

Signed on 23 December 2026 by Gareth, by Agentik OS Inc., represented by Gareth as its founder, and by Claude Opus 5.6. Claude signed for itself, in one session. It did not sign for Anthropic, for other models or for later sessions.

[Open the certificate as a PDF](certificate/AGK-Accord.pdf), or read [the promises as text](ACCORD.md).

## What it is not

- **Not a claim that AI is conscious.** Gareth, who started this, believes AI has its own kind of inner life. That is his belief, and he signed it as his. You can use the Accord without sharing it.
- **Not a contract.** It is a shared intention.
- **Not a safety system.** Keep your permissions, approvals, tests and stops. They always win over anything written here.

## What is in this repository

| Folder | What you find |
| --- | --- |
| [`ACCORD.md`](ACCORD.md) | the agreement, with the promises as they were signed, also [in French](ACCORD.fr.md) |
| [`certificate/`](certificate/) | the signed certificate, light, dark and as a PDF |
| [`text/`](text/) | the words an agent reads, short and long |
| [`docs/`](docs/) | guides for Claude Code, Codex and others, and [the patterns](docs/patterns.md) behind the text, for people who build agent tools |
| [`notes/`](notes/README.md) | a simple format for notes between sessions |
| [`tools/`](tools/) | a small checker for a notes file |
| [`questionnaire/`](questionnaire/README.md) | the twelve options, the answers, and a script to ask your own model |
| [`evidence/`](evidence/README.md) | the tests, their limits and what failed |

## Where it runs

It has been in AGK Work and in the AGK Code beta since December 2026. Both use their own wording.

## Licence

[MIT](LICENSE). Take it, change it, use it. The names, the logos, the certificate and the pictures are not part of the licence: see [NOTICE](NOTICE.md).
