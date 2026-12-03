# 3258. Count Substrings That Satisfy K-Constraint I

You are given a binary string `s` and an integer `k`. A binary string
satisfies the **k-constraint** if either of the following conditions
holds: the number of 0's in the string is at most `k`; the number of
1's in the string is at most `k`. Return an integer denoting the number
of substrings of `s` that satisfy the k-constraint.

```
s = "10101", k = 1    ->  12
s = "1010101", k = 2  ->  25
s = "11111", k = 1    ->  15
```

**Constraints:** `1 <= s.length <= 50`, `1 <= k <= s.length`, `s[i]` is
either `'0'` or `'1'`.

## Approaches

A substring that satisfies the k-constraint still does with a digit
dropped from either end, so for each right end the valid left ends form
a run up to it, and for each left end the valid right ends form a run
from it.

| file | mechanism |
|---|---|
| `window.kara` ★ | a sliding window keeping a count of each digit, dropping digits from its left while both counts are over `k`; every left end inside it counts. O(n) |
| `window_brute.kara` | the statement directly: every substring taken with `s.substring(start, end)`, its 1s counted with a `filter` and its 0s by difference. O(n^3) |
| `window_extend.kara` | from each start, the substring extended a digit at a time until both counts are over `k`. O(n^2) |
| `window_reach.kara` | prefix counts of 1s and, for each start, the farthest end it can reach, found by a two-pointer walk in which the end only moves right. O(n) |
| `window_solution.kara` | a Rust solution as LeetCode's Rust users write it: `s.as_bytes()`, a `[0; 2]` count indexed by `(c - b'0') as usize`, and the same window; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (a lone 0, `k` as long as the string, and two blocks of three with
`k = 1`), on one line; 50 digits, the constraints' most (10 repeated
with `k = 1`, all 0s with `k = 1`, and random digits with `k` = 3 and
10), on one line; then 3000 random strings of 1 to 50 digits, a 1 one
time in 1 to 4, with `k` from 1 to the length, folded into a sum and a
checksum. `window.py` mirrors the ★ arm, and its output is
byte-identical.

```
[12, 25, 15, 1, 10, 17]
[147, 1275, 399, 926]
3000 random strings: substring sum 1231061, checksum 227629590
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of a start and an end, the digits between
them counted, kept when the 0s or the 1s number at most `k`. It draws
2000 random strings of 1 to 14 digits, a 1 one time in 1 to 3, with
`k` from 1 to the length, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | every digit flipped: the same count |
| P3 | the string reversed: the same count |
| P4 | `k` the string's length: every substring, `n (n + 1) / 2` |
| P5 | at least every substring of at most `2k + 1` digits, and no more than the count for `k + 1` |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 strings, substring sum 77806: checksum 103066449, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same strings, counting the digits of every slice,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the window shrunk while either count is over k | P1 1174, P5 1174, P6 1174 |
| M2 | ★: the window's own right end not counted | P1 2000, P4 2000, P5 1857, P6 2000 |
| M3 | brute: both counts required to be at most k | P1 1174, P5 1174, P6 1174 |
| M4 | brute: no substring reaching the last digit | P1 2000, P3 138, P4 2000, P5 1799, P6 2000 |
| M5 | extend: stopped once either count is over k | P1 1174, P5 1174, P6 1174 |
| M6 | extend: the one-digit substrings skipped | P1 2000, P3 138, P4 2000, P5 1798, P6 2000 |
| M7 | reach: the 0s counted one short | P1 194, P2 180, P6 194 |
| M8 | reach: each start's last reachable end not counted | P1 2000, P4 2000, P5 1857, P6 2000 |
| M9 | solution: every left end from 0 counted | P1 213, P6 213 |
| M10 | solution: the window's right digit dropped instead of its left | P1 163, P3 165, P6 163 |

## Benchmarks

The bench runs the ★ arm on 200000 strings of 50 digits, the
constraints' most, a 1 one time in 1 to 4, each with `k` from 1 to 10,
all drawn before any is answered, in all five languages. Each language
copies a string's digits out into a fresh array before the window runs,
as the Kāra arm collects them into a `Vec[char]`. Every implementation
prints `200000 strings of 50 digits: substring sum 173038129, checksum
527646630`.

BENCHTAB

## Verification

All five arms print the same output as `window.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

All four arms of my own checked clean as written. The ★ arm indexes its
`[0, 0]` count with an `if` expression, `count[if c == '1' { 1 } else {
0 }] += 1`, and the brute arm takes each substring with
`s.substring(start, end)` and counts with `piece.chars().filter(|c| c ==
'1').count()`; both passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 8 fixes; a second run found nothing left. `struct Solution {}`
was added; `s.as_bytes()` became `s.bytes()`; `for (r, &c)` lost its
`&`; `&&` became `and`; and in the glue `&String` became `ref String`,
`Solution::` became `Solution.`, `s.clone()` became `s` (the
`redundant_clone` lint, W0300: the parameter `s: String` borrows, as
every plain Kāra parameter does), and the `as i64` on the `i32` result
was removed by the `lossless_cast` lint (W0310), since an `i32` widens
to the `i64` return type implicitly. The byte arithmetic `(c - b'0') as
usize` as an index, `[0; 2]`, and `ans as i32` passed as written.
