# 3444. Minimum Increments for Target Multiples in an Array

Given `nums` and `target`, one operation
increments any single element of `nums` by 1.
Return the minimum number of operations after
which every value in `target` has at least one
multiple among the elements of `nums`.

```
nums = [1,2,3],   target = [4]    -> 1
nums = [8,4],     target = [10,5] -> 2
nums = [7,9,10],  target = [7]    -> 0
```

In the first example incrementing `3` to `4`
gives a multiple of 4. In the second, `8` to `10`
covers both 10 and 5 in 2 operations. In the
third, `7` is already a multiple of 7.

**Constraints:** `1 <= nums.length <= 5 * 10^4`;
`1 <= target.length <= 4`; `target.length <=
nums.length`; `1 <= nums[i], target[i] <= 10^4`.
Each arm is
`fn minimum_increments_for_target_multiples_in_an_array(
nums: Vec[i64], target: Vec[i64]) -> i64` (the
solution arm as
`Solution.minimum_increments_for_target_multiples_in_an_array`;
the brute arm as
`minimum_increments_for_target_multiples_in_an_array_brute`).
Outside the constraints, an empty `target` answers
0 and an empty `nums` with targets to cover
answers -1 on all three arms.

The key observation is that an optimal answer
assigns each element a subset of the targets --
possibly empty, the subsets disjoint and covering
all targets -- and increments it to a multiple of
every target in its subset, which means a multiple
of the subset's lcm, at cost
`(lcm - x % lcm) % lcm`. With at most 4 targets
there are only 16 subsets, so the problem is
choosing the assignment. One trap: pricing each
subset by its cheapest element and then combining
subsets freely can undercount, because the same
element may be cheapest for two subsets
separately while covering both together costs far
more -- `nums = [6, 5]`, `target = [4, 9]` would
give `2 + 3 = 5` that way, but the true answer is
6. All three arms therefore decide element by
element, so each element is used at most once.

Subset lcms are capped, exactly. Covering each
target separately, on distinct elements (there are
at least as many elements as targets), costs at
most `B = sum(target[j] - 1)`, so the optimum
never exceeds `B`. A subset whose lcm `L` exceeds
`B + max(nums) + 1` would cost `L - x > B` on
every element `x` (since `x <= max(nums) < L`, the
cheapest multiple is `L` itself), so such a subset
can never appear in an optimal answer: capping
its lcm at a sentinel and pricing it at infinity
cannot create a false cheap multiple or change
the optimum. The cap check `q > limit / t` runs
before the multiply in `lcm = q * t`, so no
intermediate overflows `i64` either -- under the
constraints the exact lcm is at most
`(10^4)^4 = 10^16` and would fit, but the cap
keeps every cost and DP sum small. The cap proof
does use `target.length <= nums.length`; that is
given by the constraints.

## Approaches

| file | mechanism |
|---|---|
| `minimum_increments_for_target_multiples_in_an_array.kara` ★ | subset lcm costs plus bitmask DP over covered-target masks: `dp[mask]` is the cheapest cost covering exactly `mask` with the elements processed so far, and each new element is skipped or assigned a nonempty subset of the uncovered targets. The DP updates in place in decreasing-popcount mask order -- a transition `mask -> mask \| sub` lands on a strictly larger popcount, already processed as a source for this element, and no source mask is updated before its turn -- so each element is used at most once with no dp copy per element. `O(n * 3^m)` transitions, `O(2^m)` space, `m <= 4` |
| `minimum_increments_for_target_multiples_in_an_array_solution.kara` | the Solution template's arm: memoized recursion over `(index, mask)`, the cheapest way to cover the targets outside `mask` from element `index` on, skipping the element or assigning it any nonempty subset of the uncovered targets. Each of the `(n + 1) * 2^m` states is solved once, `O(n * 3^m)` transitions; recursion depth is `n`, which the harness keeps at 32 and which is this arm's weakness at `n = 5 * 10^4` next to the star's iteration |
| `minimum_increments_for_target_multiples_in_an_array_brute.kara` | literal assignment enumeration: walk the elements, try assigning each every nonempty subset of the still-uncovered targets in turn (larger subsets first, so a good bound is found early), then try skipping it, keeping the cheapest complete assignment. The only pruning is the incumbent bound -- no memoization, so the same `(index, mask)` state reached by different assignments is re-explored. Only feasible at the harness's small sizes |
| `differential.kara` | the three arms against a literal oracle (below), eight more properties, and fixed example / reuse-trap / cap / empty cases |

In all three arms, assigning an element an
already-covered target too could only raise the
lcm and hence the cost, so restricting assignments
to subsets of the uncovered targets loses nothing.

Idiomatic probing notes. Kara has no
standard-library gcd -- `6.gcd(10)` is rejected
with error E0236 ("no method 'gcd' on type
'i64'", probed here, the same gap noted at kata
1766) -- so each arm carries a small Euclid
helper. The bitmask idioms all work as written:
`1 << m`, `mask >> j & 1`, `full ^ mask` for the
uncovered set, and submask enumeration by
`sub = (sub - 1) & rem`. `Vec.filled(size, value)`
builds the dp, cost and `Vec[Option[i64]]` memo
tables, and the solution arm's recursion passes
`nums` / `lcms` as `ref` and the memo as
`mut ref` without friction. `karac fmt` is applied
to all five `.kara` files.

All three arms print the same 3 lines: the three
examples above plus the reuse trap (`[6,5]`,
`[4,9]`), a target of 1 (`[1]`, `[1]`), a single
element (`[10]`, `[3]`), an already-covered set
(`[6,10,15]`, `[6,10,15]`), a shared-lcm set
(`[5,5,5,5]`, `[6,10,15,30]`, where one element
raised to 30 covers everything), a cap case
(`[1,1,1,1]`, `[9973,9967,9949,9941]`, four large
primes covered separately), `[12,18,20]` /
`[8,9,5]`, `[2,4,8,16]` / `[3,5,7,11]`,
`[1,10000]` / `[9999,2]`, the empty target list
(`[5,6]`, `[]`) and the empty array (`[]`, `[3]`);
a big case of 32 elements, `nums[i] = 1 + (i *
7919) % 10000`, target `[360,420,540,630]`, whose
subset lcms run into the thousands so sharing an
element genuinely competes with covering targets
separately; and 2000 random cases from the LCG
(4..7 elements of 1..30, 1..4 targets of 1..15,
so duplicate targets, shared lcms and
already-covered targets all occur, at sizes the
brute arm can enumerate). The checksum folds each
answer in as
`check = (check * 131 + got) % 1000000007`.

```
1 2 0 6 0 2 0 25 39826 4 9 9998 0 -1
big case: 32 elements, answer 22
2000 random cases: checksum 49420726
```

`minimum_increments_for_target_multiples_in_an_array.py`
mirrors the ★ arm (subset lcm costs, capped,
in-place popcount-order DP) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle that shares no lcm arithmetic
with them: for each element and subset it finds
the covering cost by literally incrementing a copy
of the element one at a time until it is divisible
by every target in the subset, giving up
(infinity) only once the increments pass the
separate-cover bound `sum(target[j] - 1)`, past
which no optimal answer can use that assignment;
it then combines the per-element costs with a
plain dp-copy-per-element mask DP. So the
gcd/lcm/cap machinery is checked against the
definition, while the three search structures
check each other. 1500 random cases from the LCG
(4..7 elements of 1..20, 1..4 targets of 1..6),
plus fixed example, reuse-trap, already-covered,
shared-lcm, cap (`[1,1,1]` / `[101,103,107]`,
answer `100 + 102 + 106 = 308`), duplicate-target
and empty cases on all three arms and the oracle
before the loop.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | bounds: nonnegative, at least the hardest single target's cheapest cover, at most covering every target separately |
| P3 | reversing `nums` changes nothing |
| P4 | reversing `target` changes nothing |
| P5 | an extra copy of an element can only help |
| P6 | adding target 1 changes nothing |
| P7 | appending the targets themselves answers 0 |
| P8 | shifting every element by the lcm of all targets changes nothing |
| P9 | the arms agree |
| P10 | a single target is its cheapest one-element cover |

All 22,560 checks pass: `1500 cases: checksum
227688829, 22560 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer, as in
the harness.

## Benchmarks

The bench runs the ★ arm on 40 cases from the
LCG, each with 1500..2500 elements of 1..10000
and 4 targets of 1000..10000, folding each answer
into the checksum. Every implementation prints
`40 queries: checksum 915759707`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 1.3--1.6 with sibling katas running,
so the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
14 ms, Rust 17 ms, C 12 ms, Python 1.08 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
