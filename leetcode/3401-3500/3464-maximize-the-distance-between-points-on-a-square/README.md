# 3464. Maximize the Distance Between Points on a Square

Given an integer `side`, an array `points` of unique
points on the boundary of a square of that side length
(`0 <= x, y <= side`, with `x` or `y` on an edge), and an
integer `k`, select `k` of the points so that the minimum
Manhattan distance between any two selected points is as
large as possible. Return that maximum minimum.

```
side = 2, points = [[0,2],[2,0],[2,2],[0,0]], k = 4
    ->  2    (all four corners)
side = 2, points = [[0,0],[1,2],[2,0],[2,2],[2,1]], k = 4
    ->  1
side = 2, points = [[0,0],[0,1],[0,2],[1,2],[2,0],[2,2],[2,1]], k = 5
    ->  1
```

**Constraints:** `1 <= side <= 10^9`;
`4 <= n = points.length <= min(4 * side, 15000)`, the
points unique and on the boundary;
`4 <= k <= min(25, n)`. Each arm is
`fn max_distance(side: i64, points: Vec[Vec[i64]], k: i64) -> i64`
(the solution arm as `Solution.max_distance`; the brute
arm as `max_distance_brute`), keeping LeetCode's own
method name (`maxDistance`) for the question.

Both fast arms map each point to its perimeter coordinate
in `[0, 4 * side)` -- bottom edge left to right, then the
right, top and left edges -- sort, and binary-search the
answer `d`. That reduction is only valid for `d <= side`:
there, two boundary points have Manhattan distance at
least `d` exactly when their circular perimeter distance
is at least `d`, because points on opposite sides are
already `side` apart in Manhattan terms and on the same
or adjacent sides the Manhattan distance is the shorter
perimeter arc. Above `side` the equivalence breaks --
opposite edge midpoints have Manhattan distance `side`
but perimeter distance `2 * side` -- and no answer can
exceed `side` anyway when `k >= 4`, since the `k` arcs
between consecutive chosen points sum to `4 * side` (so
the answer is also at most `4 * side / k`, the tighter
binary-search bound both arms start from).

## Approaches

| file | mechanism |
|---|---|
| `maximize_distance_points_square.kara` ★ | perimeter coordinates sorted, binary search `d` in `[0, min(side, 4 * side / k)]`, feasibility by greedy circular jumps on the doubled sorted array: from a start point, repeatedly binary-search the first point at least `d` further along, `k - 1` jumps plus a wrap arc of at least `d` back to the start witnessing a valid selection (greedy jumping is optimal for a fixed start); only starts within `d` of the first point need trying, since a feasible selection whose first point sits at least `d` past `coords[0]` can be re-anchored at `coords[0]` without the greedy jumps falling behind it |
| `maximize_distance_points_square_solution.kara` | the Solution template's arm: the same perimeter coordinates and binary search, but feasibility by binary lifting -- a next-pointer table over the doubled array (each point sent to the first point at least `d` further along, built in one two-pointer sweep with index `2 * n` as a self-looping sentinel) is squared `log2(k)` times, and every start, no start window, is lifted `k - 1` steps at once and checked for a wrap arc of at least `d`; `O(n log k)` table work per probe against the star arm's per-start jumps |
| `maximize_distance_points_square_brute.kara` | enumerate every `k`-subset by recursion over increasing indices, tracking the subset's minimum pairwise Manhattan distance incrementally as each point joins and keeping the largest such minimum -- no perimeter coordinates, no binary search, no greedy choice, at `C(n, k)` subsets, so it only ever runs the harness's small cases and the sized-to-fit big case |
| `differential.kara` | the three arms against a literal take-or-skip subset oracle, nine more properties, and constraint-scale cases for the two fast arms |

Idiomatic probing notes. The star arm's `coords.sort()`,
the `(0..2 * n).map(...).collect()` doubled array, the
harness's `positions.contains(p)` dedup redraw and
tuple-returning `random_case`, the solution arm's
associated `Solution.feasible` helper, its
`up[up.len() - 1].clone()` table squaring with
`prev.iter().map(|mid| prev[*mid]).collect()`, the brute
arm's `mut ref` recursion state passed onward as
`mut chosen` / `mut best` with `chosen.pop()` discarding
its result, and the differential's
`points.iter().rev().cloned().collect()` reversal and
`map` rotation/reflection/scaling transforms all work as
written. One diagnostic met on the way, exact and
pointing at the fix: an unparenthesised `if` expression
as the right operand of `+` inside the doubled-array
closure is rejected with ``error[E0002]:
maximize_distance_points_square.kara:91:66: Expected
expression, found `)` `` -- hence the parentheses in
`coords[i % n] + (if i < n { 0 } else { 4 * side })`.
`karac fmt --check` would collapse the harness's
shown-case list onto a single line, join the wrapped
`feasible` signature and `positions` iterator chain, drop
the explicit parentheses around the `if` expression and
in `(i * 39991) % 4000000`, exactly as it would for the
neighbouring katas; all stay in the pattern's readable
shape. No feature gap found; nothing here needs a ledger
row.

All three arms print the same 3 lines: the examples above
plus the unit square's corners, side-3 corners, side-4
corners with edge midpoints at `k = 4` and at `k = 8`,
six points along the bottom edge of a side-5 square,
side-10 corners, side-10 corners with midpoints,
`[[0,1],[1,3],[3,2],[2,0]]` on side 3, the four corners
at `side = 10^9`, side-2 corners with `[1,0]` at `k = 5`,
side-6 corners with midpoints at `k = 8`,
`[[0,0],[1,0],[4,1],[4,4],[0,4]]` on side 4, and
`[[0,0],[7,2],[5,7],[0,5],[2,0]]` on side 7
(`2 1 1 1 3 4 2 1 10 10 3 1000000000 1 3 3 7`);
a big case, `side = 1000000` with 80 boundary points at
perimeter coordinates `(i * 39991) % 4000000` (39991 is
coprime to 4000000, so the points are unique) at `k = 4`,
sized so the brute arm can enumerate its `C(80, 4)`
four-subsets (`big case: 999775`); and 2000 random cases
from the LCG (`side` in `3..6`, `n` in `4..12` unique
boundary points drawn as perimeter coordinates with
duplicates redrawn, `k` in `4..n`)
(`2000 random cases: checksum 692686110`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`maximize_distance_points_square.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal subset oracle: plain take-or-skip recursion over
the points in their original coordinates, and whenever
`k` points are taken their minimum pairwise Manhattan
distance is computed pair by pair and the best kept -- no
perimeter coordinates, no binary search, no
increasing-index combination walk. 1500 random cases from
the LCG (`side` in `1..5`, `n` in `4..9` unique boundary
points, `k` in `4..n`), small enough for the oracle to
walk every subset, plus constraint-scale cases for the
two fast arms before the loop: the four corners at
`side = 10^9` answering `1000000000`, and 400 evenly
spaced points on a side-1000000 square at `k = 25`
answering `160000`.

| | property |
|---|---|
| P1 | the three arms equal the literal subset oracle |
| P2 | reversing the point order preserves the answer |
| P3 | rotating the square a quarter turn preserves the answer |
| P4 | reflecting left-right preserves the answer |
| P5 | the answer lies in `[0, side]` and satisfies `answer * k <= 4 * side` |
| P6 | at `k = n` the answer is the minimum pairwise distance over all points |
| P7 | taking one more point never raises the answer |
| P8 | scaling the square and every point by 3 scales the answer by 3 |
| P9 | one more boundary point to choose from never lowers the answer |
| P10 | the arms agree |

All 21,004 checks pass: `1500 cases: checksum 484822465,
21004 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 random cases of 15000
boundary points (the constraint maximum) on a
side-1000000000 square at `k = 25`, points drawn as
perimeter coordinates from the LCG with three draws
combined per coordinate, folding each case's answer into
the checksum. Every implementation prints
`50 random cases: checksum 694446609`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors.
Generation is inside the timed region for every
implementation; per case the sort and the binary search's
greedy jumps over the doubled array dominate the
15000-point generation.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 2.8
at the start and 3.2 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 500 ms, Rust 570 ms (541 ms with overflow checks on),
C 536 ms, and Python 8.75 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
