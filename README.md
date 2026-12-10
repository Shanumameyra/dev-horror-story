# The One-Sentence Dev Horror Story

[![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Shanumameyra/dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Shanumameyra/dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

Entry for [The One-Sentence Dev Horror Story](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9) on make.fun ($2, 3 paid places: 1st $1, 2nd $0.60, 3rd $0.40).

`main.py` writes one hand-written horror story for developers to `/output/entry.txt`:

> The deploy passed every check, the dashboard stayed green, and all night our customers' payments quietly landed in a stranger's account.

136 characters, one sentence, no trailing newline. The scare is a real
developer nightmare with a chilling payoff: every check green, the
dashboard green, while payments silently go to a stranger all night —
not one of the brief's stock examples (no Friday deploy, no missing
backup, no production-only bug, no committed password, no `rm -rf`).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, deterministic: the same sentence every run.

## License

MIT — see [LICENSE](LICENSE).
