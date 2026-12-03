# 3261. Count Substrings That Satisfy K-Constraint II

You are given a binary string `s` and an integer `k`. You are also given
a 2D integer array `queries`, where `queries[i] = [l_i, r_i]`. A binary
string satisfies the **k-constraint** if either the number of 0's in
the string is at most `k`, or the number of 1's in the string is at
most `k`. Return an integer array `answer`, where `answer[i]` is the
number of substrings of `s[l_i..r_i]` that satisfy the k-constraint.

```
s = "0001111", k = 2, queries = [[0, 6]]                  ->  [26]
s = "010101", k = 1, queries = [[0, 5], [1, 4], [2, 3]]  ->  [15, 9, 3]
```

**Constraints:** `1 <= s.length <= 10^5`, `s[i]` is either `'0'` or
`'1'`, `1 <= k <= s.length`, `1 <= queries.length <= 10^5`, `0 <= l_i
<= r_i < s.length`, all queries are distinct.

This is kata 3258 asked of up to 100000 ranges of a string up to 100000
digits long, which rules out recounting each range.

## Approaches

A sliding window gives, for each right end `i`, the smallest left end
`left[i]` whose substring to `i` satisfies the constraint, and `left`
never moves back. In a range `[l, r]` the right ends whose `left[i]`
falls before `l` come first and count every start from `l`, `i - l +
1` of them; the rest count `i - left[i] + 1`, which a prefix table sums.

| file | mechanism |
|---|---|
| `ranges.kara` ★ | that decomposition, the boundary found by a hand-written binary search over `left`. O(n + q log n) |
| `ranges_reach.kara` | the window read the other way: for each start, the first end past its longest valid substring; the starts whose reach stays inside the range sum from a prefix table, the rest count every end to `r`, and `partition_point` on a slice finds where reach passes `r`. O(n + q log n) |
| `ranges_table.kara` | the ★ decomposition with the boundary looked up: one more forward pointer fills `first[l]` for every `l`, clipped to `r + 1` per range. O(n + q) |
| `ranges_offline.kara` | offline: the ranges sorted by their left end, so the boundary only moves forward across all of them, each answer written back to its range's place. O(n + q log q) |
| `ranges_solution.kara` | a Rust solution as LeetCode's Rust users write it: the window over `s.as_bytes()` counting with `c & 1`, a prefix `sum`, and `left[ql..=qr].partition_point(..)` for the boundary; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and one more
(one-digit ranges and a whole string of two blocks), one line each;
100000 digits and 100000 ranges, the constraints' most, for random
digits with `k` = 1, 50 and 5000 and for 10 repeated with `k = 3`, each
line the ranges' total and checksum and then the whole string's answer;
then 1000 random strings of 1 to 30 digits, a 1 one time in 1 to 4,
`k` from 1 to the length, with 20 random ranges each, folded into a sum
and a checksum. The random ranges are drawn independently, so a few may
repeat, which the statement rules out; no arm depends on it.
`ranges.py` mirrors the ★ arm, and its output is byte-identical.

```
[26]
[15, 9, 3]
[1, 1, 3, 9]
(15075524646, 821938234) [450244]
(364523105701, 766728600) [10898109]
(29032320699740, 495785796) [958960583]
(23438222648, 551716480) [699979]
1000 random strings: substring sum 691541, checksum 834192426
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each range, every pair of a start and an end inside
it, the digits between counted, kept when the 0s or the 1s number at
most `k`. It draws 2000 random strings of 1 to 12 digits, a 1 one time
in 1 to 3, `k` from 1 to the length and 5 random ranges each, all
before any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | every digit flipped: the same answers |
| P3 | each range asked alone of its own substring, as the whole of it: the same answer |
| P4 | the string reversed and each range mirrored: the same answers |
| P5 | each answer at least every substring of at most `2k + 1` digits in its range, and no more than every substring |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 strings, 5 ranges each, substring sum 83904: checksum
837650447, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same ranges, counting the digits
of every slice, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the left ends never clipped to the range's start | P1 1790, P3 1790, P4 1826, P5 1789, P6 1790 |
| M2 | ★: the search never lets the boundary pass r | P1 1784, P3 1784, P4 1818, P5 1784, P6 1784 |
| M3 | reach: the starts whose reach passes r counted one end short | P1 1785, P3 1785, P4 1717, P5 1785, P6 1785 |
| M4 | reach: each start's own one-digit substring left out of the table | P1 1660, P3 1785, P4 1717, P5 1638, P6 1660 |
| M5 | table: the boundary not clipped to the range | P1 1474, P3 1474, P5 1472, P6 1474 |
| M6 | table: each right end's own one-digit substring left out of the table | P1 1644, P3 1790, P4 1717, P5 1627, P6 1644 |
| M7 | offline: the ranges sorted by their right end | P1 81, P3 81, P4 79, P6 81 |
| M8 | offline: the boundary clipped to r, not r + 1 | P1 1784, P3 1784, P4 1818, P5 1784, P6 1784 |
| M9 | solution: each right end's own one-digit substring left out of the table | P1 1644, P3 1790, P4 1717, P5 1627, P6 1644 |
| M10 | solution: the starts before the boundary counted as a square | P1 1790, P3 1790, P4 1716, P5 1786, P6 1790 |

Four mutants of the first draft were replaced because they were
equivalent. A right end whose smallest left end is exactly `l` counts
`i - l + 1` starts by either formula, so moving the boundary across
such ends changes nothing: the ★ arm's `left[middle] > l` for `>=`
(replaced before it ran), the table arm's `left[j] <= l` for `<`, and
the solution's `x <= ql` for `x < ql` all survived or would have. The
reach arm's `e <= r` for `e <= r + 1` is the same tie seen from the
start: a start whose reach is exactly `r + 1` counts `r + 1 - i` ends
either way.

## Benchmarks

The bench runs the ★ arm on 12 strings of 100000 digits with 100000
ranges each, the constraints' most, a 1 one time in 1 to 4, `k` from 1
to 100, all drawn before any is answered, in all five languages. Each
language keeps every range as its own two-element array and copies the
digits out before the window runs, as the Kāra arm does. Every
implementation prints `12 strings of 100000 digits, 100000 ranges each:
substring sum 337946446842939, checksum 536829113`.

BENCHTAB

## Verification

All five arms print the same output as `ranges.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written. The reach arm's
`reach[l..r + 1].partition_point(|e| e <= r + 1)` on a slice of a
`Vec[i64]`, the `if` that yields a tuple of the two counts, and a
`queries.iter().map(..).collect()` as the function's tail passed as
written, as did the offline arm's `order.sort_by_key(|q| queries[q][0])`
over indices into a borrowed `Vec[Vec[i64]]`. The harness did not check
at first: I had written `for (s, k) in [(random, 1), (random, 50), ..]`,
and E0500 said that `random` was moved into the first tuple and used
again; the loop now runs over the `k` values.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 31 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<Vec<i32>>` became `Vec[Vec[i32]]`; `s.as_bytes()` became
`s.bytes()`; `vec![0; n]` and `vec![0i64; n + 1]` became `Vec.filled`
calls; `cnt[(c & 1) as usize]` became `cnt[c & 1]`, the cast, once
`usize` was `i64`, a lossless widening of a `u8` (W0310); `(i - l + 1)
as i64` lost its cast as redundant; `q[0] as usize` became `q[0] as
i64`; `left[ql..=qr]` kept its inclusive range while `|&x|` lost its
`&`; and in the glue `s.clone()` became `s` and `Solution::` became
`Solution.`.
