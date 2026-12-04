# 3334. Find the Maximum Factor Score of Array

You are given an integer array `nums`. The factor score of an array is
the product of the gcd and the lcm of all its elements, and 0 for an
empty array. Return the largest factor score of `nums` after taking out
at most one element.

```
nums = [2,4,8,16]   ->  64    (take out the 2: gcd 4, lcm 16)
nums = [1,2,3,4,5]  ->  60
nums = [3]          ->  9
```

**Constraints:** `1 <= nums.length <= 100`, `1 <= nums[i] <= 30`.

## Approaches

| file | mechanism |
|---|---|
| `factor.kara` ★ | the gcd and the lcm of every prefix and of every suffix, so that taking out the number at `i` leaves the gcd of the prefix before it with the suffix after it, and the same for the lcm; an empty side is gcd 0 and lcm 1. O(n log m) |
| `factor_each.kara` | each choice tried in full: the array as it is and with each number taken out in turn, the gcd and the lcm of the rest worked out afresh, Euclid's algorithm as a `while` loop. O(n^2 log m) |
| `factor_primes.kara` | by prime powers: for each of the ten primes below 31, a `struct` of the two least and two most powers of it in the numbers and where the least and the most came from; taking a number out moves the least or the most to the second only when that number holds it. The primes a `const` `Array[i64, 10]`, the score built with `pow`. O(10 n) |
| `factor_fold.kara` | as iterators: over `-1..n`, the numbers but the one taken out, `enumerate().filter(..)` and `fold`ed into a gcd and lcm pair destructured in the closure's parameters, `max` over the scores. O(n^2 log m) |
| `factor_solution.kara` | a Rust solution as LeetCode's Rust users write it: `gcd` and `lcm` as associated functions called through `Self::`, prefix and suffix tables built with `vec![..; n + 1]`, and `ans.max(g * l)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (a 1, two numbers where keeping the larger alone wins, and every
number from 1 to 30, whose lcm is the largest there can be), on one
line; then 100 numbers, the constraints' most (every one 30; every one
30 but a 29; and random from 1 to 30); then 2000 random arrays of 1 to
12 numbers, each a base of 1 to 6 times 1 to a top that keeps it at
most 30, folded into a sum and a checksum. `factor.py` mirrors the ★
arm, and its output is byte-identical.

```
[64, 60, 9, 1, 196, 2329089562800]
[900, 900, 2329089562800]
2000 random arrays: sum 406217773, checksum 727064100
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the array as it is and with each number taken out in
turn; for each, the greatest number from the smallest down that divides
all of them, and the least multiple of the largest that all of them
divide, the score their product and 0 for none left; the best score. It
draws 2000 random arrays of 1 to 6 numbers from 1 to a top of 1 to 12,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | no less than the whole array's gcd times its lcm, and no more than its largest number times its lcm |
| P3 | the array reversed: the same score |
| P4 | every number doubled: four times the score |
| P5 | the array written twice over: the whole array's gcd times its lcm, since taking out one copy leaves the other |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 276239: checksum 93173578, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same arrays, the same searches down and up, gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M4 replaced: Euclid's loop stopping at a
remainder of 1 could return the larger number, which brought the running
lcm to 0 and then a gcd of 0, so the lcm divided by zero and the run
crashed; replaced by the first number never taken out.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the whole array's own score left out | P1 381, P2 381, P6 381 |
| M2 | ★: the gcd taken with the number left out still in | P1 437, P6 437 |
| M3 | each: the product for the lcm | P1 1108, P2 679, P4 1544, P5 1741, P6 1108 |
| M4 | each: the first number never taken out | P1 162, P3 339, P6 162 |
| M5 | primes: each prime's power counted twice | P1 1496, P2 1357, P4 1669, P5 1741, P6 1496 |
| M6 | primes: the lcm's power kept when its number is taken out | P1 320, P6 320 |
| M7 | fold: the gcd started at 1 | P1 776, P2 400, P4 2000, P5 400, P6 776 |
| M8 | fold: the lcm divided by the running gcd | P1 1621, P2 1463, P3 585, P4 714, P5 1685, P6 1621 |
| M9 | solution: the worst score kept | P1 1629, P2 1499, P6 1629 |
| M10 | solution: each suffix gcd built from itself | P1 817, P3 911, P5 1298, P6 817 |

## Benchmarks

The bench runs the ★ arm on 60000 arrays of 100 numbers, the
constraints' most, all drawn before any is answered, each a base of 1
to 6 times 1 to a top that keeps it at most 30, in all five languages.
Every implementation prints `60000 arrays of 100 numbers: sum
1394055405015182, checksum 829491830`.

BENCHTAB

## Verification

All five arms print the same output as `factor.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: a recursive `gcd`
whose body is an `if` expression, `Vec.filled(n + 1, 1)`, `(0..n).rev()`,
`let mut a = a;` shadowing a parameter, a `const PRIMES: Array[i64,
10]` walked with `.iter()` and indexed, a struct built with all six
fields and updated through `e.low = k`, `let e = ref extremes[j];`,
`PRIMES[j].pow((low + high) as u32)`, a range from `-1`, and a `fold`
whose closure takes `|(g, l), (_, x)|` after `enumerate().filter(|(i,
_)| i != skip)`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 27 fixes; a second run found nothing left. `struct Solution
{}` was added; each `Self::gcd` and `Self::lcm` became `Solution.gcd`
and `Solution.lcm`; `nums: Vec<i32>` became `own Vec[i32]`, with no
`let mut` since it is only read; `Vec<i64>` became `Vec[i64]`;
`vec![0i64; n + 1]` and `vec![1i64; n + 1]` became `Vec.filled(n + 1,
..)` without the suffix; and in the glue `&Vec<i64>` became `ref
Vec[i64]`, `|&x|` lost its `&` and `Solution::` became `Solution.`.
`nums.into_iter().map(|x| x as i64).collect()` into an annotated
`Vec[i64]` and `ans.max(g * l)` passed as written.
