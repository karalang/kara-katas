# 3670. Maximum Product of Two Integers With No Common Bits

Given an integer array `nums`, find two
distinct indices `i` and `j` such that
`nums[i]` and `nums[j]` share no common
set bits in their binary representations
and the product `nums[i] * nums[j]` is
maximized. Return that maximum product,
or 0 if no such pair exists.

```
nums = [1, 2, 3, 4, 5, 6, 7] -> 12
nums = [5, 6, 4] -> 0
nums = [64, 8, 32] -> 2048
```

In the first example the best pair is 3
(`011`) and 4 (`100`), with product 12.
In the second every pair shares a set bit,
so the answer is 0. In the third no pair
shares a bit, so the answer is the product
of the two largest elements, `64 * 32 =
2048`. The constraints are `2 <=
nums.length <= 10^5` and `1 <= nums[i] <=
10^6`. Each arm is `fn
max_product_no_common_bits(nums: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.max_product_no_common_bits`; the
brute arm as
`max_product_no_common_bits_brute`). The
arms also answer the empty array, a
singleton and inputs containing 0, outside
the constraints, with 0 or the best
non-negative product, and the answer is
i64 because products reach `10^12`.

The length ceiling is what makes the
problem: at `n = 10^5` there are about
`5 * 10^9` index pairs, far too many to
scan, but values below `2^20` are their
own 20-bit masks, and a table over all
`2^20` masks is small. The whole problem
is trading the pair scan for that table.

## Approaches

The star arm is the SOS (subset) DP. Seed
`dp[mask] = mask` when that value is
present, then for each bit let every mask
containing the bit absorb the best value
of the mask without it, in blocked ranges
so each mask is visited once per bit.
Afterwards `dp[mask]` is the largest
present value that is a submask of `mask`,
so for each `x` the largest partner
sharing no bit with `x` is
`dp[full ^ x]`, the best submask of `x`'s
complement, and the answer is the largest
`x * dp[full ^ x]`. A positive `x` shares
its own bits with itself, so it is never
its own partner and the distinct-index
condition needs no extra bookkeeping. The
width is measured from the largest value
present, so small inputs get a small
table. The Solution arm instead collapses
duplicates with a `Set` -- equal values
share their bits, so they can never be
the winning pair -- sorts the distinct
values descending, and scans pairs in
that order, breaking the inner scan once
the product can no longer beat the best
disjoint product found; only a zero
answer, where nothing prunes, scans every
distinct pair. The brute arm is the
statement literally: every pair of
distinct indices, qualifying exactly when
`(nums[i] & nums[j]) == 0`, with no DP, no
ordering and no pruning. The differential
checks all three against an independent
oracle that neither propagates a DP, nor
sorts, nor scans pairs: it puts the
present values in a `Set` and, for each
`x`, enumerates every submask of `x`'s
complement, keeping `x * sub` whenever
`sub` is present.

| file | mechanism |
|---|---|
| `max_product_no_common_bits.kara` ★ | SOS DP: seed `dp[x] = x`, blocked per-bit absorption so `dp[mask]` is the largest present submask of `mask`, answer `max(x * dp[full ^ x])`; `O(n + width * 2^width)` time, `O(2^width)` space |
| `max_product_no_common_bits_solution.kara` | the Solution template's arm: dedup with a `Set`, sort distinct values descending with `sort_by(\|a, b\| b.cmp(a))`, scan pairs breaking the inner scan when the product can no longer beat the best; `O(n + d log d)` plus unpruned pairs for `d` distinct values, `O(d)` space |
| `max_product_no_common_bits_brute.kara` | literal definition: every pair `i < j`, qualifying exactly when `(nums[i] & nums[j]) == 0`; `O(n^2)` time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (submask enumeration of each complement against a present-value `Set` -- no DP propagation, no sorting, no pair scan), twenty-three properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. Measuring the
width with `rest >>= 1`, `1 << bit`,
`full ^ *x`, the blocked `while` base loop
with the range `base + step..base + 2 *
step`, and `Vec.filled(size, 0)` in the
star arm; `Set.new()` with
`contains`/`insert` dedup,
`sort_by(|a, b| b.cmp(a))` descending
order, and `break` out of the inner index
loop in the Solution arm; the parenthesized
bitwise test `(nums[i] & nums[j]) == 0` in
the brute arm; and the oracle's `while
true` submask enumeration
`sub = (sub - 1) & complement` with
`p <<= 1` in the differential were all
probed with `karac check` and runs and
work as written. No gaps were found in any
arm (classification: none), and no
workaround phrasing was needed anywhere.

All three arms print the same 3 lines. The
first line is the three examples plus
extras, each answer separated by ` | `:
the examples `[1, 2, 3, 4, 5, 6, 7]`,
`[5, 6, 4]` and `[64, 8, 32]`; the empty
array and a singleton; `[1, 1]` and
`[2, 2, 2]`, where equal values share
their bits; `[1, 2]`; `[7, 8, 9]`;
`[10, 5, 12, 3]`, complementary nibbles;
`[6, 10, 15]`, pairwise sharing;
`[8, 7, 16, 15]`, where 16 and 15 beat the
larger-looking 16 and 8, which share bit
3; the powers of two up to 32;
`[12, 10, 9, 6]`, with one disjoint pair;
`[100, 27, 56, 7]`; `[999999, 1]`, where
999999 is odd and shares bit 0 with 1;
`[1000000, 48575]`, the constraint ceiling
paired with its 20-bit complement; and
`[65536, 65535]`: `12 | 0 | 2048 | 0 | 0 |
0 | 2 | 56 | 50 | 0 | 240 | 512 | 54 |
2700 | 0 | 0 | 48575000000 | 4294901760`;
a big case of 200 deterministic cases,
case `t` of length `2 + t % 99` (reaching
100) with element `i` equal to `((37 * t +
53 * i) % 2047) + 1`, spanning `1..2047`
so the SOS table is 2048 wide (`big case:
checksum 513526916`); and 1000 random
cases from the LCG (seed `3670`: length
uniform in `2..20`, each element uniform
in `1..255`, so zero answers, duplicates
and powers of two occur often -- 234 cases
answer 0, 220 contain a duplicate, 257
contain a power of two, and 766 contain a
disjoint pair) (`1000 random cases:
checksum 977607236`). Every checksum folds
each answer `x` in order as `check =
(check * 131 + x) % 1000000007`.
`max_product_no_common_bits.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
it neither propagates a subset DP as in
the star arm, nor sorts distinct values
as in the Solution arm, nor scans index
pairs as in the brute arm. It puts the
present values in a `Set` and, for each
`x`, enumerates every submask of `x`'s
complement -- `sub = (sub - 1) &
complement` -- keeping `x * sub` whenever
`sub` is present. A present submask of the
complement is exactly a value sharing no
bit with `x`, and it differs from `x`
itself whenever `x` is positive, so it
sits at a different index. Cases are 1000
random cases from the LCG (seed `3670`,
the same generation as the harness), the
200 deterministic big cases, the
structured harness cases, and degenerate
and out-of-constraint inputs (the empty
array, a singleton, zeros, repeated
values, and `[255, 256]` across a byte
boundary; the `10^6` ceiling itself is in
the structured cases). The checksum folds
each oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples |
| P6 | the answer is never negative |
| P7 | a positive answer is attained by an actual disjoint pair |
| P8 | the answer does not exceed the product of the two largest values |
| P9 | reversing the input changes nothing |
| P10 | rotating the input changes nothing |
| P11 | scaling every value by 4 scales the answer by 16 |
| P12 | appending a zero changes nothing |
| P13 | appending the next power of two above every value makes the answer the larger of the old answer and that power times the old maximum |
| P14 | dropping an element cannot raise the answer |
| P15 | appending an element cannot lower the answer |
| P16 | the answer is 0 exactly when no disjoint pair exists |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P21 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | zero answers, duplicates, powers of two and disjoint pairs all actually occur among the random cases (234, 220, 257 and 766) |

All 17,694 checks pass: `1000 cases:
checksum 977607236, 17694 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 200 cases
generated in the loop. The LCG seeded
`3670` (`state = (state * 1103515245 +
12345) % 2147483648`) continues across
cases, and each case is 10000 elements,
each element `state % 4095 + 1` after one
LCG step, so values span `1..4095` and the
SOS table is 4096 wide: about 25000 DP
steps against 10000 seeded and queried
elements per case. Generation is inside
the timed region for every implementation.
The sink folds every answer `ans` as
`check = (check * 131 + ans) %
1000000007`. Every implementation prints
`200 cases: checksum 210455240`; that sink
was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror. The
Kara bench binary is built and measured by
the coordinator (`bench.sh`, in the
`scripts/new-bench.sh` form, builds with
`karac build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.3, relative only; sink `200 cases: checksum 210455240` identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 43 ms |
| Rust (`rustc -O`) | 30 ms |
| Rust (`rustc -O`, overflow-checks) | 32 ms |
| C (`clang -O3`) | 25 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.69 s |
