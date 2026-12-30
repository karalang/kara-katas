# 3653. XOR After Range Multiplication Queries I


You are given an integer array `nums`
of length `n` and a 2D integer array
`queries` of size `q`, where
`queries[i] = [li, ri, ki, vi]`. For
each query, apply the following
operations in order: set `idx = li`;
while `idx <= ri`, update
`nums[idx] = (nums[idx] * vi) %
(10^9 + 7)` and set `idx += ki`.
Return the bitwise XOR of all elements
in `nums` after processing all queries.

```
nums = [1,1,1], queries = [[0,2,1,4]] -> 4
nums = [2,3,1,5,4], queries = [[1,4,2,3],[0,2,1,2]] -> 31
```

In the first example, the single query
multiplies every element by 4, giving
`[4,4,4]`, whose XOR is `4 ^ 4 ^ 4 =
4`. In the second, the first query
multiplies indices 1 and 3 by 3, giving
`[2,9,1,15,4]`, and the second
multiplies indices 0, 1 and 2 by 2,
giving `[4,18,2,15,4]`, whose XOR is
`4 ^ 18 ^ 2 ^ 15 ^ 4 = 31`.

**Constraints:** `1 <= n ==
nums.length <= 10^3`, `1 <= nums[i] <=
10^9`, `1 <= q == queries.length <=
10^3`, `queries[i] = [li, ri, ki, vi]`,
`0 <= li <= ri < n`, `1 <= ki <= n`,
`1 <= vi <= 10^5`. The product before
each modulo is at most `(10^9 + 6) *
10^5`, far inside an `i64`, and every
final value is below `10^9 + 7 < 2^30`,
so the XOR fits comfortably too. Each
arm is `fn xor_after_queries(nums: ref
Vec[i64], queries: ref Vec[Vec[i64]])
-> i64` (the solution arm as
`Solution.xor_after_queries`; the brute
arm as `xor_after_queries_brute`). The
arms also answer the degenerate cases
outside the constraints: an empty
`nums` answers 0 and empty `queries`
answer the XOR of `nums` as given.

The constraints are the whole story:
with `n, q <= 10^3` a query hits at
most `n` elements, so simulating every
query literally costs at most `10^6`
modular multiplications -- the
statement's own hint is brute force.
(The harder "II" variant raises both
bounds to `10^5`, where stride-aware
batching starts to matter; here it
would be pure overhead.) One fact does
do quiet work in the arms below:
multiplication modulo a prime
commutes, so the final value at each
index is `nums[i]` times the product
of `v` over exactly the queries whose
progression contains `i`, in any order.
That is what licenses the Solution
arm's transposed accumulation and the
differential's order-reversal property,
and the brute arm -- which assumes none
of it -- is what checks the licence.

## Approaches


The star arm simulates in place on a
clone: each query row is destructured
as `[l, r, k, v]`, its progression is
walked with the stepped inclusive range
`(l..=r).step_by(k)`, every hit is
multiplied modulo `1_000_000_007`, and
the final array is folded with XOR via
`iter().fold`. The Solution arm never
mutates an array and never walks a
progression: indices form the outer
loop and queries the inner loop, each
membership test is arithmetic (`i` in
`[l, r]` and `(i - l) % k == 0`), one
factor per index is accumulated and
multiplied in once at the end; it pays
`O(n q)` membership tests even when
strides are wide and few elements are
actually hit. The brute arm is the
statement literally: `idx = l`, a
`while idx <= r` loop updating
`a[idx]` and stepping `idx += k`, then
an explicit XOR loop. The differential
checks all three against an independent
oracle that expands every query into
`(index, sequence, multiplier)` events,
sorts them by index then sequence, and
replays them grouped by index.

| file | mechanism |
|---|---|
| `xor_after_queries.kara` ★ | in-place simulation on a clone, query rows destructured, stepped inclusive range `(l..=r).step_by(k)`, XOR by `iter().fold`; `O(total hits + n)` |
| `xor_after_queries_solution.kara` | the Solution template's arm: transposed per-index factor accumulation, arithmetic membership test `(i - l) % k == 0`, one multiply per index at the end, no array mutated; `O(n q)` |
| `xor_after_queries_brute.kara` | literal definition: `idx = l`, `while idx <= r` update and `idx += k`, then an explicit XOR loop; assumes no commutativity |
| `differential.kara` | the three arms against an independent oracle (queries expanded to `(index, sequence, multiplier)` events, sorted, replayed grouped by index -- no stepped range, no factor accumulation, no per-query while loop), twenty-two properties in all, plus the structured harness cases, degenerate inputs, a case at the `n = q = 1000` ceiling, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `nums.clone()`,
destructuring a borrowed query row with
`for [l, r, k, v] in queries`, a stepped
inclusive range `(l..=r).step_by(k)`,
`a.iter().fold(0, |acc, x| acc ^ x)`,
`events.sort()` ordering
`(i64, i64, i64)` tuples
lexicographically, and `q.clone()` on a
borrowed row were all probed with
`karac check` and runs and work as
written. One natural first attempt did
not: binding a row by index,
`let q = queries[seq]`, is rejected
with `E_INDEX_MOVE_NON_COPY` (a
`Vec[i64]` is not `Copy`); the
diagnostic itself names the fix and
`let q = ref queries[seq]` works as
written. That is the ownership model
working as designed with a precise
diagnostic, not a language gap
(classification: none).

All three arms print the same 3 lines.
The first line is the two examples (4,
31) plus extras, in order: a single
element with no queries (5); a single
multiplication (42); multiplying by 1
changes nothing (1); a step larger than
the range hits only `l` (19); a step of
2 over ones (3); a step of 2 starting
at index 1 (7); the same index hit
twice (30); the value and multiplier
ceilings wrapping modulo `1_000_000_007`
(999300007); a product wrapping to 1
(1); an even pair cancelling under XOR
(0); an odd triple leaving one copy
(15); two disjoint queries (162);
overlapping queries cancelling in pairs
(0); `k = n` hitting only the first
element (20); a single middle index
(202); the multiplier ceiling alone
(100000); repeated near-ceiling
multiplications wrapping twice
(1600552); the empty array (0); two
single-index queries at the ends (128);
two interleaved strides (184); a
ceiling pair cancelling after wrapping
(0); and the same ceiling multiplier
three times (958000007):
`4 31 5 42 1 19 3 7 30 999300007 1 0 15
162 0 20 202 100000 1600552 0 128 184 0
958000007`; a big case folding 200
deterministic cases on `n = 12` with 15
queries each, `nums[i] = 1 + (37i +
11t) % 1000` and query `j` having `l =
(5j + t) % 12`, `r = l + (7j + t) %
(12 - l)`, `k = 1 + (3j + t) % 5`, `v =
1 + (13j + 7t) % 100` for `t` in
`0..200` (`big case: checksum
169066463`); and 1000 random cases from
the LCG (seed `3653`: `n` uniform in
`1..12`, `nums` uniform in `1..10^9`,
`q` uniform in `1..12`, `l` uniform in
`0..n-1`, `r` uniform in `l..n-1`, `k`
uniform in `1..n`, `v` uniform in
`1..100000`) (`1000 random cases:
checksum 411613092`). Every checksum
folds an answer as `check = (check *
131 + ans) % 1000000007`; answers are
never negative, so no offset is needed.
`xor_after_queries.py` mirrors the ★
arm and its output is byte-identical.

## Differential


`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: it expands every query into
`(index, sequence, multiplier)` events,
sorts the events by index then
sequence, and replays them grouped by
index onto a clone before folding with
XOR. No stepped range as in the star
arm, no transposed factor accumulation
as in the Solution arm, and no literal
per-query while loop as in the brute
arm; the brute arm, which follows the
statement word for word, is what
validates the modelling -- in
particular the commutativity the other
mechanisms rely on -- against the
statement, and it agrees with the
oracle on every case. Cases are 1000
random cases from the LCG (seed `3653`,
the same generation as the harness),
the 200 deterministic big cases, the
structured harness cases, degenerate
inputs (empty array, no queries, a
multiply-by-1 pair), and a formula case
at the `n = q = 1000` constraint
ceiling answering 495113009 on all
arms and the oracle. The checksum folds
in each oracle answer as in the
harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal-statement check) |
| P4 | the arms agree with each other |
| P5 | the examples, 4 and 31 |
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
| P17 | degenerate inputs against the oracle, and the `n = q = 1000` ceiling case at 495113009 on all arms and the oracle |
| P18 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P19 | the random cases actually exercise change, unit steps and wider strides (1000, 617 and 889 of 1000) |
| P20 | no final value is 0 or at the modulus (positive inputs and multipliers below the prime modulus) |
| P21 | extending `r` past the last hit of a progression changes nothing |
| P22 | doubling the array and replaying the queries shifted by `n` cancels the XOR to 0 |

All 16,693 checks pass: `1000 cases:
checksum 411613092, 16693 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks


The bench runs the ★ arm on 120 cases
generated in the loop. Each case has
`n = 1000` and `q = 1000`, both at the
constraint ceiling, drawn from the LCG
seeded `3653` (`state = (state *
1103515245 + 12345) % 2147483648`, draw
`state / 65536`), continuing across
cases. First `nums`, uniform in
`1..10^9`. Then each query: `l` uniform
in `0..999`, `r` uniform in `l..999`,
`k` uniform in `1..16` (narrow strides,
so a query hits a few dozen elements on
average and the simulation does real
work rather than skimming), `v` uniform
in `1..100000`. Generation is inside
the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 + ans)
% 1000000007`. Every implementation
prints `120 cases: checksum
257852743`; that sink was verified on
the Kara bench source (`karac check`
and `karac __mir-run`), the Rust mirror
(`rustc -O`, and the overflow-checks
twin), the C mirror (`clang -O3`) and
the Python mirror. The Kara bench
binary is built and measured by the
coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.4, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 28 ms |
| Rust (`rustc -O`) | 23 ms |
| Rust (`rustc -O`, overflow-checks) | 21 ms |
| C (`clang -O3`) | 22 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.16 s |
