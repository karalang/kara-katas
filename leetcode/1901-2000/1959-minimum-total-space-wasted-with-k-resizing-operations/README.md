# 1959. Minimum Total Space Wasted With K Resizing Operations

You are currently designing a dynamic array. You are given a 0-indexed
integer array `nums`, where `nums[i]` is the number of elements that
will be in the array at time `i`. In addition, you are given an integer
`k`, the maximum number of times you can resize the array (to any size).
The size of the array at time `t`, `size_t`, must be at least `nums[t]`
because there needs to be enough space in the array to hold all the
elements. The space wasted at time `t` is defined as `size_t - nums[t]`,
and the total space wasted is the sum of the space wasted across every
time `t` where `0 <= t < nums.length`. Return the minimum total space
wasted if you can resize the array at most `k` times. Note: the array
can have any size at the start and does not count towards the number of
resizing operations.

```
nums = [10,20], k = 0              ->  10
nums = [10,20,30], k = 1           ->  10
nums = [10,20,15,30,20], k = 2     ->  15
```

**Constraints:** `1 <= nums.length <= 200`; `1 <= nums[i] <= 10^6`; `0
<= k <= nums.length - 1`.

The arms are `fn min_space_wasted_k_resizing(nums: Vec[i64], k: i64) ->
i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_space_wasted_k_resizing.kara` ★ | at most `k` resizes cut the times into at most `k + 1` stretches, each best held at its largest count; a table `best[j][i]` of the least waste over the first `i` times in `j` stretches, the last stretch grown backward from time `i - 1` with its largest and its sum kept. O(n^2 k) |
| `min_space_wasted_k_resizing_memo.kara` | top down: the first stretch chosen, then the rest with one resize fewer, the answers kept in a `Map[(i64, i64), i64]` by start and resizes left. O(n^2 k) |
| `min_space_wasted_k_resizing_cost.kara` | each stretch's waste `cost[l][r]` tabled first, then the stretches laid by a table over the last time covered and the resizes used. O(n^2 k) |
| `min_space_wasted_k_resizing_rolling.kara` | the stretches added one at a time, only the row for one stretch fewer kept; a row never loses by one more stretch, so the last is the answer. O(n^2 k) |
| `min_space_wasted_k_resizing_solution.kara` | a Rust solution as LeetCode's Rust users write it (`vec![vec![i32::MAX; k + 1]; n]` over the last time and the resizes used, each stretch grown backward over `(0..=i).rev()`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`10 10
15`); five edges, one time, every count the same, a resize at every
time, rising counts and no resize, and falling counts with one resize,
best made before the last (`0 0 0 10 3`); the constraints' most, 200
times of random counts up to 10^6 with 0, 1, 10, 100 and 199 resizes,
and 200 rising counts with 0 and 50 (`the most: 102146347 100907979
76523502 10999896 0 99500000 1470000`); and 3000 random cases of 1 to 8
counts up to 20, with 0 to `n - 1` resizes (`3000 random cases: checksum
605585960`). `min_space_wasted_k_resizing.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, every set of at most
`k` times to resize tried and each stretch held at its largest count or
one more, agrees with it on 3000 random cases of the harness's shape.
Every arm gives the same output under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written. The Rust solution takes 14 fixes by `karac fix`'s count, all in
one round, and its diff is: `struct Solution {}` added; `Vec<i32>` to
`Vec[i32]`, in the solution and the adapter; `let k = k as usize;` to
`as i64`, as Kāra counts and indexes in `i64`; `vec![vec![i32::MAX; k +
1]; n]` to `Vec.filled(n, Vec.filled(k + 1, i32.MAX))`; `let mut mx =
0;` and `let mut sum = 0;` given the `: i32` that `nums[j]` makes them;
each `i32::MAX` to `i32.MAX`; and in the adapter, `Solution::` to
`Solution.` and the `as i64` on the `i32` answer dropped, as it widens
itself. Its `(0..=i).rev()`, `0..=k` and `(i - j + 1) as i32` stand as
written. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every set of at most `k` times to resize at tried, each a bit
of a mask over the times 1 to `n - 1`, and each stretch between them
held at its largest count or one more, each a bit of a second mask; the
least total waste kept. It runs 2000 random cases of 1 to 7 counts up to
20, with 0 to `n - 1` resizes. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | one more resize, where there is a time for it, never wastes more |
| P3 | the times reversed waste the same |
| P4 | every count 5 more wastes the same, each stretch's size 5 more |
| P5 | every count tripled triples the waste |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 734547334,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each stretch counted one time too long | P1 2000, P4 2000, P6 8000 |
| M2 | ★: a stretch held at the count of its first time, not its largest | P1 1388, P3 1632, P6 5552 |
| M3 | memo: one resize more than `k` let through | P1 1184, P6 1184 |
| M4 | memo: every answer kept as if no resize were left | P1 87, P3 115, P6 87 |
| M5 | cost: each stretch counted one time too short | P1 2000, P4 2000, P6 2000 |
| M6 | cost: no stretch begun at time 1 | P1 766, P3 849, P6 766 |
| M7 | rolling: no stretch begun at time 1 | P1 766, P3 849, P6 766 |
| M8 | rolling: one resize fewer made | P1 1167, P6 1167 |
| M9 | solution: the times held as one stretch never counted with all `k` resizes unspent, so `k = 0` finds no answer | P1 760, P5 760, P6 760 |
| M10 | solution: each stretch after the first taken with no resize spent on it | P1 754, P6 754 |

## Benchmarks

The bench draws ten lists of 200 random counts up to 10^6 once, and
makes 400 calls of the ★ arm, each on the list and with the 1 to 25
resizes the checksum so far picks. Every implementation fills the same
table the same way, C's as one `malloc`'d block. Every implementation
prints `400 calls: checksum 54085633`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.26 s against Rust's 0.33 s (0.36 s with
overflow checks on), C's 0.15 s and Go's 0.42 s; Python takes 20.1 s.
