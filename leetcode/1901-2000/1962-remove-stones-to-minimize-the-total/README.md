# 1962. Remove Stones to Minimize the Total

You are given a 0-indexed integer array `piles`, where `piles[i]`
represents the number of stones in the `i`th pile, and an integer `k`.
You should apply the following operation exactly `k` times: choose any
`piles[i]` and remove `floor(piles[i] / 2)` stones from it. Notice that
you can apply the operation on the same pile more than once. Return the
minimum possible total number of stones remaining after applying the `k`
operations. `floor(x)` is the greatest integer that is smaller than or
equal to `x` (i.e., rounds `x` down).

```
piles = [5,4,9], k = 2    ->  12
piles = [4,3,6,7], k = 3  ->  12
```

**Constraints:** `1 <= piles.length <= 10^5`; `1 <= piles[i] <= 10^4`;
`1 <= k <= 10^5`.

The arms are `fn min_stone_sum(piles: Vec[i64], k: i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_stone_sum.kara` ★ | the largest pile halved each time, as it removes the most, the piles kept in a largest-first `PriorityQueue` built from them in O(n). O(n + k log n) |
| `min_stone_sum_buckets.kara` | the piles counted by size, at most 10^4, and the largest size's piles halved in a batch while operations are left, as what is left of each is smaller. O(n + k + 10^4) |
| `min_stone_sum_queues.kara` | the piles sorted largest first and the halved piles in a `VecDeque`: each pile taken is no larger than the one before, so what is left of it is no larger either, and the queue stays sorted; each turn takes the larger front. O(n log n + k) |
| `min_stone_sum_multiset.kara` | a `SortedMap` from size to count as a multiset, the largest size taken with `pop_last` and its piles halved in a batch. O((n + k) log n) |
| `min_stone_sum_solution.kara` | a Rust solution as LeetCode's Rust users write it (`BinaryHeap::from(piles)`, popped and pushed `k` times, then summed), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`12 12`);
five edges, one stone halved five times, one pile of 10^4 halved 10^5
times, equal piles, odd piles, and two piles where the larger is halved
twice (`1 1 12 7 35`); the constraints' most, 10^5 piles of 10^4 and
10^5 operations, 10^5 random piles and 10^5 operations, and 10^5 piles
of one stone (`the most: 500000000 189424778 100000`); and 3000 random
cases, 1 to 8 piles of 1 to 30 stones and 1 to 10 operations (`3000
random cases: checksum 261960073`). `min_stone_sum.py` mirrors the ★
arm, and its output is byte-identical; Python's literal reading, every
sequence of `k` choices tried, agrees with it on 3000 random cases of 1
to 4 piles and 1 to 5 operations. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written. The Rust solution takes 11 fixes by `karac fix`'s count, all in
one round, and its diff is: the `use std::collections::BinaryHeap;` line
dropped, as `PriorityQueue` is in the prelude, and `struct Solution {}`
added; `Vec<i32>` to `Vec[i32]`, in the solution and the adapter;
`BinaryHeap::from(piles)` to `PriorityQueue.max_first_from(piles)`,
keeping Rust's largest-first order, which is not Kāra's default, and the
parameter made `own Vec[i32]`, as the queue takes the list; and in the
adapter, `Solution::` to `Solution.` and the `as i64` on the `i32`
answer dropped, as it widens itself. Its `if let Some(top) = heap.pop()`
and `heap.iter().sum()` stand as written. Every arm's output matches on
the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every sequence of `k` choices of a pile tried, counted in
base `n`, each choice removing `floor(piles[i] / 2)` from that pile, and
the least total kept. It runs 2000 random cases of 1 to 4 piles of 1 to
30 stones and 1 to 5 operations. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the piles in another order leave the same total |
| P3 | one more operation never leaves more, and one operation alone takes half the largest pile |
| P4 | no pile falls below one stone, nor does any stone appear: the answer lies between the number of piles and the total |
| P5 | a pile of one stone added takes no operation from the rest, and adds its one stone |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 275518756,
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
| M1 | ★: the halved pile's removed half kept in its place | P1 1622, P3 984, P4 214, P5 98, P6 6488 |
| M2 | ★: one operation fewer made | P1 1873, P3 1985, P6 7492 |
| M3 | buckets: every pile of the largest size halved, whatever operations are left | P1 192, P3 77, P6 192 |
| M4 | buckets: a halved pile left with the smaller half | P1 1408, P3 969, P6 1408 |
| M5 | queues: the smaller of the two fronts taken | P1 1120, P5 518, P6 1120 |
| M6 | queues: the piles left sorted smallest first | P1 1327, P3 1477, P5 1853, P6 1327 |
| M7 | multiset: a halved pile left with the smaller half | P1 1408, P3 969, P6 1408 |
| M8 | multiset: the halving stopped when the largest pile holds 2 | P1 234, P3 31, P6 234 |
| M9 | solution: the larger half removed from each pile | P1 1622, P3 984, P4 214, P5 98, P6 1622 |
| M10 | solution: one operation fewer made | P1 1873, P3 1985, P6 1873 |

## Benchmarks

The bench draws ten lists of 10^5 random piles of 1 to 10^4 stones once,
and makes 50 calls of the ★ arm, each on the list the checksum so far
picks with 10^5 operations, the heap built from a copy of the list each
call. Each language uses its own heap: Kāra's `PriorityQueue`, Rust's
`BinaryHeap`, C an array heap of its own, Go `container/heap`, Python
`heapq` over negated piles. Every implementation prints `50 calls:
checksum 39909330`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.44 s against Rust's 0.38 s (0.39 s with overflow checks
on), C's 0.68 s and Go's 1.7 s; Python takes 4.2 s.
