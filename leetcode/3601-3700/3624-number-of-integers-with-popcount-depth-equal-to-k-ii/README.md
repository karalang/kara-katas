# 3624. Number of Integers With
Popcount-Depth Equal to K II

You are given an integer array `nums`
and a 2D integer array `queries`. For a
positive integer `x`, replace it
repeatedly by `popcount(x)`, the number
of set bits in its binary
representation; the popcount-depth of
`x` is the smallest `d >= 0` at which
the value reaches 1, so `depth(1) = 0`,
`depth(2) = 1`, `depth(3) = 2`,
`depth(7) = 3` and `depth(127) = 4`.
Each query is one of two types: `[1, l,
r, k]` asks how many elements of
`nums[l..r]` currently have
popcount-depth exactly `k`, and `[2,
idx, val]` sets `nums[idx] = val`.
Return the answers to the type-1 queries
in order.

```
[2,4], [[1,0,1,1],[2,1,1],
  [1,0,1,0]] = [2,1]
[3,5,6], [[1,0,2,2],[2,1,4],
  [1,1,2,1],[1,0,1,0]] = [3,1,0]
[1,2], [[1,0,1,1],[2,0,3],
  [1,0,0,1],[1,0,0,2]] = [1,0,1]
```

In the first example both 2 and 4 have
depth 1; after setting `nums[1] = 1`
only that element has depth 0. In the
second, 3, 5 and 6 all have popcount 2
and depth 2; after `nums[1] = 4` the
range `[1, 2]` holds one depth-1
element, and no element has depth 0. In
the third, one of `[1, 2]` has depth 1;
after `nums[0] = 3` that element has
depth 2 instead.

**Constraints:** `1 <= nums.length <=
10^5`, `1 <= queries.length <= 10^5`, `1
<= nums[i] <= 10^15`, `0 <= l <= r <
nums.length`, `0 <= k <= 5`, `0 <= idx <
nums.length`, `1 <= val <= 10^15`. Each
arm is `fn popcount_depth_ii(nums: ref
Vec[i64], queries: ref Vec[Vec[i64]]) ->
Vec[i64]` (the solution arm as
`Solution.popcount_depth_ii`; the brute
arm as `popcount_depth_ii_brute`). Rows
outside the constraints are handled the
same in every arm: a type-1 row that is
not exactly `[1, l, r, k]`, a type-2 row
that is not exactly `[2, idx, val]` and
an unknown type are ignored; a type-1
row with `k` outside `0..5` or a range
outside the array answers 0; an update
outside the array is ignored; a value
`<= 0` has depth -1 and is counted at no
`k`.

## Approaches

Depth is a property of the value alone,
and under the constraints it takes only
the values 0..4: `x <= 10^15 < 2^50` has
popcount at most 50, `depth(50) = 3` via
50 -> 3 -> 2 -> 1, so `depth(x) <= 4`
and `k = 5` always answers 0, though
every arm still keeps a slot for it. The
problem is therefore a dynamic frequency
problem over six depth classes:
maintain, under point updates, how many
positions in any range currently hold
each depth. The star arm keeps one
Fenwick tree per depth 0..5 over the
positions, all six in one flat
`Vec[i64]` of `6 * (n + 2)`, built in
linear time by seeding each position and
propagating each cell to its parent `i +
(i & -i)`; a range count is `prefix(r) -
prefix(l - 1)` on tree `k`, and an
update moves one unit between two trees
when the depth actually changes, so each
query and update costs `O(log n)` cell
steps. Depth there is iterated
`count_ones`. The Solution arm instead
cuts the array into blocks of about
`sqrt(n)` positions with six counters
per block: a range count scans the at
most two partial blocks and reads the
counters of the whole blocks between
them, an update adjusts two counters in
one block, and depth is computed by
clearing the lowest set bit, `t & (t -
1)` -- `O(sqrt n)` per query, `O(1)` per
update, no lowbit arithmetic. The brute
arm is the literal definition: it keeps
a plain copy of the array and, for every
type-1 query, walks the range
recomputing each element's depth from
scratch by counting set bits through
repeated halving, caching nothing --
`O((r - l + 1) log max)` per query,
hopeless at the `10^5` ceilings. The
differential checks all three against an
independent oracle that histograms each
queried range by popcount and sums the
bins whose popcount `c` has `depth(c) =
k - 1` from a fixed table, sharing no
mechanism with any arm.

| file | mechanism |
|---|---|
| `popcount_depth_ii.kara` ★ | one Fenwick tree per depth 0..5 in a flat `Vec[i64]`, linear-time build by parent propagation, range count as `prefix(r) - prefix(l - 1)`, update moves one unit between trees on a depth change, depth by iterated `count_ones`; `O(log n)` per query and update, `O(n)` space |
| `popcount_depth_ii_solution.kara` | the Solution template's arm: sqrt decomposition, blocks of about `sqrt(n)` with six depth counters each, partial blocks scanned and whole blocks read from counters, depth by clearing the lowest set bit `t & (t - 1)`; `O(sqrt n)` per query, `O(1)` per update, `O(n)` space |
| `popcount_depth_ii_brute.kara` | literal definition: plain array copy, every type-1 query walks the range recomputing each depth from scratch by halving (`t % 2`, `t /= 2`), nothing cached; `O((r - l + 1) log max)` per query, `O(n)` space for the copy |
| `differential.kara` | the three arms against an independent oracle (histogram the range by popcount, sum bins with `depth(c) = k - 1` from a fixed table -- no Fenwick tree, no blocks, no per-element depth iteration), twenty-two properties in all, plus the structured harness cases, the ten constructed big configurations, exhaustive length-3 and single-update sweeps, and constraint-scale cases (star and Solution only, against closed-form values) |

Idiomatic probing notes.
`x.count_ones()` for popcount, `i & -i`
for the Fenwick lowbit, `Vec.filled` for
the flat trees and block counters, a
`(Vec[i64], Vec[Vec[i64]])` tuple
returned from the case generators and
destructured at the call site, Vec
equality for answer lists in the
differential, `t & (t - 1)` bit
clearing, integer division and modulo
for block indices, and `nums.clone()`
for the brute arm's mutable copy were
all probed with `karac check` and runs
and work as written. No gaps
(classification: none).

All three arms print the same 3 lines.
The first line is the answers of the
three examples above (`2,1`, `3,1,0`,
`1,0,1`) plus extras, in order: a single
1 asked at every `k` in 0..5; a single
127 (depth 4) updated to 1; no elements;
no queries; only updates; one element of
each depth 0..4 asked at every `k`, plus
a subrange; no-op and repeated updates
of one index; queries and updates at
both boundary indices; values at the
`10^15` ceiling and `2^49`; malformed
rows (wrong length, unknown type, `k =
9`, `l > r`, an out-of-range update);
depth-4 values asked at `k = 5`; and
powers of two. Answers print
comma-separated per case, cases
space-separated, an empty answer list as
`-`: `2,1 3,1,0 1,0,1 1,0,0,0,0,0
0,1,0,1,0 0 - - 1,1,1,1,1,0,1,1
3,3,2,1,1 1,1,2,1,4,1 2,1,0,1,0 0,0,1,1
0,3,2,1 1,5,0`. Then a big case: ten
constructed configurations `t = 1..10`
with `n = 10 * t` elements drawn from a
twelve-value pool of depths 0..4
(`pool[(i * t) % 12]`) and `20 * t`
queries, every third an update, the rest
range counts with `l` and `r` from
modular strides, folding every answer
(`big case: checksum 696394620`). And
1000 random cases from the LCG (seed
`3624`: `n` uniform in 1..12, values
from the same pool, 1..24 queries, one
in three an update, the rest range
counts with `l <= r` and `k` in 0..5),
folding every answer in order (`1000
random cases: checksum 457708530`).
Every checksum folds an answer as `check
= (check * 131 + got) % 1000000007`.
`popcount_depth_ii.py` mirrors the ★ arm
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it keeps a plain copy of the array,
and for a type-1 query it histograms the
range by popcount -- counting the ones
(depth 0) separately and binning every
other value by `count_ones` -- then sums
the bins whose popcount `c` has
`depth(c) = k - 1`, read from a fixed
table of `depth(c)` for `c` in 0..63,
since `depth(x) = 1 +
depth(popcount(x))` for `x > 1`. No
Fenwick tree, no blocks, no per-element
depth iteration. Cases are 1000 random
cases from the LCG (seed `3624`, the
same generation as the harness), the ten
constructed big configurations, the
structured harness cases, exhaustive
sweeps of every length-3 array over `[1,
2, 3, 7]` under a fixed script and every
single update of `[1, 2, 3, 7, 127]`
asked at every `k`, and constraint-scale
cases at `n = 100000` where only the
star and Solution arms run against
closed-form values (all ones with one
update to 127, alternating 1 and 2 with
one update to 3, all 127 asked at `k =
4` and `k = 5`, and 5000 full-range
queries over all twos; the brute arm and
the oracle would scan `10^5` elements
per query there).

| | property |
|---|---|
| P1 | the star arm's answers agree with the oracle |
| P2 | the Solution arm's answers agree with the oracle |
| P3 | the brute arm's answers agree with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `[2, 1]`, `[3, 1, 0]` and `[1, 0, 1]`, on the star arm |
| P6 | one answer per type-1 query, each between 0 and `n` |
| P7 | the full-range counts over `k = 0..5` sum to `n`, and `k = 5` alone is 0 |
| P8 | the star arm is deterministic |
| P9 | reversing the array and mirroring every index changes no answer |
| P10 | appending a 1 leaves the original queries' answers unchanged |
| P11 | that appended 1 is exactly one more depth-0 element on the full range |
| P12 | each generated case is in the valid domain: values in range, query shapes, indices and `k` in range |
| P13 | the structured harness cases, all arms against the oracle |
| P14 | the ten constructed big configurations, all arms against the oracle, folding to the harness big checksum |
| P15 | exhaustive: every length-3 array over `[1, 2, 3, 7]` under a fixed script, all three arms against the oracle |
| P16 | exhaustive: every single update of `[1, 2, 3, 7, 127]` to six values, asked at every `k`, all three arms against the oracle |
| P17 | constraint scale at `n = 100000`: all ones with one update to 127, alternating 1 and 2 with one update to 3, all 127 at `k = 4` and `k = 5`, and 5000 full-range queries over all twos, at their closed-form values (star and Solution only) |
| P18 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P19 | zero, positive and above-one answers all actually occur among the random cases |
| P20 | prepending a no-op update changes no answer |
| P21 | a full-range count splits additively at the midpoint |
| P22 | replacing the head by a different value of the same depth changes no answer |

All 14,332 checks pass: `1000 cases:
checksum 457708530, 14332 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 3 cases,
each with `n = 100000` elements and `q =
100000` queries (both constraint
ceilings) generated in the loop from the
LCG seeded `3624` (`state = (state *
1103515245 + 12345) % 2147483648`, draw
`state / 65536`), continuing across
cases. Each element is `pool[draw % 12]`
for the twelve-value pool of depths 0..4
used in the harness. Each query draws
`kind = draw % 3`: kind 2 is an update
`[2, draw % n, pool[draw % 12]]`;
otherwise a range count `[1, l, r, draw
% 6]` with `l` and `r` two draws modulo
`n`, swapped into order. Generation is
inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + got) %
1000000007`. Every implementation prints
`3 cases: checksum 242435102`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`cc
-O2` and `clang -O3`) and the Python
mirror. The Kara bench binary is built
and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians
2026-12-29 (warmup + median of 5,
Python median of 3; KARAC_AUTO_PAR=0;
VM load ~1.2-1.6, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 56 ms |
| Rust (`rustc -O`) | 70 ms |
| Rust (`rustc -O`, overflow-checks) | 73 ms |
| C (`clang -O3`) | 37 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.78 s |
