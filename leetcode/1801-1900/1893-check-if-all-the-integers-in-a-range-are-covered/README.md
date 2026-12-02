# 1893. Check if All the Integers in a Range Are Covered

You are given a 2D integer array `ranges` and two integers `left` and
`right`. Each `ranges[i] = [start_i, end_i]` represents an inclusive
interval between `start_i` and `end_i`.

Return `true` if each integer in the inclusive range `[left, right]` is
covered by at least one interval in `ranges`. Return `false` otherwise.

An integer `x` is covered by an interval `ranges[i] = [start_i, end_i]`
if `start_i <= x <= end_i`.

```
ranges = [[1,2],[3,4],[5,6]],  left = 2,  right = 5    ->  true
ranges = [[1,10],[10,20]],     left = 21, right = 21   ->  false
```

**Constraints:** `1 <= ranges.length <= 50`, `1 <= start_i <= end_i <=
50`, `1 <= left <= right <= 50`.

The arms are `fn is_covered(ranges: Vec[Vec[i64]], left: i64, right:
i64) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `is_covered.kara` ★ | a difference array over the values: each range adds one where it starts and takes it back past where it ends, so the running sum at a value counts the ranges that hold it. O(m + 50) |
| `is_covered_each.kara` | every value asked for, held by some range, by `all` over `any`. O(50 m) |
| `is_covered_sweep.kara` | the ranges by their starts with `sort_by_key`, and the first value not yet held pushed past the end of each range that starts at or before it. O(m log m) |
| `is_covered_bits.kara` | a bit for each value: a closure makes each range's mask, every range's mask is set in one, and that one holds every bit the asked range has. O(m) |
| `is_covered_solution.kara` | a Rust solution as LeetCode's Rust users write it (an `[false; 51]` marked range by range, checked by `all`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`true
false`); seven edges, one value held and one not, two ranges meeting end
to start and two with a gap of one, ranges overlapping, an asked range
wider than every range, and ranges given out of order (`true false true
false true false true`); the constraints' most, fifty ranges of one
value each over 1 to 50, the same without 37, asked for 1 to 50 and for
38 to 50, and one range of 1 to 50 (`the most: true false true true`);
and 3000 random cases of 1 to 6 ranges over 1 to 20 and a random range
asked for (`3000 random cases: 1611 covered, checksum 87135701`).
`is_covered.py` mirrors the ★ arm, and its output is byte-identical;
Python's check of each value against every range agrees with it on 3000
more random cases over 1 to 50. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every Kāra arm and the harness check clean as first
written. The Rust solution takes 12 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `Vec<Vec<i32>>` to
`Vec[Vec[i32]]`; and in the harness, `Vec<..>` to `Vec[..]` twice,
`|&x|` to `|x|` and `Solution::` to `Solution.`. Its `[false; 51]`,
`r[0]..=r[1]`, `left..=right` and `x as usize` are Kāra as written. The
solution takes `i32`s, so its harness narrows the ranges. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every integer from `left` to `right`, each lying in some
range. It runs 2000 random cases drawn as the harness draws them. Each
arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the ranges in reverse order cover as much |
| P3 | the asked range, added as a range, is covered |
| P4 | a range one value narrower is covered when this one is, and one a value wider each way is not when this one is not |
| P5 | every range and the asked range ten higher cover as much |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 416946918, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each range taken back at its own end, not past it | P1 162, P3 790, P6 648 |
| M2 | ★: the first value asked for never checked | P1 147, P6 588 |
| M3 | each: the last value asked for never checked | P1 127, P6 127 |
| M4 | each: a range taken not to hold its own start | P1 141, P3 779, P6 141 |
| M5 | sweep: a short range inside a long one pulling the next value back | P1 391, P2 76, P3 711, P6 391 |
| M6 | sweep: a gap of one value bridged | P1 137, P6 137 |
| M7 | bits: every range's and the asked range's last value left out | P1 64, P6 64 |
| M8 | bits: covered when any value asked for is held | P1 720, P4 96, P6 720 |
| M9 | solution: each range's last value never marked | P1 162, P3 790, P6 162 |
| M10 | solution: covered when any value asked for is held | P1 720, P4 96, P6 720 |

## Benchmarks

The bench builds 1000 cases of 50 ranges of 1 to 4 values over 1 to 50
and an asked range of 1 to 8 values once, about three in four of them
covered, and makes 10^6 calls of the ★ arm, each call's case drawn from
the checksum so far. Each call is handed the list itself, not a copy.
Kāra, Rust, Go and Python hold the ranges as lists of pairs; C holds
them in one fixed `[1000][50][2]` array. It checks clean as first
written. Every implementation prints `1000000 calls: checksum 45907354`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.27 s against Rust's 0.24 s (0.40 s with overflow checks
on), C's 0.16 s and Go's 0.21 s; Python takes 7.5 s.
