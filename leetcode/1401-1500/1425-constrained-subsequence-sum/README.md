# 1425. Constrained Subsequence Sum

Given an integer array `nums` and an integer `k`, return the maximum sum of a non-empty subsequence of that array such that for every two consecutive integers in the subsequence, `nums[i]` and `nums[j]`, where `i < j`, the condition `j - i <= k` is satisfied. A subsequence of an array is obtained by deleting some number of elements (can be zero) from the array, leaving the remaining elements in their original order.

```
nums = [10,2,-10,5,20], k = 2       ->  37    the subsequence [10, 2, 5, 20]
nums = [-1,-2,-3], k = 1            ->  -1    the subsequence must be non-empty, so [-1]
nums = [10,-2,-10,-5,20], k = 2     ->  23    the subsequence [10, -2, -5, 20]
```

**Constraints:** `1 <= k <= nums.length <= 10^5`, `-10^4 <= nums[i] <= 10^4`.

Each arm is `fn constrained_subset_sum(nums: Vec[i32], k: i32) -> i32`.

## Approaches

| file | mechanism |
|---|---|
| `constrained_subset_sum.kara` ★ | `best[i]`, the most a subsequence ending at i sums to: `nums[i]` plus the most of the k bests before it when that is positive, the places of those bests kept in a `VecDeque` in falling order, so its front is the most. O(n) |
| `constrained_subset_sum_heap.kara` | the bests so far in a `PriorityQueue.max_first()` with their places, a top that has fallen more than k behind dropped only when it is the top. O(n log n) |
| `constrained_subset_sum_sorted.kara` | the last k bests counted in a `SortedMap`, the most its `last()` key: each best goes in as it is found and comes out k places later. O(n log k) |
| `constrained_subset_sum_tree.kara` | each best read off a segment tree over the places, a `struct` with `mut ref self` and `self` methods, the most over the k places before. O(n log n) |
| `constrained_subset_sum_solution.kara` | a Rust solution as LeetCode's Rust users write it (`k as usize`, `vec![0; n]`, a `VecDeque<usize>` kept in falling order of `dp`, `while let Some(&j) = dq.front()` at both ends), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 3 lines: LeetCode's three examples and four more (`37 -1 23 -5 5 6 -1`); the constraints' most, 10^5 numbers of 10^4 with k = 1, of -10^4 with k = 10^5, and drawn with k = 1, 100 and 10^5 (`10^5 numbers: 1000000000 -10000 118832 164127902 164127902`); and 2000 random cases of 1 to 60 numbers up to 10, 100 or 10^4 in size (`2000 random cases: 33616700 in all, checksum 631336165`). `constrained_subset_sum.py` mirrors the ★ arm, and its output is byte-identical. Every arm gives the same output under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: each arm takes one round. In the ★ arm `window.front() == Some(i - k - 1)` compares an `Option[ref i64]` with an `Option[i64]`, which `karac check` refuses with the advice of `.cloned()`, and `karac fix` writes it, 1 fix. The heap arm reached for Rust's `BinaryHeap`, which `karac fix` writes as Kāra's `PriorityQueue.max_first()`, 2 fixes; the sorted arm for `last_key_value()`, which it writes as `last()`, 1 fix; and the tree arm wrote its receivers `self: mut ref MaxTree` and `self: ref MaxTree`, which it writes as `mut ref self` and `self`, 2 fixes. The Rust solution takes one round of 17 fixes by `karac fix`'s count, and its diff is: `use std::collections::VecDeque;` dropped and `struct Solution;` to `struct Solution {}`; `Vec<i32>` to `Vec[i32]` and `VecDeque<usize>` to `VecDeque[i64]`, with `k as usize` to `k as i64`; `vec![0; n]` to `Vec.filled(n, 0)`; `VecDeque::new()` and `i32::MIN` to `VecDeque.new()` and `i32.MIN`; and each `Some(&j) = dq.front()` or `dq.back()` to `Some(j) = dq.front().cloned()` or `dq.back().cloned()`. Before kara d59bc658d0 the `if let` join, `nums[i] + if let Some(j) = .. { dp[j].max(0) } else { 0 }`, was refused as a mismatch of `i32` and `i64` branches with no fix, where the same join written as an `if` checked clean: B-2026-12-04-12. One refusal is left with no fix: `dp`'s `0` keeps the default, `i64`, so `res = res.max(dp[i])` is refused, and the hint that names the fill's literal, with its `0i32` fix, is lost once the `if let` has read an element (B-2026-12-04-42). The arm writes `Vec.filled(n, 0i32)` by hand.

## Differential

`differential.kara` holds copies of the five arms and the statement read literally: every non-empty subsequence, each chosen set of places in turn, kept when every two places next to each other in it are at most k apart, and the most such a subsequence sums to, while there are at most 16 numbers. LeetCode's examples, six edge cases (one number, all negative, all positive one step apart, positives exactly k apart and one more than k apart, and three positives each three apart with k = 2), the constraints' most five ways (10^5 numbers of 10^4 with k = 1, of -10^4 with k = 10^5, and drawn with k = 1, 100 and 10^5), and 1989 random cases, 1 to 16 numbers half the time and up to 2000 otherwise, up to 10, 100 or 10^4 in size, k up to every number.

The two cases of 10^5 equal numbers are pushed as `cases.push((Vec.filled(100000, 10000), 1))` into `cases: Vec[(Vec[i32], i64)]`. That was first refused as a `(Vec[i64], i64)` with no fix, since the element type did not reach inside a tuple argument ([B-2026-11-26-9](https://github.com/karalang/kara/blob/main/docs/bugs-v2.jsonl)); kara 95bb5be7d1 (B-2026-11-26-86) checks a pushed tuple against its slot, and the push checks clean as written.

P2 first read the largest number as `let largest: i64 = nums.iter().max().unwrap()`, which checks clean and stored the `ref i32` itself as the number: the compiled differential failed P2 on every case, the largest read as the element's address, and the interpreter stopped at the first comparison, "Gt on Ref(..) and Int(0)". The same held for `first()`, `last()`, `iter().next()` and `unwrap_or(0)`, while a bound `ref` read as it should ([B-2026-12-04-7](https://github.com/karalang/kara/blob/main/docs/bugs-v2.jsonl), fixed at kara ac652e6101). The differential reads it that way, as first written.

| | property |
|---|---|
| P1 | the statement read literally, while there are at most 16 numbers |
| P2 | at least the largest number, and at most the positives' sum when there is one, the largest itself when there is none |
| P3 | with every step allowed, the positives' sum, or the largest |
| P4 | one step more allowed never sums to less |
| P5 | the numbers turned round give the same answer |
| P6 | the ★ arm's answer |

All 54,045 checks pass on every arm: `2003 cases: checksum 77384380, 54045 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`. Python, by the same deque over places, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac __mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed, fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the window drops its oldest index one step early | P1 206, P6 912 |
| M2 | ★: a negative best carried forward instead of starting afresh | P1 491, P2 228, P3 965, P5 1497, P6 3968 |
| M3 | heap: an index k + 1 back still in reach | P1 134, P6 154 |
| M4 | heap: the heap keeps the value, not the best sum ending at it | P1 631, P3 1638, P6 1617 |
| M5 | sorted: the sum leaving the window removed one step late | P1 53, P5 77, P6 55 |
| M6 | sorted: a leaving sum's count never goes down | P1 162, P6 184 |
| M7 | tree: the range starts one index late | P1 206, P6 228 |
| M8 | tree: the right end takes the wrong half of each level | P1 713, P3 1754, P4 81, P5 1519, P6 1699 |
| M9 | solution: an index k back popped as out of reach | P1 206, P6 228 |
| M10 | solution: the deque pops the larger sums instead of the smaller | P1 677, P3 1759, P4 100, P5 581, P6 1660 |

## Benchmarks

The bench draws a pool of 10^6 numbers from -10^4 to 10^4 and runs the ★ arm, taking its window as a `Slice[i32]`, on 500 windows of 10^5 of them, each window's start and its k drawn, k up to 1000. C and Go have no deque in their standard libraries, so their benches keep the places in a ring of n slots, as a `VecDeque` keeps them. Every implementation prints `500 windows of 10^5 numbers: checksum 362684360`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.71 s against Rust's 0.57 s (0.55 s with overflow checks on), C's 0.59 s and Go's 1.16 s; Python takes 18.9 s.
