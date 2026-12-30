# 3671. Sum of Beautiful Subsequences


You are given an integer array `nums` of length
`n`. For every positive integer `g`, the beauty of
`g` is `g` multiplied by the number of strictly
increasing subsequences of `nums` whose greatest
common divisor (GCD) is exactly `g`. Return the
sum of the beauty values over all positive
integers `g`, modulo `10^9 + 7`.

```
nums = [1, 2, 3] -> 10
nums = [4, 6] -> 12
```

In the first example the strictly increasing
subsequences are the three singletons, the three
pairs and the whole array; five of them have GCD
1, one has GCD 2 and one has GCD 3, for a total
beauty of `5 + 2 + 3 = 10`. In the second, `[4]`,
`[6]` and `[4, 6]` have GCDs 4, 6 and 2, totalling
12.

This is a public (Hard) problem; the statement,
examples and constraints above were verified
against the LeetCode problem page. The constraints
are `1 <= n == nums.length <= 10^4` and `1 <=
nums[i] <= 7 * 10^4`. Each arm is `fn
total_beauty(nums: ref Vec[i64]) -> i64` (the
solution arm as `Solution.total_beauty`; the brute
arm as `total_beauty_brute`). The arms also answer
the empty array, outside the constraints, with 0.
Grouping the beauty sum by subsequence instead of
by `g`, the answer is equally the sum of the GCD
of every non-empty strictly increasing
subsequence, which is the form the brute arm and
the differential oracle use.

The whole problem is turning "GCD exactly `g`"
into a condition that can be counted bucket by
bucket. A subsequence is strictly increasing in
value while keeping the input order, and
duplicates are the trap: equal values can each
start a subsequence but can never extend one
another, so every counting pass below queries
strictly smaller values before recording the
current one. With `m` the largest element, both
fast arms first count, for each `g`, the `F[g]`
strictly increasing subsequences that use only
multiples of `g` -- those whose GCD is a multiple
of `g` -- by filing each element under its
divisors (or sweeping the multiples) scaled by `x
/ g`, and counting increasing subsequences inside
each bucket with a Fenwick tree or a segment tree
over the scaled values. They differ in how they
get from `F[g]` to the answer.

## Approaches


The star arm uses the identity `d = sum of phi(g)
over the divisors g of d`: a subsequence with GCD
`d` contributes `phi(g)` for exactly those `g`
dividing every element, so the answer is the sum
over `g` of `phi(g) * F[g]`, with `phi` from a
sieve up to `m`. Each element is filed under each
of its divisors by trial division, scaled to `x /
g`, in input order, and a Fenwick tree over the
scaled values counts the bucket's strictly
increasing subsequences. The Solution arm recovers
the exact counts instead: `E[g]`, the number with
GCD exactly `g`, is `F[g]` minus `E` over the
proper multiples of `g`, computed from large `g`
down, and the answer is the sum of `g * E[g]`. Its
buckets are built the other way round -- positions
filed by value, multiples of `g` swept in value
order, the `(index, scaled value)` pairs sorted
back into input order -- and counted with an
iterative segment tree. The brute arm is the
statement literally: every non-empty subset of
indices by bitmask, kept exactly when its values
strictly increase along the scan, contributing its
GCD. The differential checks all three against an
independent oracle that runs the textbook dynamic
program over positions, keeping for each index a
`Map` from GCD value to the number of strictly
increasing subsequences ending there with that
GCD.

| file | mechanism |
|---|---|
| `total_beauty.kara` ★ | phi weighting: `sum phi(g) * F[g]`, phi sieve to `m`, each element filed under its divisors by trial division scaled to `x / g`, Fenwick count of strictly increasing subsequences per bucket; `O(m log log m + n sqrt(m) + D log m)` time for `D` divisor entries, `O(m + D)` space |
| `total_beauty_solution.kara` | the Solution template's arm: exact counts `E[g] = F[g] - sum E[proper multiples]` descending, positions filed by value, multiples swept and pairs sorted back into input order, iterative segment tree per bucket; `O(m log m + D log m)` time, `O(m + D)` space |
| `total_beauty_brute.kara` | literal definition: every non-empty index subset by bitmask, strictly increasing subsets contribute their GCD via `g.gcd(x)`; `O(n 2^n)` time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (per-position `Map` from GCD to count of increasing subsequences ending there -- no phi, no divisor buckets, no subset enumeration), twenty-three properties in all, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `nums.iter().max() ?? 0`
for the value ceiling, `(0..=m).collect()` seeding
the phi sieve, `(p..=m).step_by(p)` and
`(g..=m).step_by(g)` for sieve and multiples
sweeps, `Vec.filled(m + 1, [])` for bucket tables
(each inner `Vec` independent, probed by pushing
into one and reading the neighbours' lengths),
`buckets[d].push(...)` and
`positions[nums[i]].push(i)` for filing, `i & -i`
for the Fenwick lowbit, pairs as `Vec[(i64, i64)]`
sorted with `sort_by_key(|p| p.0)`,
`(1..=m).rev()` for the descending exact-count
pass, an empty `(2 * g..=m).step_by(g)` once `2 *
g` passes `m`, `1 << n` with `mask & (1 << i) !=
0` and `break` in the brute arm, `g.gcd(nums[i])`
with `gcd(0, 5) = 5`, and in the oracle a
`Vec[Map[i64, i64]]` iterated as `for (d, c) in
dp[j].iter()` with updates through a bound `entry`
slot were all probed with `karac check` and runs
and work as written. Writing `nums.max()` is
rejected with a diagnostic pointing at
`.iter().max()`, and `mp.get(k) ?? []` for a `Vec`
value is rejected as a reference to a temporary
outliving its statement, with `if let Some(got) =
mp.get(k)` the working form -- guided rejections,
not gaps. Kara's `%` keeps the sign of the
dividend (probed: `-5 % 1000000007` is `-5`), so
the Solution arm normalizes its subtraction
explicitly rather than assuming a Euclidean
remainder. No gaps (classification: none).

All three arms print the same 3 lines. The first
line is the two examples plus extras, space-
separated: the examples `[1, 2, 3]` and `[4, 6]`;
the empty array; lone 1 and lone 70000 at the
value ceiling; three equal 2s, the decreasing `[3,
2, 1]`, and three equal 1s, where only singletons
are strictly increasing; `[6, 10, 15]`, whose
pairwise GCDs are 2, 3 and 5; `[4, 6, 8, 12]` and
`[5, 5, 6, 6, 7]`, with duplicates that cannot
extend each other; powers of two `[2, 4, 8, 16,
32]`; the increasing `[1, 2, 3, 4, 5, 6, 7, 8]`
and its reverse, which answers the plain sum 36;
`[6, 6, 10, 15, 30]`; the ceiling pair in both
orders, `[69999, 70000]` gaining the extra GCD-1
pair over `[70000, 69999]`; and `[12, 18, 20, 27,
30, 36]`: `10 12 0 1 70000 6 6 3 42 64 41 160 298
36 138 140000 139999 350`; a big case of 200
deterministic cases, case `t` of length `1 + t %
12` with element `i` equal to `1 + (37 * t + 53 *
i + 17 * t * i) % 700`, lengths staying small
enough for the brute arm's literal subset
enumeration while values span 1..700 (`big case:
checksum 578230212`); and 1000 random cases from
the LCG (seed `3671`: length uniform in `1..12`,
each element uniform in `1..30`, so duplicates and
shared factors occur often -- 103 cases are
singletons, 437 contain a duplicate value, 158
have no strictly increasing pair, 702 have an
increasing pair with GCD above 1, and 203 contain
a 1) (`1000 random cases: checksum 476601372`).
Every checksum folds each answer as `check =
(check * 131 + ans) % 1000000007`.
`total_beauty.py` mirrors the ★ arm and its output
is byte-identical.

## Differential


`differential.kara` holds copies of the three arms
and an independent oracle. The oracle shares no
mechanism with any arm: it neither weights
divisibility counts by phi as in the star arm, nor
subtracts exact counts over multiples as in the
Solution arm, nor enumerates subsets as in the
brute arm. For each index `i` it keeps a `Map`
from GCD value to the number of strictly
increasing subsequences ending at `i` with exactly
that GCD, extending every earlier smaller
element's map through `gcd(d, nums[i])` and adding
the singleton, and the answer sums `d` times its
count over every ending position. Cases are 1000
random cases from the LCG (seed `3671`, the same
generation as the harness), the 200 deterministic
big cases, the structured harness cases, and
degenerate and boundary inputs (the empty array,
repeated values, and `[70000, 70000]` at the
ceiling). The checksum folds each oracle answer as
in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples, plus `[6, 10, 15]` answering 42 |
| P6 | the answer is a residue modulo `1000000007` |
| P7 | the answer is at least the plain sum (the singletons) and at most `30 * (2^n - 1)` |
| P8 | sorting descending leaves only singletons, answering the plain sum |
| P9 | sorting ascending never decreases the answer |
| P10 | scaling every element by 3 scales the answer by 3 |
| P11 | prepending 31, above every generated value, adds only its singleton |
| P12 | appending 31 adds its singleton plus one GCD-1 extension of every strictly increasing subsequence |
| P13 | a prefix's answer does not exceed the whole array's |
| P14 | appending another copy of the minimum adds only its singleton |
| P15 | prepending another copy of the maximum adds only its singleton |
| P16 | a constant triple answers three singletons |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate and boundary inputs, all arms against the oracle |
| P21 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | singletons, duplicates, cases with no increasing pair, cases with an increasing pair sharing a factor, and cases containing a 1 all actually occur among the random cases (103, 437, 158, 702 and 203) |

All 17,683 checks pass: `1000 cases: checksum
476601372, 17683 checks over 3 arms: 0 failures`.
The checksum folds each oracle answer as in the
harness.

## Benchmarks


The bench runs the ★ arm on 3 cases generated in
the loop. Each case is 10000 elements -- the
length ceiling -- drawn from the LCG seeded `3671`
(`state = (state * 1103515245 + 12345) %
2147483648`), each element `state % 70000 + 1`
after one LCG step, so values span the whole
1..70000 range, continuing across cases. Each case
runs the full star arm: phi sieve to the largest
element, divisor buckets, and a Fenwick count per
bucket; generation is inside the timed region for
every implementation. The sink folds every answer
as `check = (check * 131 + ans) % 1000000007`.
Every implementation prints `3 cases: checksum
145487486`; that sink was verified on the Kara
bench source (`karac check` and `karac __mir-
run`), the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`clang -O3`,
with the divisor buckets kept flat -- entries
counted per divisor, prefix-summed into offsets,
and scattered stably into one array -- where the
other mirrors allocate a vector per bucket) and
the Python mirror. The Kara bench binary is built
and measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds with
`karac build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.3, relative only; sink `3 cases: checksum 145487486` identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 61 ms |
| Rust (`rustc -O`) | 71 ms |
| Rust (`rustc -O`, overflow-checks) | 73 ms |
| C (`clang -O3`) | 49 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.46 s |
