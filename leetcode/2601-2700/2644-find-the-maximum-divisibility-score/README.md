# 2644. Find the Maximum Divisibility Score

You are given two integer arrays `nums` and `divisors`. The
divisibility score of `divisors[i]` is the number of indices `j` such
that `nums[j]` is divisible by `divisors[i]`. Return the integer
`divisors[i]` with the maximum divisibility score. If several integers
have the maximum score, return the smallest of them.

```
nums = [2,9,15,50],   divisors = [5,3,7,2]   ->  2
nums = [4,7,9,3,9],   divisors = [5,2,3]     ->  3
nums = [20,14,21,10], divisors = [10,16,20]  ->  10
```

**Constraints:** `1 <= nums.length, divisors.length <= 1000`;
`1 <= nums[i], divisors[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `score.kara` ★ | each divisor's score is the count of numbers it divides, and a divisor is kept when its score is larger, or equal and the divisor smaller. O(nk) |
| `score_sort.kara` | the divisors are sorted and each distinct one scored once, smallest first, so a divisor is kept only when its score is strictly larger and a tie keeps the smaller. O(k log k + nk) |
| `score_naive.kara` | a divisor is the answer when no divisor scores more and none that scores as much is smaller, every other divisor's score counted afresh, and the first that passes is returned. O(k^2 n) |
| `score_rec.kara` | recursion: a score is a recursion over the numbers, and the best divisor from i on a recursion over the divisors, returning (score, divisor) and keeping divisor i unless the rest score more, or as much with a smaller divisor. Depth: n, and k |
| `score_iter.kara` | iterators: `max_by_key` over the divisors on the pair (its score by `filter` and `count`, minus itself): the top score, the smallest divisor of a tie |
| `score_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `i32` out, `use std::cmp::Ordering` and a `match` on `cnt.cmp(&best)`, `for &d in &divisors`, a `\|&&x\|` filter, a `usize` best and a `first` flag; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more (no divisor scoring, a divisor given twice, the largest number
dividing itself, and 1 dividing everything), then 2000 random problems
of 1 to 8 numbers up to 60 and 1 to 8 divisors up to 12, and 3 of 300
numbers up to 10^9 and 300 divisors from 2 to 201, as a total of the
answers and a checksum. `score.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against a brute force that scores
every divisor and takes the smallest no other divisor outscores, on 5000
random problems of 1 to 8 numbers up to 40 and divisors up to 15, and
the two agreed on all of them.

The large problems were first 1000 numbers and 1000 divisors, as the
constraints allow. There the naive arm makes about 4 x 10^8 remainders
per problem and ran for minutes under `karac __mir-run`, so they were
cut to 300, and the naive arm's own score was taken once per divisor
rather than once per comparison.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `use std::cmp::Ordering;`, `Vec<i32>` four times,
`for &d in &divisors`, `|&&x|` and `|&x|` closures, `cnt.cmp(&best)`,
`Ordering::Greater` and its two siblings, `||`, `struct Solution;` and a
`Solution::` call. `check` reports 17 errors and `karac fix` carries the
arm in one call, reporting 23 edits. The `use` goes, as `Ordering` is in
Kāra's prelude; the generic brackets take Kāra's spelling; the `&`s
leave the patterns and the argument, and `&divisors` becomes `ref
divisors`; the `::` paths become `.`, `||` becomes `or` and the struct
gets its braces. On its second round the `usize` best becomes `i64`, as
`count()` is, and the adapter's `as i64` goes, as the `i32` result
widens. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every divisor's score counted, the top score found, and the
smallest divisor that has it. It checks 400 random problems of 1 to 8
numbers up to 60 and 1 to 8 divisors up to 12, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the numbers in reverse order: the same answer |
| P3 | the divisors in reverse order: the same answer |
| P4 | every number and divisor times 7: the answer times 7 |
| P5 | every number listed twice: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 problems, total 1424: checksum 675070930,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against
Python. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M4 | ★: the numbers summed, not counted | P1 21, P6 21 |
| M5 | ★: the first divisor never scored | P1 66, P3 134, P6 66 |
| M6 | ★: the best score kept one too high | P1 60, P3 101, P5 11, P6 60 |
| M7 | sort: the divisors never sorted | P1 59, P3 93, P6 59 |
| M8 | sort: a tie kept by the larger divisor | P1 109, P6 109 |
| M9 | sort: the numbers not divided counted | P1 284, P6 284 |
| M13 | naive: a divisor losing to itself | P1 241, P3 308, P6 241 |
| M15 | naive: the first number skipped | P1 13, P2 27, P5 8, P6 13 |
| M16 | naive: the last number skipped | P1 26, P2 27, P5 14, P6 26 |
| M18 | rec: the last divisor scored 0 | P1 47, P3 82, P6 47 |
| M19 | rec: every number counted | P1 36, P6 36 |
| M20 | rec: a tie kept by the later divisor | P1 57, P3 93, P6 57 |
| M23 | iter: the lowest score kept | P1 332, P6 332 |
| M24 | iter: the number dividing the divisor | P1 105, P6 105 |
| M26 | iter: the divisor itself not counted | P1 12, P6 12 |
| M28 | solution: the best never raised | P1 151, P3 217, P6 151 |
| M30 | solution: a remainder of 1 counted | P1 163, P4 138, P6 163 |

P1 and P6 kill all seventeen, P3 seven, P5 three, P2 two and P4 one.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
The template arm's best starting at 1 (M31) fails in a way of its own
but would leave that arm with three. Thirteen fail with the same counts
as a kept edit, because the same slip fails alike in every arm: a tie
kept by the larger divisor (M1, M12, M17, M22, M27, as M8); a tie kept
by the first divisor given (M2, as M7, which leaves the divisors in the
order given); a tie kept by the last (M25, M29, as M20); the number
dividing the divisor (M3, as M24); the divisor itself not counted (M10,
as M26); every divisor scoring alike, so the smallest answered (M11, as
M19); the first number skipped (M21, as M15); and the first divisor
always answered, by losing to itself or comparing only with those
before it (M14, as M13).

## Verification

Every arm prints the same output as `score.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.26 to 0.66 s under every lane (compile included where there is one),
except the naive arm, 1.8 s under AddressSanitizer and 9.5 s under
`karac __mir-run`; the differential takes 0.49 to 0.89 s.

## Benchmarks

The bench builds 1000 numbers up to 10^9 and 1000 divisors from 2 to 201
once from its own generator, then makes 200 passes, each replacing 10
numbers and 10 divisors the generator picks and asking for the divisor
with the top score, and folds every answer plus the pass into the
checksum. It uses the ★ arm's counting in all five languages, arrays in
C and vectors or lists in the rest. Every implementation prints `200
passes over 1000 numbers and 1000 divisors: checksum 501013928`, under
both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
