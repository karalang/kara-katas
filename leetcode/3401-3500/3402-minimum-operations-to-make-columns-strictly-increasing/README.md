# 3402. Minimum Operations to Make Columns Strictly Increasing

Given an `m x n` grid of non-negative integers, one
operation increments a single cell by 1. Return the
minimum number of operations needed to make every
column strictly increasing from top to bottom.

```
grid = [[3,2],[1,3],[3,4],[0,1]]      ->  15
grid = [[3,2,1],[2,1,0],[1,2,3]]      ->  12
```

**Constraints:** `1 <= m, n <= 50`; `0 <= grid[i][j] < 2500`.
The arms also honour the empty grid and a row of length
zero (no columns, so `0`), which the harness exercises.
Each arm is
`fn minimum_operations(grid: Vec[Vec[i64]]) -> i64`
(the solution arm as `Solution.minimum_operations`; the
brute arm as `minimum_operations_brute`).

## Approaches

| file | mechanism |
|---|---|
| `minimum_operations_to_make_columns_strictly_increasing.kara` ★ | scan each column top to bottom carrying the previous fixed value: a cell keeps its value when it already exceeds the cell above, otherwise it must rise to exactly one more than above (any higher costs more now and forces at least as much below, so the greedy choice is forced); spelled as `grid.iter().map(\|row\| row[j]).scan(-1, ...)` emitting each cell's increments, summed over cells and columns |
| `minimum_operations_to_make_columns_strictly_increasing_solution.kara` | the Solution template's arm: walk row by row carrying the whole previous fixed row, starting from all `-1`; each new row is the original row `zip`ped against the previous row and `map`ped to the elementwise `max(v, p + 1)`, and the operations spent are the elementwise differences |
| `minimum_operations_to_make_columns_strictly_increasing_brute.kara` | the operation simulated literally: on a clone of the grid, walk the cells below the first row and, while a cell does not exceed the already-fixed cell above it, increment it by one and count the operation |
| `differential.kara` | the three arms against a per-column closed-form oracle (the final value of cell `(i, j)` is `max` over `k <= i` of `grid[k][j] + (i - k)`), nine more properties |

Idiomatic probing notes. The star arm's `scan` works in
Kāra's by-value form -- the closure takes the state
`prev` by value and returns `Some((cur, cur - v))` as
(next state, item) -- and the nested closures elsewhere
all behave: the harness's grid generator nests a `map`
closure inside a `map` closure, both capturing the LCG
seed by `mut ref`; the solution arm's `zip`/`map` with a
destructured `|(v, p)|` closure and a `.sum()` over the
zipped differences; the brute arm's nested-index
`g[i][j] += 1` on a cloned `Vec[Vec[i64]]`; and the
differential's slice collects (`row[..half].iter().collect()`),
`chain` of a row with itself, and `enumerate().map(...)`
over rows.

One gap is filed for the ledger, in a diagnostic rather
than the language: writing the scan closure in Rust's
style, dereferencing the state (`v > *prev`), is
rejected with a helpful-sounding rewrite --

```
error[E0200]: this closure writes the state `prev` through
`*prev`, as Rust's `scan` does; Kāra's `scan` closure
takes the state by value and returns
`Some((next_state, item))`, where Rust's lends it to be
written in place: write `|prev, v| { let cur = if v >
prev { v } else { prev + 1 }; Some((prev, (cur, cur - v))) }`
```

-- but the suggested rewrite is wrong twice over: it
keeps the old state (`prev`, not `cur`, as the next
state) and wraps the item in a tuple, so following it
literally fails to type-check downstream (`.sum()` over
`(i64, i64)` items: trait bound `ItemV: Add` is not
satisfied). The correct Kāra form is
`Some((cur, cur - v))`, which is what the star arm uses;
no workaround was needed, only ignoring the suggestion.
Minimal repro: `.scan(-1, |prev, v| { let cur = if v >
*prev { v } else { *prev + 1 }; Some((cur, cur - v)) })`
over `[3, 1, 2].iter()`.

All three arms print the same 3 lines: the examples above
plus `[]`, `[[]]`, `[[0]]`, `[[5]]`, `[[0,0]]`,
`[[0],[0],[0]]`, `[[2],[2],[2]]`, `[[3],[2],[1]]`,
`[[0,5],[0,5]]`, `[[0,1],[1,2],[2,3]]`,
`[[5,0],[0,5],[0,0]]`, `[[2499],[2499]]`,
`[[0,0,0],[0,0,0]]`, and `[[3],[2],[1],[0]]`
(`15 12 0 0 0 0 0 3 3 6 2 0 19 1 3 12`); a big case, a
50 x 50 grid with `grid[i][j] = 49 - i`, strictly
decreasing down every column, so each column ends as
`49..98`, row `i` costs `2i`, and the answer is
`50 * 2450 = 122500` (`big case: 122500`); and 2000
random cases from the LCG (`m` and `n` in 1..12, values
in `0..vmax` for `vmax` in 1..20)
(`2000 random cases: checksum 314259111`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`minimum_operations_to_make_columns_strictly_increasing.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
per-column closed-form oracle: the final value of cell
`(i, j)` is forced to be at least `grid[k][j] + (i - k)`
for every `k <= i` (strictly increasing by at least one
per step below row `k`, and cells only rise), and taking
exactly that maximum over `k` is achievable, so the
operations are the sum of final minus original -- no arm
computes it this way. 1500 random cases from the LCG
(`m` and `n` in 1..10, values in `0..vmax` for `vmax` in
1..15).

| | property |
|---|---|
| P1 | the three arms equal the closed-form oracle |
| P2 | reversing the column order preserves the answer |
| P3 | adding a constant to every cell preserves the answer |
| P4 | the answer adds over columns: left half + right half = whole |
| P5 | placing the grid beside itself doubles the answer |
| P6 | adding `i * 10000` to row `i` makes every column already strictly increasing, so 0 |
| P7 | the oracle's final grid is literally strictly increasing, dominates the original cell by cell, and its total rise is exactly the answer |
| P8 | appending a row of huge values (10000) adds nothing |
| P9 | idempotence: the final grid needs no further operations |
| P10 | bounds: the answer is in `0..=m * n * (vmax + m)` |
| | the arms agree |

All 24,000 checks pass: `1500 cases: checksum 822085524,
24000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 4000 random 50 x 50 grids
from the LCG (values in `0..2500`, the constraint
range), folding each case's answer into the checksum.
Every implementation prints
`4000 random cases: checksum 542860275`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for
every implementation.

BENCHTAB

Measured by hand under the build lock (load average
about 2.1 at the start and 1.6 at the end, with sibling
katas benching on the same VM, so the medians are
soft), one warmup run then medians of 5 whole-process
runs: Kara 63 ms, Rust 48 ms (65 ms with overflow
checks on), C 82 ms (`cc -O2`), and Python 5.9 s
(median of 3). The Go mirror is written but untested --
no Go toolchain on this machine.
