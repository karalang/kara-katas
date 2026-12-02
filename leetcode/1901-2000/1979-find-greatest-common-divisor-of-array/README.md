# 1979. Find Greatest Common Divisor of Array

Given an integer array `nums`, return the greatest common divisor of the
smallest number and largest number in `nums`. The greatest common
divisor of two numbers is the largest positive integer that evenly
divides both numbers.

```
nums = [2,5,6,9,10]  ->  2
nums = [7,5,6,8,3]   ->  1
nums = [3,3]         ->  3
```

**Constraints:** `2 <= nums.length <= 1000`; `1 <= nums[i] <= 1000`.

The arms are `fn find_gcd(nums: Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `find_gcd.kara` ★ | the smallest and the largest in one walk, then Euclid's algorithm, the larger replaced by the remainder until it is zero. O(n) |
| `find_gcd_iter.kara` | the smallest and the largest by `min()` and `max()` on the iterator, and their greatest common divisor by a recursion. O(n) |
| `find_gcd_sort.kara` | a sorted copy's ends, and their greatest common divisor by Stein's binary method, shifts and subtractions in place of division. O(n log n) |
| `find_gcd_divisors.kara` | every candidate from the smallest value down, the first that divides both the smallest and the largest, those two found by `fold`. O(n + min) |
| `find_gcd_solution.kara` | a Rust solution as LeetCode's Rust users write it (`*nums.iter().min().unwrap()` and a `gcd` nested in the method), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 1 3`);
six edges, the least and the most values, two equal at the most, a
common factor of 6, one value half the other, two primes with the larger
first, and the smallest dividing the largest from the middle of the list
(`1 1000 6 500 1 8`); the constraints' most, 1000 values, every one
1000, 1 to 1000 shuffled, and random multiples of 24 (`the most: 1000 1
24`); and 3000 random cases of 2 to 10 values from 1 to 60 (`3000 random
cases: 1843 with no common factor, checksum 863752246`). `find_gcd.py`
mirrors the ★ arm, and its output is byte-identical; Python's literal
reading, the largest number from 1 to 1000 that divides both, agrees
with it and with `math.gcd` on 5000 random lists of values up to 1000.
Every arm gives the same output under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`.

The Mend loop: the three other Kāra arms and the harness check clean as
first written. The ★ arm's first version read `let (mut a, mut b) =
(large, small);`, and check refused the `mut` inside the pattern with
E0001, as Kāra puts it before the whole pattern; `karac fix` wrote `let
mut (a, b) = (large, small);`, 3 fixes by its count. The Rust solution
takes 10 fixes by `karac fix`'s count, and its diff is: the nested `fn
gcd` lifted out of the method to the top level, and `struct Solution {}`
added; `Vec<i32>` to `Vec[i32]`; and in the adapter, `|&x|` to `|x|`,
`Solution::` to `Solution.`, and an `as i64` on the `i32` answer, which
widens itself, dropped. `*nums.iter().min().unwrap()` stands as written.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every number from 1 to the smallest value tried, and the
largest that divides both the smallest and the largest value kept. It
runs 2000 random cases of 2 to 8 values from 1 to 60. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the values in another order give the same |
| P3 | every value tripled triples it |
| P4 | it divides the smallest and the largest, and is no larger than the smallest |
| P5 | one more value between the smallest and the largest gives the same |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 293409789,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. One first
edit survived as equivalent, and the table holds the second edit tried
in its place: the sort arm's loop that makes the smaller end odd
dropped: with the common factors of 2 already out, one of the two is
odd, and the subtraction loop halves only while the other is, so it
loses no factor of the answer. Two edits were set aside before running:
the remainder in the recursion made a quotient, which need not end, and
the sort arm's swap reversed, which runs the difference below zero and
on to an overflow.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the largest kept in place of the smallest | P1 1998, P4 1998, P6 7992 |
| M2 | ★: Euclid's algorithm started from the smallest plus one | P1 1304, P3 2000, P4 821, P6 5216 |
| M3 | iter: the recursion stopping at a remainder of 1 as well as 0 | P1 1257, P3 1257, P4 1257, P6 1257 |
| M4 | iter: the first value taken for the smallest | P1 956, P2 1125, P4 767, P6 956 |
| M5 | sort: the common factors of 2 not put back | P1 524, P6 524 |
| M6 | sort: the second largest taken for the largest | P1 1037, P4 662, P5 379, P6 1037 |
| M7 | divisors: the first candidate dividing either value taken | P1 1554, P4 1554, P6 1554 |
| M8 | divisors: the candidates started at half the smallest | P1 210, P3 286, P6 210 |
| M9 | solution: the largest taken twice | P1 1998, P4 1998, P6 1998 |
| M10 | solution: the largest taken one less | P1 1327, P3 2000, P4 710, P6 1327 |

## Benchmarks

The bench draws ten lists of 1000 values up to 1000 once, each the
multiples of a factor of its own from 1 to 30, and makes 250,000 calls
of the ★ arm, each on the list the checksum so far picks. Each language
walks its own list, a `Vec`, a slice, a C array or a Python list. Every
implementation prints `250000 calls: checksum 236246060`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.10 s against Rust's 0.15 s (0.12 s with
overflow checks on), C's 0.13 s and Go's 0.23 s; Python takes 16.4 s.
