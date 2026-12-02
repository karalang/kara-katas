# 2568. Minimum Impossible OR

You are given a 0-indexed integer array `nums`. An integer `x` is
**expressible** from `nums` if some non-empty subsequence of `nums` has
a bitwise OR equal to `x`. Return the minimum positive non-zero integer
that is not expressible from `nums`.

```
nums = [2,1]    ->  4     1, 2 and 3 = 1 | 2 are expressible
nums = [5,3,2]  ->  1
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `or.kara` ★ | an OR has a bit only if one of its numbers has it, so a power of two is expressible only if it is in `nums`; and if every power below `2^k` is, every number below `2^k` is their OR; the answer is the least power of two missing from a `Set`. O(n) |
| `or_bits.kara` | bits: the powers of two in `nums` (`x & (x - 1) == 0`) ORed into a mask, and the mask's lowest clear bit, `~mask & (mask + 1)`. O(n), no set |
| `or_naive.kara` | the statement as written: the candidates 1, 2, 3, ... in turn, each expressible when the numbers that fit inside it OR together to exactly it. O(answer n) |
| `or_rec.kara` | recursion over the powers of two: a power present passes the question to the next one up |
| `or_iter.kara` | iterators: the powers `1 << k` and the first one `find` sees missing from a `Set` |
| `or_solution.kara` | LeetCode's Rust template: `nums.into_iter().collect()` into a `HashSet`, then `x <<= 1` while `set.contains(&x)`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's two examples and six
more; then 2000 random arrays of 1 to 12 numbers and 20 of 1 to 2000,
each number a power of two below `2^bits` (one time in two) or any
number to `2^bits`, with `bits` 5 and 11, as a total and a checksum.
The numbers stay small for the naive arm, whose candidates run up to
the answer. `or.py` mirrors the ★ arm and its output is byte-identical.
The mirror was checked against the OR of every non-empty subsequence on
20000 random arrays of 1 to 10 numbers, and the two agreed on all of
them.

## Check and fix

`check` reported nothing on four of the Kāra arms as first written. The
bits arm wrote Rust's `!mask` for the complement; `check` says Kāra
writes `~` for an integer, and `karac fix` makes it `~mask`.

The template wrote `use std::collections::HashSet;`, `struct
Solution;`, `Vec<i32>`, `HashSet<i32>`, `contains(&x)`, `|&x|` and a
`Solution::` call. `check` reports 7 errors and `karac fix` carries the
arm in one call, reporting 12 edits: the `use` line goes, `HashSet`
becomes `Set`, the parameter becomes `nums: own Vec[i32]` (the body
consumes it with `into_iter`), the `&`s go, and the wrapper's `as i64`
widening is dropped. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the OR of every non-empty subsequence, as a bit mask over
the positions, put in a `Set`, and the least positive number not in it.
It checks 400 random arrays of 1 to 10 numbers, each a power of two
below 32 or any number from 1 to 32; all are drawn before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | every number doubled and a 1 added: twice the answer |
| P3 | the answer put into the array: a larger power of two |
| P4 | a 3 added: the same answer |
| P5 | every number put in twice: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 1339: checksum 53466083,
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
| M3 | ★: 4 taken as present | P1 45, P2 144, P6 45 |
| M5 | ★: every number made odd | P1 92, P2 191, P3 191, P6 92 |
| M6 | ★: the first number left out | P1 46, P5 46, P6 46 |
| M7 | bits: a power and its next bit taken as a power | P1 25, P2 25, P4 283, P6 25 |
| M9 | bits: the powers XORed | P1 70, P5 150, P6 70 |
| M10 | bits: the last number left out | P1 54, P2 400, P3 346, P4 54, P5 54, P6 54 |
| M12 | naive: the numbers holding the candidate | P1 155, P2 66, P3 344, P4 66, P6 155 |
| M14 | naive: the numbers summed | P1 95, P3 128, P4 36, P5 140, P6 95 |
| M16 | naive: the answer one less | P1 400, P2 400, P3 400, P6 400 |
| M17 | rec: every other power | P1 135, P2 400, P6 135 |
| M19 | rec: a number one above a power taken for it | P1 99, P2 99, P4 93, P6 99 |
| M21 | rec: only the first half searched | P1 81, P2 355, P3 342, P4 13, P5 81, P6 81 |
| M22 | iter: the powers from 2 | P1 209, P2 209, P6 209 |
| M23 | iter: each power with its low bit | P1 191, P2 400, P3 400, P4 172, P6 191 |
| M24 | iter: numbers from 16 left out | P1 11, P2 21, P3 21, P6 11 |
| M29 | solution: the numbers taken mod 16 | P1 46, P2 94, P3 34, P6 46 |
| M30 | solution: the search stopping at 8 | P1 21, P2 47, P3 47, P6 21 |

P1 and P6 kill all seventeen, P2 fourteen, P3 ten, P4 seven and P5
five.

None of the thirty-one first edits survived, crashed or failed
differently under the two backends, so none was replaced.

Fourteen are not kept, and none survives. Six fail exactly as a kept
edit: the search from 2 in the ★, recursive and template arms (M1, M18,
M28, as M22); every other power in the ★ arm and the template (M2, M27,
as M17); and the iter arm's last missing power (M25, as M16). The other
eight (M4, M8, M11, M13, M15, M20, M26, M31) fail in ways of their own
and are left out only because each arm keeps three and the template
two.

## Verification

Every arm prints the same output as `or.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.4 s, except the naive arm at 28 s,
and the differential 0.7 s; under `karac __mir-llvm-asan` the arms take
0.4 to 0.5 s, the naive arm 4.3 s, and the differential 0.6 s.

## Benchmarks

The bench builds 100 arrays of 10000 numbers once from its own
generator, each number a power of two below 2^20 or (one time in two)
any number to 10^9, then makes 10 passes. Each pass sets one number of
every array (picked by the generator) to a power of two, then asks
every array, starting at an offset the checksum so far picks, and folds
each answer plus the pass into the checksum. The bench uses the ★ arm
in all five languages: Rust's `HashSet`, Go's `map`, Python's `set`,
and in C an open-addressing table cleared between arrays by a
generation stamp. Every implementation prints `10 passes over 100
arrays of 10000 numbers: checksum 78860759`.

BENCHTAB
