# 3354. Make Array Elements Equal to Zero

You are given an integer array `nums`. Pick a start `curr` with
`nums[curr] == 0` and a direction, left or right, then repeat while
`curr` is inside the array: at a 0, move one step the way you face; at a
value above 0, take one off it, turn round, and move one step. A choice
of start and direction is valid if every value is 0 when the walk ends.
Return the number of valid choices.

```
nums = [1,0,2,0,3]      ->  2   (start at 3, either way)
nums = [2,3,4,0,4,1,0]  ->  0
```

**Constraints:** `1 <= nums.length <= 100`, `0 <= nums[i] <= 100`,
at least one `nums[i]` is 0.

## Approaches

| file | mechanism |
|---|---|
| `zero.kara` ★ | one pass with the sum to the left of each place and the total; a `match` on the left side less the right gives a 0 two starts when the sides are equal, one when they differ by one, since the walk takes one from each side by turns, starting with the side it faces. O(n) |
| `zero_sides.kara` | the sums to the left of each place by a `scan`, those to the right by the same over the array reversed, and the two zipped with the values; each 0 counted by how far apart its sides are. O(n) |
| `zero_walk.kara` | the walk itself, from each 0 both ways, on a copy: past the 0s in one jump to the next value that is not 0, which is taken down by one and turns the walk round, until it leaves the array. O(n * sum) |
| `zero_balance.kara` | a `struct Sides` of the two sides' sums carried along the array, with a `selections(self)` method asked at each 0 and a `pass(mut ref self, x)` that moves each value from the right side to the left. O(n) |
| `zero_solution.kara` | a Rust solution as LeetCode's Rust users write it: the total by `iter().sum()`, a running left sum over `for &x in &nums`, and `(left - right).abs() == 1` for the one-way starts; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (a lone 0, a 1 beside a 0, three 0s, and sides of 4 and 3 around
one 0), on one line; then 100 values, the constraints' most (all 0,
100s with a 0 just left of the middle and one at the end, and values up
to 100 at random, about one in three a 0), on one line; then 2000
random arrays of 1 to 20 values from 0 to a top of 0 to 5, one place
made 0, folded into a sum and a checksum. `zero.py` mirrors the ★ arm,
and its output is byte-identical.

```
[2, 0, 2, 1, 6, 1]
[200, 2, 0]
2000 random arrays: sum 8514, checksum 620123869
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: from each 0, left and then right, one step at a time on
a copy, a 0 passed the way the walk faces and a value above 0 taken down
by one with a turn, and the start counted when every value is 0 once the
walk leaves the array. It draws 2000 random arrays of 1 to 10 values
from 0 to a top of 0 to 6, one place made 0, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from 0 to twice the number of 0s |
| P3 | the array reversed: the same answer |
| P4 | a 0 put at the end: 2 more when every value is 0, 1 more when the values add to 1, else the same |
| P5 | every value doubled, and every value tripled: the same answer, even, and no more than the array's own |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 4724: checksum 603551414, 60000 checks over
5 arms: 0 failures` under every lane in Verification. A Python reading
of the same arrays, the same step-by-step walks, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a start counted when its sides differ by 2 | P1 154, P3 265, P4 148, P5 177, P6 154 |
| M2 | ★: a 0 counted after its own value joined the left | P1 866, P3 529, P4 641, P5 199, P6 866 |
| M3 | sides: the sums to the right left in reverse order | P1 949, P3 1182, P4 795, P6 949 |
| M4 | sides: a balanced 0 counted once | P1 687, P4 530, P5 472, P6 687 |
| M5 | walk: a value taken down without turning round | P1 417, P4 223, P6 417 |
| M6 | walk: only the starts facing right tried | P1 864, P3 287, P4 641, P5 472, P6 864 |
| M7 | balance: a value moved to the left but kept on the right | P1 816, P3 1018, P4 1470, P6 816 |
| M8 | balance: a gap of 1 not counted | P1 313, P4 111, P6 313 |
| M9 | solution: the right side taken as the whole total | P1 816, P3 1018, P4 1470, P6 816 |
| M10 | solution: a balanced 0 counted once | P1 687, P4 530, P5 472, P6 687 |

## Benchmarks

The bench runs the ★ arm on 1000 arrays of 100 values, the constraints'
most, from 0 to 2, drawn once; then 900 rounds, each setting one place
in every array to a new value and answering every array again, in all
five languages. Every implementation prints `900 rounds over 1000
arrays of 100 values: sum 412023, checksum 110644351`. Go's `switch`
and C's `if` chain stand for the ★ arm's `match`.

BENCHTAB

## Verification

All five arms print the same output as `zero.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: a `match` on an
`i64` difference with an or-pattern `1 | -1` as the operand of `+=`, a
`loop` with an inner `while` and `break`, `nums.clone()` taken down in
place, `for facing in [-1, 1]`, `.all(|v| v == 0)`, and a `struct` with
a `self` method and a `mut ref self` one. The sides arm, written with
Rust's `scan`, whose closure writes its state through `*sum += x` and
returns `Some(here)`, drew E0200 twice: Kāra's `scan` takes the state by
value and returns `Some((next_state, item))`. `karac fix` rewrote each
closure as `|sum, x| { let here = sum; let sum = sum + x; Some((sum,
here)) }`, on one line where the original spread over four;
`after.reverse()` and the `zip` of a `zip` with the pattern `|(_, (l,
r))|` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 11 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `for &x in &nums` became `for
x in ref nums`; and in the glue `&Vec<i64>` became `ref Vec[i64]`,
`|&x|` lost its `&`, `Solution::` became `Solution.` and the closing `as
i64` was dropped. `let total: i32 = nums.iter().sum();` and `(left -
right).abs() == 1` passed as written.
