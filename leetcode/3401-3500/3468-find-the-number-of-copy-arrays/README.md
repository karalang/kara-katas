# 3468. Find the Number of Copy Arrays

Given an array `original` of length `n` and a 2D array
`bounds` of length `n x 2`, where `bounds[i] = [u_i, v_i]`,
find the number of possible arrays `copy` of length `n`
such that `(copy[i] - copy[i - 1]) == (original[i] -
original[i - 1])` for `1 <= i <= n - 1` and
`u_i <= copy[i] <= v_i` for `0 <= i <= n - 1`. Return the
number of such arrays.

```
original = [1,2,3,4], bounds = [[1,2],[2,3],[3,4],[4,5]]     ->  2
original = [1,2,3,4], bounds = [[1,10],[2,9],[3,8],[4,7]]    ->  4
original = [1,2,1,2], bounds = [[1,1],[2,3],[3,3],[2,3]]     ->  0
```

**Constraints:** `2 <= n == original.length <= 10^5`;
`1 <= original[i] <= 10^9`; `bounds.length == n`;
`bounds[i].length == 2`;
`1 <= bounds[i][0] <= bounds[i][1] <= 10^9`. Each arm is
`fn count_arrays(original: Vec[i64], bounds: Vec[Vec[i64]])
-> i64` (the solution arm as `Solution.count_arrays`; the
brute arm as `count_arrays_brute`), keeping LeetCode's own
method name (`countArrays`) for the question.

## Approaches

| file | mechanism |
|---|---|
| `find_the_number_of_copy_arrays.kara` ★ | equal adjacent differences mean a copy is the original shifted by one constant, `copy[i] = original[i] + shift`, so each bound constrains the shift to `[bounds[i][0] - original[i], bounds[i][1] - original[i]]` and the feasible shifts are the intersection of those intervals: one `original.iter().zip(bounds.iter()).fold(...)` tracking the largest lower end and the smallest upper end (from sentinels at `-/+10^12`, outside any shift the constraints allow), answer `(hi - lo + 1).max(0)`; O(n) time, O(1) extra space |
| `find_the_number_of_copy_arrays_solution.kara` | the Solution template's arm, carrying the feasible interval for `copy[i]` itself along the array: it starts as `bounds[0]`, each step shifts the whole interval by `original[i] - original[i - 1]` and intersects it with `bounds[i]` (`mn = (mn + diff).max(bounds[i][0])`, `mx = (mx + diff).min(bounds[i][1])`), and the answer is the size of the interval left at the last position; O(n) time, O(1) extra space |
| `find_the_number_of_copy_arrays_brute.kara` | no interval reasoning: try every candidate first value in `bounds[0][0]..=bounds[0][1]`, where a candidate fixes the whole copy through `copy[i] = first + original[i] - original[0]`, and count it when `(0..n).all(...)` finds every position inside its bound; O(width(bounds[0]) * n) time, O(1) extra space |
| `differential.kara` | the three arms against a literal oracle that builds each candidate copy step by step from the adjacent differences, eleven more properties |

Idiomatic probing notes. Everything probed worked as
written: the star arm's `zip(...).fold(...)` with tuple
destructuring in both the accumulator and the item
(`|(lo, hi), (x, b)| ...`), `i64.max` / `i64.min`, and
`(hi - lo + 1).max(0)`; the brute arm's inclusive range
`bounds[0][0]..=bounds[0][1]` and `(0..n).all(|i| ...)`
capturing `original` and `bounds`; the harness's
`random_case` returning a `(Vec[i64], Vec[Vec[i64]])`
tuple destructured at the call site; and the
differential's `bounds.iter().map(|b| b[1] - b[0]).min()
.unwrap_or(0)`, `take(n - 1).cloned().collect()`, and
`map(|b| [b[0] + 7, b[1] + 7])` building a fresh
`Vec[Vec[i64]]`. One diagnostic worth recording, not a
gap: collecting `bounds.iter().rev()` directly is
rejected with `error[borrow_projection_copy]: cannot
move a non-`Copy` value out of a borrowed place: the
items are `ref Vec[i64]`, lent by the collection they
walk, and `collect` would move each one out of it (core
semantics §5.10). Write `.cloned()` before `collect`` --
the differential writes `.rev().cloned().collect()` as
directed. No feature gap found; nothing here needs a
ledger row.

All three arms print the same 3 lines: the examples
above plus `[5,5]` pinned by `[[5,5],[5,5]]`, `[5,6]`
against `[[5,5],[7,7]]`, `[10,10]` in `[[1,100],[1,100]]`,
the decreasing `[4,3,2,1]` in
`[[4,5],[3,4],[2,3],[1,2]]`, the constant `[7,7,7]` in
`[[5,9],[6,8],[7,7]]`, `[10^9,1]` in
`[[999999999,10^9],[1,2]]`, `[1,10^9]` in
`[[1,2],[1,10^9]]`, `[1,2,3]` made impossible only at
the last bound `[[1,10],[2,11],[100,100]]`, the zigzag
`[3,1,3,1]` in `[[2,4],[1,2],[2,4],[1,2]]`, `[2,4]` in
`[[1,3],[3,5]]`, `[5,9,4]` pinned by its own values as
bounds, `[5,9,4]` with slack only below, and
`[10^9,10^9]` in `[[999999000,10^9],[999999000,10^9]]`
(`2 | 4 | 0 | 1 | 0 | 100 | 2 | 1 | 1 | 1 | 0 | 2 | 3 |
1 | 4 | 1001`); a big case, `n = 10000` with
`original[i] = 500000 + ((i * 2654435761) % 1000)` and
`bounds[i] = [original[i] - (3 + i % 97), original[i] +
(4 + (i * 31) % 89)]`, whose tightest slacks are 3 and 4
so the answer is `8` (the bench runs the `n = 100000`
constraint maximum; the harness big case stays smaller
so the brute arm's candidate scan remains tractable);
and 2000 random cases from the LCG (`n` in `2..30`,
`original` values in `20..39`; one case in four draws
its bounds independently, `lo` in `1..40` and width in
`0..5`, so usually no copy fits, the rest set each bound
around a shifted original, shift in `-10..10`, with
slack base `0..5` plus `0..2` on each side, so at least
one copy fits) (`2000 random cases: checksum
614614137`). The checksum folds in each answer as
`check = (check * 131 + got) % 1000000007`.
`find_the_number_of_copy_arrays.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
a literal oracle: for every candidate first value in
`bounds[0]`, build the copy element by element, each
step adding the original's adjacent difference, and
count the candidate when every built value lies in its
bound -- no shift interval and no closed form for
`copy[i]`. 1500 random cases from the LCG (`n` in
`2..10`, `original` values in `20..39`; one case in
four with independently drawn bounds as in the harness,
the rest with bounds around a shifted original, slack
base `0..3` plus `0..2` on each side).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer lies between `0` and the number of candidate first values |
| P3 | the answer is at most the narrowest bound width `+ 1` |
| P4 | shifting the original and every bound by the same constant preserves the count |
| P5 | widening every bound by `1` on each side adds at most `2` copies, loses none |
| P6 | raising every lower bound by `1` loses at most `1` copy, adds none |
| P7 | reversing both arrays preserves the count |
| P8 | appending a repeat of the last element with the last bound again preserves the count |
| P9 | mirroring around `100` (`x -> 100 - x`, each bound flipped) preserves the count |
| P10 | dropping the last position can only add copies |
| P11 | widening only the upper bounds by `3` adds at most `3` copies, loses none |
| P12 | the shift interval is a witness: its lower end builds a copy inside every bound when the answer is positive, and it is empty when the answer is `0` |
| P13 | the arms agree |

All 24,000 checks pass: `1500 cases: checksum
879526584, 24000 checks over 3 arms: 0 failures`. The
checksum folds in each oracle answer.

## Benchmarks

The bench runs the ★ arm on 10 random cases of
`n = 100000` (the constraint maximum) from the LCG.
Each case draws a slack base in `0..49999`, then per
position an original value near `5 * 10^8`
(`500000000 + r % 1000000`) and a bound around it with
slack `base + 0..99` on each side, so the answer is
about twice the base and varies from case to case; the
checksum folds in each answer. Every implementation
prints `10 random cases: checksum 351136543`; that sink
was verified identical across the C and Python mirrors,
and `bench.sh` checks the compiled Kara sink against
the Rust, C and Go mirrors before timing. Generation is
inside the timed region for every implementation; per
case the generation loop (three LCG draws and a nested
bound allocation per position, the C mirror keeping
its bounds in two flat arrays instead) and the fold are
both linear passes over the same 100,000 positions, so
generation and the algorithm are the same order of
magnitude. The Go mirror is written but
untested -- no Go toolchain on this machine.

BENCHTAB
