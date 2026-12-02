# 3010. Divide an Array Into Subarrays With Minimum Cost I

You are given an array of integers `nums` of length `n`.

The **cost** of an array is the value of its **first** element. For
example, the cost of `[1, 2, 3]` is `1` while the cost of `[3, 4, 1]`
is `3`.

You need to divide `nums` into `3` **disjoint contiguous** subarrays.

Return *the **minimum** possible **sum** of the cost of these
subarrays*.

```
nums = [1, 2, 3, 12]  ->  6
nums = [5, 4, 3]      ->  12
nums = [10, 3, 1, 1]  ->  12
```

**Constraints:** `3 <= n <= 50`; `1 <= nums[i] <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `cost.kara` ★ | the first piece always starts at index 0, and the other two may start at any two later indices, so the cost is nums[0] and the two smallest values after it, kept in one pass as the smallest and the runner-up. O(n) |
| `cost_splits.kara` | every way to cut: the second piece starting at i and the third at j, 1 <= i < j < n, each costing nums[0] + nums[i] + nums[j], and the least. O(n^2) |
| `cost_heap.kara` | the values after the first pushed through a largest-first `PriorityQueue` trimmed back to two, so the two smallest are what stays. O(n) |
| `cost_twice.kara` | the smallest value after the first found by `min_by_key` over its positions, taken out with `remove`, and the smallest of what is left found the same way. O(n) |
| `cost_solution.kara` | a Rust solution as LeetCode's Rust users write it: the vector taken `mut`, everything after the first sorted in place by `nums[1..].sort()`, and the first three summed, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 50
values, LeetCode's most, all 50, then falling 50 to 1 and rising 1 to
50; then the costs' sum and a checksum over 20000 random arrays of 3 to
50 values up to 1, 3, 10 or 50. `cost.py` mirrors the ★ arm and its
output is byte-identical.

```
6 12 12
150 53 6
20000 random arrays: cost 262289, checksum 971511794
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every way to cut the array into three contiguous pieces
that are not empty, each piece built as its own `Vec`, the cost the sum
of each piece's first element, and the least. It draws 2000 random
arrays of 3 to 9 values up to 2, 5 or 50, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the values after the first reversed: the same cost |
| P3 | every value plus 3: the cost plus 9 |
| P4 | a 51 put at the end: the same cost |
| P5 | between the first value and twice the smallest after it, and the first three values' sum |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, cost 44467: checksum 113676587,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same arrays gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M1 to M4 are killed by a crash under both: each
leaves `i64.MAX` standing as a cost on some three-value array, as the
runner-up never set or the best never lowered, and the overflow check
stops the run when that cost is added to.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a new smallest not demoting the old to runner-up | killed under both: runtime error: integer overflow |
| M2 | ★: the value right after the first never considered | killed under both: runtime error: integer overflow |
| M3 | splits: the last value never a piece's start | killed under both: runtime error: integer overflow |
| M4 | splits: the second piece never starting at index 1 | killed under both: runtime error: integer overflow |
| M5 | heap: the queue smallest-first, so the largest stay | P1 1673, P4 2000, P5 1328, P6 1673 |
| M6 | heap: three values kept | P1 1728, P3 1728, P4 272, P5 934, P6 1728 |
| M7 | twice: one value taken after the first | P1 2000, P3 2000, P5 2000, P6 2000 |
| M8 | twice: the smallest never taken out | P1 1146, P6 1146 |
| M9 | solution: the first value sorted in with the rest | P1 704, P5 597, P6 704 |
| M10 | solution: the smallest after the first counted twice | P1 1146, P6 1146 |

## Benchmarks

The bench draws 200000 arrays of 50 values, LeetCode's most, up to 50,
all first, then answers each 10 times by the ★ arm in all five
languages, every cost folded into the checksum. Every implementation
prints `200000 arrays of 50 values, 10 rounds: checksum 793842888`.

BENCHTAB

## Verification

All five arms print the same output as `cost.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three arms of my own checked clean as written: `i64.MAX` as a start,
`for x in nums[1..].iter()`, a `PriorityQueue.max_first()` drained by
`while let Some(x) = kept.pop()`. The fourth carried a Rust habit:
`min_by_key(|(_, x)| *x)` dereferenced the pair's value as Rust's
`&(usize, i64)` needs; the check refused the `*` on an `i64` (E0209),
and `karac fix` dropped it. `let (at, x) = ..unwrap()` and
`rest.remove(at)` passed. The differential builds each piece with
`nums[..i].to_vec()` in a `Vec[Vec[i64]]` literal.

LeetCode's Rust template took 13 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; the `mut
nums: Vec<i32>` parameter became `nums: own Vec[i32]` with `let mut
nums = nums` at the top of the body; `Vec<..>` became `Vec[..]`; the
`&Vec<i64>` parameter became `ref Vec[i64]`, the `|&x|` lost its `&`,
`Solution::` took `.`, and the final `as i64` went. `nums[1..].sort()`,
sorting a range of the vector in place, passed as written.
