# 3177. Find the Maximum Length of a Good Subsequence II

You are given an integer array `nums` and a non-negative integer `k`. A
sequence of integers `seq` is called good if there are at most `k`
indices `i` in the range `[0, seq.length - 2]` such that `seq[i] !=
seq[i + 1]`. Return the maximum possible length of a good subsequence of
`nums`.

```
nums = [1, 2, 1, 1, 3],    k = 2  ->  4
nums = [1, 2, 3, 4, 5, 1], k = 0  ->  2
```

**Constraints:** `1 <= nums.length <= 5 * 10^3`, `1 <= nums[i] <= 10^9`,
`0 <= k <= min(nums.length, 50)`.

## Approaches

The same problem as 3176 with ten times the length, so every arm here
is O(n k): a good subsequence ending at an element continues the best
one ending in the same value, at no cost, or the best one ending
anywhere before it, spending one change.

| file | mechanism |
|---|---|
| `good.kara` ★ | for every value, the longest ending in it with each number of changes, in a `Map`, beside the longest ending anywhere; an element extends its own value's best, or the overall best with one change fewer, the changes walked from `k` down so that it reads the overall bests from before it. O(n k) |
| `good_previous.kara` | `longest[i][c]` per index, from the previous index with the same value (found in a `Map` of last positions) and a running best per `c` over the indices before. O(n k) |
| `good_layers.kara` | one pass per number of changes: in layer `c` an element extends the best of its own value in this layer so far, or the best of any value in layer `c - 1` before it, kept as a `Map` and a running best. O(n k) |
| `good_ranks.kara` | the values replaced by their ranks among the distinct values (sorted, deduplicated, `binary_search`), the ★'s bests by value kept as rows of one flat table. O(n log n + n k) |
| `good_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap` of rows through `entry(x).or_insert`, and `mx` holding the overall bests shifted by one; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (`[7]` with `k = 0`; `[1, 2, 1, 2, 1, 2]` with `k = 0`, one value
taken; `[5, 5, 9, 5, 5]` with `k = 1`, where the four 5s beat any path
through the 9); four arrays of 5000 values, the constraints' longest,
with `k = 50`, the largest allowed, over 3, 60, 1000 and 10^9 values;
then 5000 random arrays of 1 to 40 values of 1 to 6 with `k` from 0 to
the length, folded into a checksum. `good.py` mirrors the ★ arm, and its
output is byte-identical.

```
[4, 2, 1, 3, 4]
[2148, 328, 134, 51]
5000 random arrays: length sum 78361, checksum 194247510
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subsequence is tried, the bits of a mask choosing
the indices, the neighbouring pairs that differ counted, and the longest
with at most `k` of them wins. It draws 2000 random arrays of 1 to 10
values of 1 to 4 with `k` from 0 to the length, all before any arm
answers.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | every value `v` renamed `10 v + 3`: the same length |
| P3 | the array reversed: the same length |
| P4 | `k` one more: no shorter |
| P5 | at least the count of the commonest value, at most the length |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, length sum 9058: checksum
986404258, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, the same masks, gives
the same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a value's own best not carried | P1 1005, P5 416, P6 1005 |
| M2 | ★: another value adding nothing | P1 1437, P6 1437 |
| M3 | previous: the previous index never recorded | P1 1005, P5 416, P6 1005 |
| M4 | previous: another value taken with no change spent | P1 590, P6 590 |
| M5 | layers: the layer below never read | P1 1437, P6 1437 |
| M6 | layers: the layer below never kept | P1 1437, P6 1437 |
| M7 | ranks: the overall bests never raised | P1 2000, P5 2000, P6 2000 |
| M8 | ranks: another value taken with no change spent | P1 590, P6 590 |
| M9 | solution: another value taken with no change spent | P1 881, P6 881 |
| M10 | solution: one change fewer allowed | P1 1100, P5 401, P6 1100 |

## Benchmarks

The bench runs the ★ arm on 100 arrays of 5000 values, the constraints'
longest, over 2, 12, 22, ... 992 values, all drawn before any is
answered, each answered with `k = 50`, the largest allowed, in all five
languages; the C mirror keeps the rows by value in an open-addressing
hash table and copies a row out and back as the Kāra arm's `cloned` and
`insert` do. Every implementation prints `100 arrays of 5000 values, k =
50: length sum 21564, checksum 165325696`.

BENCHTAB

## Verification

All five arms print the same output as `good.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ranks arm was first written with Rust's `match
distinct.binary_search(x) { Ok(r) => .., Err(r) => .. }`. Kāra's
`binary_search` returns an `Option[i64]`, the index of an equal element
or `None`, and `karac check` said so, naming `partition_point` for the
insertion point; `karac fix` rewrote the match through
`partition_point`. Since every value is in the table, the arm was then
written as `distinct.binary_search(x).unwrap()`. Every other arm and the
differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 23 fixes; a second run found nothing left. The `use
std::collections::HashMap;` line was dropped and `struct Solution {}`
added; each `Vec<..>` became `Vec[..]` and `HashMap<i32, Vec<i32>>`
became `Map[i32, Vec[i32]]`, `HashMap::new()` `Map.new()`; `k as usize`
became `k as i64`; `vec![0; k + 2]` became `Vec.filled(k + 2, 0i32)` and
`vec![0; k + 1]` `Vec.filled(k + 1, 0)`; `for &x` lost its `&`; and in
the glue `&Vec<i64>` became `ref Vec[i64]`, `|&x|` lost its `&`,
`Solution::` became `Solution.` and the `as i64` on the result was
dropped. The `x as i32` and `k as i32` casts were kept as written.
