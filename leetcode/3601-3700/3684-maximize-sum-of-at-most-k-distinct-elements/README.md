# 3684. Maximize Sum of At Most K Distinct Elements

You are given a positive integer array `nums`
and an integer `k`. Choose at most `k` elements
from `nums` so that their sum is maximized, with
the chosen numbers all distinct. Return an array
containing the chosen numbers in strictly
descending order.

```
nums = [84, 93, 100, 77, 90], k = 3 -> [100, 93, 90]
nums = [84, 93, 100, 77, 93], k = 3 -> [100, 93, 84]
nums = [1, 1, 1, 2, 2, 2], k = 6 -> [2, 1]
```

In the first example the maximum sum is 283,
attained by choosing 93, 100 and 90. In the
second, 93 appears twice but can be chosen only
once, so the best three distinct values are 100,
93 and 84, summing to 277. In the third there
are only two distinct values, so both are
returned even though `k = 6` allows more.

This is a public (Easy) problem; the statement,
examples and constraints here follow the
LeetCode problem. The constraints are `1 <=
nums.length <= 100`, `1 <= nums[i] <= 10^9` and
`1 <= k <= nums.length`. Each arm is `fn
max_k_distinct(nums: ref Vec[i64], k: i64) ->
Vec[i64]` (the solution arm as
`Solution.max_k_distinct`; the brute arm as
`max_k_distinct_brute`). The arms also answer
the empty array and `k <= 0`, both outside the
constraints, with the empty array.

The whole problem is noticing that positivity
makes the choice greedy. Adding an element
always increases the sum, so take as many as
allowed; and among distinct values the largest
ones win, since swapping any chosen value for a
larger unchosen one only raises the sum. The
answer is therefore simply the `k` largest
distinct values in descending order, or every
distinct value when fewer than `k` exist. The
trap is only the distinctness: a repeated large
value still counts once, so `[84, 93, 100, 77,
93]` with `k = 3` cannot take 93 twice.

## Approaches

The star arm sorts once: `nums.sorted()` puts
duplicates side by side, `dedup()` collapses
each run to one copy, `reverse()` gives
descending order, and
`iter().take(k).cloned().collect()` keeps the
largest `k` -- or all of them when `k` exceeds
the distinct count. The Solution arm keeps only
the current best `k` instead: a `Set` remembers
which values have been seen so each distinct
value is offered once, and a `PriorityQueue` --
a min-heap, smallest on top -- holds the
survivors, popping its smallest whenever it
grows past `k`; draining it yields the survivors
smallest-first, so one `reverse()` finishes. The
brute arm maintains nothing: each round rescans
the whole array for the largest value strictly
below the one chosen last round, which is the
distinctness rule stated directly, until `k`
values are chosen or none remain. The
differential checks all three against an
independent oracle that neither sorts, heaps nor
selects: it counts each distinct value's rank
from the top -- how many distinct values are
greater -- and writes every value whose rank is
below `k` directly into that rank's slot of a
pre-sized output.

| file | mechanism |
|---|---|
| `max_k_distinct.kara` ★ | `nums.sorted()`, then `dedup()`, `reverse()` and `iter().take(k).cloned().collect()`; `O(n log n)` time, `O(n)` space |
| `max_k_distinct_solution.kara` | the Solution template's arm: distinct values offered once via a `Set[i64]` (`seen.insert(x)`), a bounded min-heap `PriorityQueue[i64]` of the best `k` (pop the smallest past `k`), drained and reversed; `O(n log k)` time, `O(n)` space |
| `max_k_distinct_brute.kara` | literal repeated selection: each round rescans for the largest value strictly below the last chosen, no sort and no heap; `O(n * k)` time, `O(k)` space |
| `differential.kara` | the three arms against an independent oracle (distinct-greater rank counting into a pre-sized output -- no sort, no heap, no selection), twenty-five properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `nums.sorted()` on a
`ref Vec[i64]`, `dedup()`, `reverse()` and
`iter().take(k).cloned().collect()` in the star
arm -- `take(0)` and `take(-1)` both answering
the empty array; `Set[i64]` with
`seen.insert(x)` returning whether the value was
new, and `PriorityQueue[i64]` with `push`,
`pop()` answering an `Option` and `len()` in the
Solution arm, where popping a fresh heap
confirmed the min-heap order (smallest first)
the bounded selection relies on, and discarding
the `Option` from the eviction `pop()` is
accepted; plain scans over `nums.iter()` with
boolean flags in the brute arm; and
`vals.contains(*x)`, `Vec.filled(kept, 0)` with
indexed slot writes, `nums.clone()` and
`all.sorted() == vals.sorted()` in the
differential were all probed with `karac check`
and runs and work as written. The `Set` is used
for membership only, never walked, so no output
depends on hash order. No gaps (classification:
none).

All three arms print the same 3 lines. The first
line is the three examples plus extras, each
case space-separated with cases separated by ` |
` (an empty answer as `[]`): the examples `[84,
93, 100, 77, 90]` and `[84, 93, 100, 77, 93]`
with `k = 3` and `[1, 1, 1, 2, 2, 2]` with `k =
6`; the empty array; a lone 7; three 5s with `k
= 2`; already descending and ascending runs;
duplicated 10s, 9s and an 8; the `10^9` bound
taken once; `k = 1` over repeated 3s and 1s; `k
= 0`, outside the constraints; four 4s; `k = 6`
over four distinct values; a descending run cut
at `k = 3`; interleaved large and small values;
three duplicated pairs plus a 5 with `k = 4`;
and `[2, 2, 1]` with `k = 3`: `100 93 90 | 100
93 84 | 2 1 | [] | 7 | 5 | 5 4 3 2 1 | 5 4 | 10
9 8 | 1000000000 1 | 3 | [] | 4 | 6 3 2 1 | 50
49 48 | 100 99 98 | 8 7 6 5 | 2 1`; a big case
of 200 deterministic cases, case `t` of length
`1 + t % 100` (reaching the constraint ceiling)
with element `i` equal to `1 + (37 * t + 53 * i)
% 50`, spanning `1..50` with frequent
duplicates, and `k = 1 + (7 * t) % n` (`big
case: checksum 142174030`); and 1000 random
cases from the LCG (seed `3684`: length uniform
in `1..20`, each element uniform in `1..10`, `k`
uniform in `1..n`, so duplicates are the norm --
813 cases contain a duplicate, 297 ask for more
elements than there are distinct values, 204
have `k = 1`, 162 have `k = n`, 47 are
singletons and 187 are all-distinct) (`1000
random cases: checksum 597872061`). Every
checksum folds each output element `x` in order
as `check = (check * 131 + x) % 1000000007`.
`max_k_distinct.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it lists the
distinct values by first occurrence, counts for
each how many distinct values are greater -- its
rank from the top -- and writes every value
whose rank is below `k` directly into that
rank's slot of a pre-sized output, so no
comparison ever moves a value past another -- no
sort as in the star arm, no bounded heap as in
the Solution arm, and no repeated selection as
in the brute arm. Cases are 1000 random cases
from the LCG (seed `3684`, the same generation
as the harness), the 200 deterministic big
cases, the structured harness cases, and
degenerate and out-of-constraint inputs (the
empty array, `k = 0`, `k = -1`, `k` far past the
distinct count, and values at the `10^9` bound).
The checksum folds each oracle output element as
in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | the length is the smaller of `k` and the distinct count |
| P7 | the output is strictly descending, so no value is chosen twice |
| P8 | every chosen value occurs in the input |
| P9 | no unchosen distinct value beats a chosen one (no improving swap) |
| P10 | the first element is the input maximum and the sum is at least length times the smallest chosen value |
| P11 | `k = 1` answers just the maximum |
| P12 | asking for every distinct value returns all of them, descending |
| P13 | a smaller `k` is a prefix of a larger `k` |
| P14 | reversing the input changes nothing |
| P15 | appending a duplicate of an existing value changes nothing |
| P16 | appending a new maximum puts it first, followed by the answer for `k - 1` |
| P17 | scaling by a positive factor scales the output element for element |
| P18 | shifting every value by a constant shifts the output element for element |
| P19 | the star arm is deterministic |
| P20 | each generated case is in the valid domain |
| P21 | the structured harness cases, all arms against the oracle |
| P22 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P23 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | duplicates, `k` past the distinct count, `k = 1`, `k = n`, singletons and all-distinct inputs all actually occur among the random cases (813, 297, 204, 162, 47 and 187) |

All 19,693 checks pass: `1000 cases: checksum
597872061, 19693 checks over 3 arms: 0
failures`. The checksum folds each oracle output
element as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000 cases
generated in the loop. The LCG seeded `3684`
(`state = (state * 1103515245 + 12345) %
2147483648`) continues across cases, and each
case is 100 elements -- the constraint ceiling
-- each element `state % 100 + 1` after one LCG
step, so values span `1..100` and duplicates are
frequent. Each case takes its 25 largest
distinct values in descending order (sort,
dedup, reverse, take 25); generation is inside
the timed region for every implementation. The
sink folds every output element `x` as `check =
(check * 131 + x) % 1000000007`. Every
implementation prints `20000 cases: checksum
171923080`; that sink was verified on the Kara
bench source (`karac check` and `karac
__mir-run`), the C mirror (`clang -O3`, `qsort`
with an in-place dedup, reverse and truncate
over a stack array) and the Python mirror. The
Kara bench binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac build
--release`); the Rust and Go mirrors are
untested, no Rust or Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.4-2.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 60 ms |
| Rust (`rustc -O`) | 66 ms |
| Rust (`rustc -O`, overflow-checks) | 67 ms |
| C (`clang -O3`) | 177 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.00 s |
