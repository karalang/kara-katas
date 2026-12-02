# 3038. Maximum Number of Operations With the Same Score I

Given an array of integers called `nums`, you can perform the following
operation while `nums` contains **at least** `2` elements:

- Choose the first two elements of `nums` and delete them.

The **score** of the operation is the sum of the deleted elements.

Your task is to find the **maximum** number of operations that can be
performed, such that **all operations have the same score**.

Return *the **maximum** number of operations possible that satisfy the
condition mentioned above*.

```
nums = [3, 2, 1, 4, 5]  ->  2
nums = [3, 2, 6, 1, 4]  ->  1
```

**Constraints:** `2 <= nums.length <= 100`; `1 <= nums[i] <= 1000`.

## Approaches

| file | mechanism |
|---|---|
| `score.kara` ★ | the first two elements fix the score, and pairs are taken from the front two at a time while each sums to it. O(n) |
| `score_chunks.kara` | `chunks(2)` cuts the array into pairs, the last one short when the length is odd, and `take_while` counts the whole pairs from the front whose sum is the first pair's. O(n) |
| `score_zip.kara` | two strided views, the elements at even places and those at odd places, `step_by(2)` each, zipped into the pairs the operations remove; the first pair's sum taken with `next`, then the pairs counted while they keep it. O(n) |
| `score_recursive.kara` | by recursion: the operations from a place are one, if the two there still make the score, plus the operations two places on. O(n) |
| `score_solution.kara` | a Rust solution as LeetCode's Rust users write it: `nums.chunks_exact(2).take_while(..).count() as i32`, carried to Kāra by `karac fix`, with `chunks_exact`, which Kāra's `Vec` lacks, changed by hand |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 100 equal
values, LeetCode's most, and 100 alternating 1 and 999 with the last
pair broken; then the operations and a checksum over 20000 random
arrays of 2 to 100 values up to 2, 10 or 1000, each pair after the
first summing to the first pair's score 3 times in 4. `score.py`
mirrors the ★ arm and its output is byte-identical.

```
2 1
50 49
20000 random arrays: 86737 operations, checksum 809952215
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the first two elements deleted again and again from a
copy with `remove(0)`, each deletion's score recorded, stopping before
the first whose score is not the first one's or when fewer than two are
left. It draws 2000 random arrays of 2 to 12 values up to 2, 4 or 20,
each pair after the first summing to the first pair's score 3 times in
4, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every value plus 7: the same answer |
| P3 | every value doubled: the same answer |
| P4 | each whole pair's two values swapped: the same answer |
| P5 | 1 <= the answer <= n / 2, and the first answer pairs all sum to the first pair's sum |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, 4863 operations: checksum
76093281, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same arrays gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M5 was first the odd places' view started two
along; on a two-value array its zip is empty and the `next().unwrap()`
stopped both lanes, a kill by crash, so it was swapped for the edit in
the table.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the last pair never taken | P1 635, P5 160, P6 635 |
| M2 | ★: the pairs overlapping, one step at a time | P1 1400, P4 312, P5 449, P6 1400 |
| M3 | chunks: any larger sum allowed | P1 397, P5 397, P6 397 |
| M4 | chunks: the first pair not counted | P1 2000, P5 653, P6 2000 |
| M5 | zip: the first view one step at a time | P1 1148, P4 233, P5 124, P6 1148 |
| M6 | zip: the first pair not counted | P1 2000, P5 653, P6 2000 |
| M7 | recursive: the last pair never taken | P1 635, P5 160, P6 635 |
| M8 | recursive: the pairs started one along | P1 1856, P4 312, P5 1495, P6 1856 |
| M9 | solution: the score from the first and last values | P1 1318, P4 431, P5 1318, P6 1318 |
| M10 | solution: any smaller sum allowed | P1 342, P5 342, P6 342 |

## Benchmarks

The bench draws 50000 arrays of 100 values, LeetCode's most, each pair
after the first matching its score 63 times in 64, all first, then
answers each 50 times by the ★ arm in all five languages, every answer
folded into the checksum. Every implementation prints `50000 arrays of
100 values, 50 rounds: checksum 121235235`.

BENCHTAB

## Verification

All five arms print the same output as `score.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★ and recursive arms checked clean as written. The pairs arm was
first written with Rust's `chunks_exact(2)`; the check answered `no
method 'chunks_exact' on type 'Vec'` (E0236) without pointing at
`chunks`, the method Kāra has, so it became `chunks(2)` with
`pair.len() == 2` in the predicate. The zip arm counted with
`take_while(|s| *s == score)`, as Rust's `take_while` lends each item;
Kāra lends the bare item, so the check refused the `*` on an `i64`
(E0209), and `karac fix` took it off. (In 3035 the same `*` after a
`scan` passed the check.)

LeetCode's Rust template met the same `chunks_exact`: `karac fix` made
its other edits and stopped with that one error left, and by hand
`nums.chunks_exact(2).take_while(|c| c[0] + c[1] == s)` became
`nums.chunks(2).take_while(|c| c.len() == 2 && c[0] + c[1] == s)`.
A second `karac fix` run then added the `.into_iter()` a `Vec` needs
before an adaptor and turned `&&` into `and`. In all: `struct Solution
{}` came for the `impl`; `Vec<..>` became `Vec[..]`; the `&Vec<i64>`
parameter became `ref Vec[i64]`; `Solution::` took `.`, the `|&x|`
lost its `&` and the final `as i64` went. `.count() as i32` passed as
written.
