# makefun-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zyxjody/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zyxjody/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree solver in pure standard-library Python 3.13,
built for the make.fun Minimum Spanning Tree Blitz bounty.

`main.py` reads the single case file in `/input` (first line `n m`, then
`m` lines of `u v w` with 0-based endpoints and weights below 2^62) and
writes the exact MST total weight, or `-1` when the graph is not
connected, to the matching file in `/output`. Run locally with no
`/input` directory, it reads standard input and prints the answer.

Approach: the fixed plain-decimal input is parsed in one pass by the
standard library's C JSON scanner after turning separators into commas.
Sparse graphs use Kruskal's algorithm over an index sort keyed on the
weight array, with a path-halving union-find merged by size. Dense
graphs on few vertices instead build a cheapest-edge matrix and run
Prim's algorithm in O(n^2), avoiding a large sort to accept a few
hundred edges. All arithmetic is exact integer arithmetic, so totals
past 2^63 are written in full.
