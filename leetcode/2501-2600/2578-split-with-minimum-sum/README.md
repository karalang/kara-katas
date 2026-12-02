# 2578. Split With Minimum Sum

Given a positive integer `num`, split it into two non-negative integers
`num1` and `num2` such that the digits of `num1` and `num2` together
are a permutation of the digits of `num` (each may have leading zeros).
Return the minimum possible sum of `num1` and `num2`.

```
num = 4325  ->  59    num1 = 24, num2 = 35
num = 687   ->  75    num1 = 68, num2 = 7
```

**Constraints:** `10 <= num <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `split.kara` ★ | the smallest sum gives the two numbers the same number of digits, give or take one, with the small digits in the high places: sort the digits and deal them out to the two numbers in turn. O(d log d) for d digits |
| `split_count.kara` | counting sort: a count of each digit 0 to 9, read back from 0 upward, each digit going to whichever number's turn it is. O(d) |
| `split_naive.kara` | every split tried: each of the 2^d ways to give the digits to the two numbers, each number then its digits sorted from smallest, the least sum kept. O(2^d d log d) |
| `split_rec.kara` | recursion: the sorted digits dealt by a function that appends the next digit to the number whose turn it is and hands on the two numbers, swapped, for the next one. d deep |
| `split_iter.kara` | iterators: the digit chars `collect`ed and sorted, then `enumerate`d and `fold`ed into the pair of numbers, even places to the first and odd to the second. O(d log d) |
| `split_solution.kara` | LeetCode's Rust template: the digits of `num.to_string()` as `u32`s through `to_digit`, `sort_unstable`, and a `for (i, &x) in d.iter().enumerate()` loop dealing them out; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more, then 2000 random numbers of 2 to 10 digits to 10^9 and 2000 of 2
to 9 digits drawn from 0, 1 and 9 only, so that repeated digits and
zeros are common, each set as a total of the sums and a checksum.
`split.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against every split of the digits into two groups,
each group's every ordering tried, on 3000 random numbers from 10 to
10^7, and the two agreed on all of them.

## Check and fix

`check` reported nothing on the five Kāra arms as first written, and
`karac fix --dry-run` had nothing to apply.

The template wrote `struct Solution;`, `Vec<u32>`, `let (mut a, mut b)
= (0u32, 0u32)`, `for (i, &x) in`, `sort_unstable` and a `Solution::`
call. `check` reports 6 errors and `karac fix` carries the arm in one
call, reporting 10 edits: the binding becomes `let mut (a, b) = ..`,
since Kāra puts `mut` before the whole pattern; `sort_unstable`
becomes `sort`; the `&` pattern goes; the struct gets its braces, the
type is written `Vec[u32]`, the path is written with `.`, and the
wrapper's `as i64` widening goes. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every ordering of the digits of num, cut at every place into
num1 and num2 (either may be empty and count as 0), the least sum kept.
It checks 400 random numbers of 2 to 6 digits, all drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the digits rearranged, largest first: the same answer |
| P3 | each digit written twice (numbers of up to 4 digits): twice the digits sorted from smallest, read as one number |
| P4 | no more than the last digit split off: `num / 10 + num % 10` |
| P5 | the answer leaves the remainder num leaves on division by 9 |
| P6 | each arm agrees with at least three of the other five |

P3 holds because the doubled digits deal one copy of each to each
number; it stops at 4 digits so the doubled number fits the template's
`i32`. Building it with `flat_map(|d| [d, d])` was refused: Kāra's
`flat_map` takes a closure that returns an iterator, and `check`
offered the `.into_iter()` that `karac fix` would add, which the
harness takes.

The differential prints `400 numbers, total 70276: checksum 159141595,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement over every permutation. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the digits not sorted | P1 271, P2 271, P3 203, P4 33, P6 271 |
| M3 | ★: the first three digits to the first number | P1 319, P3 224, P4 128, P6 319 |
| M6 | ★: the sum taken as a difference | P1 390, P3 224, P5 366, P6 390 |
| M7 | count: the 9s never counted | P1 132, P3 62, P6 132 |
| M9 | count: each digit counted twice | P1 400, P3 224, P4 361, P5 356, P6 400 |
| M11 | count: every other digit of the number read | P1 393, P2 271, P3 224, P5 345, P6 393 |
| M12 | naive: each part read largest first | P1 310, P3 203, P4 19, P6 310 |
| M13 | naive: the first two digits always to the second number | P1 127, P2 189, P3 187, P4 69, P6 127 |
| M16 | naive: each part read in base 9 | P1 306, P3 214, P5 285, P6 306 |
| M19 | rec: the digits dealt unsorted | P1 271, P2 271, P6 271 |
| M20 | rec: the end doubling the larger number | P1 389, P4 114, P5 386, P6 389 |
| M21 | rec: the deal starting at the second digit | P1 284, P3 224, P5 284, P6 284 |
| M23 | iter: two places in three to the first number | P1 255, P3 224, P4 73, P6 255 |
| M24 | iter: the first number in base 100 | P1 282, P3 214, P4 114, P6 282 |
| M26 | iter: each digit read one high | P1 400, P3 224, P4 113, P5 400, P6 400 |
| M28 | solution: b shifted along with a | P1 320, P3 214, P4 79, P6 320 |
| M30 | solution: the sum one short | P1 400, P3 224, P5 400, P6 400 |

P1 and P6 kill all seventeen, P3 fifteen, P4 ten, P5 eight and P2
four. P2 sees only an arm that reads the digits in the order given.

All thirty-one first edits were killed, so none was replaced. None
crashed or failed differently under the two backends. Three edits
first drafted were dropped before running as equivalent: the even and
odd places swapped (the sum is symmetric), the count arm's 0s skipped
(leading zeros add nothing, and an odd count of them only swaps which
number takes which digit), and the naive arm's masks cut to half (each
split appears twice, once per side).

Fourteen are not kept, and none survives. Eleven fail alike in groups,
none of them as a kept edit: the digits sorted largest first in the ★,
iter and template arms (M2, M22, M27); the last digit dropped in the ★
arm, the rec arm's deal ending a digit early and the template's last
digit left out (M5, M18, M29); the count arm's every digit to the first
number, the naive arm's digit given to both and the rec arm's turns
never swapped (M8, M14, M17); and the iter arm's fold started at (1, 0)
and the template's a starting at 1 (M25, M31). Three fail their own way
and are left out because their arm already has three: the ★ arm's
second number in base 100 (M4), the count arm's second number counted
twice (M10), and the naive arm's every split one too high (M15).

## Verification

Every arm prints the same output as `split.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 to 0.4 s, except the naive arm at 6.0 s,
and the differential 2.2 s; under `karac __mir-llvm-asan` (compile
included) the arms take 0.4 to 0.5 s, the naive arm 2.4 s and the
differential 1.0 s.

## Benchmarks

The bench draws 2,000,000 numbers from 10 to 10^9 from its own
generator and answers each as it is drawn, folding each answer into the
checksum. The bench uses the ★ arm in all five languages; each collects
the digits into a growable array on the heap and sorts it, C with
`qsort` and Go with `sort.Slice`. Every implementation prints `2000000
numbers to 10^9: checksum 769568117`.

BENCHTAB
