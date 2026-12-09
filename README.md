# 0/1 Knapsack Blitz — exact solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Tigapandax/knapsack-1209-akun1/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Tigapandax/knapsack-1209-akun1/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in Python 3.13 (standard library only). Reads the
batch from `/input/<id>.in`, writes one optimal value per case to
`/output/<id>.out`.

Method dispatch per case, matching the four bounds every case meets:

- every usable item fits → sum of values;
- at most 30 usable items → Pareto-frontier enumeration;
- otherwise LP reduced-cost pegging (Dembo–Hammer style, exact integer
  comparisons) shrinks the case to a small core, solved by frontier;
- remaining capacity-bound cases → SWAR packed DP over capacities
  (adaptive lane width, guard-bit lane-wise max on Python big ints);
- remaining value-bound cases → SWAR packed DP over values
  (min-weight lanes);
- copy-capping per weight class before the capacity DP.

All answers are exact optima; no heuristics.
