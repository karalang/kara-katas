# 3234. Count the Number of Substrings With Dominant Ones

You are given a binary string `s`. Return the number of substrings with
**dominant** ones. A string has **dominant** ones if the number of ones
in the string is **greater than or equal to** the **square** of the
number of zeros in the string.

```
s = "00011"   ->  5
s = "101101"  ->  16
```

**Constraints:** `1 <= s.length <= 4 * 10^4`, `s` consists only of
characters `'0'` and `'1'`.

## Approaches

A substring with `z` zeros needs at least `z * z` ones, so it is at
least `z * z + z` long, and no substring holds more than about the
square root of `n` zeros. Every arm walks `z` only that far.

| file | mechanism |
|---|---|
| `dominant.kara` ★ | from each start, the ends with exactly `z` zeros form one stretch between two zeros of a zero-position list; those at least `z * z + z` digits on all count. O(n sqrt(n)) |
| `dominant_ends.kara` | the same count read from the right: for each end a `last_zero` table walks left zero by zero, and the starts far enough back in each stretch count. O(n sqrt(n)) |
| `dominant_window.kara` | one sweep per zero count `z`: the zero positions, with `n` as a sentinel, give each start its stretch of ends holding exactly `z` zeros. O(n sqrt(n)) |
| `dominant_search.kara` | prefix counts of 1s, and the first end in each stretch with `z * z` ones found by binary search; every end after it counts. O(n sqrt(n) log n) |
| `dominant_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `nxt` array of the next zero, and from each start a jump zero to zero adding `(cnt1 - cnt0 * cnt0 + 1).min(...)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (a lone 0, a lone 1, `10`, and a 0 between runs of four 1s); three
strings of 40000 digits, the constraints' most (all 1s, a 0 one time in
50, and a 0 one time in 2); then 2000 random strings of 1 to 60 digits,
a 0 one time in 1 to 8, folded into a checksum. `dominant.py` mirrors
the ★ arm, and its output is byte-identical.

```
[5, 16, 0, 1, 2, 53]
[800020000, 81619914, 135352]
2000 random strings: substring sum 582609, checksum 411981576
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring, its 1s and 0s counted by a full scan,
counts when the 1s reach the square of the 0s. It draws 2000 random
strings of 1 to 20 digits, a 0 one time in 1 to 5, all before any arm
answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the string reversed: the same count |
| P3 | a `1` appended: at least one more |
| P4 | a string of `n` 1s: `n (n + 1) / 2` |
| P5 | at least the number of 1s and at most every substring, every one exactly when there is no 0 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, substring sum 72520: checksum
893810867, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same strings gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a stretch's shortest end short by z | P1 1760, P5 393, P6 1760 |
| M2 | ★: a zero at the start skipped | P1 1809, P2 844, P5 511, P6 1809 |
| M3 | ends: the latest start one too early | P1 1363, P6 1363 |
| M4 | ends: each stretch one start short | P1 1554, P2 891, P3 581, P4 2000, P5 425, P6 1554 |
| M5 | window: the shortest end one too far | P1 1363, P6 1363 |
| M6 | window: a zero at the start skipped | P1 1809, P2 844, P5 511, P6 1809 |
| M7 | search: an end with ones equal to z squared refused | P1 1363, P6 1363 |
| M8 | search: a zero at the start skipped | P1 1809, P2 832, P5 450, P6 1809 |
| M9 | solution: ones equal to zeros squared refused | P1 1123, P2 724, P6 1123 |
| M10 | solution: a zero at the start not counted | P1 1809, P2 844, P5 511, P6 1809 |

## Benchmarks

The bench runs the ★ arm on 3 strings of 40000 digits, the
constraints' most, a 0 one time in 2 to 50, all drawn before any is
answered, in all five languages. Python takes about 5 seconds on them,
so they are answered once. Every implementation prints `3 strings of
40000 digits: substring sum 126098774, checksum 589266759`.

BENCHTAB

## Verification

All five arms print the same output as `dominant.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own check clean: a zero-position list built with
`(0..n).filter(...).collect()`, a `last_zero` table filled by an `if`
expression with three arms, a sentinel pushed onto the zero list, and a
`let` bound by an `if` whose last branch is `else { break }` inside a
`while`.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 9 fixes; a second run found nothing left. `struct Solution {}`
was added; `s.as_bytes()` became `s.bytes()`; `vec![n; n + 1]` became
`Vec.filled(n + 1, n)`; `let mut ans = 0` was given its type, `ans:
i32`; `&&` became `and`; and in the glue `&String` became `ref String`,
`Solution::` became `Solution.`, the `.clone()` on the argument was
dropped and so was the `as i64` on the result. `b'0'` comparisons,
`nxt[j + 1] - j` and the `as i32` on the added count passed as written.
