# 3449. Maximize the Minimum Game Score

You are given an array `points` of size `n` and
an integer `m`. There is another array
`gameScore` of size `n`, where `gameScore[i]`
represents the score achieved at the `i`-th
game, initially all zeros. You start at index
`-1`, outside the array before index 0, and can
make at most `m` moves. In each move you either
increase the index by 1 or decrease it by 1, and
add `points[i]` to `gameScore[i]` at the new
index. After the first move the index must
always remain within the bounds of the array.
Return the maximum possible minimum value in
`gameScore` after at most `m` moves.

```
points = [2,4],   m = 3 -> 4
points = [1,2,3], m = 5 -> 2
```

In the first example the walk `0, 1, 0` leaves
`gameScore = [4, 4]`. In the second,
`0, 1, 0, 1, 2` leaves `[2, 4, 3]`, and no walk
of 5 moves pushes the minimum past 2: reaching
index 2 at all spends 3 of the moves, and the
two spare moves cannot lift both index 0 (1
point a visit) and index 2 above 2.

**Constraints:** `2 <= n == points.length <=
5 * 10^4`; `1 <= points[i] <= 10^6`;
`1 <= m <= 10^9`. Each arm is
`fn maximize_the_minimum_game_score(points:
Vec[i64], m: i64) -> i64` (the solution arm as
`Solution.maximize_the_minimum_game_score`; the
brute arm as
`maximize_the_minimum_game_score_brute`).
Outside the constraints, an empty array or
`m <= 0` answers 0 on all three arms, and a
single game answers `points[0]` (one step onto
it, then no legal move remains). The answer can
reach about `m * 10^6 / 2 = 5 * 10^14`, which
fits in `i64`, as does the binary-search bound
`m * max(points) <= 10^15`.

Feasibility is monotone: if a minimum score of
`x` is reachable, so is every smaller one, so
all but the brute arm binary-search `x`. A
minimum of `x` needs index `i` visited at least
`ceil(x / points[i])` times. The star arm's
check sweeps left to right, never going further
right than needed. When index `i` is first
reached it may already have `pre` visits, left
over from bouncing `i - 1 -> i -> i - 1` while
satisfying `i - 1`. If `k` more visits are still
needed -- `k` at least 1 before the last index,
since the walk must pass through -- they are
bought by bouncing `i -> i + 1 -> i`: entering
`i` plus `k - 1` round trips costs `2k - 1`
moves and leaves `k - 1` free visits on `i + 1`.
At the last index `k` may be 0 or negative: the
bounces from `n - 2` already satisfied it, and
the walk stops at `n - 2` without a final step
right. That stop-early case is what
`points = [3,5,4,5], m = 7 -> 5` exercises (the
walk `0, 1, 0, 1, 2, 3, 2` ends at index 2).

## Approaches

| file | mechanism |
|---|---|
| `maximize_the_minimum_game_score.kara` ★ | binary search on the answer; greedy left-to-right feasibility sweep carrying `pre`, the free visits bounced onto the current index from the previous one. `k` further visits cost `2k - 1` moves and pass `k - 1` free visits right; the last index may need `k <= 0`, ending the walk at `n - 2`. `O(n log(m * max(points)))` time, `O(1)` space |
| `maximize_the_minimum_game_score_solution.kara` | the Solution template's arm: binary search, but feasibility is a DP over edge traversals `t[i]` (crossings of the edge between `i` and `i + 1`). Index `i` is visited `ceil(t[i-1]/2) + floor(t[i]/2)` times; flow conservation forces the parities of `t` to be nonincreasing and every `t[i] >= 1`. Given `t[i-1]`, the smallest `t[i]` of each parity satisfying index `i` (and, on the last edge, the last index) is forced, and the DP keeps the Pareto frontier of (total moves, `t[i]`) per parity. `O(n log(m * max(points)))` time up to the tiny frontier, `O(frontier)` space |
| `maximize_the_minimum_game_score_brute.kara` | no binary search, no move accounting: scan the answer upward from 0 and test each candidate by literally simulating the walk step by step with an explicit visit-count array, bouncing until each index reaches `ceil(x / points[i])` visits and stopping at `n - 2` if the bounces already satisfied the last index. Each simulation is `O(m + n)` single steps and the scan runs `answer + 1` of them; only feasible at the harness's sizes |
| `differential.kara` | the three arms against a literal walk-enumeration oracle (below), nine more properties, fixed example / stop-early / edge cases, and constraint-scale star-vs-Solution cases |

Idiomatic probing notes. The Solution arm's
frontier is a `Vec[(i64, i64, i64)]` of
(parity, total moves, `t[i]`) triples, indexed
by position, and the differential oracle's
recursion carries its score array and best value
as `mut ref` parameters; both work as written.
One gap, probed here: moving a `Vec[i64]` out
of a tuple stored in a `Vec` -- `let points =
fixed[c].0;` over a `Vec[(Vec[i64], i64, i64)]`
of fixed differential cases -- is rejected with
error E0515 ("cannot move a non-`Copy` value out
of a collection element: the collection still
owns it", with `ref` suggested). The minimal
alternative used is destructuring in the loop
header, `for (points, m, want) in fixed.iter()`,
which borrows each case in place and passes the
borrowed `points` straight to the arms.
`karac fmt` is applied to all five `.kara`
files.

All three arms print the same 3 lines: the two
examples above plus `[1,1]` with `m = 1`
(unreachable last index) and `m = 3`, `[5,5]`
with `m = 1`, the asymmetric pair `[5,1]` /
`[1,5]` with `m = 3`, the stop-early
`[3,5,4,5]` with `m = 7`, `[1,4,4,5,1]` with
`m = 12`, `[10,1,10]` with `m = 5`, `[2,2,2]`
with `m = 5`, and the outside-the-constraints
single game, empty array and `m = 0` cases; a
big case of 5000 games, `points[i] = (i * 7) %
9 + 1`, `m = 50000`, at a size the brute arm's
incremental scan still handles; and 2000 random
cases from the LCG (2..8 games, points 1..6,
`m` 1..20). The checksum folds each answer in
as `check = (check * 131 + got) % 1000000007`.

```
4 2 0 1 0 1 2 5 2 2 2 7 0 0
big case: n=5000, m=50000, answer 23
2000 random cases: checksum 944220820
```

`maximize_the_minimum_game_score.py` mirrors
the ★ arm (binary search, greedy sweep with the
`pre` carry) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a literal oracle that shares no
machinery with them: it enumerates every legal
walk of up to `m` moves by recursion, maintains
the exact `gameScore` array, and takes the best
minimum seen at any stopping point -- no visit
needs, no greedy sweep, no edge traversals, no
scan. So the star arm's greedy accounting, the
Solution arm's edge-traversal DP and the brute
arm's simulated scan are all checked against
the definition, and against each other. 1500
random cases from the LCG (2..7 games, points
1..5, `m` 1..11), plus the fixed cases above on
all three arms and the oracle before the loop,
and constraint-scale cases the brute arm cannot
reach: `[1000000, 1000000]` with `m = 10^9`
answers `500000000000000` on both binary-search
arms, 50000 games with `points[i] = 1 + (i *
37) % 1000000` and `m = 10^9` agree between
star and Solution (answer 387916196), and the
harness big case answers 23 on all three arms.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | bounds: nonnegative, and 0 when `m < n` |
| P3 | one more move can only help |
| P4 | one more point on the first game can only help |
| P5 | scaling every point by 3 scales the answer by exactly 3 |
| P6 | the answer is the feasibility boundary: `x` feasible, `x + 1` not |
| P7 | no index is visited more than `ceil(m/2)` times, so the answer is at most that many visits to the smallest game |
| P8 | the arms agree |
| P9 | equal games with `m == n` answer the common point value |
| P10 | `2n - 2` extra moves buy at least the smallest point everywhere (walk to index 0, then across) |

All 22,562 checks pass: `1500 cases: checksum
574440284, 22562 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer, as in the harness.

## Benchmarks

The bench runs the ★ arm on 6 cases from the
LCG, each 40000..50000 games with points
500000..1000000 and `m = 10^9`, folding each
answer into the checksum. Every implementation
prints `6 queries: checksum 636155176`; that
sink was verified identical across the Kara,
Rust, C and Python mirrors. Generation is
inside the timed region for every
implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 2.2 with sibling katas running,
so the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
97 ms, Rust 71 ms, C 69 ms, Python 6.49 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
