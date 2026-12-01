# Standup Alibi Sprint

[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![make.fun Rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/iqbalbeladaz/standup-alibi/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![make.fun Reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/iqbalbeladaz/standup-alibi/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the make.fun bounty [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) ($2, deadline 2 Dec 2026 19:20 WIB).

## The line

> I missed standup because the lift broke between floors with me, a pigeon, and no signal, and the pigeon got out first.

118 characters, one sentence — a real excuse for missing the morning standup, with a twist nobody sees coming.

## How it works

`main.py` (Python stdlib only, deterministic, no network, no randomness) writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), with asserts guarding the gate: 1–180 characters, single line, printable, no leading/trailing whitespace, valid UTF-8. It also runs `check_judge_criteria()` first: the line must be an excuse for missing standup, must contain no worn-out excuse phrase (alarm, overslept, traffic, sick, dog ate it, Wi-Fi down, power cut, coffee), must be exactly one sentence with no colon, semicolon or explainer clause, and must name a concrete detail — otherwise the run fails loudly instead of writing a bad entry.

```sh
python3 main.py
```

## Candidates and why the winner wins

Twelve candidate lines were drafted and scored against the judge's criteria in order (really an excuse for missing standup, unexpected twist, lands in one breath, specific concrete detail, fresh wording that reads well out loud). See the docstring in `main.py` for the full list.

The winner beats the runners-up because its joke turns twice: a pigeon is already inside the broken lift with the speaker, and then the pigeon — not the speaker — gets out first. The cause (trapped between floors, no signal) is exactly why the speaker could not join standup, the payoff lands inside the same sentence, and the details (lift between floors, pigeon, no signal) make the scene vivid. No alarm, no oversleep, no traffic, no sickness, no Wi-Fi, no coffee — none of the excuses made a hundred times before.

Runner-up: *"I missed standup because I got stuck behind a goose on the office stairs, and the goose had seniority."* (102 chars) — the shortest and punchiest candidate, one clean turn, but a single joke beat with a thinner excuse; the winner's double turn lands harder.
