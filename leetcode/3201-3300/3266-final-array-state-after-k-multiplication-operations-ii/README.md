# 3266. Final Array State After K Multiplication Operations II

You are given an integer array `nums`, an integer `k`, and an integer
`multiplier`. You need to perform `k` operations on `nums`. In each
operation, find the minimum value `x` in `nums`; if there are multiple
occurrences of the minimum value, select the one that appears first.
Replace the selected minimum value `x` with `x * multiplier`. After the
`k` operations, apply modulo `10^9 + 7` to every value in `nums`.
Return an integer array denoting the final state of `nums` after
performing all `k` operations and then applying the modulo.

```
nums = [2, 1, 3, 5, 6], k = 5, multiplier = 2       ->  [8, 4, 6, 5, 6]
nums = [100000, 2000], k = 2, multiplier = 1000000  ->  [999999307, 999999993]
```

**Constraints:** `1 <= nums.length <= 10^4`, `1 <= nums[i] <= 10^9`, `1
<= k <= 10^9`, `1 <= multiplier <= 10^6`.

## Approaches

With `k` up to `10^9` the operations cannot all be run. Every arm runs
them one at a time only while the smallest value times the multiplier
stays within the largest starting value. Once it does not, every value
is within one factor of the multiplier of every other, so multiplying
the smallest sends it past all the rest: the operations then go round
the values in sorted (value, index) order. The `left` operations still
to do give every value `left / n` more multiplications and the first
`left % n` in that order one more, raised by fast powers mod `10^9 + 7`.
A multiplier of 1 changes nothing. The arms differ in how they run the
first phase.

| file | mechanism |
|---|---|
| `state.kara` ★ | a `PriorityQueue` of (value, index), smallest first: peek, stop if the product passes the maximum, else pop, multiply, push; `into_sorted_vec` gives the round-robin order. O(n log n log(max) + n log k) |
| `state_sorted.kara` | a `SortedSet` of (value, index): `pop_first`, put back and stop if the product passes the maximum, else insert the product; the set's own walk gives the order. O(n log n log(max) + n log k) |
| `state_candidates.kara` | no queue: the queue pops its pairs in increasing (value, index) order, and pops exactly the pairs `(nums[i] * multiplier^j, i)` whose product stays within the maximum. So list those candidates, sort them, and take the first `k`: each one taken is one multiplication of its index. O(n log(max) log(n log(max)) + n log k) |
| `state_threshold.kara` | a binary search on the value the `k`-th operation multiplies: count, for a bound `x`, the multiplications of values up to `x`; the smallest `x` whose count reaches `k` is that value. Every candidate below it is taken, and the rest of the `k` go to the values equal to it in index order. O(n log(max)^2 + n log n + n log k) |
| `state_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `BinaryHeap<Reverse<(i64, usize)>>`, `sort_unstable` and a closure for the fast power; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's two examples and three
more (a multiplier of 1, `k` far past the first round, and ties broken
by the first index), one line each; the constraints' most (10000 values
from 1 to `10^9` with `k = 10^9` and multipliers 2 and `10^6`, the same
values with `k = 5000` and multiplier 3, and 10000 equal values with `k
= 10^9 - 1`), each final state folded to a hash, on one line; then 3000
random arrays of 1 to 20 values from 1 to 50, `k` from 1 to 60 and a
multiplier from 1 to 4, folded into a checksum. `state.py` mirrors the ★
arm, and its output is byte-identical.

```
[8, 4, 6, 5, 6]
[999999307, 999999993]
[3, 1, 2]
[136365236, 136365236, 204547854]
[16, 8, 8, 8]
[119888962, 729775633, 826929498, 603250657]
3000 random arrays: checksum 584460756
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: `k` times, the minimum value found with `min`, its
first occurrence with `position`, and that element multiplied, with
every value taken mod `10^9 + 7` only at the end. It draws 2000 random
arrays of 1 to 8 values from 1 to 6, so that ties are common, with `k`
from 1 to 24, far past the first round on short arrays, and a
multiplier from 1 to 5, all before any arm answers. The exact values
stay within `i64`: at most `6 * 5^24`.

| | property |
|---|---|
| P1 | the final state is the literal reading's |
| P2 | every value lies in `0 .. 10^9 + 7` |
| P3 | a multiplier of 1: nothing changes |
| P4 | every value multiplied by 7: the final state multiplied by 7, mod `10^9 + 7` |
| P5 | `k / 2` operations done literally, then `k - k / 2` by the arm: the same final state |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, value sum 43648050781: checksum 120991123, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same arrays, with `list.index(min(..))` and the
modulo at the end, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the first phase running while the product reaches the maximum | P1 63, P5 62, P6 63 |
| M2 | ★: the round robin starting from the largest value | P1 1024, P5 770, P6 1024 |
| M3 | sorted: the pair that stops the first phase not put back | P1 1555, P5 773, P6 1555 |
| M4 | sorted: the rank never advanced | P1 1024, P5 770, P6 1024 |
| M5 | candidates: a product equal to the maximum not a candidate | P1 63, P5 62, P6 63 |
| M6 | candidates: the candidates taken in index order, unsorted | P1 12, P5 2, P6 12 |
| M7 | threshold: the values equal to the bound taken from the last index | P1 31, P5 6, P6 31 |
| M8 | threshold: the candidates equal to the bound all taken | P1 31, P5 3, P6 31 |
| M9 | solution: one more value given the extra multiplication | P1 1629, P6 1629 |
| M10 | solution: the heap's pairs left in heap order | P1 377, P5 511, P6 377 |

## Benchmarks

The bench runs the ★ arm on 100 arrays of 5000 values from 1 to `10^9`,
spread over every order of magnitude so that the first phase runs long,
each with `k = 10^9` and a multiplier of 2 or 3, all drawn before any is
answered, in all five languages. C and Go use a hand-written binary heap
of (value, index) and their library sort; Rust a
`BinaryHeap<Reverse<..>>` and `into_sorted_vec`; Python `heapq` and
`sorted`. Every language pops and then pushes, as the Kāra arm does.
Every implementation prints `100 arrays of 5000 values, k = 10^9: value
sum 253409414344377, checksum 870441505`.

BENCHTAB

## Verification

All five arms print the same output as `state.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★, sorted and candidates arms checked clean as written:
`PriorityQueue[(i64, i64)]` with `peek` destructured through `*`, and
`into_sorted_vec`; `SortedSet` with `pop_first` and a walk in key order;
and `Vec[(i64, i64)].sort()` on tuples. The threshold arm had three Rust
habits of mine, `&&` twice and `let (mut low, mut high) = ..`; `karac
fix` reported 5 fixes, turning `&&` into `and` and the pattern into `let
mut (low, high) = ..`, and a second run found nothing left.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 41 fixes; a second run found nothing left. `struct Solution {}`
was added; `nums: Vec<i32>` became `nums: own Vec[i32]`, since a plain
Kāra parameter borrows; `BinaryHeap<Reverse<(i64, usize)>>` with
`BinaryHeap::new()` became `PriorityQueue[(i64, i64)]` with
`PriorityQueue.new()`, which pops smallest first, and every
`Reverse(..)` wrapper in a push or a pattern was dropped, leaving the
identity `.map(|p| p)` where `.map(|Reverse(p)| p)` had been;
`sort_unstable` became `sort`; the closure's `|mut b: i64, mut e: i64|
-> i64` became `|b: i64, e: i64|` with `let mut b = b;` and `let mut e =
e;` inside, and `1i64` became `1`; `vec![0i32; n]` became `Vec.filled(n,
0i32)`; the `n as i64` casts in `k / n` and `k % n` and the `as usize`
on the latter were dropped, since the widening is implicit; the `&` in
the `for` patterns `(i, &x)` and `(j, &(x, i))` and in the closure
`|&v|` was dropped; and in the glue `&Vec<i64>` became `ref Vec[i64]`
and `Solution::` became `Solution.`. The early `return nums;` of the
owned parameter, the `const MOD` inside the method, the `e & 1` and `e
>>= 1` of the fast power, and the `as i32` narrowing passed as written.
