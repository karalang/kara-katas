# 2562. Find the Array Concatenation Value

You are given a 0-indexed integer array `nums`. The concatenation of
two numbers is the number formed by concatenating their numerals: the
concatenation of `15` and `49` is `1549`.

The **concatenation value** of `nums` is initially equal to `0`.
Perform this operation until `nums` becomes empty:

- If there exists more than one number in `nums`, pick the first
  element and last element in `nums` respectively and add the value of
  their concatenation to the concatenation value of `nums`, then delete
  the first and last element from `nums`.
- If one element exists, add its value to the concatenation value of
  `nums`, then delete it.

Return the concatenation value of `nums`.

```
nums = [7,52,2,4]       ->  596    74 + 522
nums = [5,14,13,8,12]   ->  673    512 + 148 + 13
```

**Constraints:** `1 <= nums.length <= 1000`; `1 <= nums[i] <= 10^4`.

## Approaches

| file | mechanism |
|---|---|
| `concat.kara` ★ | two pointers from the ends: each pair's concatenation is the first number times the power of ten just above the last, plus the last; a middle number left alone adds itself. O(n) |
| `concat_text.kara` | as the statement says it: each pair's numerals joined in an f-string and parsed back with `i64.parse` |
| `concat_naive.kara` | the operation as written: the first and last taken off a copy (`remove(0)` and `pop`) until it is empty, each pair joined by the last one's digit count. O(n^2) |
| `concat_rec.kara` | recursion on the range between the ends: nothing, one number, or the ends' join plus what lies between; the digit count is recursive too |
| `concat_iter.kara` | iterators: the front half `zip`ped with the back half reversed, each pair joined, `sum`med, plus the middle number when the length is odd |
| `concat_solution.kara` | LeetCode's Rust template: `usize` pointers, each pair joined with `format!` and parsed with `parse::<i64>()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more; then 2000 random arrays of 1 to 10 numbers to 100, and 20 of 1 to
1000 numbers to 10^4, as a total and a checksum. `concat.py` mirrors
the ★ arm and its output is byte-identical. The mirror was checked
against the operation done literally, joining numerals as strings, on
20000 random arrays of 1 to 12 numbers (a third of them powers of ten),
and the two agreed on all of them.

## Check and fix

`check` reported nothing on four of the Kāra arms as first written.
The ★ arm wrote Rust's `let (mut i, mut j) = ..`, which `karac fix`
rewrites to `let mut (i, j) = ..`, and the text arm wrote Rust's
`joined.parse::[i64]()`; Kāra has no call-site type arguments, and the
fix names the type before the call, `i64.parse(joined)`.

The template wrote `struct Solution;`, `Vec<i32>`, `let (mut i, mut j)
= (0usize, ..)`, `format!("{}{}", nums[i], nums[j]).parse::<i64>()` and
a `Solution::` call. `check` reports 7 errors and `karac fix` carries
the arm in one call, reporting 12 edits: the `format!` becomes the
f-string `f"{nums[i]}{nums[j]}"` and the `parse` turbofish
`i64.parse(..)` around it, the `0usize` becomes `0`, and the `as i64`
widening of the middle number is dropped. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: a `VecDeque` the operation empties from both ends, each
pair's numerals joined as text and parsed back. It checks 400 random
arrays of 1 to 10 numbers, each a random number to 1000 or (one in
four) a power of ten to 1000; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | 7 put before the array and 13 after it: the answer plus 713 |
| P3 | each half reversed (a middle number kept): the same answer |
| P4 | for an even length a 5 put in the middle: the answer plus 5; for an odd length the middle number taken out: the answer less it |
| P5 | the first and last swapped: the answer less their join, plus the join the other way |
| P6 | each arm agrees with at least three of the other five |

P3 holds because reversing each half keeps every pair: the `i`th from
the front of the first half meets the `i`th from the back of the second.

The differential prints `400 arrays, total 560025944: checksum
379389124, 14400 checks over 6 arms: 0 failures` under every lane in
Verification; the total and checksum of the literal answers were
checked against a Python reading of the statement. On a failure it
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
| M1 | ★: a power of ten shifted one short | P1 141, P5 104, P6 141 |
| M2 | ★: the pair joined the other way | P1 354, P2 400, P5 349, P6 354 |
| M8 | text: the middle of an even length added | P1 213, P3 164, P4 358, P5 46, P6 213 |
| M9 | text: one pair fewer | P1 358, P2 42, P3 280, P5 74, P6 358 |
| M10 | text: the pairs read as their sum | P1 355, P5 337, P6 355 |
| M11 | naive: the last taken twice | P1 358, P2 400, P3 277, P4 358, P5 349, P6 358 |
| M12 | naive: the digits of the first | P1 265, P2 400, P5 154, P6 265 |
| M14 | naive: one digit more | P1 358, P2 400, P5 338, P6 358 |
| M16 | rec: a two-digit number taken as one digit | P1 350, P2 400, P5 340, P6 350 |
| M18 | rec: the recursion skips a pair | P1 309, P2 400, P3 162, P4 196, P6 309 |
| M20 | rec: the end one short | P1 280, P2 358, P3 278, P4 256, P5 275, P6 280 |
| M21 | iter: the back half not reversed | P1 149, P2 339, P5 161, P6 149 |
| M24 | iter: one pair too many | P1 187, P4 358, P6 187 |
| M25 | iter: the digits of the length | P1 350, P2 359, P5 348, P6 350 |
| M26 | solution: the pointers stop a pair early | P1 358, P2 42, P3 280, P4 358, P5 74, P6 358 |
| M29 | solution: the numbers capped at 999 | P1 103, P4 13, P5 44, P6 103 |
| M31 | ★: the left pointer moves two | P1 309, P2 398, P3 266, P4 357, P6 309 |

P1 and P6 kill all seventeen, P5 fourteen, P2 twelve, P4 eight and P3
seven.

Two of the thirty-one first edits were replaced, each equivalent and
surviving: the ★ arm's shift starting from 1 (every number is at least
1, so the loop lifts it to 10 at once) and an index expression in the
text arm that reduced to the same index. They became M5 and M7.

Fourteen are not kept, and none survives. Eleven fail exactly as
another edit: the middle number dropped in the ★ and rec arms and
the template, and the naive arm's lone number counted twice (M3, M17,
M27, M13, as M24);
the pair joined the other way in the text and iter arms and the
template (M6, M23, M28, as M2); the pairs summed and the last dropped
(M4, M15, alike); the iter arm's middle of an even length added (M22,
as M8); and the rec arm's digits of the first (M19, as M12). The other
three (M5, M7, M30) fail in ways of their own and are left out only
because each arm keeps three and the template two.

## Verification

Every arm prints the same output as `concat.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.5 s and the differential 0.7 s; under
`karac __mir-llvm-asan` the arms take 0.4 to 0.6 s and the differential
0.6 s.

## Benchmarks

The bench builds 2000 arrays of 999 numbers to 10^4 once from its own
generator, then makes 10 passes. Each pass raises one number of every
array (picked by the generator) by the pass, then asks every array,
starting at an offset the checksum so far picks, and folds each answer
plus the pass into the checksum. The bench uses the ★ arm in all five
languages. Every implementation prints `10 passes over 2000 arrays of
999 numbers: checksum 614423460`.

BENCHTAB
