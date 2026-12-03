# 3209. Number of Subarrays With AND Value of K

Given an array of integers `nums` and an integer `k`, return the number
of subarrays of `nums` where the bitwise `AND` of the elements of the
subarray equals `k`.

```
nums = [1, 1, 1],  k = 1  ->  6
nums = [1, 1, 2],  k = 1  ->  3
nums = [1, 2, 3],  k = 2  ->  2
```

**Constraints:** `1 <= nums.length <= 10^5`, `0 <= nums[i], k <= 10^9`.

## Approaches

The ANDs of the subarrays ending at one index only lose bits as the
start moves left, so they take at most 31 distinct values and, read
from the right, never grow. The arms differ in how they use that.

| file | mechanism |
|---|---|
| `subarrays.kara` ★ | the distinct ANDs ending at each index kept as `(value, how many starts give it)` pairs, rebuilt from the last index's pairs by ANDing each with the new value and merging equal neighbours; the pairs equal to `k` add their starts. O(n * 31) |
| `subarrays_sparse.kara` | a sparse table of ANDs over power-of-two lengths; for each end `r`, two binary searches (closures `range_and` and `first_at_least`) find the first start whose AND is at least `k` and at least `k + 1`, the starts between them giving exactly `k`. O(n log n) |
| `subarrays_window.kara` | two pointers count the subarrays whose AND is at least a floor, a count per bit of how many values in the window hold it giving the window's AND; exactly `k` is at least `k` less at least `k + 1`. O(n * 31) |
| `subarrays_map.kara` | the ANDs ending at each index kept in a `Map` from value to how many starts give it, the next map built by `entry(value & x).or_insert(0)`; the walk only adds into the next map, so its order is never seen. O(n * 31) |
| `subarrays_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut nums` ANDed in place leftwards from each index until a value already holds no bit `x` lacks, leaving `nums[..=i]` sorted, then two `partition_point` calls; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and two
more (`k` of 0, and a `k` no subarray gives); 100000 values, the
constraints' most (all 10^9 with `k` of 10^9, 29 bits each set 29
times in 30 with `k` the AND of a stretch, and 3 bits with `k` of 0);
then 3000 random arrays of 1 to 40 values of 3 or 29 bits with `k` the
AND of a random stretch, folded into a checksum. `subarrays.py` mirrors
the ★ arm, and its output is byte-identical.

```
[6, 3, 2, 3, 0]
[5000050000, 18, 4999835792]
3000 random arrays: count sum 210588, checksum 794890640
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray's AND taken afresh, value by value, and
counted when it equals `k`. It draws 2000 random arrays of 1 to 12
values of 3 or 29 bits, `k` the AND of a random stretch or, one time in
five, a value drawn on its own, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | the array reversed: the same count |
| P3 | bit 29, which no value holds, set in every value and in `k`: the same count |
| P4 | at most `n(n + 1)/2`, and exactly that when every value is `k` |
| P5 | a 0 appended: the same count when `k > 0`, `n + 1` more when `k = 0` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, count sum 11112: checksum
561310592, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: two starts merged into one pair counted once | P1 141, P2 157, P5 92, P6 141 |
| M2 | ★: the ANDs ORed with the new value | P1 1244, P5 843, P6 1244 |
| M3 | sparse: the start search after an AND above the floor, not at it | P1 1733, P4 193, P5 119, P6 1733 |
| M4 | sparse: no start past r, so a lone value equal to k is lost | P1 1214, P4 192, P5 119, P6 1214 |
| M5 | window: a lone value below the floor still counted | P1 1214, P4 192, P5 119, P6 1214 |
| M6 | window: the right value's bits taken out, not the left's | P1 1323, P2 1195, P4 32, P5 1147, P6 1323 |
| M7 | map: starts reaching the same AND counted once | P1 628, P2 400, P4 35, P5 112, P6 628 |
| M8 | map: k looked up in the last index's map | P1 1117, P2 1062, P4 192, P5 1118, P6 1117 |
| M9 | solution: the stop test asks whether x is within nums[j] | P1 634, P2 643, P4 30, P5 1017, P6 634 |
| M10 | solution: the first start search one value short | P1 1059, P4 16, P5 1881, P6 1059 |

## Benchmarks

The bench runs the ★ arm on 4 arrays of 100000 values, the
constraints' most, each value all 29 bits but one, so the ANDs ending
at an index run to many distinct values, with `k` the AND of a stretch
of four; all drawn before any is answered, each answered 3 rounds over,
in all five languages. Every implementation prints `4 arrays of 100000
values, 3 rounds: count sum 51, checksum 759827033`.

BENCHTAB

## Verification

All five arms print the same output as `subarrays.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Three arms of my own checked clean as written, among them the window
arm's `[0; 31]` tally passed to a closure as `ref Array[i64, 31]` and
the map arm's `*next.entry(value & x).or_insert(0) += starts`. The
sparse arm opened its binary search with Rust's `let (mut low, mut
high) = (0, r + 1);`, which is E0001; one `karac fix` run, reporting 3
fixes, rewrote it to `let mut (low, high) = (0, r + 1);`, and a second
found nothing left. The differential's literal reading first named its
running AND `and`, a reserved word (E_RESERVED_KEYWORD); `karac fix`
would write it `r#and`, and the copy here names it `value` instead.

LeetCode's Rust solution, with the glue, took one `karac fix` run,
which reported 13 fixes; a second run found nothing left. `struct
Solution {}` was added; the parameter `mut nums: Vec<i32>` became
`nums: own Vec[i32]` with `let mut nums = nums;` opening the body; the
two `|&v|` and the glue's `|&x|` lost their `&`; the `as i64` on
`b - a` was dropped; and in the glue `&Vec<i64>` became `ref Vec[i64]`
and `Solution::` became `Solution.`. The in-place `nums[j] &= x`, the
`(0..i).rev()` walk and `nums[..=i].partition_point(..)` passed as
written.
