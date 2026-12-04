# 3325. Count Substrings With K-Frequency Characters I

Given a string `s` and an integer `k`, return the number of substrings
of `s` in which at least one character appears at least `k` times.

```
s = "abacb", k = 2  ->  4
s = "abcde", k = 1  ->  15
```

**Constraints:** `1 <= s.length <= 3000`, `1 <= k <= s.length`, `s` is
lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `kfreq.kara` ★ | one sliding window: for each end, the start moves on while the end's letter occurs `k` times in the window, and every start before it is counted. O(n) |
| `kfreq_start.kara` | by start: the letters counted rightward in a `Map[u8, i64]` until one reaches `k`; that end and every end after it count, and the scan breaks. O(n^2) |
| `kfreq_places.kara` | by end: each letter's places so far; a substring ending here counts exactly when it starts no later than some letter's `k`-th last place, so the latest such place, plus one, is added. O(26 n) |
| `kfreq_search.kara` | prefix counts of each letter, and for each start a `partition_point` per letter, read through `let row = ref prefix[letter]`, for the first end with `k` of it; the earliest, and every end after it, counts. O(26 n log n) |
| `kfreq_solution.kara` | a Rust solution as LeetCode's Rust users write it: the same window over `as_bytes()` with a `[0; 26]` array, `for &c in s.iter()` and `usize` indexes; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`k = 1`, where every substring counts; a letter too few times for
`k`; and every letter once with `k = 2`), on one line; then words of
3000 letters, the constraints' most (all `a` with `k = 3000`, from 3
letters with `k = 2`, and from all 26 with `k = 100`); then 2000 random
words of 1 to 60 letters from the first 1 to 26 letters, with `k` from
1 to `n`, folded into a sum and a checksum. `kfreq.py` mirrors the ★
arm, and its output is byte-identical.

```
[4, 15, 10, 0, 0]
[1, 4495842, 397313]
2000 random words: sum 115560, checksum 529873562
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every substring cut out with `substring`, kept when
some letter occurs in it at least `k` times, counted one by one. It
draws 2000 random words of 1 to 30 letters from the first 1 to 6
letters, with `k` from 1 to `n`, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to `n(n + 1)/2`, the number of substrings |
| P3 | `k = 1`: every substring, `n(n + 1)/2` |
| P4 | the word reversed: the same count |
| P5 | `k` one larger: no more |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 words, sum 63791: checksum 710103163, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same words, every slice tested with `count`, gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the start moved on only past k occurrences | P1 1100, P3 2000, P6 1100 |
| M2 | ★: half the starts counted | P1 1100, P3 2000, P4 345, P6 1100 |
| M3 | start: the end that first reaches k not counted | P1 1100, P3 2000, P4 395, P6 1100 |
| M4 | start: a substring of one letter never counted | P1 266, P3 2000, P5 72, P6 266 |
| M5 | places: the latest place taken from this letter alone | P1 310, P4 236, P5 1, P6 310 |
| M6 | places: one start fewer at every end | P1 2000, P2 1154, P3 2000, P6 2000 |
| M7 | search: k - 1 more of a letter taken as enough | P1 1251, P2 266, P3 2000, P6 1251 |
| M8 | search: a start whose only end is the last left out | P1 845, P3 2000, P4 321, P6 845 |
| M9 | solution: the start moved on only at k + 1 | P1 1100, P3 2000, P6 1100 |
| M10 | solution: one start fewer at every end | P1 2000, P2 1154, P3 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 640 random words of 3000 letters, the
constraints' most, each from the first 1 to 26 letters and each asked
for 20 values of `k` from 1 to 100, all drawn before any is answered,
in all five languages. Every implementation prints `640 words of 3000
letters, 20 questions each: sum 40418421984, checksum 874095761`.

BENCHTAB

## Verification

All five arms print the same output as `kfreq.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `count[c - b'a']`
indexed by a `u8` difference, `s.bytes().iter()`, a `Map[u8, i64]`
updated with `count[c] = count.get(c).unwrap_or(0) + 1`, `Vec.filled(26,
Vec.new())` grown by `push`, `c as i64 - 'a' as i64`, `max` and `min`
on `i64`s, and `let row = ref prefix[letter];` read inside a
`partition_point` closure.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 14 fixes; a second run found nothing left. `struct Solution
{}` was added; `as_bytes()` became `bytes()`; `for &c in s.iter()` lost
its `&`; each `(c - b'a') as usize` index lost its cast; `let mut ans =
0` became `let mut ans: i32 = 0`; and in the glue `&String` became `ref
String`, `Solution::` became `Solution.`, and `s.clone()` and the
closing `as i64` were dropped. `let mut cnt = [0; 26];`, a fixed array,
and `ans += l as i32` passed as written.
