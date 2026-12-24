# 3506. Find Time Required to Eliminate Bacterial Strains

You are given an array `timeReq`, where
`timeReq[i]` is the time needed to eliminate
the `i`-th bacterial strain, and an integer
`splitTime`. There is initially one white
blood cell (WBC). A WBC can either:

- eliminate one strain, taking `timeReq[i]`
  time, after which the WBC is exhausted; or
- split into two WBCs, taking `splitTime`
  time, after which the two WBCs act in
  parallel.

Each strain must be eliminated by exactly one
WBC. Return the **minimum** total time needed
to eliminate all strains, choosing the order
of splits and eliminations optimally.

```
timeReq = [10,4,5], splitTime = 2 -> 12
timeReq = [10,4],   splitTime = 5 -> 15
```

**Constraints:** `2 <= n == timeReq.length <=
10^5`; `1 <= timeReq[i] <= 10^9`; `1 <=
splitTime <= 10^9`; the answer fits in `i64`
(at most `10^9 + (n - 1) * 10^9`). Each arm is
`fn min_time(time_req: ref Vec[i64],
split_time: i64) -> i64` (the solution arm as
`Solution.min_time`; the brute arm as
`min_time_brute`), keeping LeetCode's own
method name (`minTime`) for the question. The
arms also handle the out-of-constraint empty
array (answer 0) and single strain (its own
time, no split needed).

## Approaches

Read the process backwards. A split tree's
leaves are the strains and its internal nodes
are splits; a subtree finishing at time `t`
joined under one more split with a sibling
finishing at `t' >= t` gives a subtree
finishing at `splitTime + t'` -- the split,
then the slower side, the faster side waiting
inside that. So building the tree bottom-up,
each join takes two finishing times `a <= b`
and produces `splitTime + b`. Joining the two
smallest first is optimal by the usual Huffman
exchange argument: the two smallest finishing
times can be made siblings under a deepest
split without raising the maximum leaf time
`timeReq[i] + depth(i) * splitTime`, and the
joined value then stands in for both. The
last value left after `n - 1` joins is the
answer. The three arms differ in how they
obtain it: the brute arm does not use the
insight at all.

| file | mechanism |
|---|---|
| `min_time.kara` ★ | a smallest-first `PriorityQueue` seeded with `PriorityQueue.from(time_req.clone())`; repeatedly pop the two smallest `a <= b` and push `split_time + b`, until one value remains; O(n log n) time, O(n) space |
| `min_time_solution.kara` | the Solution template's arm: sort once, then merge Huffman-style with two queues -- the sorted times and the joined values, which come out nondecreasing -- taking the smaller queue head twice per join; no heap; O(n log n) time for the sort, O(n) space |
| `min_time_brute.kara` | the statement literally as a split tree: one WBC facing a set `S` with `|S| > 1` must split first, so `f(S) = split_time + min` over partitions `S = A + B` of `max(f(A), f(B))`, with `f({i}) = time_req[i]`; every partition is enumerated recursively (lowest strain pinned to the left side), memoized over subsets; no greedy insight; O(3^n) time, O(2^n) space |
| `differential.kara` | the three arms against a bottom-up subset-DP oracle (`dp[mask]` filled in increasing mask order over the same partition recurrence, no heap, no greedy merge, no recursion), thirteen more properties |

Idiomatic probing notes. The gap: the natural
symmetric spelling of a smallest-first queue,
`PriorityQueue.min_first()` (matching the
existing `max_first()`), is rejected with
``error[E0236]: no associated function
'min_first' on type 'PriorityQueue'; a queue
that pops the smallest first is
`PriorityQueue.new()` (`new` pops the smallest
first, `max_first` the largest)``, and
`PriorityQueue.min_first_from(...)` (matching
`max_first_from(...)`) is likewise rejected
with ``error[E0236]: no associated function
'min_first_from' on type 'PriorityQueue':
`PriorityQueue.from` is already smallest
first, and `max_first_from` is the other way
(library/collections.md)`` -- so the star arm
uses exactly that `PriorityQueue.from(...)`
form, as written above; no silent workaround
is hidden anywhere else. Everything else
probed worked as written: `heap.len()`,
`heap.pop().unwrap()` and `heap.push(...)` for
the merge loop, `sorted.sort()` and head-index
queues for the solution arm, bit operations
(`mask & (mask - 1)`, `mask & (0 - mask)`,
`mask ^ sub`, `1 << n`) and
`mask.trailing_zeros()` for the subset arms,
`Vec.filled(1 << n, 0 - 1)` for the memo
table, `i64.MAX / 4` as the partition-search
seed, `left.max(right)`, `Vec[Vec[i64]]` case
literals with a parallel splits array,
`(0..n).map(|i| times[n - 1 - i]).collect()`
for reversal, `Vec.filled(n, 7)` for the
constant strains, and elementwise
`map(|x| *x * 3)` / `map(|x| *x + 10)` for the
scaling and shifting properties.

All three arms print the same 3 lines: the two
examples above plus `[1]` split 7, `[5,5]`
split 1, `[5,5]` split 10, `[1,100]` split 1,
`[100,1,1]` split 1, `[3,3,3,3]` split 2,
`[1,2,3,4]` split 10, `[8,7,6,5]` split 3,
`[10^9,10^9]` split `10^9`, `[1,1,1]` split
100 and `[2,2,2,2,2]` split 1, in order
(`12 15 1 6 15 101 101 7 24 14 2000000000 201
5`); a big case, 12 strains with times and a
split time in `1..=10^9` from the LCG (seed
1234567; the 12 times drawn first, then the
split time, each combining two LCG outputs),
which answers `big case: checksum 772981867`;
and 1000 random cases from the LCG (seed 3506:
length in `2..=8` drawn first, then times in
`1..=20`, then a split time in `1..=20`)
(`1000 random cases: checksum 17686721`).
Small `n` in both lines keeps the brute arm's
exhaustive partition search feasible on the
identical generation. The checksums fold in
each answer as `check = (check * 131 + got %
1000000007) % 1000000007`. `min_time.py`
mirrors the ★ arm (`heapq` min-heap) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a bottom-up subset-DP oracle:
`dp[mask]` is the least time for one WBC
facing exactly the strains in `mask`,
singletons are their own time, and every
larger mask splits into a proper submask
holding the lowest strain and its complement;
masks are filled in increasing numeric order,
and a proper submask is numerically smaller,
so both sides are already known. No heap, no
greedy merge, no recursion. 1000 random cases
from the LCG (seed 3506, the same generation
as the harness: length in `2..=8`, times in
`1..=20`, split time in `1..=20`).

| | property |
|---|---|
| P1 | the three arms equal the subset-DP oracle |
| P2 | bounds: at least the slowest strain, at most that plus `(n - 1) * split` |
| P3 | order does not matter: reversed times answer the same |
| P4 | scaling every time and the split by 3 scales the answer by 3 |
| P5 | a split slower by 5 never helps and costs at most `5 * (n - 1)` |
| P6 | a free split (out of constraint) leaves just the slowest strain |
| P7 | one strain needs no split; no strains need no time |
| P8 | two strains answer `split + max(a, b)` |
| P9 | an extra strain never makes the set faster |
| P10 | making one strain 7 slower raises the answer by at most 7, never lowers it |
| P11 | `n` strains all taking 7 answer `7 + ceil(log2 n) * split` |
| P12 | doubling the set answers between the original and the original plus one split |
| P13 | shifting every strain up by 10 shifts the answer up by exactly 10 |
| P14 | the arms agree |

All 18,000 checks pass: `1000 cases: checksum
17686721, 18000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 200 random cases
of 10000 strains with times in `1..=10000` and
a split time in `1..=10000` from the LCG (seed
3506; per case the 10000 times are drawn
first, then the split time), folding every
answer into the checksum. Every implementation
prints `200 random cases: checksum 408264252`; that
sink was verified identical across the Kara,
Rust (including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for
every implementation; per case it draws 10000
times and then runs 9999 heap joins over them,
so the joins dominate. The Go mirror is
written but untested -- no Go toolchain on
this machine.

BENCHTAB

Measured by hand under the build lock
(load about 2.1--2.8, sibling work on
the same VM, so medians are soft), one warmup
then medians of 5 whole-process runs (Python
3): Kara 353 ms, Rust 325 ms
(301 ms overflow-checks), C 751 ms, Python
3.65 s. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no Go
toolchain.
