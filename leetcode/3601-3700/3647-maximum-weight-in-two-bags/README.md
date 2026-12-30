# 3647. Maximum Weight in Two Bags

You are given an integer array `weights`
and two integers `w1` and `w2` representing
the maximum capacities of two bags. Each
item may be placed in at most one bag such
that bag 1 holds at most `w1` total weight
and bag 2 holds at most `w2` total weight.
Return the maximum total weight that can
be packed into the two bags. (Premium
problem; statement, examples and
constraints verified against public
mirrors of the problem.)

```
weights = [1, 4, 3, 2], w1 = 5, w2 = 4 -> 9
weights = [3, 6, 4, 8], w1 = 9, w2 = 7 -> 15
weights = [5, 7], w1 = 2, w2 = 3 -> 0
```

In the first example bag 1 takes 3 and 2
(`3 + 2 = 5 <= w1`), bag 2 takes 4, and
the 1 stays unpacked, for a total of 9. In
the second bag 1 takes 8 and bag 2 takes
3 and 4 (`3 + 4 = 7 <= w2`), total 15. In
the third no weight fits in either bag, so
the answer is 0.

**Constraints:** `1 <= weights.length <=
100`, `1 <= weights[i] <= 100`,
`1 <= w1, w2 <= 300`. Each arm is
`fn max_weight(weights: ref Vec[i64], w1:
i64, w2: i64) -> i64` (the solution arm as
`Solution.max_weight`; the brute arm as
`max_weight_brute`).

The key observation is that the state is
genuinely two-dimensional: which load
pairs `(a, b)` the two bags can reach, or
equivalently the best total for each
capacity pair. It does not collapse to one
dimension. For a fixed bag-1 load, keeping
only the largest bag-2 load (or the
largest total) loses optima, because the
fuller bag 2 may refuse a later item that
the emptier one would have taken -- the
first example is already a counterexample:
the optimum 9 needs the state
`bag1 = 0, bag2 = 0` after the 1 is
skipped, which the state `bag2 = 1`
dominates in total but not in room, since
the 4 then fits neither bag alongside the
3 and 2. Greedy fails too: with weights
`[4, 4, 3, 2]` and capacities 5 and 5,
taking both 4s gives 8 while 3 + 2 in one
bag and 4 in the other gives 9. With both
capacities at most 300 the pair grid is at
most 301 x 301, so a DP over load pairs or
capacity pairs costs about `100 * 301 *
301`, roughly `9 * 10^6` cell visits at
the ceiling.

## Approaches

The star arm tracks reachable load pairs
in a flat `(w1 + 1) x (w2 + 1)` boolean
grid, starting from only `(0, 0)`; each
item extends every reachable pair `(a, b)`
to `(a + x, b)` and `(a, b + x)` when
those fit, with both loads scanned
downward so the update is in-place safe
(the targets have a strictly larger load
in one bag, so they were already scanned
as sources for this item and cannot chain
it twice), and the answer is the largest
`a + b` over reachable pairs. The Solution
arm instead tracks values: `f[j][k]` is
the best total packable into bags of
capacities `j` and `k`, updated per item
by scanning both capacities downward and
trying `f[j - x][k] + x` (item in bag 1)
and `f[j][k - x] + x` (item in bag 2),
with skipping the item as the value
already there; the answer is `f[w1][w2]`.
The brute arm is the literal definition:
recurse over the items branching on skip,
bag 1 if the room left allows, and bag 2
if the room left allows, taking the best
total over all `3^n` assignments. The
differential checks all three against an
independent oracle that keeps the explicit
set of reachable load pairs as encoded
integers `a * 512 + b`, expands it three
ways per item, sorts and dedups -- no grid
scan, no capacity table, no recursion.

| file | mechanism |
|---|---|
| `max_weight.kara` ★ | reachable load-pair grid: flat `Vec[bool]` of `(w1 + 1) * (w2 + 1)`, per item both loads scanned downward extending `(a, b)` to `(a + x, b)` / `(a, b + x)` in place, answer the largest reachable `a + b`; about `9 * 10^6` cell visits at the ceiling |
| `max_weight_solution.kara` | the Solution template's arm: capacity value table `f[j][k]` = best total for capacities `j`, `k`, per item both capacities scanned downward trying `f[j - x][k] + x` and `f[j][k - x] + x`, answer `f[w1][w2]`; same grid size, values instead of reachability |
| `max_weight_brute.kara` | literal definition: recursion over items branching skip / bag 1 / bag 2 against the remaining capacities, best total over all `3^n` assignments; infeasible at the 100-item ceiling, kept to at most 12 items here |
| `differential.kara` | the three arms against an independent oracle (explicit reachable-pair set encoded `a * 512 + b`, expanded three ways per item, sorted and deduped -- no downward grid scan, no capacity value table, no assignment recursion), twenty-two properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive small tuples (every 4-tuple of weights in 1..4 at capacities 5 and 4, every 5-tuple in 1..3 at 4 and 6), 30 medium random cases at 25 items with capacities up to 90 and large structured cases at the 300/300 ceiling (star and Solution arms; the brute arm's `3^25` assignments are infeasible there) |

Idiomatic probing notes. A flat
`Vec[bool]` from `Vec.filled` indexed by
`a * stride + b`, `(0..w + 1).rev()` for
the downward scans, weights passed as
`ref Vec[i64]`, a `Vec` literal passed
straight to a `ref Vec` parameter in the
harness, case generation filling a
`mut ref Vec[i64]` plus `mut ref i64`
capacities, `pairs.sort()` followed by a
dedup pass in the oracle, and the Solution
struct/impl wrapper were all probed with
`karac check` and runs and work as
written. One natural first attempt did not
survive contact with the examples, for
algorithmic rather than language reasons:
the one-dimensional `dp[a]` = largest
bag-2 load at bag-1 load `a`, updated from
a cloned layer (`dp.clone()`, which itself
works as written), answers 8 on the first
example instead of 9, for the dominance
reason above; the grid is the fix. No gaps
(classification: none).

All three arms print the same 3 lines. The
first line is the three examples (9, 15, 0)
plus extras, in order: a single item that
fits exactly (`[1]`, 1, 1) and one that
fits neither bag (`[2]`, 1, 1); an item
filling bag 1 exactly (`[10]`, 10, 1); the
greedy trap `[4, 4, 3, 2]` at 5 and 5;
everything packing exactly (`[1, 2, 3]` at
3 and 3, `[1, 2, 3, 4]` at 5 and 5); three
5s packing all 15 at capacities 10 and 5
but only 10 at 9 and 9; a heavy item plus
two light ones (`[100, 1, 1]`, 100, 2);
three 100s at the capacity ceiling
(`[100, 100, 100]`, 300, 300); four 7s at
14 and 13; `[2, 3, 7, 8]` packing all 20
at 10 and 10 but only 17 at 9 and 9; five
1s at 2 and 2; `[30, 40, 50]` at 60 and
60; and `[6, 10, 15]` at 15 and 15:
`9 15 0 1 0 10 9 6 10 15 10 102 300 21 20
17 4 90 25`; a big case folding the 125
constructed cases with `x`, `y` and `z`
each in 0..4 (12 items with weights
`1 + (11x + 7y + 5z + 13i + 3i^2) % 17`
for `i` in 0..12, capacities `w1 = 18 + 4x
+ 2y` and `w2 = 16 + 5z + y`, so the total
weight, about 108, far passes the combined
capacity, 34..82, while 12 items keep the
brute arm feasible) (`big case: checksum
759531825`); and 1000 random cases from
the LCG (seed `3647`: each case draws
`n = 1 + draw % 10` items, then `n` weights
`1 + draw % 15`, then `w1 = 1 + draw % 30`
and `w2 = 1 + draw % 30`, in that order, so
every arm including the brute arm stays
feasible; 15 of the 1000 answers are 0,
300 fill both bags exactly, and 679 leave
some weight unpacked) (`1000 random cases:
checksum 583626873`). Every checksum folds
an answer as `check = (check * 131 + ans)
% 1000000007`. `max_weight.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it keeps the explicit set of reachable
load pairs as encoded integers
`a * 512 + b` in a `Vec` (safe because
both loads stay at most 300 here, under
the 512 stride), and for each item expands
the set three ways -- skip, into bag 1,
into bag 2 -- then sorts and drops
duplicates, answering with the largest
`a + b` in the final set; no downward
grid scan, no capacity value table, and no
assignment recursion. Cases are the 1000
harness random cases (LCG seed `3647`, at
most 10 items so the brute arm stays
feasible), the 125 constructed cases, the
structured harness cases, exhaustive small
tuples (every 4-tuple of weights in 1..4
at capacities 5 and 4, and every 5-tuple
of weights in 1..3 at capacities 4 and 6,
all arms against the oracle), 30 medium
random cases continuing the same LCG past
the harness draws (25 items with weights
`1 + draw % 60`, then `w1 = 30 + draw %
61` and `w2 = 30 + draw % 61`; star and
Solution arms against the oracle, the
brute arm's `3^25` assignments being
infeasible), and large structured cases at
the capacity ceiling (100 items of weight
100 packing 600, 100 items of weight 1
packing 100, and 20 items of weight
`90 + (7i % 11)` packing 589 at capacities
300 and 290 and 398 at 200 and 200). The
checksum folds in each oracle answer as in
the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (where its `3^n` assignments are feasible) |
| P4 | the arms agree with each other |
| P5 | the examples, on all three arms: 9, 15, 0 |
| P6 | the answer is within the combined capacity `w1 + w2` |
| P7 | the answer is within the total weight |
| P8 | the answer is at least the best single item that fits either bag |
| P9 | a larger bag-1 capacity never packs less: `f(w1 + 1, w2) >= f(w1, w2)` |
| P10 | a larger bag-2 capacity never packs less: `f(w1, w2 + 1) >= f(w1, w2)` |
| P11 | swapping the bags changes nothing: `f(w2, w1) = f(w1, w2)` |
| P12 | reversing the item order changes nothing |
| P13 | an item too heavy for either bag (`w1 + w2 + 1`) changes nothing |
| P14 | the star arm is deterministic |
| P15 | each generated case is in the valid domain |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P18 | exhaustive small tuples: every 4-tuple of weights in 1..4 at capacities 5 and 4, every 5-tuple in 1..3 at 4 and 6, all arms against the oracle |
| P19 | 30 medium random cases at 25 items, capacities up to 90, star and Solution arms against the oracle, folding to a pinned checksum |
| P20 | large structured cases at the 300/300 ceiling against the oracle, answers pinned (600, 100, 589, 398) |
| P21 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P22 | the random answers cover the extremes: 15 pack nothing, 300 fill both bags exactly, 679 leave weight unpacked |

All 18,691 checks pass: `1000 cases:
checksum 583626873, 18691 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the star arm on 24 cases
generated in the loop: each case has 10
items with weights `70 + draw % 31` and
capacities `w1 = w2 = 300`, the capacity
ceiling, drawn from the LCG seeded `3647`
(`state = (state * 1103515245 + 12345) %
2147483648`, draw `state / 65536`),
continuing across cases. Ten heavy items
rather than 100 light ones: at 100 items
the subset sums are so dense that every
answer saturates at 600 and the sink stops
discriminating, while 10 items of weight
70..100 keep the grid at the full
301 x 301 ceiling (about `2.2 * 10^7` cell
visits over the 24 cases) and the answers
spread over 520..593, none of them full.
Generation is inside the timed region for
every implementation. The sink folds every
answer as `check = (check * 131 + ans) %
1000000007`. Every implementation prints
`24 cases: checksum 475849884`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The
Kara bench binary is built and measured by
the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.7-1.9, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 24 ms |
| Rust (`rustc -O`) | 35 ms |
| Rust (`rustc -O`, overflow-checks) | 36 ms |
| C (`clang -O3`) | 20 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.27 s |
