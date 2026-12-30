# 3682. Minimum Index Sum of Common Elements


You are given two integer arrays `nums1`
and `nums2`, both of the same length `n`.
A pair of indices `(i, j)` is a **good
pair** if `nums1[i] == nums2[j]`. Return
the **minimum index sum** `i + j` among
all good pairs, or `-1` if no such pair
exists.

```
nums1 = [3, 2, 1], nums2 = [1, 3, 1] -> 1
nums1 = [5, 1, 2], nums2 = [2, 1, 3] -> 2
nums1 = [6, 4], nums2 = [7, 8] -> -1
```

In the first example the common elements
are 1 and 3: 3 sits at `[i, j] = [0, 1]`
for a sum of 1, and 1 at `[2, 0]` for a
sum of 2, so the minimum is 1. In the
second, 1 gives `[1, 1]` and 2 gives
`[2, 0]`, both summing to 2. In the third
the arrays share no element, so the answer
is -1.

This is a premium (Medium) problem; the
statement, examples and constraints here
follow the LeetCode problem as briefed for
this kata. The constraints are `1 <=
nums1.length == nums2.length <= 10^5` and
`-10^5 <= nums1[i], nums2[i] <= 10^5`.
Each arm is `fn minimum_sum(nums1: ref
Vec[i64], nums2: ref Vec[i64]) -> i64`
(the solution arm as
`Solution.minimum_sum`; the brute arm as
`minimum_sum_brute`). The arms also answer
the empty pair, outside the constraints,
with -1.

The whole problem is noticing that only
first occurrences matter. For a value that
appears in both arrays, pairing any index
in `nums1` with a later occurrence in
`nums2` only makes the sum larger, so each
common value contributes exactly one
candidate per `nums1` index: `i` plus the
value's first index in `nums2`. The traps
are the duplicates -- recording the *last*
occurrence instead of the first quietly
inflates some answers -- and the disjoint
case, where no candidate is ever formed
and the answer is -1 rather than 0.

## Approaches


The star arm records each value's first
index in `nums2` in a `Map`, then scans
`nums1` once, looking each value up and
keeping the smallest `i + j` in an
`Option` that stays `None` exactly when
the arrays are disjoint. The Solution arm
sorts `nums2`'s `(value, index)` pairs --
lexicographic order puts each value's
smallest index first among its copies --
and binary-searches for the leftmost copy
of each `nums1` value, trading hashing for
a sort. The brute arm compares every pair
`(i, j)` and keeps the smallest sum over
the equal pairs, with no first-occurrence
shortcut at all. The differential checks
all three against an independent oracle
that walks the anti-diagonals `i + j = s`
in increasing `s` and returns the first
diagonal holding an equal pair.

| file | mechanism |
|---|---|
| `minimum_sum.kara` ★ | first-index `Map` over `nums2`, one lookup scan over `nums1`, best sum in an `Option`; expected `O(n)` time, `O(n)` space |
| `minimum_sum_solution.kara` | the Solution template's arm: sort `nums2`'s `(value, index)` pairs and binary-search the leftmost copy of each `nums1` value; `O(n log n)` time, `O(n)` space |
| `minimum_sum_brute.kara` | literal grid: compare every pair `(i, j)`, keep the smallest sum over equal pairs; `O(n^2)` time, `O(1)` space |
| `differential.kara` | the three arms against an independent oracle (anti-diagonals `i + j = s` in increasing `s`, first diagonal with an equal pair wins -- no `Map`, no sort, no full grid), twenty-six properties in all, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes.
`iter().enumerate()` yielding `i64`
indices, `Map[i64, i64]` with
`contains_key` and `if let Some(j) =
first.get(*x)`, `Option[i64]` with
`unwrap_or` and `i64.min` in the star arm,
`Vec[(i64, i64)]` with `pairs.sort()`
ordering tuples lexicographically and
`pairs[mid].0` / `.1` field access in the
Solution arm's hand-written lower-bound
search, nested `enumerate` loops in the
brute arm, and clamped diagonal bounds,
`Vec.filled(n, 7)` and clone-and-push /
prepend-by-construction helpers in the
differential were all probed with `karac
check` and runs and work as written. No
gaps (classification: none).

All three arms print the same 3 lines. The
first line is the three examples plus
extras, space-separated: the examples
`[3, 2, 1] / [1, 3, 1]`, `[5, 1, 2] / [2,
1, 3]` and `[6, 4] / [7, 8]`; the empty
pair and a lone 7 against itself, then
against 8; `[1, 2, 3] / [2, 4, 1]`;
duplicates in `nums2`, where only the
first 5 counts, and duplicates in `nums1`;
the value ceilings 100000 and -100000
swapped; `[0, -1, 1]` reversed, every
common value summing to 2; four 4s against
themselves; disjoint negatives; a common
value only at the last index of both; a
common value first in `nums2` and last in
`nums1`; `[2, 1] / [1, 2]` tied at 1;
`[10, 20, 30]` reversed, the middle value
winning; a lone common value in the
middle; and `[8, 1, 2] / [1, 8, 8]`, where
the first 8 in `nums2` is not the winner:
`1 2 -1 -1 0 -1 1 2 2 1 2 0 -1 6 3 1 2 2
1`; a big case of 200 deterministic cases,
case `t` of length `6 + t % 7` with
`nums1[i] = (37 * i + 11 * t) % 11 - 5` and
`nums2[i] = (53 * i + 7 * t + 2) % 11 - 5`
-- 18 cases answer 0 and 182 answer more,
none answer -1 (`big case: checksum
251874573`); and 1000 random cases from
the LCG (seed `3682`: length uniform in
`1..12`, a spread uniform in `1..5`, each
element of both arrays uniform in
`-spread..spread` -- 142 cases answer -1,
181 answer 0, 677 answer more, 75 have
length 1, 82 have length 12, and 220 draw
from spread 1) (`1000 random cases:
checksum 843834491`). Every checksum folds
each answer as `check = (check * 131 + ans
+ 1) % 1000000007`, so the -1 answer folds
as 0. `minimum_sum.py` mirrors the ★ arm
and its output is byte-identical.

## Differential


`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it builds no first-index `Map` as in the
star arm, sorts no pairs as in the
Solution arm, and compares no full grid of
pairs as in the brute arm. Instead it
walks the anti-diagonals `i + j = s` in
increasing `s` and returns the first `s`
on which some pair is equal, or -1 when
no diagonal holds an equal pair -- the
answer read straight off the definition
of minimum. Cases are 1000 random cases
from the LCG (seed `3682`, the same
generation as the harness), the 200
deterministic big cases, the structured
harness cases, and degenerate and
boundary inputs (the empty pair, and the
value ceilings `100000` and `-100000`).
The checksum folds each oracle answer as
in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples |
| P6 | the answer is -1 or a real index sum, `0..2n - 2` |
| P7 | -1 exactly when the arrays are disjoint |
| P8 | a non-negative answer is attained by some good pair |
| P9 | no good pair sums to less than the answer |
| P10 | swapping the arrays leaves the answer unchanged |
| P11 | shifting every value in both arrays by +1000 leaves the answer unchanged |
| P12 | negating every value in both arrays leaves the answer unchanged |
| P13 | appending a brand-new value to each array, different in the two, leaves the answer unchanged |
| P14 | prepending brand-new different values grows a real answer by 2 and keeps -1 |
| P15 | appending the same brand-new value to both only wins when there was no good pair, answering `2n` |
| P16 | prepending the same brand-new value to both answers 0 |
| P17 | doubling both arrays by concatenation leaves the answer unchanged |
| P18 | an array against itself answers 0 |
| P19 | shifting only `nums2` by +100, clear of `nums1`'s range, answers -1 |
| P20 | all-same arrays answer 0 when the values agree and -1 when they do not |
| P21 | the star arm is deterministic |
| P22 | each generated case is in the valid domain (`1 <= n <= 12`, equal lengths, `1 <= spread <= 5`, elements in `-spread..spread`) |
| P23 | the structured harness cases, all arms against the oracle |
| P24 | degenerate and boundary inputs, all arms against the oracle |
| P25 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P26 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum, and -1, 0 and positive answers, length 1 and 12, and spread-1 draws all actually occur among the random cases (142, 181, 677, 75, 82 and 220) |

All 22,687 checks pass: `1000 cases:
checksum 843834491, 22687 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks


The bench runs the ★ arm on 20 cases
generated in the loop. Each case is two
arrays of 100000 -- the length ceiling --
drawn from the 20001 values
-10000..10000 by the LCG seeded `3682`
(`state = (state * 1103515245 + 12345) %
2147483648`, continuing across cases and
across the two arrays, one step per
element giving `(state / 65536) % 20001 -
10000`). About 19900 distinct values land
in `nums2`'s first-index `Map` and nearly
every `nums1` element finds its value
there, so both the `Map` build and the
lookup scan run hot; the answers land
between 38 and 299. Each case runs the
full star arm, the first-index `Map` build
plus the lookup scan; generation is inside
the timed region for every implementation.
The sink folds every answer as `check =
(check * 131 + ans + 1) % 1000000007`.
Every implementation prints `20 cases:
checksum 693462202`; that sink was
verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust
mirror (`rustc -O`, and the overflow-
checks twin), the C mirror (`clang -O3`,
with the first indices in a small
open-addressing table and the two arrays
in flat static arrays where the other
mirrors allocate per case) and the Python
mirror. The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`,
builds with `karac build --release`); the
Go mirror is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.4-2.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 204 ms |
| Rust (`rustc -O`) | 167 ms |
| Rust (`rustc -O`, overflow-checks) | 162 ms |
| C (`clang -O3`) | 44 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 2.83 s |
