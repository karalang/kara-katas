# 3115. Maximum Prime Difference

You are given an integer array `nums`.

Return an integer that is the **maximum** distance between the
**indices** of two (not necessarily different) prime numbers in `nums`.

```
nums = [4,2,9,5,3]  ->  3
nums = [4,8,2,8]    ->  0
```

**Constraints:** `1 <= nums.length <= 3 * 10^5`; `1 <= nums[i] <=
100`; the input is generated so that `nums` holds at least one prime.

## Approaches

The farthest pair is the first prime and the last one.

| file | mechanism |
|---|---|
| `prime.kara` ★ | a sieve of Eratosthenes up to 100, then the first prime from the left and the first from the right. O(n) |
| `prime_trial.kara` | every prime's position collected through `filter`, primality by trial division up to the square root; the last position less the first. O(n sqrt(max)) |
| `prime_fold.kara` | one `fold` carrying the first and last prime positions as an `Option` of a pair, primes looked up in a `Set` of the 25 below 100. O(n) |
| `prime_search.kara` | `position` from the front and `rposition` from the back, each asking a 100-bit mask in two `u64` words through a closure. O(n) |
| `prime_solution.kara` | a Rust solution as LeetCode's Rust users write it: a trial-division closure over `(2..x).take_while(..)`, then `position` and `rposition`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 300000
values with primes only in the middle third (values from 1 to 100
there, and 1, 4, 6, 8, 9 or 10 outside); then 20000 random arrays of 1
to 30 values from 1 to 100, the distances summed and a checksum. Where
a random array drew no prime, one place is overwritten with 2, 3, 5 or
7, since the statement promises one. `prime.py` mirrors the ★ arm, and
its output is byte-identical.

```
3 0
99994
20000 random arrays: distance sum 192928, checksum 285438224
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a value is prime when exactly two of `1..=value` divide
it, and every pair of places holding primes is measured, the farthest
kept. It draws 2000 random arrays of 1 to 12 values from 1 to 100, one
place often overwritten with a prime and a 2 put in when none was
drawn, all before any arm answers.

| | property |
|---|---|
| P1 | the distance is the literal reading's |
| P2 | the array reversed: the same distance |
| P3 | a 4 put at both ends: the same distance |
| P4 | a 2 put at both ends: `n + 1` |
| P5 | the array written twice: `n` more |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, distance sum 5713: checksum
950256350, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, divisor counts
over every pair, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M7 first left 97 out of the fold arm's set and
M8 first set every bit of the search arm's mask one place high; on an
array whose only primes they no longer knew, neither found a prime and
unwrap stopped both backends, so each was replaced by the one listed.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: each prime's own square never struck | P1 269, P3 2000, P6 269 |
| M2 | ★: the sieve stops at 5, so 49, 77 and 91 stay prime | P1 207, P6 207 |
| M3 | ★: the distance counted inclusive | P1 2000, P4 2000, P6 2000 |
| M4 | trial: a prime's square taken as prime | P1 269, P3 2000, P6 269 |
| M5 | trial: measured from the middle prime, not the first | P1 1300, P2 571, P4 2000, P5 2000, P6 1300 |
| M6 | fold: the last prime never moved on | P1 1300, P4 2000, P5 2000, P6 1300 |
| M7 | fold: the first prime moved on and the last kept | P1 1300, P4 2000, P5 2000, P6 1300 |
| M8 | search: 1 marked prime with the rest | P1 65, P6 65 |
| M9 | search: the last prime found from the front too | P1 1300, P4 2000, P5 2000, P6 1300 |
| M10 | solution: a prime's square taken as prime | P1 269, P3 2000, P6 269 |

## Benchmarks

The bench runs the ★ arm on 30 arrays of 500000 values, built first,
whose first and last two fifths hold no prime, so each scan walks two
fifths of the array, in all five languages, every distance folded into
the checksum. Every implementation prints `30 arrays of 500000 values:
checksum 885223578`.

BENCHTAB

## Verification

All five arms print the same output as `prime.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The fold arm is written as Rust writes it, `fold(None, |span, (i, x)|
{ .. match span { None => Some((i, i)), Some((first, _)) =>
Some((first, i)) } })`. `karac check` first refused it with E0128,
reading the pattern `None` as a new binding while the accumulator's
type was not yet fixed, and offered no machine fix; rustc accepts the
same text. The help's other suggestion, `Option.None =>`, checked clean
and then stopped every lane with E0516, karac's own "a gap in the
compiler" report. The arm was annotated `|span: Option[(i64, i64)],
(i, x)|` to run. kara B-2026-12-04-76 types such a scrutinee from the
enum its arms name, as Rust's inference does from a pattern, and the
annotation is gone; both spellings of the arm now run. The other three
arms of my own and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run of
14 fixes; a second run found nothing left. `struct Solution {}` was
added; `Vec<..>` became `Vec[..]`; `&&` became `and`; the `|&x|`
patterns became `|x|`; and in the glue `&Vec<i64>` became `ref
Vec[i64]`, `Solution::` became `Solution.`, and the `as i64` on the
method's `i32` result was dropped.
