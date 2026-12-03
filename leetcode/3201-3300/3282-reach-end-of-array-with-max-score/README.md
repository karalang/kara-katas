# 3282. Reach End of Array With Max Score

You are given an integer array `nums` of length `n`. Your goal is to
start at index 0 and reach index `n - 1`. You can only jump to indices
greater than your current index. The score for a jump from index `i` to
index `j` is calculated as `(j - i) * nums[i]`. Return the maximum
possible total score by the time you reach the last index.

```
nums = [1,3,1,5]    ->  7
nums = [4,3,1,3,2]  ->  16
```

**Constraints:** `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^5`.

## Approaches

A jump from `i` scores `nums[i]` for every step it covers, so each step
from `k` to `k + 1` is best paid for by the largest value at or before
`k`: the best route lands exactly on the values larger than every one
before them.

| file | mechanism |
|---|---|
| `reach.kara` ★ | the sum, over the first `n - 1` places, of the largest value so far. O(n) |
| `reach_jumps.kara` | the jumps themselves: from `i`, a forward scan to the first larger value, or to the last index, and the jump scored. O(n) |
| `reach_stack.kara` | every index's next larger value, found from the right with a stack of indices whose values fall from bottom to top; then the chain of next-larger hops followed from 0. O(n) |
| `reach_lichao.kara` | the dynamic programme as stated, `best[j]` the largest `best[i] + (j - i) * nums[i]` over `i < j`: each `i` a line with slope `nums[i]`, kept in a Li Chao tree over `0..n`, a `struct` of three `Vec`s, asked for its highest value at `x = j`. O(n log n) |
| `reach_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mx = mx.max(x)` over `&nums[..nums.len() - 1]`, summed as `i64`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one value, values falling, values rising), on one line; 100000
values, the constraints' most, random from 1 to `10^5`, rising and
falling, on one line; then 2000 random arrays of 1 to 10 values from 1
to 10, folded into a sum and a checksum. `reach.py` mirrors the ★ arm,
and its output is byte-identical.

```
[7, 16, 0, 36, 10]
9998974973 4999950000 9999900000
2000 random arrays: score sum 71386, checksum 539181481
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every route from index 0 to the last, as a bitmask of
the intermediate indices landed on, each scored jump by jump, and the
largest score. It draws 2000 random arrays of 1 to 8 values from 1 to 5,
so that values repeat, all before any arm answers.

| | property |
|---|---|
| P1 | the score is the literal reading's |
| P2 | the score lies between `(n - 1) * nums[0]`, one jump, and `(n - 1)` times the largest value |
| P3 | the last value changed to 99: the same score |
| P4 | every value times 3: the score times 3 |
| P5 | any value appended: the score plus the largest value |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, score sum 27563: checksum 47401541, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same arrays, over every route, gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last value paid for too | P1 2000, P2 1567, P3 2000, P5 288, P6 2000 |
| M2 | ★: each step paid for by the value on it | P1 1246, P2 675, P5 1131, P6 1246 |
| M3 | jumps: a value one larger skipped over | P1 539, P4 539, P5 456, P6 539 |
| M4 | jumps: each jump charged at the value it lands on | P1 1523, P2 595, P3 1748, P5 1791, P6 1523 |
| M5 | stack: each hop one place past the larger value | P1 970, P2 185, P5 763, P6 970 |
| M6 | stack: the stack never popped | P1 1246, P2 675, P5 1131, P6 1246 |
| M7 | lichao: the line lower at the middle kept in the node | P1 638, P2 216, P5 628, P6 638 |
| M8 | lichao: each place asked for the score one place back | P1 1748, P2 1343, P5 965, P6 1748 |
| M9 | solution: each step paid for by its own value | P1 1246, P2 675, P5 1131, P6 1246 |
| M10 | solution: the first value skipped and the last counted | P1 1528, P2 496, P3 1748, P5 551, P6 1528 |

## Benchmarks

The bench runs the ★ arm on 60 arrays of 100000 values from 1 to
`10^5`, the constraints' most, all drawn before any is answered, each
answered 5 times, from index 0, 1, 2, 3 and 4 on, in all five
languages. Each language copies the array from that index before
answering, as the Kāra arm's `nums[skip..].to_vec()` does. Every
implementation prints `60 arrays of 100000 values, 5 starts: score sum
2999589404133, checksum 370666460`.

BENCHTAB

## Verification

All five arms print the same output as `reach.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

All four arms of my own checked clean as written: a slice
`nums[0..nums.len() - 1].iter()` folded with `max`; a `while` scan with
`and` guarding the index; `while let Some(top) = stack.last()` with a
`break` in its `else`; and a `struct LiChao` of three `Vec`s passed as
`mut ref` into a recursive insert, with `i64.MIN` for an empty node.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 12 fixes; a second run found nothing left. `struct Solution {}`
was added; `Vec<i32>` became `Vec[i32]`; `for &x in &nums[..nums.len() -
1]` became `for x in nums[..nums.len() - 1]`, a slice being a view
already; `let mut ans = 0i64` lost its suffix, `i64` being the literal's
default, and `ans += mx as i64` its cast, `karac check` reporting that
`mx` is an `i64` already; and in the glue `&Vec<i64>` became `ref
Vec[i64]`, `|&v|` lost its `&` and `Solution::` became `Solution.`.
`mx.max(x)`, an `i64` receiver with the `i32` `x`, passed as written.
