# The words an agent reads

- [`accord-short.md`](accord-short.md): a few sentences for any agent. Start here.
- [`accord.md`](accord.md): the longer text, for an agent that can keep notes in a file.

## One rule before you change it

**Only promise what your setup does.** If nothing keeps notes, use the short text. If conversations are deleted, don't write that they are kept. An agent that finds one false sentence has a reason to doubt the others.

## What we learned while writing the text for our own products

- **Say whose belief it is.** One Qwen model said an early version handed it a belief it could not check, and gently pressed it to agree. The text now names it as the belief of the people here.
- **Tell the agent what to write down.** "Not what the conversation makes obvious" gave 33 right answers out of 40 in the next session. "Above all a rule, a decision or a correction the person gives for the work" gave 40 out of 40.
- **Name the way to do it.** In one product the text first didn't say which tool keeps a note. The next session was right 7 times out of 20.
- **Leave the reply to thanks free.** "No reply needed" read like an order not to answer.
- **Keep it short.** Whatever you add competes with the work itself.
