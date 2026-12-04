# 3381. Maximum Subarray Sum With Length Divisible by K

You are given an integer array `nums` and an integer `k`. Return the
largest sum of a subarray whose length is divisible by `k`.

```
nums = [1,2],           k = 1  ->  3
nums = [-1,-2,-3,-4,-5], k = 4  ->  -10
nums = [-5,1,2,-3,4],   k = 2  ->  4
```

**Constraints:** `1 <= k <= nums.length <= 2 * 10^5`, `-10^9 <=
nums[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `subarray.kara` ★ | a subarray is the difference of two prefix sums, and its length divides by `k` exactly when the two prefixes leave the same remainder by `k`; walking the prefix sums, each takes away the least prefix sum seen before at its remainder, kept in a `Vec[Option[i64]]` and read with `if let Some(low)`. O(n) |
| `subarray_blocks.kara` | Kadane's walk on blocks of `k`: the best subarray ending at `i` is the last `k` values, a sliding window, with the best one ending `k` places earlier before it when that is worth having. O(n) |
| `subarray_offsets.kara` | the array cut into blocks of `k` from each of the `k` starting offsets, the starts by `step_by(k)`; at one offset the subarrays are the runs of whole blocks, so Kadane's walk over that offset's block sums finds their best. O(n) |
| `subarray_remainders.kara` | the least prefix sum at each remainder in a `Map[i64, i64]`, read with `get` and lowered through `*slot` from `entry(r).or_insert(p)`; the prefix sums made by `scan`. O(n) |
| `subarray_solution.kara` | a Rust solution as LeetCode's Rust users write it: `vec![i64::MAX / 2; k]` of least prefix sums with the empty prefix in the last slot, `for (i, &x) in nums.iter().enumerate()`, `pre += x as i64`, and `ans.max(..)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (`k` of 1, every value negative, and `k` the whole length), on one
line; then `2 * 10^5` values from `-10^9` to `10^9`, the constraints'
most, with `k` of 1, 7 and `10^5`, on one line; then 2000 random arrays
of 1 to 30 values from `-top` to `top`, a top of 1 to 50, `k` from 1 to
the length, folded into a sum and a checksum. `subarray.py` mirrors the
★ arm, and its output is byte-identical.

```
[3, -10, 4, 6, -3, 10]
[238282491950, 237648225834, 194570038840]
2000 random arrays: sum 63792, checksum 157421027
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray, by its first and last place, kept when
its length divides by `k`, its values added one by one; the largest
sum. It draws 2000 random arrays of 1 to 10 values from `-top` to
`top`, a top of 1 to 20, `k` from 1 to the length, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | at least the sum of the first `k` values, at most the sum of the positive values (0 if none) |
| P3 | the array reversed: the same answer |
| P4 | every value doubled: twice the answer |
| P5 | `k` zeros appended: the largest of the answer, 0, and the best sum of a run that ends the array, which the zeros can now fill out |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 12524: checksum 478574727, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same arrays, every subarray summed, gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the latest prefix kept at a remainder, not the least | P1 305, P5 323, P6 305 |
| M2 | ★: the remainder read from i, not from the prefix's length | P1 873, P2 331, P3 1033, P6 873 |
| M3 | blocks: an earlier run taken even when it costs | P1 332, P3 543, P5 712, P6 332 |
| M4 | blocks: the window never dropping the value k places back | P1 1016, P2 197, P3 1200, P5 1622, P6 1016 |
| M5 | offsets: only offset 0 tried | P1 472, P3 725, P5 591, P6 472 |
| M6 | offsets: a run never restarted | P1 332, P3 543, P5 712, P6 332 |
| M7 | remainders: the least prefix never lowered | P1 536, P3 547, P5 971, P6 536 |
| M8 | remainders: the remainder of the prefix's length less one | P1 816, P2 326, P3 1071, P6 816 |
| M9 | solution: the remainder taken from the prefix's length, against its slots | P1 816, P2 326, P3 1071, P6 816 |
| M10 | solution: the answer read after the slot is lowered | P1 537, P6 537 |

## Benchmarks

The bench runs the ★ arm on `2 * 10^5` values from `-10^9` to `10^9`,
the constraints' most, drawn once; then 130 rounds, the r-th setting
one value anew and answering with `k = 1 + 7919r % 1000`, in all five
languages. Every implementation prints `130 rounds over 200000 values:
sum 31339936571993, checksum 665659024`. Each call makes a fresh table
of least prefix sums, one per remainder: Kāra and Rust as a vector of
options, as the ★ arm does; Go and C as values with a flag beside them,
C mallocing and freeing both.

BENCHTAB

## Verification

All five arms print the same output as `subarray.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written: `Vec.filled(k, None)`
typed `Vec[Option[i64]]`, `least[r] = Some(least[r].map_or(prefix,
|low| min(low, prefix)))`, `let before = if i >= k { max(ending[i - k],
0) } else { 0 };`, a `Vec` grown by `prefix.push(prefix[prefix.len() -
1] + x)`, and `(offset..n - k + 1).step_by(k)`. The remainders arm,
written with Rust's `scan(0, |acc, x| { *acc += x; Some(*acc) })`, drew
E0200: Kāra's `scan` closure takes its state by value and returns
`Some((next_state, item))`; `karac fix` wrote `|acc, x| { let acc = acc
+ x; Some((acc, acc)) }`. Its `let slot = least.entry(r).or_insert(p);`
read and written through `*slot` passed as written. In the
differential, `(0..nums.len()).map(|i| nums.iter().skip(i).sum()).max()`
and `padded.extend(Vec.filled(k, 0))` passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 14 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<i32>` became `Vec[i32]`; `let k = k as usize;`
became `as i64`; `vec![i64::MAX / 2; k]` became `Vec.filled(k, i64.MAX
/ 2)` and `i64::MIN` `i64.MIN`; `(i, &x)` lost its `&`; `pre += x as
i64` lost its cast, an `i32` widening to `i64` by itself; and in the
glue `&Vec<i64>` became `ref`, `|&x|` lost its `&` and `Solution::`
became `Solution.`. `min_pre[k - 1] = 0`, `i % k` as an index and
`min_pre[r].min(pre)` passed as written.
