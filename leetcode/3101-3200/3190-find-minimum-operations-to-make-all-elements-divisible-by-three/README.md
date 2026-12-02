# 3190. Find Minimum Operations to Make All Elements Divisible by Three

You are given an integer array `nums`. In one operation, you can add or
subtract 1 from any element of `nums`. Return the minimum number of
operations to make all elements of `nums` divisible by 3.

```
nums = [1, 2, 3, 4]  ->  3
nums = [3, 6, 9]  ->  0
```

**Constraints:** `1 <= nums.length <= 50`, `1 <= nums[i] <= 50`.

## Approaches

The elements are independent, and every value is at most one step from
a multiple of 3: one down when it leaves a remainder of 1, one up when
it leaves 2, none when it leaves 0. The arms differ in how they find the
remainder and its cost.

| file | mechanism |
|---|---|
| `operations.kara` ★ | the values that are not multiples of 3 counted with `filter` and `count`. O(n) |
| `operations_nearest.kara` | each value moved to its nearest multiple, `v % 3` steps down or `(3 - v % 3) % 3` up, the cheaper summed. O(n) |
| `operations_digits.kara` | divisibility read from the decimal digits: each value's digit sum, folded down to one digit, tested against 3, 6 and 9. O(n log v) |
| `operations_tally.kara` | the values tallied by remainder in a three-slot array, each tally weighed by its remainder's cost, 0, 1 and 1. O(n) |
| `operations_solution.kara` | a Rust solution as LeetCode's Rust users write it: `filter(\|&&x\| x % 3 != 0).count() as i32`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 2 lines: LeetCode's two examples and three
more (50, one below a multiple; 49, one above; and 1 to 50, every value
the constraints allow); then 3000 random arrays of 1 to 50 values of 1
to 50, the constraints' range, folded into a checksum. `operations.py`
mirrors the ★ arm, and its output is byte-identical.

```
[3, 0, 1, 1, 34]
3000 random arrays: operations sum 52038, checksum 659803236
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, without the independence of the elements: a
breadth-first search over whole arrays, where an operation adds 1 to or
subtracts 1 from any one element, until every element is divisible by
3. It draws 2000 random arrays of 1 to 4 values of 1 to 50, all before
any arm answers.

| | property |
|---|---|
| P1 | the operations are the literal reading's |
| P2 | the array reversed: the same operations |
| P3 | every value raised by 3: the same operations |
| P4 | the array written twice: twice the operations |
| P5 | none exactly when every value is a multiple of 3, never more than one a value |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, operations sum 3390: checksum
140960134, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python search over the same arrays gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the multiples counted instead | P1 1658, P5 1096, P6 1658 |
| M2 | ★: only the values 1 above a multiple counted | P1 1198, P5 528, P6 1198 |
| M3 | nearest: always moved down | P1 1198, P5 738, P6 1198 |
| M4 | nearest: a value 1 below a multiple moved 2 either way | P1 1198, P5 738, P6 1198 |
| M5 | digits: the digit sum never folded | P1 180, P3 340, P5 40, P6 180 |
| M6 | digits: the last digit left out of the sum | P1 1207, P3 665, P5 341, P6 1207 |
| M7 | tally: a remainder of 2 counted free | P1 1198, P5 528, P6 1198 |
| M8 | tally: a remainder of 2 counted twice | P1 1198, P5 738, P6 1198 |
| M9 | solution: the multiples counted instead | P1 1658, P5 1096, P6 1658 |
| M10 | solution: every value counted | P1 1163, P5 259, P6 1163 |

## Benchmarks

The bench runs the ★ arm on 2000 arrays of 50 values of 1 to 50, the
constraints' largest, all drawn before any is answered, each answered
1000 rounds over, in all five languages. Every implementation prints
`2000 arrays of 50 values, 1000 rounds: operations sum 67890000,
checksum 12224200`.

BENCHTAB

## Verification

All five arms print the same output as `operations.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 11 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`; the `|&&x|`
and `|&x|` patterns lost their `&`s; `Solution::` became `Solution.`;
and the `as i64` on the `i32` answer was dropped, a widening on its own.
The `count() as i32` and `x as i32` casts were kept as written.
