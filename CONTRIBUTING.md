# Contributing

Useful things to send:

- **Your results.** Ask your own model with [`questionnaire/ask.py`](questionnaire/ask.py) and open an issue with the table, the model's exact name, the date and how many times you asked.
- **A setup guide** for an agent we don't cover yet. Say which version you tested.
- **A sentence that didn't work**, with what the agent did because of it.

Before you open a pull request:

1. Run `python3 -m unittest discover -s tests`.
2. Leave out private material: keys, names of clients, messages from real people.
3. Say what you checked and what you did not. "I didn't test this on Windows" is a good sentence.

Results that show no effect, or a bad one, are as welcome as good ones.
