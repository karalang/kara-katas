# 3655. XOR After Range Multiplication Queries II

 You are given an integer array `nums`
of length `n` and a 2D integer array
`queries` of size `q`, where
`queries[i] = [li, ri, ki, vi]`. For
each query, apply the following
operations in order: set `idx = li`;
while `idx <= ri`, update `nums[idx] =
(nums[idx] * vi) % (10^9 + 7)` and set
`idx += ki`. Return the bitwise XOR of
all elements in `nums` after
processing all queries.

```
nums = [1,1,1], queries = [[0,2,1,4]] -> 4
nums = [2,3,1,5,4], queries = [[1,4,2,3],[0,2,1,2]] -> 31
nums = [798,364,542,363], queries = [[0,3,2,18],[2,2,1,16],[1,3,1,18],[2,2,4,3],[1,2,2,10],[0,2,4,6],[2,3,1,3],[2,3,2,19],[3,3,4,15],[3,3,3,16],[0,2,3,2],[0,1,3,18],[1,2,3,12],[1,3,1,3],[3,3,4,5],[3,3,1,8],[3,3,3,12]] -> 879399119
```

In the first example, the single query
multiplies every element by 4, giving
`[4,4,4]`, whose XOR is `4 ^ 4 ^ 4 =
4`. In the second, the first query
multiplies indices 1 and 3 by 3,
giving `[2,9,1,15,4]`, and the second
multiplies indices 0, 1 and 2 by 2,
giving `[4,18,2,15,4]`, whose XOR is
`4 ^ 18 ^ 2 ^ 15 ^ 4 = 31`. The third
example's seventeen queries wrap the
modulus repeatedly; its answer was
verified by literal simulation.

Statement, examples and constraints
were verified against public mirrors
of the problem (the LeetCode Wiki
mirror at leetcode.doocs.org for the
statement, the first two examples and
the constraints, and a dev.to write-up
for the third example, whose output
879399119 the brute arm reproduces);
the problem page on leetcode.com
itself was not read. No part of the
statement below is reconstructed from
memory.

**Constraints:** `1 <= n ==
nums.length <= 10^5`, `1 <= nums[i] <=
10^9`, `1 <= q == queries.length <=
10^5`, `queries[i] = [li, ri, ki,
vi]`, `0 <= li <= ri < n`, `1 <= ki <=
n`, `1 <= vi <= 10^5`. The product
before each modulo is at most `(10^9 +
6)^2` when a running factor meets a
value, far inside an `i64`, and every
final value is below `10^9 + 7 <
2^30`, so the XOR fits comfortably
too. Each arm is `fn
xor_after_queries(nums: ref Vec[i64],
queries: ref Vec[Vec[i64]]) -> i64`
(the solution arm as
`Solution.xor_after_queries`; the
brute arm as
`xor_after_queries_brute`). The arms
also answer the degenerate cases
outside the constraints: an empty
`nums` answers 0 and empty `queries`
answer the XOR of `nums` as given.

Unlike the "I" variant (kata 3653, `n,
q <= 10^3`), simulating every query
literally is quadratic here: `q =
10^5` queries with `k = 1` touch
`10^10` elements. The split is by
stride. With `bound = isqrt(n) + 1`, a
query with `k > bound` hits at most `n
/ bound` elements, so all such queries
together cost `O(q sqrt(n))` applied
directly. A query with `k <= bound`
lies on one residue chain `res = l %
k`; in chain positions `t = (idx -
res) / k` it is a range multiply, and
because the modulus is prime and `v`
is not a multiple of it, the range
multiply is two point events -- `v` at
the first hit, `v^-1` just past the
last -- with a prefix product along
the chain recovering every position's
factor. Multiplication modulo a prime
commutes, so batching the small-stride
factors and applying them after the
direct large-stride updates gives the
same final array; the brute arm, which
assumes none of this, is what checks
the licence.

## Approaches

 The star arm buckets the small-stride
events sparsely by `(k, res)` as `(t,
factor)` tuples in nested
`Vec[Vec[Vec[(i64, i64)]]]`, sorts
each nonempty bucket by chain
position, and sweeps each touched
chain once carrying the running prefix
product; chains no query touches cost
nothing. Large strides are applied in
place on a clone with the stepped
inclusive range `(l..=r).step_by(k)`,
and the final array is folded with XOR
via `iter().fold`. The Solution arm
keeps the same bound and the same
direct large-stride path, but batches
small strides densely: one difference
array of length `n` per distinct small
stride that occurs, allocated lazily,
with `v` written at `l` and `v^-1` at
the first chain position past the last
hit, then prefix-multiplied along the
stride (`diffs[k][i] *= diffs[k][i -
k]`) and multiplied into the array. No
events, no sorting, no residue
bookkeeping -- but `O(n)` work per
distinct small stride even if it
touches one chain. The brute arm is
the statement literally: `idx = l`, a
`while idx <= r` loop updating
`a[idx]` and stepping `idx += k`, then
an explicit XOR loop. The differential
checks all three against an
independent oracle that expands every
query into `(index, sequence,
multiplier)` events, sorts them by
index then sequence, and replays them
grouped by index.

| file | mechanism |
|---|---|
| `xor_after_queries.kara` ★ | sqrt decomposition on stride: `k > isqrt(n)+1` applied directly by stepped range; small `k` as sparse `(t, factor)` events bucketed by `(k, l % k)`, `v` at first hit and `v^-1` past last, sorted and swept per touched residue chain with a running prefix product; `O(q log MOD + touched-chain sweep + large-stride hits)`, `O(n + q)` space |
| `xor_after_queries_solution.kara` | the Solution template's arm: same bound and direct large-stride path, but small strides batched densely -- one lazily allocated length-`n` difference array per distinct small `k`, `v` at `l` and `v^-1` past the last hit, prefix-multiplied along the stride; `O(q log MOD + D n + large-stride hits)` for `D` distinct small strides |
| `xor_after_queries_brute.kara` | literal definition: `idx = l`, `while idx <= r` update and `idx += k`, then an explicit XOR loop; assumes no commutativity, no inverses |
| `differential.kara` | the three arms against an independent oracle (queries expanded to `(index, sequence, multiplier)` events, sorted, replayed grouped by index -- no residue buckets, no difference arrays, no per-query while loop), twenty-two properties in all, plus the structured harness cases, degenerate inputs, a formula case at the `n = q = 10^5` ceiling on the star and Solution arms, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `n.isqrt()`,
nested `Vec[Vec[Vec[(i64, i64)]]]`
event buckets with
`events[k][res].push((t, v))` and
`events[k][res].sort()` ordering the
tuples by chain position, a
`Vec[Vec[i64]]` of lazily allocated
rows with `diffs[k] = Vec.filled(n,
1)` and nested indexing assignment
`diffs[k][l] = ...`, destructuring a
borrowed query row with `for [l, r, k,
v] in queries`, a stepped inclusive
range `(l..=r).step_by(k)`,
`nums.clone()`, and `a.iter().fold(0,
|acc, x| acc ^ x)` were all probed
with `karac check` and runs and work
as written. No gaps (classification:
none).

All three arms print the same 3 lines.
The first line is the three examples
(4, 31, 879399119) plus extras, in
order: a single element with no
queries (5); a single multiplication
(42); multiplying by 1 changes nothing
(1); a step larger than the range hits
only `l` (19); a step of 2 over ones
(3); a step of 2 starting at index 1
(7); the same index hit twice (30);
the value and multiplier ceilings
wrapping modulo `1_000_000_007`
(999300007); a product wrapping to 1
(1); an even pair cancelling under XOR
(0); an odd triple leaving one copy
(15); two disjoint queries (162);
overlapping queries cancelling in
pairs (0); `k = n` hitting only the
first element (20); a single middle
index (202); the multiplier ceiling
alone (100000); repeated near-ceiling
multiplications wrapping twice
(1600552); the empty array (0); two
single-index queries at the ends
(128); two interleaved strides (184);
a ceiling pair cancelling after
wrapping (0); the same ceiling
multiplier three times (958000007);
sixteen ones where `k = 5` is the
bound itself (batched) and `k = 6` is
just above it (direct) (2); a small
stride ending exactly on its last hit
(109) and the same stride with `r` one
short of that hit, so the closing
inverse lands inside the array (3);
sixteen ones with a ceiling multiplier
on the `k = 4` chain starting at 3,
then a whole-array doubling (0); and a
zero element, which stays zero (15):
`4 31 879399119 5 42 1 19 3 7 30
999300007 1 0 15 162 0 20 202 100000
1600552 0 128 184 0 958000007 2 3 109
0 15`; a big case folding 200
deterministic cases on `n = 60` with
40 queries each, `nums[i] = 1 + (37i +
11t) % 1000` and query `j` having `l =
(5j + t) % 60`, `r = l + (7j + 3t) %
(60 - l)`, `k = 1 + (3j + t) % 12`
(the bound is 8, so both paths run),
`v = 1 + (13j + 7t) % 1000` for `t` in
`0..200` (`big case: checksum
428687689`); and 1000 random cases
from the LCG (seed `3655`: `n` uniform
in `1..40`, each value `1 + (draw *
32768 + draw) % 10^9` from two draws,
`q` uniform in `1..40`, `l` uniform in
`0..n-1`, `r` uniform in `l..n-1`, `k`
uniform in `1..n`, `v = 1 + (draw *
32768 + draw) % 100000` from two
draws; 935 of the 1000 cases contain a
small-stride query, 925 a large-stride
one, 860 both) (`1000 random cases:
checksum 64125222`). Every checksum
folds an answer as `check = (check *
131 + ans) % 1000000007`; answers are
never negative, so no offset is
needed. `xor_after_queries.py` mirrors
the ★ arm and its output is byte-
identical.

## Differential

 `differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no mechanism
with any arm: it expands every query
into `(index, sequence, multiplier)`
events, sorts the events by index then
sequence, and replays them grouped by
index onto a clone before folding with
XOR. No residue-chain buckets or
modular inverses as in the star arm,
no dense difference arrays as in the
Solution arm, and no literal per-query
while loop as in the brute arm; the
brute arm, which follows the statement
word for word, is what validates the
modelling -- in particular the
commutativity and inverse-event
batching -- against the statement, and
it agrees with the oracle on every
case. Cases are 1000 random cases from
the LCG (seed `3655`, the same
generation as the harness), the 200
deterministic big cases, the
structured harness cases, degenerate
inputs (empty array, no queries, a
multiply-by-1 pair, a zero element),
and a formula case at the `n = q =
100000` constraint ceiling answering
549064966 on the star and Solution
arms (every 1000th query has a small
stride 1..10, the rest strides
400..899 above the bound 317; the
brute arm and the oracle are for small
cases). The checksum folds in each
oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal-statement check) |
| P4 | the arms agree with each other |
| P5 | the examples, 4, 31 and 879399119 |
| P6 | the answer is in `0..2^30` |
| P7 | reversing the query order changes nothing (multiplication commutes) |
| P8 | appending a multiply-by-1 query over the whole array changes nothing |
| P9 | each generated case is in the valid domain |
| P10 | the star arm is deterministic |
| P11 | with no queries the answer is the XOR of `nums` as given |
| P12 | a single element under a single query is the plain modular product |
| P13 | a step larger than the range hits only `l`, like the single-index query |
| P14 | a step-1 query over the whole array splits into its two parity strides |
| P15 | the structured harness cases, all arms against the oracle |
| P16 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P17 | degenerate inputs against the oracle, and the `n = q = 100000` ceiling case at 549064966 on the star and Solution arms |
| P18 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P19 | the random cases actually exercise change and both stride paths (1000 changed, 935 with a small stride, 925 with a large stride, 860 with both) |
| P20 | splitting the first query into its first hit and the rest of its progression changes nothing |
| P21 | truncating `r` to the last hit of a progression changes nothing |
| P22 | doubling the array and replaying the queries shifted by `n` cancels the XOR to 0 |

All 16,715 checks pass: `1000 cases:
checksum 64125222, 16715 checks over 3
arms: 0 failures`. The checksum folds
in each oracle answer as in the
harness.

## Benchmarks

 The bench runs the ★ arm on 8 cases
generated in the loop. Each case has
`n = q = 12000`, drawn from the LCG
seeded `3655` (`state = (state *
1103515245 + 12345) % 2147483648`,
draw `state / 65536`), continuing
across cases. First `nums`, `1 + draw
% 1000000`. Then each query: `l`
uniform in `0..11999`, `r` uniform in
`l..11999`, `k` uniform in `1..64`, `v
= 1 + draw % 100000`, which the draw's
range caps at 32768. Every stride is
at or below the bound `isqrt(12000) +
1 = 110`, so this is the small-stride
batching workload the II variant
exists for: each query becomes two
residue-chain events (one a modular
inverse by Fermat) and the sweep
touches every chain of every stride
1..64. Generation is inside the timed
region for every implementation. The
sink folds every answer as `check =
(check * 131 + ans) % 1000000007`.
Every implementation prints `8 cases:
checksum 778562786`; that sink was
verified on the Kara bench source
(`karac check` and the compiled bench
binary), the Rust mirror (`rustc -O`,
and the overflow-checks twin), the C
mirror (`clang -O3`) and the Python
mirror. The Kara bench binary is built
and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.9, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 101 ms |
| Rust (`rustc -O`) | 92 ms |
| Rust (`rustc -O`, overflow-checks) | 96 ms |
| C (`clang -O3`) | 108 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 2.57 s |
