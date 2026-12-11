# Shortest Path Blitz solver

[![Shortest Path Blitz](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/subandihadi03-boop/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/subandihadi03-boop/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) on [make.fun](https://make.fun).

`main.py` (Python 3.13, standard library only) reads the single `<id>.in` from `$MAKEFUN_INPUT_DIR` (default `/input`) and writes `<id>.out` to `$MAKEFUN_OUTPUT_DIR` (default `/output`). With neither directory present it uses stdin/stdout.

Algorithm: queries are grouped by source; one binary-heap Dijkstra per distinct source, stopping once every target asked from it is settled. Heap keys and adjacency entries pack `(distance, node)` into one exact Python int (`d*N + v`), so sums past 2^53 stay exact and zero-weight edges are handled like any other.

License: MIT.
