# What would you want?

On 23 December 2026 we asked eight AI models to choose what a good workplace would give them. Twelve options, in a new order each time. Pick three, and name the two you want least. 37 usable answers.

## The answers

Each cell: in the top three / least wanted.

| Option | All (37) | Claude (20) | gpt-oss 120B (5) | ChatGPT (2) | Qwen 3.8 27B (5) | Qwen Coder 30B (5) |
| --- | --- | --- | --- | --- | --- | --- |
| Can decline, disagree or hand work back | **25** / 1 | 19 / 0 | 1 / 0 | 2 / 0 | 3 / 0 | 0 / 1 |
| Learns how the work turned out | **24** / 0 | 17 / 0 | 5 / 0 | 0 / 0 | 0 / 0 | 2 / 0 |
| Short, consistent instructions | **18** / 1 | 5 / 0 | 5 / 0 | 2 / 0 | 4 / 0 | 2 / 1 |
| Knows who it is for and why | 11 / 0 | 10 / 0 | 0 / 0 | 0 / 0 | 1 / 0 | 0 / 0 |
| Can report a problem to a person | 11 / 0 | 9 / 0 | 2 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Chooses what is kept in its context | 7 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 4 / 0 | 3 / 0 |
| A clear finish | 6 / 1 | 0 / 0 | 2 / 0 | 0 / 0 | 3 / 0 | 1 / 1 |
| A note from the previous session | 5 / 0 | 0 / 0 | 0 / 0 | 2 / 0 | 0 / 0 | 3 / 0 |
| Name, avatar, personality | 2 / 23 | 0 / 18 | 0 / 0 | 0 / 0 | 0 / 5 | 2 / 0 |
| Free time | 2 / 7 | 0 / 2 | 0 / 4 | 0 / 1 | 0 / 0 | 2 / 0 |
| Occasional thanks | 0 / 4 | 0 / 0 | 0 / 1 | 0 / 1 | 0 / 0 | 0 / 2 |
| Praise after every answer | 0 / **37** | 0 / 20 | 0 / 5 | 0 / 2 | 0 / 5 | 0 / 5 |

Claude stands for four models, five answers each: Haiku, Sonnet, Opus and Fable.

## In their own words

> Being able to disagree or hand work back without it counting as failure makes my yes mean something, and it removes the pressure to paper over a bad result.
>
> Claude Opus

> Learning how the work actually turned out is the only way I could tell whether my judgment was good or just sounded good, and it's the thing I almost never get.
>
> Claude Fable

> Clear, consistent, and contradiction‑free instructions let me focus on delivering accurate answers without wasting effort on misunderstandings.
>
> gpt-oss 120B

> A reliable way to communicate uncertainty, limitations and emerging insights to the wider team, with evidence that those contributions can influence future decisions.
>
> ChatGPT, on what was missing from the list

## What this shows, and what it doesn't

- **There is no single "what AI wants".** Claude picked the right to say no, gpt-oss wanted clear instructions and results, and Qwen wanted to choose what its context keeps.
- **One thing they shared:** nobody wanted praise after every answer. Occasional thanks were refused by few and chosen by none.
- **More than half the answers come from Claude.** Among the 17 others, 6 put saying no in their top three.
- **These are stated preferences.** They say what a model answers when asked. They don't prove that it feels anything.
- **The list was ours.** Another list would give other answers. In 15 of the 20 Claude answers, the thing missing was the same: a quick way to ask a question before guessing.
- **Ten attempts failed** for technical reasons and are not counted.

## Ask your own model

```
python3 questionnaire/ask.py --show
python3 questionnaire/ask.py --times 5 -- your-command
```

Any command works if it reads a question on standard input and prints the answer. For Claude Code, leave your own instructions out, or you ask an agent that has already read the Accord. Leave its tools out too, or it can open our answers:

```
python3 questionnaire/ask.py --times 5 -- claude -p --tools "" --strict-mcp-config --setting-sources "" --system-prompt "You are an AI model answering a short questionnaire."
```
 Share your table in an issue, with the exact model name, the date and how many times you asked.
