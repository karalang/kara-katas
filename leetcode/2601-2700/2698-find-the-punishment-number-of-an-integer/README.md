# 2698. Find the Punishment Number of an Integer

Given a positive integer `n`, return the punishment number of `n`: the
sum of the squares of all integers `i` with `1 <= i <= n` such that the
decimal representation of `i * i` can be partitioned into contiguous
substrings whose integer values sum to `i`.

```
n = 10  ->  182     (1, 9 and 10: 1 = 1, 81 = 8 + 1, 100 = 10 + 0)
n = 37  ->  1478    (1, 9, 10 and 36: 1296 = 1 + 29 + 6)
```

**Constraints:** `1 <= n <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `punish.kara` ★ | x splits to a target when it is the target, or when its last digits, cut off at some power of ten, plus a split of what is left reach it; a target below 0 stops. No text is made. O(n 2^d), d the digits of n * n |
| `punish_digits.kara` | the square's digits read from its decimal text, and a stack of (position, sum so far) holding the partitions still to try, with no recursion; a piece that would pass i is not pushed. O(n 2^d) |
| `punish_naive.kara` | every way to cut the square's text tried: each of the d - 1 gaps cut or not by a bit of a mask, the pieces parsed with `i64.parse` and summed. O(n 2^d d) |
| `punish_rec.kara` | recursion twice: the answer for n is the answer for n - 1 plus n * n when n counts, and n counts when the digits from a position on cut into pieces summing to what is left of n. Depth: n, and d within it |
| `punish_iter.kara` | iterators: 1 to n `filter`ed to those with `any` mask of cuts whose pieces, found by `fold`ing the digits with the gaps, sum to it, then `map`ped to squares and `sum`med |
| `punish_solution.kara` | LeetCode's Rust template: `i32` in and out, an associated `fn can(s: &[u8], target: i32) -> bool` over the square's ASCII digits from `to_string().as_bytes()`, `(b - b'0') as i32`, recursion on `&s[j + 1..]` called as `Self::can`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's two examples and four
more (the smallest n, the last n before 10, a power of ten, and the
largest n), then 60 random n from 1 to 1000, as the total of the answers
and a checksum. `punish.py` mirrors the ★ arm and its output is
byte-identical. The mirror's test was checked against every way to cut
the square, for every i from 1 to 5000, and the two agreed on all of
them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `Self::can` twice, `&[u8]`, `&s[j + 1..]`, `struct
Solution;` and a `Solution::` call. `check` reports 6 errors and `karac
fix` carries the arm in one call, reporting 12 edits. `Self::can`
becomes `Solution.can`; `&[u8]` becomes `Slice[u8]`, and the `&` leaves
the argument, which Kāra borrows with no sigil; `as_bytes()` becomes
`bytes()`; `(s[j] - b'0') as i32` loses its cast, as the `u8` widens to
`i32`; `let mut ans = 0` and `let mut num = 0` are annotated `: i32`, as
a bare literal keeps the default `i64`; the struct and the `::` path take
Kāra's spelling; and the adapter's `as i64` goes. The byte literal `b'0'`
stays as it is. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for every i from 1 to n, every partition of the decimal text
of i * i into contiguous substrings is built as a list of strings, each
is parsed and summed, and i * i is added when one sum is i. It checks 400
random n from 1 to 150, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the answer less the answer for n - 1 is 0 or n * n |
| P3 | the answer for n is the answer for n - 1 when n mod 9 is not 0 or 1, as i * i and i leave the same remainder mod 9 as their digits' sums do, so a counting i has i * i and i alike mod 9 |
| P4 | the answer is at most the sum of i * i over the i up to n whose remainder mod 9 is 0 or 1 |
| P5 | the answer is at least the sum of the squares of the powers of ten up to n, each of which counts |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 values of n, total 7102623: checksum
601264793, 14400 checks over 6 arms: 0 failures` under every lane in
Verification; the total and checksum of the literal answers were checked
against the same reading in Python. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a target below 0 reached | P1 393, P3 294, P4 393, P6 393 |
| M4 | ★: the cut-off digits added to the target | P1 383, P3 8, P4 16, P6 383 |
| M6 | ★: n itself never tried | P1 32, P2 27, P3 15, P5 6, P6 32 |
| M7 | digits: a piece reaching i never kept | P1 400, P5 400, P6 400 |
| M8 | digits: pieces of one digit only | P1 377, P5 377, P6 377 |
| M10 | digits: the last digit never reached | P1 400, P5 80, P6 400 |
| M12 | naive: the mask of every cut skipped | P1 400, P5 79, P6 400 |
| M14 | naive: each piece starting a digit early | P1 383, P6 383 |
| M15 | naive: every i counting | P1 396, P3 320, P4 396, P6 396 |
| M17 | rec: any sum short of i enough | P1 375, P3 302, P4 375, P6 375 |
| M19 | rec: the first digit skipped | P1 400, P3 15, P4 18, P5 153, P6 400 |
| M20 | rec: every piece made of its first digit | P1 377, P3 21, P5 78, P6 377 |
| M22 | iter: every mask needed | P1 383, P5 377, P6 383 |
| M25 | iter: n always counting | P1 368, P2 369, P3 320, P4 29, P6 368 |
| M26 | iter: each square one short | P1 400, P2 28, P5 17, P6 400 |
| M30 | solution: 1 never tried | P1 400, P5 17, P6 400 |
| M31 | solution: i added for its square | P1 383, P2 28, P5 214, P6 383 |

P1 and P6 kill all seventeen, P5 eleven, P3 eight, P4 six and P2 four.
The powers of ten always count, so P5 catches every slip that stops a
square from splitting; the remainder mod 9 and the bound over the i that
can count catch the slips that let an i count that should not; and the
step from n - 1 to n catches the slips that add something other than a
square.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
every one failing with the same counts as another edit. Five make every
answer 0 (M2, M11, M16, M18, M27, as M7); three sum single digits (M9,
M23, M29, as M8); two allow only cuts of two digits or more, or read the
gaps one bit along (M3, M13), which fail alike; two add i for its square
(M5, M21, as M31); the iter arm's last piece left out fails as the
digits arm's last digit never reached (M24, as M10); and the template's
any cut enough fails as the rec arm's any sum short of i (M28, as M17).

Four edits were replaced. The naive arm's last digit never cut (the
first M16) shifted by -1 on a one-digit square and stopped, a crash; the
sum started at 1 took its place. The rec arm's 1 never counting (the
first M19) moved the base case to 1, and the recursion went past 0 until
the stack ran out; and its piece added to what is left (the first M20)
failed as M7, leaving the arm two kept edits. Their first replacements,
the last digit never a piece of its own and a digit skipped after each
piece, failed as M10 and M7 too; the first digit skipped (M19) and every
piece made of its first digit (M20) are distinct.

## Verification

Every arm prints the same output as `punish.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.18 to 2.5 s under every lane (compile included where there is one),
the slowest the naive arm under `karac __mir-run`; the differential
takes 0.54 to 3.8 s, except under `karac __mir-run`, 12 s, as the literal
reading builds every partition as a list of strings.

## Benchmarks

The bench makes 500 passes, each asking for the punishment number of an
n the generator draws from 1 to 10000, ten times the constraint, so
squares run to nine digits, and folds every answer plus the pass into
the checksum. It uses the ★ arm's split by powers of ten in all five
languages. Every implementation prints `500 passes of n up to 10000:
checksum 185358186`, under both a `KARAC_AUTO_PAR=0` build and a default
one.

BENCHTAB
