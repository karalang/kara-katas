# 3192. Minimum Operations to Make Binary Array Elements Equal to One II

You are given a binary array `nums`. You can do the following operation
on the array any number of times (possibly zero): choose any index `i`
from the array and flip all the elements from index `i` to the end of
the array (change 0 to 1 and 1 to 0). Return the minimum number of
operations required to make all elements in `nums` equal to 1.

```
nums = [0, 1, 1, 0, 1]  ->  4
nums = [1, 0, 0, 0]  ->  1
```

**Constraints:** `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 1`.

## Approaches

Flips commute and two at the same index cancel, so an answer is a set
of indices. The leftmost index that reads 0 can only be fixed by the
flip starting there, as a flip further left would break an index
already settled; so a left-to-right sweep is forced, and it flips at a
leading 0 and then wherever the value changes from its neighbour.

| file | mechanism |
|---|---|
| `operations.kara` ★ | the forced sweep: each element read through the parity of the flips made so far, a flip made at every 0 read. O(n) |
| `operations_changes.kara` | the sweep's flips counted directly: one for a leading 0, one for each index whose value differs from its left neighbour. O(n) |
| `operations_runs.kara` | the runs of equal values found with `dedup`; every run takes a flip at its start except a leading run of ones. O(n) |
| `operations_zip.kara` | the changes counted by zipping the array with itself one along and folding, a 1 put in front so a leading 0 counts as a change. O(n) |
| `operations_solution.kara` | a Rust solution as LeetCode's Rust users write it: `x ^ (ans & 1)` tested in a `for &x` loop; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (a lone 1, nothing to do; a lone 0, one flip; and a zero between
ones, two flips); three arrays of 100000, the constraints' longest:
random bits, all zeros, and 0 and 1 alternating, a flip at every index;
then 3000 random arrays of 1 to 14 bits, folded into a checksum.
`operations.py` mirrors the ★ arm, and its output is byte-identical.

```
[4, 1, 0, 1, 2]
[50109, 1, 100000]
3000 random arrays: operations sum 11281, checksum 671909875
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, with no claim that the sweep is forced: a breadth-first
search over whole arrays, each a bit mask, where an operation flips
every element from any index to the end, until every element is 1. It
draws 2000 random arrays of 1 to 10 bits, all before any arm answers.

| | property |
|---|---|
| P1 | the operations are the literal reading's |
| P2 | every bit flipped: one operation more or one fewer |
| P3 | every element written twice in place: the same operations |
| P4 | a 1 written in front: the same operations |
| P5 | 0 to n operations, none exactly when every element is 1 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, operations sum 5599: checksum
782049752, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python search over the same arrays gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a 1 read as needing the flip | P1 2000, P4 1024, P5 390, P6 2000 |
| M2 | ★: the flips' parity never applied | P1 1276, P2 1289, P3 1814, P6 1276 |
| M3 | changes: a leading 0 not counted | P1 1024, P2 2000, P4 1024, P5 204, P6 1024 |
| M4 | changes: the last change missed | P1 899, P3 899, P4 109, P5 91, P6 899 |
| M5 | runs: a leading run of ones also flipped | P1 976, P2 2000, P4 1024, P5 186, P6 976 |
| M6 | runs: runs never merged | P1 1596, P3 2000, P4 976, P5 93, P6 1596 |
| M7 | zip: a 0 put in front | P1 2000, P4 1024, P5 390, P6 2000 |
| M8 | zip: the neighbours zipped two along | P1 1341, P2 202, P3 1486, P4 1024, P5 216, P6 1341 |
| M9 | solution: a 1 read as needing the flip | P1 2000, P4 1024, P5 390, P6 2000 |
| M10 | solution: the flips' parity never applied | P1 1276, P2 1289, P3 1814, P6 1276 |

## Benchmarks

The bench runs the ★ arm on 8 arrays of 100000 bits, the constraints'
longest, a bit differing from the one before with a chance of 1 in 2,
3, .. 9, all drawn before any is answered, each answered 130 rounds
over, in all five languages. As the Kāra arm takes the array `own`,
every implementation gives each answer its own copy. Every
implementation prints `8 arrays of 100000 bits, 130 rounds: operations
sum 23769460, checksum 615454560`.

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

Every arm checked clean as written. The differential needed one change:
`nums.iter().flat_map(|v| [v, v])` was refused E0200, `flat_map`
wanting an `Iterator` from its closure and getting a `Vec`
(`docs/library/iterators.md` gives it the bound `U: Iterator`); `karac
fix` applied the diagnostic's machine edit, `[v, v].into_iter()`.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 12 fixes; a second run found nothing left. `struct
Solution {}` was added; each `Vec<..>` became `Vec[..]`; `let mut ans =
0` gained `: i32`; `for &x` lost its `&`; and in the glue `|&x|` lost
its `&`, `Solution::` became `Solution.`, and the `as i64` on the `i32`
answer was dropped, a widening on its own. The `x as i32` cast was kept
as written.
