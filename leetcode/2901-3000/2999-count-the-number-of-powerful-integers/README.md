# 2999. Count the Number of Powerful Integers

You are given three integers `start`, `finish`, and `limit`. You are
also given a **0-indexed** string `s` representing a **positive**
integer.

A **positive** integer `x` is called **powerful** if it ends with `s`
(in other words, `s` is a **suffix** of `x`) and each digit in `x` is
at most `limit`.

Return *the **total** number of powerful integers in the range*
`[start..finish]`.

A string `x` is a suffix of a string `y` if and only if `x` is a
substring of `y` that starts from some index (**including** `0`) in `y`
and extends to the index `y.length - 1`. For example, `25` is a suffix
of `5125` whereas `512` is not.

```
start = 1,    finish = 6000, limit = 4, s = "124"   ->  5
start = 15,   finish = 215,  limit = 6, s = "10"    ->  2
start = 1000, finish = 2000, limit = 4, s = "3000"  ->  0
```

**Constraints:** `1 <= start <= finish <= 10^15`; `1 <= limit <= 9`;
`1 <= s.length <= floor(log10(finish)) + 1`; `s` only consists of
numeric digits which are at most `limit`; `s` does not have leading
zeros.

## Approaches

| file | mechanism |
|---|---|
| `powerful.kara` ★ | the count up to n, taken at finish and at start - 1: walking n's prefix digit by digit, a smaller digit leaves every later place free, `(limit + 1).pow(rest)` ways, a digit above `limit` ends the walk with all of them, and a prefix equal to n's counts once when n's tail, compared as a byte slice, is at least s. O(log n) |
| `powerful_digits.kara` | a top-down digit DP with a tight flag: each prefix digit up to `limit` and, while tight, up to n's; once below n's the count from a place on is the same for every prefix, remembered per place in a `Vec[i64]`. O(10 log n) |
| `powerful_clamp.kara` | arithmetic only: the prefixes allowed up to n are 0 to `(n - s) / 10^k`, and those with every digit at most `limit` are counted by clamping that bound to the largest such number and reading it in base limit + 1. O(log n) |
| `powerful_range.kara` | both ends at once: start padded with zeros to finish's length, one digit DP with a flag for each end, memoized on `(place, low, high)` in a `Map`, and the tail fixed to s and compared with both ends' tails as `Vec[u8]`s. O(10 log n) |
| `powerful_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `count(x)` helper on `x.to_string().as_bytes()` adding `(limit + 1).pow(..)` per smaller prefix digit and comparing `&t[n..] >= s.as_bytes()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1 to
10^15, LeetCode's most, with limit 9 and s `"1"`, limit 1 and s `"1"`,
and limit 4 and s `"4444"`; then the counts' sum and a checksum over
20000 random cases: finish of 1 to 15 digits, start from 1 to finish,
limit 1 to 9, and s of 1 to finish's length digits up to limit, the
first not 0. `powerful.py` mirrors the ★ arm and its output is
byte-identical.

```
5 2 0
100000000000000 16384 48828125
20000 random cases: count 871509469751487, checksum 457364486
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every x from start to finish written out, and counted
when it `ends_with(s)` and no digit of it is above `limit`. It draws
2000 random cases: finish up to 600, start from 1 to finish, limit 1 to
9, and s of 1 to finish's length digits up to limit, the first not 0,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the range split at its middle: the two counts add up to it |
| P3 | limit 9: every x ending with s counts, `(n - s) / 10^k + 1` of them up to n |
| P4 | start and finish times 10 and a `0` appended to s: the same count |
| P5 | 0 <= count <= (finish - start) / 10^k + 1, since the x ending with s are 10^k apart |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, count 7139: checksum 197376708,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a digit above limit freeing one place too few | P1 350, P5 164, P6 350 |
| M2 | ★: a tail equal to s refused | P1 91, P3 131, P4 53, P6 91 |
| M3 | digits: a tail equal to s refused | P1 91, P3 131, P4 53, P6 91 |
| M4 | digits: digits above limit allowed | P1 607, P6 607 |
| M5 | clamp: the last prefix rounded up | P1 653, P3 427, P4 48, P5 262, P6 653 |
| M6 | clamp: the digits after a clamped one kept | P1 30, P5 7, P6 30 |
| M7 | range: a tail equal to start's refused | P1 77, P2 50, P3 108, P6 77 |
| M8 | range: the high end kept tight after a smaller digit | P1 447, P2 439, P3 610, P6 447 |
| M9 | solution: a digit above limit freeing one place too few | P1 350, P5 164, P6 350 |
| M10 | solution: each smaller digit counted one short | P1 584, P3 444, P5 56, P6 584 |

## Benchmarks

The bench draws 500000 random cases as the arms' last line does, finish
of 1 to 15 digits as LeetCode allows, all first, then answers each 10
times by the ★ arm in all five languages, every count folded into the
checksum. Every implementation prints `500000 cases, 10 rounds:
checksum 450012091`.

BENCHTAB

## Verification

All five arms print the same output as `powerful.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
`f"{n}"` for the digits, `(limit + 1).pow(rest)` with a `u32` exponent,
`b[free..] >= s.bytes()` comparing two byte slices, `i64.parse(s)` and
`10.pow(..)`, a `Map[(i64, bool, bool), i64]` keyed by a tuple,
`c.to_digit(10)`, and an `f"..."` argument holding a quoted `"124"`.

LeetCode's Rust template took 15 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`Self::count` became `Solution.count`; the `&s` arguments lost their
`&`, and `limit as i64` on an `i32` went, as a widening the parameter
takes as it is; the `&str` parameter became `Str`; `t.as_bytes()` and
`s.as_bytes()` became `bytes()`; `0i64` became `0`; `&t[n..]` lost its
`&`, since a range of a slice is already a view; the `&String`
parameter became `ref String` and the `.clone()` on the call went;
`Solution::` took `.`. `x.to_string()`, `(n - i) as u32` and the
comparison of two slices passed as written.
