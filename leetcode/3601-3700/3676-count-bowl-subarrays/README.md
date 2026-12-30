# 3676. Count Bowl Subarrays


You are given an integer array `nums` with
distinct elements. A subarray `nums[l...r]` is
called a **bowl** if it has length at least 3
and the minimum of its two ends is strictly
greater than the maximum of all elements in
between: `min(nums[l], nums[r]) > max(nums[l +
1], ..., nums[r - 1])`. Return the number of
bowl subarrays in `nums`.

```
nums = [2, 5, 3, 1, 4] -> 2
nums = [5, 1, 2, 3, 4] -> 3
nums = [1000000000, 999999999, 999999998] -> 0
```

In the first example the bowls are `[3, 1, 4]`
and `[5, 3, 1, 4]`. In the second they are
`[5, 1, 2]`, `[5, 1, 2, 3]` and `[5, 1, 2, 3,
4]`. In the third the only subarray is the
whole array, and `min(1000000000, 999999998)`
does not beat the interior `999999999`.

This is a public (Medium) problem; the
statement, examples and constraints above were
verified against the LeetCode problem page
(mirrored statement pages agree on all three
examples). The constraints are `3 <=
nums.length <= 10^5`, `1 <= nums[i] <= 10^9`
and `nums` consists of distinct elements. Each
arm is `fn bowl_subarrays(nums: ref Vec[i64])
-> i64` (the solution arm as
`Solution.bowl_subarrays`; the brute arm as
`bowl_subarrays_brute`). The arms also answer
arrays shorter than 3, outside the constraints,
with 0.

The whole problem is noticing that a bowl is
determined by one interior element. Distinct
values give every bowl a unique tallest
interior element `k`, and its ends are forced:
they are the nearest element greater than
`nums[k]` on each side, since anything taller
than `nums[k]` sitting between an end and `k`
would itself be a taller interior element. So
bowls are in bijection with elements that have
a greater element on both sides -- the answer
is at most `n - 2`, however large `n` is, and
the trap is counting endpoint pairs instead,
which overcounts whenever several taller
elements stand on one side. Distinctness is
load-bearing for the bijection: with equal
values the tallest interior element need not
be unique.

## Approaches


The star arm finds those elements with a
decreasing stack in one pass. When `x`
arrives, every smaller stack top it pops has
just met its nearest greater element on the
right, and it counts exactly when the stack is
still non-empty after the pop, which says a
greater element also stands to its left;
elements never popped have no greater element
to the right. The Solution arm splits at the
global maximum instead: every element left of
the peak already has a greater element on its
right (the peak itself), so it counts exactly
when it is not a left-to-right maximum, and a
mirror scan from the right handles the other
side, in `O(1)` extra space. The brute arm is
the statement literally: every pair of ends,
the interior maximum rescanned from scratch.
The differential checks all three against an
independent oracle that precomputes a sparse
table for range-maximum queries and tests
every pair of ends in `O(1)` from two
overlapping table entries.

| file | mechanism |
|---|---|
| `bowl_subarrays.kara` ★ | decreasing stack: a popped element counts when the stack stays non-empty, i.e. it has a greater element on both sides; `O(n)` time, `O(n)` space |
| `bowl_subarrays_solution.kara` | the Solution template's arm: split at the peak, count non-records scanning in from each end with a running maximum; `O(n)` time, `O(1)` extra space |
| `bowl_subarrays_brute.kara` | literal definition: every pair of ends `(l, r)`, interior maximum rescanned, counted when `min(nums[l], nums[r])` beats it; `O(n^3)` time, `O(1)` extra space |
| `differential.kara` | the three arms against an independent oracle (sparse-table range maxima, every endpoint pair tested in `O(1)` -- no stack, no peak split, no interior rescans), twenty-four properties in all, plus the structured harness cases, degenerate and boundary inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes.
`stack[stack.len() - 1]` for the stack top,
`stack.pop()` as a statement discarding the
popped value, `high.max(nums[i])` for a
running maximum, `nums[l].min(nums[r])` for the
smaller end, `(peak + 1..nums.len()).rev()` for
the right-to-left scan, `(1..n).rev()` with a
swap through a temporary for the harness
Fisher-Yates shuffle, a `Vec[Vec[i64]]` of
sparse-table rows with `rows[k - 1][i].max(rows
[k - 1][i + half])` for the build, `1 << k` for
window lengths, and `logs[i / 2] + 1` for the
floor-log table were all probed with `karac
check` and runs and work as written. Writing
`nums.reversed()` is rejected with a diagnostic
pointing at `reverse` -- a guided rejection,
not a gap; the differential clones and calls
`reverse()` on the clone. No gaps
(classification: none).

All three arms print the same 3 lines. The
first line is the three examples plus extras,
space-separated: the examples `[2, 5, 3, 1,
4]`, `[5, 1, 2, 3, 4]` and the decreasing
ceiling triple; the empty array, a lone 7 and
the pair `[7, 1]`, all too short for a bowl;
the triples `[3, 1, 2]`, `[1, 3, 2]` and `[2,
3, 1]`, of which only the first is a bowl; the
increasing `[1, 2, 3]` and decreasing `[3, 2,
1]`; `[9, 2, 5, 1, 7]` and `[4, 1, 3, 2, 5]`,
three bowls each; the monotone `[5, 4, 3, 2,
1]` and `[1, 2, 3, 4, 5]`; `[3, 1, 4, 2, 5]`;
the sawtooth `[10, 1, 9, 2, 8, 3, 7]`; and
`[1000000000, 1, 999999999]`, a bowl at the
value ceiling: `2 3 0 0 0 0 1 0 0 0 0 3 3 0 0
2 3 1`; a big case of 200 deterministic cases,
case `t` of length `3 + t % 10` with element
`i` equal to `1 + (37 * i + 11 * t) % 97`,
distinct within a case because 37 is coprime
to the prime 97 and `i` stays below 12 (`big
case: checksum 173514578`); and 1000 random
cases from the LCG (seed `3676`: length
uniform in `3..12`, the values `1..n` shuffled
by Fisher-Yates from the same LCG, so every
case is a distinct permutation -- 120 cases
answer 0, 880 answer more, the maximum sits at
an end in 314 and inside in 686, 99 are
triples, and 43 are monotone) (`1000 random
cases: checksum 45933083`). Every checksum
folds each answer as `check = (check * 131 +
ans) % 1000000007`. `bowl_subarrays.py` mirrors
the ★ arm and its output is byte-identical.

## Differential


`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it neither
runs a decreasing stack as in the star arm, nor
splits at the peak as in the Solution arm, nor
rescans interiors as in the brute arm. It
precomputes a sparse table for range-maximum
queries -- row `k` holds the maximum of every
length-`2^k` window, built from two
overlapping halves of the row below -- and
then tests every pair of ends `(l, r)` in
`O(1)`, reading the interior maximum from two
overlapping table entries. Cases are 1000
random cases from the LCG (seed `3676`, the
same generation as the harness), the 200
deterministic big cases, the structured
harness cases, and degenerate and boundary
inputs (lengths below 3, and the value ceiling
at either end). The checksum folds each oracle
answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples |
| P6 | the answer is between 0 and `n - 2` |
| P7 | reversing the array leaves the answer unchanged |
| P8 | scaling by 3 and shifting by 100 leaves the answer unchanged |
| P9 | sorting ascending answers 0 |
| P10 | sorting descending answers 0 |
| P11 | appending a new global minimum (0) leaves the answer unchanged |
| P12 | prepending a new global minimum (0) leaves the answer unchanged |
| P13 | appending a new global maximum (100) gains one bowl per suffix maximum other than the last element |
| P14 | prepending a new global maximum (100) gains one bowl per prefix maximum other than the first element |
| P15 | a prefix's answer does not exceed the whole array's |
| P16 | a suffix's answer does not exceed the whole array's |
| P17 | the records identity: the answer is `n` minus the left records minus the right records plus 1 |
| P18 | the star arm is deterministic |
| P19 | each generated case is in the valid domain (a permutation of `1..n`, `3 <= n <= 12`) |
| P20 | the structured harness cases, all arms against the oracle |
| P21 | degenerate and boundary inputs, all arms against the oracle |
| P22 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P23 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P24 | zero and positive answers, the peak at an end and inside, triples and monotone cases all actually occur among the random cases (120, 880, 314, 686, 99 and 43) |

All 18,684 checks pass: `1000 cases: checksum
45933083, 18684 checks over 3 arms: 0
failures`. The checksum folds each oracle
answer as in the harness.

## Benchmarks


The bench runs the ★ arm on 100 cases
generated in the loop. Each case is 100000
elements -- the length ceiling -- a distinct
permutation built from the LCG seeded `3676`
(`state = (state * 1103515245 + 12345) %
2147483648`), one step per case giving an
offset `state % 100000`, element `i` equal to
`(((i * 7919 + offset) % 100000) + 1) * 10000`:
7919 is coprime to 100000, so the residues are
a permutation of `0..99999` and the values span
`10000..1000000000`, touching the value
ceiling. Each case runs the full star arm, the
decreasing-stack pass; generation is inside
the timed region for every implementation. The
sink folds every answer as `check = (check *
131 + ans) % 1000000007`. Every implementation
prints `100 cases: checksum 546130516`; that
sink was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the Rust
mirror (`rustc -O`, and the overflow-checks
twin), the C mirror (`clang -O3`, with the
input and the stack kept in flat static arrays
where the other mirrors allocate a vector per
case) and the Python mirror. The Kara bench
binary is built and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.9-2.0, relative only; sink `100 cases: checksum 546130516` identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 52 ms |
| Rust (`rustc -O`) | 50 ms |
| Rust (`rustc -O`, overflow-checks) | 51 ms |
| C (`clang -O3`) | 46 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 4.43 s |
