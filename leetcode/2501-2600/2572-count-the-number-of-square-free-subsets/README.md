# 2572. Count the Number of Square-Free Subsets

You are given a positive integer 0-indexed array `nums`. A subset of
`nums` is **square-free** if the product of its elements is a
square-free integer, one divisible by no square number other than 1.
Return the number of non-empty square-free subsets of `nums`, modulo
`10^9 + 7`. Two subsets are different when the indices they take differ.

```
nums = [3,4,4,5]  ->  3    [3], [5], [3,5]
nums = [1]        ->  1
```

**Constraints:** `1 <= nums.length <= 1000`; `1 <= nums[i] <= 30`.

## Approaches

| file | mechanism |
|---|---|
| `square.kara` ★ | a product is square-free when no prime divides two of its numbers and no number holds a square, so each usable number is the set of primes below 30 it holds, a 10-bit mask; count the subsets by the mask of their primes, each number joining every count whose mask it misses, the masks walked downward. O(n 2^10) |
| `square_count.kara` | counts per value: a square-free product takes at most one copy of each number above 1, in as many ways as it has copies, and any subset of the 1s; so the 18 square-free values from 2 to 30 are counted by prime mask, value by value, and multiplied by `2^ones`. O(30 2^10 + n) |
| `square_naive.kara` | the statement as written, over values: a search that takes or skips each value from 1 to 30 in turn, carrying the product, and takes a value only while the product stays square-free by trial division of every square up to it; taking a value counts the ways to pick its copies |
| `square_rec.kara` | recursion on the numbers in order with the primes used so far: each number is skipped, or taken when its primes miss them, and each (index, primes) pair is answered once from a memo. O(n 2^10) |
| `square_iter.kara` | iterators: each number's primes found with `filter` and `fold`, then the numbers `fold`ed over the table of counts by prime mask, each step a fresh table `map`ped from the last. O(n 2^10) |
| `square_solution.kara` | LeetCode's Rust template: a `vec![0i64; 1 << 10]` table, `for &x in &nums` with an `'outer` label to skip a number a square divides, and the masks walked by `(0..1 << 10).rev()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 11 lines: LeetCode's two examples and seven
more; then 2000 random arrays of 1 to 12 numbers and 20 of 1 to 1000,
each number from 1 to 30, as a total and a checksum. `square.py`
mirrors the ★ arm and its output is byte-identical. The mirror was
checked against every subset multiplied out and tested by trial
division, on 20000 random arrays of 1 to 12 numbers (four in five of
them drawn from 1, 2, 3 and 6, the rest from 1 to 30), and the two
agreed on all of them.

## Check and fix

The Kāra arms as first written declared their primes Rust's way, `const
PRIMES: [i64; 10]`; `check` reports that Kāra writes a fixed-size array
`Array[T, N]`, and `karac fix` rewrites each in 2 edits. The naive arm
has no such table, and `check` reported nothing on it.

The template wrote `struct Solution;`, `Vec<i32>`, `[i32; 10]`, `for &x
in &nums`, `for (i, &p) in ..`, `f.iter().sum::<i64>()` and a
`Solution::` call. `check` reports 8 errors and `karac fix` carries the
arm in one call, reporting 13 edits: the `&`s go (`for x in ref nums`),
the `sum` turbofish goes and the annotated binding `let total: i64`
gives the type, `vec![0i64; 1 << 10]` becomes `Vec.filled(1 << 10,
0)`, and the wrapper's `as i64` widening is dropped. The `'outer`
label, `continue 'outer` and the `0usize` mask are Kāra as they stand.
A second call finds nothing on any arm.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every non-empty subset of the array's positions, its product
multiplied out and tested by trial division of every square up to it.
It checks 400 random arrays of 1 to 10 numbers, each from 1 to 30 or
(one time in three) one of 1, 2, 3, 4 and 6; all are drawn before any
arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | a 1 put at the end: twice the answer plus 1 |
| P3 | a 4 put at the front: the same answer |
| P4 | the array reversed: the same answer |
| P5 | the 1s taken out: the answer plus 1 is that answer plus 1 times 2 to the number of 1s |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 6786: checksum 151111109,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a prime's index ORed in for its bit | P1 222, P6 222 |
| M4 | ★: the primes from 3 | P1 300, P3 400, P6 300 |
| M5 | ★: a mask joining any count | P1 169, P4 155, P6 169 |
| M7 | count: one way per value | P1 134, P6 134 |
| M8 | count: the 1s not doubling | P1 150, P2 400, P5 150, P6 150 |
| M11 | count: 4 taken as square-free | P1 267, P3 400, P6 267 |
| M12 | naive: a square of 9 not refused | P1 193, P6 193 |
| M13 | naive: the 1s counted once | P1 37, P2 150, P5 37, P6 37 |
| M15 | naive: the search stopping at 29 | P1 45, P6 45 |
| M19 | rec: the last number skipped | P1 270, P2 255, P4 225, P5 21, P6 270 |
| M20 | rec: a square divisor of 25 not refused | P1 58, P6 58 |
| M21 | rec: the taken branch counted twice | P1 377, P2 400, P5 150, P6 377 |
| M23 | iter: a number joining a count that holds its primes | P1 364, P6 364 |
| M24 | iter: the primes from 3 | P1 157, P6 157 |
| M26 | iter: the empty subset kept | P1 400, P2 400, P5 150, P6 400 |
| M28 | solution: the primes to 23 | P1 2, P6 2 |
| M29 | solution: numbers above 20 left out | P1 188, P6 188 |

P1 and P6 kill all seventeen, P2 and P5 five, and P3 and P4 two.

Four of the thirty-one first edits survived, each equivalent, and were
replaced. The masks walked upward in the ★ arm and the template, and
the count arm's table updated in place rather than from a copy: a
number's count lands on a mask that holds its own primes, which the
same walk never adds to again, so the order of the walk and the copy
change nothing. And the template's walk stopping short of mask 1023:
only a subset holding all ten primes reaches it, and no array of ten
numbers here holds them all. The ★ arm's prime index ORed in for its
bit, the count arm's copies added rather than multiplied, the
template's primes to 23 and its 1s skipped took their places. None
crashed or failed differently under the two backends.

Fourteen are not kept, and none survives. Ten fail exactly as a kept
edit: a square divisor not refused in the ★ arm (M2, as M11); the empty
subset kept in the ★ and naive arms and the answer one high in the
template (M3, M16, M31, as M26); the counts summed from mask 1 in the ★
arm, a 1 not doubling in the iter arm and the 1s skipped in the
template (M6, M22, M30, as M8); the count arm's 30 left out (M9, as
M15); and the count arm's copies added and the naive arm's two copies
counted (M10, M14, as M7). Four fail alike in pairs: the rec arm's memo
keyed by index alone and a number taken whatever its primes (M17,
M18), and the iter arm's squares not refused and the template's square
divisor skipping only its prime (M25, M27).

## Verification

Every arm prints the same output as `square.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 2.7 to 10 s, except the rec arm at 41 s and
the naive arm at 52 s, and the differential 27 s; under `karac
__mir-llvm-asan` the arms take 0.9 to 2.6 s, the rec arm 8.3 s, the
naive arm 20 s, and the differential 7.5 s. The 20 arrays of up to 1000
numbers dominate every arm.

## Benchmarks

The bench builds 100 arrays of 1000 numbers from 1 to 30 once from its
own generator, then makes 10 passes. Each pass sets one number of every
array (picked by the generator) to a new one, then asks every array,
starting at an offset the checksum so far picks, and folds each answer
plus the pass into the checksum. The bench uses the ★ arm in all five
languages. Every implementation prints `10 passes over 100 arrays of
1000 numbers: checksum 8669024`.

BENCHTAB
