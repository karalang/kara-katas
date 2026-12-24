# 3418. Maximum Amount of Money Robot Can Earn

A robot starts at the top-left cell of a grid
`coins` and moves only right or down to the
bottom-right cell, collecting each cell's value.
A negative cell is a robber who takes that many
coins; the robot may neutralize at most two robber
cells along its path, gaining 0 from them instead.
Return the maximum total it can earn, which can be
negative when every path meets more than two
robbers it cannot all neutralize.

```
coins = [[0,1,-1],[1,-2,3],[2,-3,4]]  ->  8
coins = [[10,10,10],[10,10,10]]       ->  40
```

In the first example the path right, down, right,
down collects `0 + 1 + 0 + 3 + 4 = 8`, neutralizing
the `-2` robber on the way.

**Constraints:** `m, n <= 500` (the arms also handle
1-row, 1-column and empty grids, the empty grid
answering 0);
`-1000 <= coins[i][j] <= 1000`. Each arm is
`fn maximum_amount(coins: Vec[Vec[i64]]) -> i64`
(the solution arm as `Solution.maximum_amount`; the
brute arm as `maximum_amount_brute`). A path has at
most `m + n - 1 <= 999` cells, so totals stay within
about `10^6` and i64 is never stressed; it is used
throughout anyway, with `-10^9` as the unreachable
sentinel in the DP arms.

The neutralization budget is the state that matters:
where you are is not enough, how many robbers you
can still neutralize decides what a negative cell
costs. All three arms carry that count, in three
different shapes -- DP layers, a recursion argument
with a memo table, and a branching walk.

## Approaches

| file | mechanism |
|---|---|
| `maximum_amount_of_money_robot_can_earn.kara` ★ | rolling-row DP with three neutralization layers: `prev[j]` / `cur[j]` is an `Array[i64, 3]` whose `k`-th entry is the best total reaching that cell having neutralized at most `k` robbers. Stepping onto value `v` either pays it (best predecessor above/left in layer `k`, plus `v`) or, when `v < 0` and `k > 0`, neutralizes it (best predecessor in layer `k - 1`, plus 0). O(m·n) time, O(n) space |
| `maximum_amount_of_money_robot_can_earn_solution.kara` | the Solution template's arm: memoized recursion `dfs(i, j, k)`, the best total from cell `(i, j)` to the corner inclusive with `k` neutralizations still in hand, branching on pay vs neutralize as `(gain, left)` tuples. The memo is an explicit flat `Vec[Option[i64]]` table indexed by `((i * n + j) * 3 + k)`. O(m·n) time and space; recursion depth is the path length `m + n - 1` (999 at the constraint maximum, 23 in the harness big case, 500 in the differential's corridor) |
| `maximum_amount_of_money_robot_can_earn_brute.kara` | enumerate literally: `walk(i, j, k, total)` branches on paying the cell and, robber permitting, on neutralizing it, then steps right and down in every combination. Nothing is memoized, so the cost is the number of (path, neutralize-choice) pairs, exponential in `m + n`; the harness grids stay small |
| `differential.kara` | the three arms against a move-mask oracle (every right/down mask with exactly `m - 1` downs, each path scored as its sum minus its two most negative cells), ten more properties, and a 1x500 all-robber corridor on the two fast arms |

Idiomatic probing notes. The layer state is a
fixed-size array and the natural spellings all work:
`Vec[Array[i64, 3]]` rows built with
`Vec.filled(n, [neg, neg, neg])`, read as
`prev[j][k]`, written as `cur[j][k] = cand`; the
transposed spelling `Array[Vec[i64], 3]` of three
rows also checks and indexes as `layers[2][3]`
(probed). Tuple state works as written: the
solution and brute arms branch over a
`Vec[(i64, i64)]` of `(gain, left)` / `(total,
left)` pairs destructured with `let (gain, left) =
branches[b]`, and a tuple-keyed memo
`Map[(i64, i64, i64), i64]` with `insert((1, 2, 2),
42)` and `get` returning `Some(42)` also checks
(probed) -- the explicit flat `Vec[Option[i64]]`
table is used instead, since the state space is a
dense rectangle; `Vec.filled(size, None)` and
`match memo[idx] { Some(saved) => return saved,
None => {} }` check as written. Nested grid
literals infer `Vec[Vec[i64]]` directly, including
the empty `[]`. The gap: there is no three-way
maximum -- `max(3, 9, 5)` is
`error[E0202]: expected 2 argument(s), found 3`
(with a knock-on `error[E0238]` on the result type),
so maxima chain as `a.max(b).max(c)`, which checks
(probed). Passing the memo table down the recursion
needs the call-site marker: `dfs(coins, memo, ...)`
is `error[E0218]: parameter expects 'mut ref
Vec[Option[i64]]'; every argument to a mutating
parameter is marked`, and `dfs(coins, mut memo,
...)` is the spelling that checks. Recursion depth
was probed to 2000 frames in the interpreter without
incident. `karac fmt --check` would collapse the
harness's shown-case list and the multi-line `dfs` /
`walk` signatures onto single lines, exactly as it
would for the neighbouring katas; they stay in the
pattern's one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus `[]`, `[[-5]]`, `[[0]]`, `[[-5,-6,-7]]`,
`[[-1,-2],[-3,-4]]`, `[[5,-100,5]]`,
`[[-1000,1000],[1000,-1000]]`,
`[[3,-1,2],[-4,5,-2],[1,-3,6]]`, `[[1,2,3],[4,5,6]]`,
`[[-2],[3],[-4],[5]]`, `[[7,-3,-3,-3,7]]`,
`[[-10,-10],[-10,50]]`,
`[[2,-5,2],[-5,2,-5],[2,-5,2]]`, `[[100,-1,-1,-1]]`,
`[[-1,-1,-1,100]]` and `[[4,4,-9],[4,-9,4],[-9,4,4]]`
(`8 40 0 0 0 -5 -1 10 1000 14 16 8 11 50 6 99 99
16`); a big case of a 12x12 grid with
`v = ((31i + 17j) % 9) - 4`, values cycling through
-4..4 so every path meets robbers (`big case: 37`)
-- 12x12 keeps the brute arm's enumeration
(C(22, 11) = 705432 paths, times the neutralize
choices) feasible and the solution arm's recursion
23 deep; and 2000 random cases from the LCG
(`m, n` in 1..6, values in -5..5, small enough for
the brute arm to enumerate) (`2000 random cases:
checksum 83420733`). Answers can be negative, so the
checksum folds each one in as
`check = ((check * 131 + got) % 1000000007 +
1000000007) % 1000000007`, back into range.
`maximum_amount_of_money_robot_can_earn.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a move-mask oracle: every mask of `m + n - 2`
moves with exactly `m - 1` downs is walked, its
cells collected, and the path scored directly as
its sum minus its two most negative cells -- what
neutralizing optimally on a fixed path gains. No
arm scores paths this way: the star rolls DP layers,
the solution arm recurses over a memo table, and
the brute branches on each neutralize choice as it
walks. 1500 random cases from the LCG (`m, n` in
1..6, values in -5..5), plus a 1x500 corridor of
-1000 robbers before the loop, answering -498000
(two neutralized, 498 paid) on the two fast arms;
the brute arm is not asked, its neutralize branching
over 500 cells is cubic, and the solution arm
recurses 500 deep there.

| | property |
|---|---|
| P1 | the three arms equal the move-mask oracle |
| P2 | bounds: at most every positive coin in the grid, at least the paid cells of a path at the worst cell |
| P3 | transpose invariance (right and down swap) |
| P4 | scaling every cell by 3 scales the answer by 3 |
| P5 | raising cells never hurts (robbers defused to 0 first) |
| P6 | bumping the start cell by 7 gains between 0 and 7 |
| P7 | the budget is worth at most the two largest robbers: oracle with 0 neutralizations does no better, with 3 does no worse |
| P8 | a single row is its sum minus its two most negative cells |
| P9 | rotating the grid 180 degrees changes nothing |
| P10 | a constant 2x2 grid of `v` answers `3v`, or `v` when `v` is a robber |
| P11 | the arms agree |

All 21,002 checks pass: `1500 cases: checksum
271649436, 21002 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 5 grids from the LCG,
each 500x500 (the constraint maximum) with values
in -1000..1000, folding each answer into the
checksum. Every implementation prints
`5 queries: checksum 219968456`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 1.1-1.5, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 20 ms, Rust 27 ms, C 30 ms, Python 4.38 s. The Go mirror is written but untested -- no Go toolchain on this machine.
