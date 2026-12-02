# 3012. Minimize Length of Array Using Operations

You are given a **0-indexed** integer array `nums` containing
**positive** integers.

Your task is to **minimize** the length of `nums` by performing the
following operations **any** number of times (including zero):

- Select **two distinct** indices `i` and `j` from `nums`, such that
  `nums[i] > 0` and `nums[j] > 0`.
- Insert the result of `nums[i] % nums[j]` at the end of `nums`.
- Delete the elements at indices `i` and `j` from `nums`.

Return *an integer denoting the **minimum** **length** of* `nums`
*after performing the operation any number of times.*

```
nums = [1, 4, 3, 1]      ->  1
nums = [5, 5, 5, 10, 5]  ->  2
nums = [2, 3, 4]         ->  1
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `shrink.kara` ★ | let m be the smallest value. If some value x is not a multiple of m, then x % m is a new value below m, and that one value can wipe out every other value, since v % (it) = it leaves it standing: the answer is 1. Otherwise no operation makes anything below m, and two copies of m meet only as m % m = 0, so the c copies of m pair off: (c + 1) / 2. O(n) |
| `shrink_gcd.kara` | the greatest common divisor of all the values, folded by Euclid's algorithm: it is below the smallest value exactly when some value is not a multiple of the smallest, and then the answer is 1; otherwise the copies of the smallest pair off. O(n log max) |
| `shrink_sorted.kara` | the values sorted: the smallest is first, its copies are the run at the front, and every later value is checked for being a multiple of it. O(n log n) |
| `shrink_counts.kara` | the values counted in a `SortedMap`, whose first key is the smallest value and whose first count is its copies; any key it does not divide makes the answer 1. O(n log n) |
| `shrink_solution.kara` | a Rust solution as LeetCode's Rust users write it: the minimum dereferenced out of `iter().min()`, `any(\|&x\| x % mn != 0)`, and the minimum's copies counted with `filter(\|&&x\| ..)` and halved rounding up, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 10^5
values, LeetCode's most: all 7; multiples of 3 with five 3s among
them; and the same with one 10^9 + 1, which 3 does not divide; then
the lengths' sum and a checksum over 20000 random arrays of 1 to 200
values, each a base of 1 to 6 times 1 to 4, or, for a quarter of them,
anything up to 10^9. `shrink.py` mirrors the ★ arm and its output is
byte-identical.

```
1 2 1
50000 3 1
20000 random arrays: length 197149, checksum 509513406
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every operation tried from every array reached, two
places i != j with both values above 0 replaced by nums[i] % nums[j] at
the end, each array kept sorted as a key of a `Map[Vec[i64], i64]` memo
holding the shortest length reachable from it. It draws 2000 random
arrays of 1 to 5 values, a base of 1 to 3 times 1 to 3, or anything
from 1 to 6, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the array reversed: the same length |
| P3 | every value times 3: the same length |
| P4 | a value one below the smallest put in, when the smallest is above 1: length 1 |
| P5 | 1 <= the length <= (n + 1) / 2 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, length 2122: checksum 14934461,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same arrays gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M5 is killed by a crash under both: when every
value is a copy of the smallest, `copies + 1` is past the end and the
slice `v[copies + 1..]` is refused.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every value taken as a multiple of the smallest | P1 25, P6 25 |
| M2 | ★: the copies halved rounding down | P1 1162, P4 581, P5 1055, P6 1162 |
| M3 | gcd: the divisor below the smallest not enough | P1 14, P3 14, P6 14 |
| M4 | gcd: the fold started at 1, not 0 | P1 73, P3 47, P6 73 |
| M5 | sorted: the first later value never checked | killed under both: runtime error: index out of bounds |
| M6 | sorted: one copy of the smallest counted | P1 120, P6 120 |
| M7 | counts: the largest key taken as the smallest | P1 80, P6 80 |
| M8 | counts: the copies counted as distinct values | P1 630, P4 472, P6 630 |
| M9 | solution: a value off the multiples ignored | P1 25, P6 25 |
| M10 | solution: every copy of the minimum left standing | P1 485, P5 186, P6 485 |

## Benchmarks

The bench draws 100 arrays of 10^5 values, LeetCode's most, each a
base of 1 to 1000 times 1 to 1000, every other one with one value off
the base's multiples, all first, then answers each 5 times by the ★
arm in all five languages, every length folded into the checksum.
Every implementation prints `100 arrays of 100000 values, 5 rounds:
checksum 420228202`.

BENCHTAB

## Verification

All five arms print the same output as `shrink.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written:
`nums.iter().min().unwrap()` compared inside `filter(|x| x == m)`, a
one-line `if b == 0 { a } else { gcd(b, a % b) }`, `fold(0, |g, x|
gcd(g, x))`, `v[copies..].iter()`, and `let (m, copies) =
counts.iter().next().unwrap()` taking the first entry of a
`SortedMap`. The differential's memo is a `Map` keyed by `Vec[i64]`,
read with `memo.get(state)` on a `ref Vec[i64]`.

LeetCode's Rust template took 13 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; the `|&x|` and `|&&x|` closures lost their `&`s; the
`&Vec<i64>` parameter became `ref Vec[i64]`, `Solution::` took `.`,
and the final `as i64` went. `*nums.iter().min().unwrap()` and
`count() as i32` passed as written.
