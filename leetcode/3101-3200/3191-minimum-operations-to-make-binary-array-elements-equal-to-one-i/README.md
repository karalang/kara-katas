# 3191. Minimum Operations to Make Binary Array Elements Equal to One I

You are given a binary array `nums`. You can do the following operation
on the array any number of times (possibly zero): choose any 3
consecutive elements from the array and flip all of them (change 0 to 1
and 1 to 0). Return the minimum number of operations required to make
all elements in `nums` equal to 1. If it is impossible, return -1.

```
nums = [0, 1, 1, 1, 0, 0]  ->  3
nums = [0, 1, 1, 1]  ->  -1
```

**Constraints:** `3 <= nums.length <= 10^5`, `0 <= nums[i] <= 1`.

## Approaches

Flips commute and two flips at the same place cancel, so an answer is a
set of starting points. The leftmost zero can only be fixed by the flip
starting at it, as a flip further left would break an index already
settled; so a left-to-right sweep is forced at every step, and the last
two elements, which no flip can start at, decide whether it succeeded.

| file | mechanism |
|---|---|
| `operations.kara` ★ | the forced sweep in place: every zero met flips itself and the next two, and the last two must come out as ones. O(n) |
| `operations_lazy.kara` | the same sweep without touching the array: a flag per flip start, and the parity of the flips covering the current index, updated as a flip opens and as one three back expires. O(n) |
| `operations_queue.kara` | the same sweep with the open flips in a `VecDeque` of the indices where they end, its length the number covering the current index. O(n) |
| `operations_backward.kara` | the mirror sweep from the right, the rightmost zero fixed by the flip ending at it, and the first two left to decide. O(n) |
| `operations_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `mut nums: Vec<i32>` swept with three `^= 1`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (all ones, nothing to do; three zeros, one flip; and a lone zero
at the end, out of reach); three arrays of 100000, the constraints'
longest: random bits, all ones after 30000 random flips of three, so
always solvable, and 99999 zeros; then 3000 random arrays of 3 to 14
bits, folded into a checksum. `operations.py` mirrors the ★ arm, and
its output is byte-identical.

```
[3, -1, 0, 1, -1]
[-1, 22522, 33333]
3000 random arrays: operations sum 286, checksum 540466640
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, with no claim that the sweep is forced: a breadth-first
search over whole arrays, each a bit mask, where an operation flips any
three consecutive elements, until every element is 1, or -1 when the
search runs out. It draws 2000 random arrays of 3 to 10 bits, all
before any arm answers.

| | property |
|---|---|
| P1 | the operations are the literal reading's |
| P2 | the array reversed: the same operations |
| P3 | three ones written in front: the same operations |
| P4 | a solvable array written twice: twice the operations |
| P5 | -1, or 0 to n - 2 operations of the parity of the count of zeros, as each flip changes that count by an odd number |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, operations sum -359: checksum
67725468, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python search over the same arrays gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only two elements flipped | P1 817, P2 517, P5 280, P6 817 |
| M2 | ★: the second-to-last element never checked | P1 519, P2 725, P4 493, P5 519, P6 519 |
| M3 | lazy: a flip kept open over four elements | P1 655, P2 379, P4 225, P5 201, P6 655 |
| M4 | lazy: a flip allowed to start at n - 2 | P1 462, P2 817, P4 404, P5 462, P6 462 |
| M5 | queue: a flip closed after two elements | P1 817, P2 517, P5 280, P6 817 |
| M6 | queue: a flip allowed to start at n - 2 | P1 462, P2 817, P4 404, P5 462, P6 462 |
| M7 | backward: the third element never flipped | P1 762, P2 517, P3 537, P5 234, P6 762 |
| M8 | backward: one leftover one taken for two | P1 961, P2 1080, P3 961, P4 867, P5 961, P6 961 |
| M9 | solution: the third element never flipped | P1 817, P2 517, P5 280, P6 817 |
| M10 | solution: every flip counted twice | P1 443, P5 347, P6 443 |

## Benchmarks

The bench runs the ★ arm on 8 arrays of 100000 bits, the constraints'
longest, each all ones after 10000, 20000, .. 80000 random flips of
three, so always solvable, all built before any is answered, each
answered 80 rounds over on a fresh copy, in all five languages. Every
implementation prints `8 arrays of 100000 bits, 80 rounds: operations
sum 17561760, checksum 453660135`.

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
which reported 13 fixes; a second run found nothing left. `struct
Solution {}` was added; the `mut nums: Vec<i32>` parameter became `nums:
own Vec[i32]` with a `let mut nums = nums;` rebinding; each `Vec<..>`
became `Vec[..]`; `&&` became `and`; and in the glue `|&x|` lost its
`&`, `Solution::` became `Solution.`, and the `as i64` on the `i32`
answer was dropped, a widening on its own. The `x as i32` cast was kept
as written.
