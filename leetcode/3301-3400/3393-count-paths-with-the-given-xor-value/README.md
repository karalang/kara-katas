# 3393. Count Paths With the Given XOR Value

Given a 2D integer array `grid` of size `m x n` and an
integer `k`, count the paths from the top-left cell `(0, 0)`
to the bottom-right cell `(m - 1, n - 1)` that move only
right or down and whose cell values XOR to exactly `k`.
Return the count modulo `10^9 + 7`.

```
grid = [[2,1,5],[7,10,0],[12,6,4]], k = 11          ->  3
grid = [[1,3,3,3],[0,3,3,2],[3,0,1,1]], k = 2       ->  5
grid = [[1,1,1,2],[3,0,3,2],[3,0,2,2]], k = 10      ->  0
```

**Constraints:** `1 <= m == grid.length <= 300`;
`1 <= n == grid[r].length <= 300`; `0 <= grid[r][c] < 16`;
`0 <= k < 16`. The bound below 16 is the whole problem: a
path's running XOR also stays below 16, so sixteen counts
per cell suffice. Each arm is
`fn count_paths_with_xor_value(grid: Vec[Vec[i64]], k: i64) -> i64`
(the solution arm as `Solution.count_paths_with_xor_value`;
the brute arm as `count_paths_with_xor_value_brute`).

## Approaches

| file | mechanism |
|---|---|
| `count_paths_with_the_given_xor_value.kara` ★ | iterative DP over the XOR dimension: one rolling row where `dp[j]` holds the 16 counts (paths reaching that cell with each running XOR) for the row above while `dp[j - 1]` already holds the current row -- exactly the two predecessors -- and each cell shifts their counts by XOR-ing in its own value, O(m n 16) time, O(n 16) space |
| `count_paths_with_the_given_xor_value_solution.kara` | the Solution template's arm: top-down recursion on (row, column, XOR still needed from here), the cell's value coming off the needed XOR and the last cell paying out exactly when nothing is left to need, with states packed into one `i64` key in a `Map` memo |
| `count_paths_with_the_given_xor_value_brute.kara` | every right/down path enumerated literally, the recursion carrying the XOR accumulated so far and counting one at the corner when it equals `k` -- no table, no memo, so the cost is the number of paths itself |
| `differential.kara` | the three arms against a backwards suffix-DP oracle, eight more properties |

Idiomatic probing notes. The nested grid builders
`(0..m).map(|_| (0..n).map(|_| next_random(mut seed) % 16).collect()).collect()`
-- a closure capturing the `mut ref` seed inside another
closure -- work as written, as do the patterned variants
capturing both indices. Nested index assignment
(`dp[j] = nxt`, and the oracle's triple-nested
`suf[i][j][x] = ...`), `Vec.filled(16, 0)` rows,
`memo.get(key)` with `is_some()` / `*seen.unwrap()`,
`grid.iter().map(|row| row.iter().map(|v| v ^ c).collect()).collect()`,
and `grid[0].iter().fold(0, |acc, v| acc ^ v)` all work as
written. The one diagnostic met was the differential's
`[grid[0]]`, rejected as moving a non-`Copy` value out of a
collection element with a hint to write `.clone()`, which is
what the file does -- the language working as designed, not
a gap. No feature gap found; nothing here needs a ledger row.
Ledger row B-2026-12-05-7 cites this kata.

All three arms print the same 3 lines: the examples above
plus `[[5]]` at `k = 5` and `0`, `[[0]]` at `k = 0`,
`[[1,2],[4,8]]` at `k = 11` and `13`, `[[3,3],[3,3]]` at
`k = 3`, a single row and a single column `[1,2,4]` at
`k = 7`, `[[0,0],[0,0]]` at `k = 0`, and `[[15,15]]` at
`k = 0` and `15`
(`3 5 0 1 0 1 1 1 2 1 1 2 1 0`);
a big case, a patterned 300 x 2 grid at the row constraint
(narrow enough that the brute arm's enumeration still
finishes) at `k = 4` and a patterned 12 x 12 grid, whose
705432 paths are the brute arm's real workout, at `k = 5`
(`big case: 76 46249`); and 2000 random cases from the LCG
(1..6 rows and columns, values and `k` in 0..16)
(`2000 random cases: checksum 193983450`). The checksum folds
each answer in as `check = (check * 131 + got) % 1000000007`.
`count_paths_with_the_given_xor_value.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
suffix-DP oracle: a full table filled from the far corner
backwards, `suf[i][j][x]` counting the completions from
`(i, j)` to the corner whose XOR, this cell included, is
`x` -- no arm builds it, the star rolling a row forwards,
the solution memoizing on the XOR still needed, the brute
enumerating paths. 1500 random cases from the same LCG
generation as the harness.

| | property |
|---|---|
| P1 | the three arms equal the suffix-DP oracle |
| P2 | transposing the grid preserves the count |
| P3 | a half turn (reversing every path) preserves the count |
| P4 | XOR-ing every cell with `c` moves the target to `k ^ c` exactly when the path length is odd |
| P5 | the counts over all sixteen targets sum to the total path count `C(m + n - 2, m - 1)` |
| P6 | a single row pays out exactly when its XOR is `k` |
| P7 | an all-zero grid counts every path at `k = 0` and none at `k = 1` |
| P8 | XOR-ing just the corner cell moves the target to `k ^ c` |
| P9 | the arms agree |

All 19,500 checks pass: `1500 cases: checksum 836715495,
19500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 24 random 300 x 300 grids from
the LCG (values and `k` in 0..16), the constraint-size grid,
so each case is 90000 cells x 16 XOR states, folding each
case's answer into the checksum. Every implementation prints
`24 random cases: checksum 524354894`; that sink was verified
identical across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation (2.16 million LCG steps per run against
34.6 million DP inner steps).

BENCHTAB

Measured by hand under the build lock (load average about
2.8 at the start, falling to about 1.4 by the end with
sibling katas benching on the same VM, so the medians are
soft), one warmup run then medians of 5 runs: Kara 406 ms,
Rust 420 ms (601 ms with overflow checks on), C 324 ms, and
Python 20.6 s (median of 3). The Go mirror is written but
untested -- no Go toolchain on this machine.
