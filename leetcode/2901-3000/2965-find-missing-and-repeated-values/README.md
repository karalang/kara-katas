# 2965. Find Missing and Repeated Values

You are given a **0-indexed** 2D integer matrix `grid` of size `n * n`
with values in the range `[1, n^2]`. Each integer appears **exactly
once** except `a` which appears **twice** and `b` which is
**missing**. The task is to find the repeating and missing numbers `a`
and `b`.

Return *a **0-indexed** integer array* `ans` *of size* `2` *where*
`ans[0]` *equals to* `a` *and* `ans[1]` *equals to* `b`*.*

```
grid = [[1, 3], [2, 2]]                  ->  [2, 4]
grid = [[9, 1, 7], [8, 9, 2], [3, 4, 6]] ->  [9, 5]
```

**Constraints:** `2 <= n == grid.length == grid[i].length <= 50`;
`1 <= grid[i][j] <= n * n`; for all `x` with `1 <= x <= n * n` there
is exactly one `x` that is not equal to any of the grid members, and
exactly one `x` that is equal to exactly two of them; every other `x`
is equal to exactly one of them.

## Approaches

| file | mechanism |
|---|---|
| `values.kara` ★ | a count for every value from 1 to n^2; the repeated one is counted twice and the missing one never. O(n^2) |
| `values_sums.kara` | two sums: the grid's sum less 1 + .. + n^2 is a - b, and its sum of squares less theirs is (a - b)(a + b), so a + b follows by one division. O(n^2) |
| `values_xor.kara` | every value and every number to n^2 xored together leaves a ^ b; its lowest set bit splits them in two, each half xored alone gives a and b, and the one the grid holds is the repeat. The values by `flat_map`. O(n^2) |
| `values_sorted.kara` | the grid flattened by `extend` and sorted; the repeat is the value equal to its neighbour in `windows(2)`, and the missing one the first place the `dedup`ed values skip. O(n^2 log n) |
| `values_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![0; n * n + 1]` of counts filled by `for row in &grid` and `for &x in row`, read back over `1..=n * n`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; a 50 x 50
grid, LeetCode's most; then a total of a + b and a checksum over 20000
random grids of 2 x 2 to 10 x 10. Each grid is 1 to n^2 shuffled, the
number at one place overwritten by the number at another, and cut into
rows. `values.py` mirrors the ★ arm and its output is byte-identical.

```
[2, 4] [9, 5]
[91, 1626]
20000 random grids: 872045 summed, checksum 712404577
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every number from 1 to n^2 taken in turn and the grid
scanned whole for its copies; the one found twice is a and the one
found nowhere is b. It draws 2000 random grids of 2 x 2 to 6 x 6, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the grid transposed: the same answer |
| P3 | every value v made n^2 + 1 - v: the answer made so too |
| P4 | the rows in reverse order: the same answer |
| P5 | a and b differ, both in 1..n^2, the grid holding a twice and b never |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 grids, 39173 summed: checksum 359046443,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same grids gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: n^2 itself never checked | P1 335, P3 647, P5 335, P6 335 |
| M2 | ★: a value seen once taken as missing | P1 1785, P3 2000, P5 1785, P6 1785 |
| M3 | sums: 1 + .. + n^2 taken one term short | P1 2000, P3 2000, P5 2000, P6 2000 |
| M4 | sums: a and b swapped | P1 2000, P5 2000, P6 2000 |
| M5 | xor: the split on every set bit of a ^ b | P1 1282, P3 1745, P5 1282, P6 1282 |
| M6 | xor: the value the grid holds taken as missing | P1 2000, P5 2000, P6 2000 |
| M7 | sorted: the repeat left in for the missing scan | P1 784, P3 1615, P5 784, P6 784 |
| M8 | sorted: a missing n^2 read as n^2 - 1 | P1 178, P3 363, P5 178, P6 178 |
| M9 | solution: the range stopping before n^2 | P1 335, P3 647, P5 335, P6 335 |
| M10 | solution: the missing value taken where the count is 1 | P1 2000, P3 2000, P5 2000, P6 2000 |

## Benchmarks

The bench draws 2000 grids of 50 x 50, LeetCode's most, all first,
then answers each 5 times by the ★ arm in all five languages, a and b
folded into the checksum. Every implementation prints `2000 grids of 50
x 50, 5 rounds: checksum 370449644`.

BENCHTAB

## Verification

All five arms print the same output as `values.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `both & -both` for
the lowest set bit, `values.contains(half)`, `flat_map(|row|
row.iter().cloned())`, and `windows(2)` straight off a `Vec` in a `for`.
The differential did not: P3 first compared an arm's answer with
`found.iter().map(|v| m + 1 - v).collect()`, and the check refused it
(E0238), a comparison not fixing what `collect` builds; `karac fix`
rewrote it as `Vec[i64].from_iter(..)` in one run.

LeetCode's Rust template took 22 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`Vec<Vec<i32>>` and `Vec<i32>` became `Vec[Vec[i32]]` and `Vec[i32]`;
both `vec![0; ..]`s became `Vec.filled(.., 0)`; `for row in &grid`
became `for row in ref grid`, and `for &x in row` lost its `&`; the
`&Vec<Vec<i64>>` parameter became `ref Vec[Vec[i64]]`; `Solution::`
took `.`, and the `|&x|`s lost their `&`. `1..=n * n`, `cnt[x as
usize]` and `i as i32` passed as written.
