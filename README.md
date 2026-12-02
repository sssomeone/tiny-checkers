# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sssomeone/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sssomeone/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python: a single 4,096-byte `main.py` that plays 8×8 English draughts against the house ladder. Alpha-beta search to a fixed depth 8 (depth 9 in quiet positions) with a transposition table, killer-move ordering, and capture quiescence — captures are compulsory, so quiescence never stands pat while a capture is available. Evaluation is material (man 100, king 130) plus piece-square tables with an endgame term that makes the side ahead in material more ahead as pieces come off. Deterministic: fixed depth, a fixed node-budget safety valve, no clock, no randomness. Locally it scores about Elo 1135–1150 on the practice ladder (house depth-6 is 1087, depth-8 is 1235).

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=sssomeone&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
