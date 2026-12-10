# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/wszc180/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/wszc180/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree total weight, as fast as pure Python allows:
packed-integer Kruskal with a counting-bucket path for small weight ranges.

## Run it

```sh
python3 main.py < input.txt
```

Input: first line `n m`, then `m` lines `u v w` (0-based endpoints, integer
weight; negative/zero weights, self-loops and parallel edges allowed).
Output: one integer, the exact MST total weight, or `-1` if disconnected.

## Algorithm

Kruskal with path-halving union-find (union by size), stopping the moment
`n-1` edges are taken. Edge order is produced two ways depending on shape:
counting buckets by weight when the weight range is small (no comparison
sort, heavy buckets may never be touched on dense inputs), otherwise edges
packed into single integers `((w-lo) << 2s) | (u << s) | v` and sorted as
plain ints, which CPython sorts far faster than tuples. Trivially
disconnected inputs (`m < n-1`) answer `-1` from the header alone.

## Local checks

300 random small graphs (negative weights, self-loops, parallel edges,
disconnected) cross-checked against a brute-force Kruskal: all match.
Timed locally (shared CPU, includes interpreter start): sparse
n=200000/m=1.2M about 3.9 s, dense n=2000/m=1.0M about 2.3 s,
equal-weights n=100000/m=600k about 0.7 s.

---

<sub>Entered on [make.fun](https://make.fun/?ref=5a5qfzdd&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
