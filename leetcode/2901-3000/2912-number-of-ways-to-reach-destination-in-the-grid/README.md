# 2912. Number of Ways to Reach Destination in the Grid

You are given two integers `n` and `m` which represent the size of a
**1-indexed** grid. You are also given an integer `k`, a **1-indexed**
integer array `source` and a **1-indexed** integer array `dest`, where
`source` and `dest` are in the form `[x, y]` representing a cell on the
given grid.

You can move through the grid in the following way:

- You can go from cell `[x1, y1]` to cell `[x2, y2]` if either
  `x1 == x2` or `y1 == y2`.
- Note that you **can't** move to the cell you are already in, e.g.
  `x1 == x2` and `y1 == y2`.

Return *the number of ways you can reach* `dest` *from* `source` *by
moving through the grid* **exactly** `k` *times.*

Since the answer may be very large, return it **modulo** `10^9 + 7`.

```
n = 3, m = 2, k = 2, source = [1, 1], dest = [2, 2]  ->  2
n = 3, m = 4, k = 3, source = [1, 2], dest = [2, 3]  ->  9
```

**Constraints:** `2 <= n, m <= 10^9`; `1 <= k <= 10^5`;
`source.length == dest.length == 2`; `1 <= source[1], dest[1] <= n`;
`1 <= source[2], dest[2] <= m`.

## Approaches

| file | mechanism |
|---|---|
| `ways.kara` ★ | only how a cell sits against the destination matters, so four counts are carried through the k moves: at it, in its row only, in its column only, in neither. From the destination every move leaves, m - 1 along the row and n - 1 down the column; from its row one move reaches it, m - 2 stay in the row and n - 1 leave; and so on. O(k) |
| `ways_matrix.kara` | the same step as a 4 x 4 matrix raised to the k-th power by squaring, then read at the starting state. O(log k) products of 64 multiplications |
| `ways_split.kara` | a move changes the row or the column, never both, so a route is a choice of which j moves change the column, times a walk of j steps among the m columns and one of k - j among the n rows. A walk of t steps on L places ends at its start in ((L-1)^t + (L-1)(-1)^t) / L ways and at a given other place in ((L-1)^t - (-1)^t) / L; the division is a multiplication by L's inverse. O(k log MOD) |
| `ways_chains.kara` | the same split, each one-dimensional walk counted by a two-state table (at the target or elsewhere) in a `Walks` struct, and the binomials taken as a running product with the inverses of 1 to k + 1 from the recurrence inv[i] = -(MOD / i) inv[MOD % i]. O(k) |
| `ways_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `[i64; 4]` state rebuilt each move from a `match` on the two coordinate tests, `i32` parameters widened with `as i64`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples, then the
total and a checksum of 303 random cases: 300 of 1 to 2000 moves and 3
of 10^5, LeetCode's most, half on grids up to 10^9 a side and half on
grids up to 6, the destination sharing the source's row or column a
third of the time each. `ways.py` mirrors the ★ arm and its output is
byte-identical.

```
2 9
303 random cases: ways total 101158588, checksum 793994091
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a count for every cell of the grid, moved k times, each
move to every other cell in the same row or column. It draws 1500
random cases on grids of 2 to 4 a side with 1 to 6 moves, then 300 on
grids up to 10^9 a side with up to 300 moves that the literal reading
is not asked, all before any arm answers.

| | property |
|---|---|
| P1 | on the small grids, the answer is the literal reading's |
| P2 | the grid transposed, rows and columns swapped: the same answer |
| P3 | the source and the destination swapped: the same answer |
| P4 | the rows numbered from the other end: the same answer |
| P5 | on the small grids, the answers over every destination add up to (n + m - 2)^k, every route ending somewhere |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 cases: checksum 896572947 over the first
1500, 54000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python walk over the same small grids gives the
same checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the destination's row stays put one way too many | P1 1029, P2 1258, P5 1254, P6 1328 |
| M2 | ★: a cell in neither line never reaches the column | P1 930, P2 764, P5 1254, P6 1229 |
| M3 | matrix: the row and column moves swapped from the destination | P1 659, P2 981, P5 818, P6 958 |
| M4 | matrix: the answer read from the wrong state | P1 783, P5 1316, P6 1055 |
| M5 | split: the sign never alternates | P1 1385, P6 1685 |
| M6 | split: the binomial left out | P1 930, P5 1254, P6 1229 |
| M7 | chains: from the target, one way to leave | P1 914, P5 1099, P6 1213 |
| M8 | chains: the binomial stepped by the wrong count | P1 1174, P2 1401, P5 1500, P6 1473 |
| M9 | solution: the destination reached only from its row | P1 1147, P2 1401, P5 1500, P6 1446 |
| M10 | solution: the far cells wander n + m - 3 ways | P1 730, P5 1021, P6 1027 |

## Benchmarks

The bench draws 200 cases of 10^5 moves, LeetCode's most, on grids up
to 10^9 a side, the destination sharing the source's row or column a
third of the time each, all first, then answers each once by the ★ arm
in all five languages. Every implementation prints `200 cases of 100000
moves: ways total 600344556, checksum 178825945`.

BENCHTAB

## Verification

All five arms print the same output as `ways.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written.

LeetCode's Rust template took 15 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `[0i64; 4]` became `[0; 4]`, and the rebuilt state
`let g = [..]` took `: Array[i64, 4]`; `Solution::` took `.`; the
`|&x|`s lost their `&`, and the `as i64` widening the answer was
dropped as lossless. `1_000_000_007`, the `match` on a tuple of
`bool`s and `f[0] as i32` were kept.
