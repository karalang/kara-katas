# 2652. Sum Multiples

Given a positive integer `n`, find the sum of all integers in the range
`[1, n]` inclusive that are divisible by 3, 5, or 7.

```
n = 7   ->  21
n = 10  ->  40
n = 9   ->  30
```

**Constraints:** `1 <= n <= 10^3`.

## Approaches

| file | mechanism |
|---|---|
| `multiples.kara` ★ | every number from 1 to n, added when 3, 5 or 7 divides it. O(n) |
| `multiples_formula.kara` | inclusion and exclusion: the multiples of d up to n sum to d m (m + 1) / 2 for m = n / d; the sums for 3, 5 and 7 count the multiples of two of them twice and of all three three times, so those of 15, 21 and 35 are taken off and those of 105 put back. O(1) |
| `multiples_naive.kara` | the multiples of 3, of 5 and of 7 up to n each listed by stepping, a number taken once however many lists hold it, and the ones taken added. O(n) |
| `multiples_rec.kara` | recursion: the sum up to n is the sum up to n - 1, with n added when 3, 5 or 7 divides it. Depth: n |
| `multiples_iter.kara` | iterators: `filter` keeps the numbers from 1 to n that `any` of 3, 5 and 7 divides, and `sum` adds them |
| `multiples_solution.kara` | LeetCode's Rust template: `i32` in and out, `(1..=n)`, a `\|&x\|` filter with `\|\|`, and `.sum()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's three examples and four
more (below every divisor, the first multiple, the product 3 x 5 x 7,
and the largest n), then every n the constraints allow, 1 to 1000, as a
total of the answers and a checksum. `multiples.py` mirrors the ★ arm
and its output is byte-identical. The mirror was checked against the
sum of the union of the three sets of multiples, for every n from 1 to
1000, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote a `|&x|` closure, `||` twice, `struct Solution;` and
a `Solution::` call. `check` reports 5 errors and `karac fix` carries
the arm in one call, reporting 6 edits: the `&` leaves the closure, `||`
becomes `or`, the struct gets its braces, the `::` path becomes `.`, and
the adapter's `as i64` goes, as the `i32` result widens. `(1..=n)`
stands. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every number from 1 to n, kept when it is 3, 5 or 7 times a
whole number, found by trying the multipliers once for each number up to
1000. It checks every n the constraints allow, 1 to 1000.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | n's own share: the answer for n less that for n - 1 is n when 3, 5 or 7 divides it, and 0 otherwise |
| P3 | the complement: the answer and the sum of the numbers up to n that share no factor with 105 make 1 + 2 + ... + n |
| P4 | n a whole number m of blocks of 105: 3045 m + 57 x 105 x m (m - 1) / 2 |
| P5 | between the multiples of 3 alone and 1 + 2 + ... + n |
| P6 | each arm agrees with at least three of the other five |

The literal reading first tried the multipliers for every number again
for each n, which took 14 s under `karac __mir-run`; trying them once
per number brought it to 5 s.

The differential prints `1000 values of n, total 90745510: checksum
341313190, 36000 checks over 6 arms: 0 failures` under every lane in
Verification; the total and checksum of the literal answers were checked
against the Python mirror. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: 7 left out | P1 994, P2 76, P3 994, P4 9, P6 994 |
| M4 | ★: each number counted, not added | P1 998, P2 543, P3 998, P4 9, P5 998, P6 998 |
| M6 | ★: the numbers after each multiple added | P1 998, P2 543, P3 998, P4 9, P6 998 |
| M7 | formula: the multiples of 105 not put back | P1 896, P2 9, P3 896, P4 9, P6 896 |
| M8 | formula: the pairs not taken off | P1 986, P2 123, P3 986, P4 9, P6 986 |
| M9 | formula: the triangle from 0 to m - 1 | P1 998, P2 543, P3 998, P4 9, P5 11, P6 998 |
| M12 | naive: each divisor itself skipped | P1 998, P2 3, P3 998, P4 9, P5 7, P6 998 |
| M14 | naive: 5 left out | P1 996, P2 115, P3 996, P4 9, P6 996 |
| M15 | naive: every other multiple | P1 995, P2 271, P3 995, P4 9, P5 990, P6 995 |
| M17 | rec: the base case at 3 | P1 998, P2 1, P3 998, P4 9, P5 2, P6 998 |
| M18 | rec: every other number counted as 1 | P1 1000, P2 456, P3 1000, P4 9, P6 1000 |
| M20 | rec: the rest counted from n - 2 | P1 996, P2 997, P3 996, P4 9, P5 991, P6 996 |
| M23 | iter: all needed | P1 998, P2 534, P3 998, P4 9, P5 998, P6 998 |
| M25 | iter: the numbers no divisor takes | P1 999, P2 999, P3 999, P4 9, P5 6, P6 999 |
| M26 | iter: 9 in place of 3 | P1 998, P2 152, P3 998, P4 9, P5 3, P6 998 |
| M30 | solution: 10 in place of 5 | P1 996, P2 58, P3 996, P4 9, P6 996 |
| M31 | solution: the numbers from 2 | P1 544, P2 857, P3 544, P6 544 |

P1, P2, P3 and P6 kill all seventeen, P4 sixteen and P5 nine.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Two fail in ways of their own but would give their arm a fourth: the
formula arm's 21 in place of 35 (M11) and the rec arm's number added
twice (M21). Twelve fail with the same counts as another edit, because
the same slip fails alike in every arm: n itself left out, or the
template's numbers taken from 0 (M2, M13, M24, M27, M29), which fail
alike and are all left out; all three divisors needed (M3, as M23); 6 in
place of 7 (M5, as M1); the multiples counted, not
summed (M10, as M4); the numbers no divisor takes added (M16, as M25); 3
left out (M19, M22), which fail alike and are both left out; and 5 left
out (M28, as M14).

Two edits to the rec arm were replaced before the final run. The base
case at 1 survived by changing nothing, as 1 adds nothing either way.
An edit meant to add nothing ever, `n < 0 and` put before the first
test, bound only to the test for 3 and so left 3 out, as M19 does. Their
places went to M17 and M18.

## Verification

Every arm prints the same output as `multiples.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.19 to 1.04 s under every lane (compile included where there is one);
the differential 0.48 to 1.7 s, and 5.2 s under `karac __mir-run`.

## Benchmarks

The bench asks 600 questions, each an n up to 1000000 its own generator
picks, and folds every answer plus the question's number into the
checksum. It uses the ★ arm's loop in all five languages. Every
implementation prints `600 questions of n up to 1000000: checksum
712942699`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
