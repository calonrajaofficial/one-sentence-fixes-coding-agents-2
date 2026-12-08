# one-sentence-fixes-coding-agents-2

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/calonrajaofficial/one-sentence-fixes-coding-agents-2/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/calonrajaofficial/one-sentence-fixes-coding-agents-2/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

One system-prompt line that fixes coding agents: edit only the files the task names and revert any change that turns a green test red.

## The sentence

> Edit only the files the task names, run the tests first to record the baseline, and revert any change that turns a green test red.

130 characters. Paste it into a system prompt or `CLAUDE.md` unchanged.

## Why it works

It targets a failure mode that costs real production work: an agent
wandering outside the task's scope, silently breaking behaviour that
used to work, and never noticing because it never compared test
results before and after its change. One line closes the whole loop:

1. **Scope the edits** — "only the files the task names" draws a
   hard boundary the agent can check before touching anything.
2. **Record the baseline first** — "run the tests first to record
   the baseline" makes the before-state a fact, not a memory.
3. **Revert what regresses** — "revert any change that turns a
   green test red" turns a silent regression into an undo, so the
   agent fixes its own damage instead of shipping it.

Every clause is a concrete, checkable behaviour — no advice, no
adjectives, nothing left for the reader to decode or edit.

## Run it

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=q42h6nem&utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
