# 3462. Maximum Sum With at Most K Elements

Given an `n x m` integer matrix `grid`, an integer array
`limits` of length `n`, and an integer `k`, find the
maximum sum of at most `k` elements from `grid` such that
the number of elements taken from the `i`th row does not
exceed `limits[i]`. Return the maximum sum.

```
grid = [[1,2],[3,4]], limits = [1,2], k = 2        ->  7    (4 + 3)
grid = [[5,3,7],[8,2,6]], limits = [2,2], k = 3    ->  21   (8 + 7 + 6)
```

**Constraints:** `n == grid.length == limits.length`;
`m == grid[i].length`; `1 <= n, m <= 500`;
`0 <= grid[i][j] <= 10^5`; `0 <= limits[i] <= m`;
`0 <= k <= min(n * m, sum(limits))`. Each arm is
`fn max_sum(grid: Vec[Vec[i64]], limits: Vec[i64], k: i64) -> i64`
(the solution arm as `Solution.max_sum`; the brute arm as
`max_sum_brute`), keeping LeetCode's own method name
(`maxSum`) for the question.

## Approaches

| file | mechanism |
|---|---|
| `maximum_sum_at_most_k_elements.kara` ★ | sort each row descending and take its `limits[i]` prefix as that row's only candidates (any feasible selection from the row can swap in those largest values without losing sum), then stream the candidates through a smallest-first `PriorityQueue` capped at `k` entries -- push each candidate, pop the smallest whenever the queue grows past `k` -- leaving the `k` largest candidates overall, whose sum is the answer since values are non-negative |
| `maximum_sum_at_most_k_elements_solution.kara` | the Solution template's arm: flatten every cell into a `(value, row)` pair with `enumerate().flat_map(...)`, sort the whole list by value descending, and walk it taking each cell whose row has not yet reached its limit, stopping after `k` takes -- greedy is exact because the feasible sets form a matroid (the row limits' partition matroid truncated to `k`); no per-row sorting and no heap |
| `maximum_sum_at_most_k_elements_brute.kara` | dynamic programming over exact pick counts, no greedy choice: for each row a knapsack over its cells gives the best sum for taking exactly `s` of them (`s` up to the row's limit), folded into a running `dp[t]` = best sum using exactly `t` elements from the rows so far (`-1` for unreachable, as sums are non-negative); the answer is the best `dp[t]` over `t <= k` |
| `differential.kara` | the three arms against a literal take-or-skip enumeration oracle, nine more properties |

Idiomatic probing notes. The star arm's
`grid.iter().zip(limits.iter())` with a cloned row sorted
by `sort_by(|a, b| b.cmp(a))`, the capped
`PriorityQueue` push/pop loop and the final
`heap.iter().sum()`, the solution arm's
`enumerate().flat_map(...)` flattening and
`for (v, i) in cells` destructuring, the brute arm's
`(0..limit).rev()` knapsack sweep, and the harness's
tuple-returning `random_case` all work as written. Two
diagnostics met on the way, both exact and both pointing
at the fix: sorting a row bound by iterating `grid` by
value is rejected with ``error[E0517]: `sorted` is bound
from a `ref` to an element of the collection the `for`
iterates (§4.6), so it is that `ref` too, and
`sorted.sort_by` (a method that writes its receiver)
cannot modify it`` -- hence the clone in the star arm;
and passing a `mut ref` binding onward without the marker
is rejected with ``error[E0218]: parameter expects
`mut ref Vec[i64]`; every argument to a mutating
parameter is marked, a `mut ref` binding's included
(design.md § Call-site `mut` markers). Write
`mut <expr>` `` -- hence `mut counts` at the oracle's
recursive call sites. No feature gap found; nothing here
needs a ledger row.

All three arms print the same 3 lines: the examples above
plus `[[5]]` at limit `0`, `k = 0` and at limit `1`,
`k = 1`, an all-zero `2 x 2` grid, `[[9,1],[4,6],[2,8]]`
at limits `[1,2,1]`, `k = 2` (17), `[[3,3,3],[1,1,1]]` at
limits `[3,0]`, `k = 2` (6), `[[10,9,8],[1,1,1]]` at
limits `[1,3]`, `k = 3` (the row cap forces `10 + 1 + 1`),
`k = 0` on `[[5,4],[3,2]]`, four `100000`s taken whole,
`[[7,7,7]]` at limit `2`, `[[1,2,3,4]]` at `k = 2`,
`[[8,6,4],[7,5,3],[9,1,1]]` at limits `[2,1,1]`, `k = 3`
(24), a zero-limit middle row in `[[2],[9],[4]]`,
`[[6,6],[6,6]]` at `k = 1`, and `[[0,5],[5,0]]` at
`k = 3`
(`7 21 0 5 0 17 6 12 0 400000 14 7 24 6 6 10`);
a big case, a `500 x 500` grid (the constraint maximum)
with cell `(i, j)` holding
`((i * 500 + j) * 2654435761) % 100000`, every row's limit
`1` and `k = 500`, so the answer is the sum of the 500 row
maxima (`big case: 49914452`); and 2000 random cases from
the LCG (`n, m` in `1..6`, values in `0..20`, each limit
in `0..m`, `k` in `0..sum(limits)`)
(`2000 random cases: checksum 508381836`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`maximum_sum_at_most_k_elements.py` mirrors the ★ arm and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal enumeration oracle: plain take-or-skip recursion
over every cell, a cell taken only while its row is under
its limit and fewer than `k` cells are taken -- no
sorting, no heap, no DP table. 1500 random cases from the
LCG (`n` in `1..4`, `m` in `1..3`, values in `0..9`, each
limit in `0..m`, `k` in `0..sum(limits)`), small enough
for the oracle to try every subset.

| | property |
|---|---|
| P1 | the three arms equal the literal enumeration oracle |
| P2 | reversing the row order, limits travelling with their rows, preserves the answer |
| P3 | reversing each row preserves the answer |
| P4 | at `k = 0` every arm answers `0` |
| P5 | with every limit `0` the answer is `0` |
| P6 | one more allowed element never lowers the answer and raises it by at most the largest cell |
| P7 | scaling every value by 3 scales the answer by 3 |
| P8 | raising the first row's limit by one can only help |
| P9 | at `k = sum(limits)` the answer is each row's top-`limits[i]` sum |
| P10 | the arms agree |

All 24,000 checks pass: `1500 cases: checksum 582122652,
24000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 random `200 x 200` grids
from the LCG (values in `0..100000`, every row's limit
`100`, `k = 5000`), folding each case's answer into the
checksum. Every implementation prints
`100 random cases: checksum 330618144`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation; per case the row sorts and the capped
heap stream 20,000 candidates, so generation and the
algorithm are the same order of magnitude.

BENCHTAB

Measured by hand under the build lock (1-minute load
average about 2.2 at the start and 2.2 at the end, with
sibling katas benching on the same VM, so the medians are
soft), one warmup run then medians of 5 whole-process
runs: Kara 358 ms, Rust 306 ms (238 ms with overflow
checks on), C 511 ms, and Python 4.9 s (median of 3). The
Go mirror is written but untested -- no Go toolchain on
this machine.
